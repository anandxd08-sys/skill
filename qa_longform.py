#!/usr/bin/env python3
"""Frame-by-frame QA for a 16:9 long-form mythology video (every frame, any length).

Checks:
  SPECS     resolution, fps, duration (target 5-6 min, warn outside 4.5-7.5), audio stream
  LOUDNESS  integrated LUFS / true peak (target -14 LUFS, peak <= -1 dBTP)
  FLICKER   one-frame brightness blips in any of 16x9 screen tiles (lights, shadows, z-fighting, textures)
            and whole-frame brightness blips; reports frame + tile so you can look at the exact spot
  POPS      sudden frame-difference spikes that are not planned cuts/transitions
  CUTS      hard cuts detected vs the cuts you planned (the channel wants as few cuts as possible)
  STALE     spans where the picture 2 s later is almost the same as now (pacing: never stuck > 2 s)
  BLACK / WHITE / FROZEN frames
  SHEETS    contact sheets (one per minute, a thumbnail every 2 s, timecodes burned in) for visual review
  PLAN      if plan.json has "beats", checks no gap between subject changes is longer than max_hold_s

Usage:
  python qa_longform.py VIDEO.mp4 OUTDIR [plan.json]

plan.json (all keys optional):
  {"cuts": [frame, ...],                 # planned hard cuts (e.g. into a flashback)
   "planned": [[a, b], ...],             # planned transition windows (flashes, dissolves, whip pans)
   "beats": [{"f": 0, "subject": "Krishna"}, ...],
   "max_hold_s": 2.0}

Exit code 0 = no findings, 1 = findings (read OUTDIR/qa_report.txt).
Needs: ffmpeg, ffprobe, numpy, Pillow.
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

if len(sys.argv) < 3:
    sys.exit(__doc__)
vid, out = sys.argv[1], sys.argv[2]
plan = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
os.makedirs(out, exist_ok=True)
run = lambda *a: subprocess.run(a, capture_output=True, text=True)
R, findings = [], []


def finding(msg):
    findings.append(msg)
    R.append("!! " + msg)


# ---------------------------------------------------------------- specs + loudness
pr = json.loads(run("ffprobe", "-v", "error", "-show_entries",
                    "stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels:format=duration",
                    "-of", "json", vid).stdout)
v = next(s for s in pr["streams"] if s["codec_type"] == "video")
au = [s for s in pr["streams"] if s["codec_type"] == "audio"]
num, den = map(int, v["r_frame_rate"].split("/"))
fps = num / den
dur = float(pr["format"]["duration"])
R.append(f"SPECS {v['codec_name']} {v['width']}x{v['height']} {fps:.3f} fps, {dur:.2f} s ({dur / 60:.2f} min); audio: "
         + (", ".join(f"{s['codec_name']} {s['sample_rate']} Hz {s['channels']}ch" for s in au) or "NONE"))
if v["width"] * 9 != v["height"] * 16:
    finding(f"aspect is not 16:9 ({v['width']}x{v['height']})")
if abs(fps - 30) > 0.01:
    finding(f"fps {fps:.3f}, expected 30")
if not 270 <= dur <= 450:
    R.append(f"note: duration {dur / 60:.2f} min is outside the usual 4.5-7.5 min")
if not au:
    finding("no audio stream")
else:
    e = run("ffmpeg", "-hide_banner", "-i", vid, "-map", "0:a:0", "-af", "ebur128=peak=true", "-f", "null", "-").stderr
    tail = e[e.rfind("Summary:"):]
    vals = {}
    for line in tail.splitlines():
        p = line.split()
        if len(p) >= 2 and p[0] in ("I:", "Peak:"):
            vals[p[0]] = float(p[1])
    R.append(f"LOUDNESS integrated {vals.get('I:')} LUFS, true peak {vals.get('Peak:')} dBTP")
    if "I:" in vals and not -15.5 <= vals["I:"] <= -12.5:
        finding(f"loudness {vals['I:']} LUFS, target -14")
    if vals.get("Peak:", -99) > -0.9:
        finding(f"true peak {vals['Peak:']} dBTP, keep <= -1")

# ---------------------------------------------------------------- decode every frame small
W, H = 96, 54
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", vid, "-vf", f"scale={W}:{H}:flags=area", "-f", "rawvideo",
                      "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
n = len(F)
Y = (F.astype(np.float32) / 255) @ np.array([0.2126, 0.7152, 0.0722], np.float32)  # n,H,W luma
tc = lambda f: f"{int(f / fps // 60)}:{f / fps % 60:05.2f} (f{f})"

planned = set()
for a, b in plan.get("planned", []):
    planned.update(range(a - 2, b + 3))
for c in plan.get("cuts", []):
    planned.update(range(c - 2, c + 3))

# ---------------------------------------------------------------- frame diff, cuts, pops
diff = np.abs(np.diff(Y, axis=0)).mean(axis=(1, 2))                      # n-1
med = np.array([np.median(diff[max(0, i - 15):i + 16]) for i in range(len(diff))])
yy = Y.reshape(n, -1)
yc = yy - yy.mean(1, keepdims=True)
corr = (yc[1:] * yc[:-1]).sum(1) / (np.linalg.norm(yc[1:], axis=1) * np.linalg.norm(yc[:-1], axis=1) + 1e-6)
cuts = [i + 1 for i in range(len(diff)) if corr[i] < 0.55 and diff[i] > 0.06]
unplanned_cuts = [c for c in cuts if c not in planned]
R.append(f"CUTS detected {len(cuts)} ({len(cuts) / max(dur / 60, 1e-6):.1f}/min); planned {len(plan.get('cuts', []))}")
for c in unplanned_cuts[:40]:
    finding(f"unplanned hard cut at {tc(c)}: replace with a camera move, or add it to plan 'cuts' if intended")
pops = [i + 1 for i in range(len(diff)) if diff[i] > 3 * med[i] + 0.012 and (i + 1) not in planned and (i + 1) not in cuts]
for p in pops[:40]:
    finding(f"pop (sudden jump) at {tc(p)}")

# ---------------------------------------------------------------- flicker: one-frame blips per tile and globally
TY, TX = 9, 16
T = Y[:, :H // TY * TY, :W // TX * TX].reshape(n, TY, H // TY, TX, W // TX).mean(axis=(2, 4))  # n,9,16
flick = {}
for name, S, thr in (("tile", T, 0.035), ("frame", Y.mean(axis=(1, 2))[:, None, None], 0.012)):
    d1 = S[1:-1] - S[:-2]          # change into frame i
    d2 = S[2:] - S[1:-1]           # change out of frame i
    back = np.abs(S[2:] - S[:-2])  # neighbours agree with each other
    blip = (np.abs(d1) > thr) & (np.abs(d2) > thr) & (np.sign(d1) != np.sign(d2)) & (back < 0.5 * np.minimum(np.abs(d1), np.abs(d2)))
    for i, ty, tx in zip(*np.nonzero(blip)):
        f = int(i) + 1
        if f in planned:
            continue
        flick.setdefault(f, []).append(name if name == "frame" else f"tile r{ty}c{tx}")
fl = sorted(flick)
R.append(f"FLICKER frames with one-frame blips: {len(fl)}")
for f in fl[:60]:
    finding(f"flicker at {tc(f)} in {', '.join(flick[f][:6])}{' ...' if len(flick[f]) > 6 else ''}")

# ---------------------------------------------------------------- black / white / frozen
for f in [i for i in range(n) if Y[i].mean() < 0.04 and i not in planned][:20]:
    finding(f"black frame at {tc(f)}")
for f in [i for i in range(n) if Y[i].mean() > 0.93 and i not in planned][:20]:
    finding(f"white frame at {tc(f)}")
start = None
for i in range(len(diff) + 1):
    still = i < len(diff) and diff[i] < 0.0015
    if still and start is None:
        start = i
    elif not still and start is not None:
        if i - start >= 12:
            finding(f"frozen picture {tc(start)} -> {tc(i)} ({(i - start) / fps:.1f} s): every hold needs a creeping move")
        start = None

# ---------------------------------------------------------------- stale: picture 2 s later nearly the same
lag = int(round(2 * fps))
if n > lag:
    d2s = np.abs(Y[lag:] - Y[:-lag]).mean(axis=(1, 2))
    start = None
    for i in range(len(d2s) + 1):
        st = i < len(d2s) and d2s[i] < 0.02
        if st and start is None:
            start = i
        elif not st and start is not None:
            if i - start >= int(fps):  # stale for 1 s+ beyond the 2 s window
                finding(f"stale framing {tc(start)} -> {tc(i + lag)}: the shot barely changes for {(i + lag - start) / fps:.1f} s")
            start = None
R.append(f"MOTION mean frame diff {diff.mean() * 255:.2f}/255; held frames (diff<0.3/255) {(diff < 0.3 / 255).mean() * 100:.0f}%")

# ---------------------------------------------------------------- plan pacing
beats = sorted(plan.get("beats", []), key=lambda b: b["f"])
if beats:
    mh = plan.get("max_hold_s", 2.0)
    edges = [b["f"] for b in beats] + [n]
    for b, nxt in zip(beats, edges[1:]):
        if (nxt - b["f"]) / fps > mh + 0.25:
            finding(f"plan: '{b.get('subject', '?')}' held {(nxt - b['f']) / fps:.1f} s from {tc(b['f'])} (max {mh} s)")
    R.append(f"PLAN {len(beats)} beats, mean hold {(n / fps) / len(beats):.2f} s")

# ---------------------------------------------------------------- contact sheets: 1 per minute, 1 thumb per 2 s
def grab(frames, w, h):
    """Exact frames by frame number (decode order), one decoding pass. Timestamp seeking can land a frame off."""
    frames = sorted(set(f for f in frames if 0 <= f < n))
    if not frames:
        return {}
    expr = "+".join(f"eq(n\\,{f})" for f in frames)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", vid, "-vf", f"select='{expr}',scale={w}:{h}", "-fps_mode",
                          "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    imgs = [Image.frombytes("RGB", (w, h), raw[i * w * h * 3:(i + 1) * w * h * 3]) for i in range(len(raw) // (w * h * 3))]
    return dict(zip(frames, imgs))


tw, th, cols, per = 320, 180, 5, 30
idx = list(range(0, n, lag))
thumbs = {}
for s in range(0, len(idx), 200):  # keep the select expression short
    thumbs.update(grab(idx[s:s + 200], tw, th))
for s in range(0, len(idx), per):
    chunk = idx[s:s + per]
    rows = (len(chunk) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * (th + 18)), (20, 20, 20))
    dr = ImageDraw.Draw(sheet)
    for k, f in enumerate(chunk):
        if f in thumbs:
            sheet.paste(thumbs[f], ((k % cols) * tw, (k // cols) * (th + 18) + 18))
        dr.text(((k % cols) * tw + 4, (k // cols) * (th + 18) + 3), tc(f), fill=(255, 220, 120))
    sheet.save(os.path.join(out, f"sheet_{s // per + 1:02d}.jpg"), quality=88)
R.append(f"SHEETS {(len(idx) + per - 1) // per} contact sheets in {out}/ (look at every one)")

# flagged frames at full size, as [frame before | flagged frame | frame after], for close inspection
flagged = sorted(set(fl[:20] + pops[:10] + unplanned_cuts[:10]))
full = grab([g for f in flagged for g in (f - 1, f, f + 1)], v["width"], v["height"])
for f in flagged:
    strip = Image.new("RGB", (3 * v["width"], v["height"]))
    for k, g in enumerate((f - 1, f, f + 1)):
        if g in full:
            strip.paste(full[g], (k * v["width"], 0))
    strip.save(os.path.join(out, f"flag_f{f:05d}.jpg"), quality=90)

R.insert(0, f"QA {vid}: {'PASS - no findings' if not findings else f'{len(findings)} FINDINGS'}")
open(os.path.join(out, "qa_report.txt"), "w").write("\n".join(R) + "\n")
print("\n".join(R))
sys.exit(1 if findings else 0)
