---
name: hindi-mythology-longform
description: Make the user's long-form (5-6 min, 16:9, 1080p) Hindi mythology YouTube videos about Shri Krishna, Radha Rani, Vrindavan and the Hindu gods, from topic and BORED-structured script (with ElevenLabs emotion tags) to a rendered, checked animation with chibi characters in a solid 3D world (three.js inside Remotion), fast pacing, smooth camera with clean cuts, and every story verified against the original scriptures. Use whenever the user asks for a new video, script, topic, title, thumbnail or render for their mythology / Krishna-Radha / bhakti channel, mentions BORED, or sends a voiceover for such a video.
---

# Hindi mythology long-form videos (Krishna, Radha, Vrindavan, the gods)

The user's channel tells Hindu mythological stories in Hindi: mostly Shri Krishna and Radha Rani, Vrindavan and its
people, Vishnu and the other gods. Each video opens a curiosity and resolves it with real stories from the
scriptures. This skill is the user's standing brief: follow it without re-asking what is decided here. Record every
new rule the user gives in the **Training log** at the bottom.

**Start every video from `templates/project/`.** It is the complete, working project of video 04 ("Krishna Ne Indra Ko
Saza Kyun Nahi Di?"): 3D engine, chibi cast, sets, timeline, camera system, checks, render and join scripts, voice
alignment and the music/SFX score. Copy it, then change the story parts. Do not rebuild the engine from scratch and do
not go back to CSS-3D or painted-card worlds: that is what went wrong in v1 (see "Never again").

## What is fixed (the user's rules)
- **Length:** about 5-6 minutes (narration 800-1,000 Hindi words), unless the user says otherwise.
- **Format:** 16:9, **1920x1080, 30 fps**, H.264 + AAC 48 kHz, -14 LUFS. No captions unless asked.
- **Script structure: BORED** (Beginning curiosity, Open the loop, Recurring stages, End with the real answer, Direct
  call to action). `references/script-bored.md`.
- **Truth:** every story checked against the original texts and attributed; never fake, one-sided or hurtful.
  `references/sources.md`.
- **Voice:** the user makes the voice in ElevenLabs from our script (Devanagari Hindi, English emotion tags in square
  brackets `[sweetly]`, `[loud]`...). We build the video on their audio and never trim or replace it.
- **Characters:** chibi (big round heads, glossy eyes, soft blush, plum outline #2b1a2e); approved cast in
  `templates/project/src/govinda/chars.js` (Krishna, Radha, gopis, Yashoda, Nanda, sakhas, Garga, brahmana, Indra,
  Airavata, cows...). Main characters must look the same in every video.
- **World:** SOLID 3D: ground, houses, hills/mountains, trees, clouds, pillars, altars are real three.js meshes with
  ink outlines and scene lighting. Only characters and small props/effects are flat cards. `references/visual-style.md`.
- **Sharp:** no depth-of-field blur, no motion blur. The only blur allowed is a ≤4-frame whip between two scenes.
- **Pace and camera:** new subject/angle/action every 1-2 s. The camera holds with a slow push-in, glides smoothly
  between nearby framings, and CUTS cleanly for big jumps (cuts are allowed).
- **Zero visual defects:** no flicker, no half or cut faces, no face filling the screen, nobody inside a house/hill/
  another character, no wall filling the frame, no camera flying through a character, no empty shots by accident.
- **Final format 1080p.** Deliver the video only after the checks below pass.

## Pipeline (one video)
1. **Topic + curiosity.** Without a topic, propose 3-5 (Hinglish titles when asked), each a B question with its sources.
2. **Sources first,** then **SCRIPT.md** from `templates/SCRIPT_TEMPLATE.md` (`make_script.py` in the project shows the
   generator): BORED parts, numbered lines with ElevenLabs tags + a visual note per line that names the 3D set and the
   shot, 3 titles, 3 thumbnail ideas, paste-ready tagged + clean copies. **Send it and wait for the voiceover.**
3. **Voice timings:** `whisper voice16k.wav --model medium --language hi --word_timestamps True --output_format json`
   (check the JSON covers the whole length; Whisper can skip a stretch: re-run that clip and merge), then
   `python3 voice/align.py voice.json make_script.py` → `lines.json` (per script line start/end) + `mouth.json`
   (mouth openness per frame for lip-sync).
4. **Timeline** (`src/govinda/video.tsx`): segments (`set`, `from`/`to` via `F(line, frac)`, camera `keys`, `actors`,
   `params`, `trans`). Write camera keys as holds (two keys with a small move) per beat; the camera system turns them
   into holds, glides and cuts (see "Camera system"). Reactions land 0-3 frames before their word.
5. **Sets and cast** (`sets.tsx`, `stage.tsx`, `chars.js`): reuse VillageSet / MeadowSet / SkyCourt / StormWorld or add
   new ones with the 3D parts in `stage.tsx`: `Ground`, `House`, `Hill` (with `under` for a lifted hill), `FarHills`,
   `Tree3`, `Cloud3`, `Pillar3`, `Altar3`, `Disc` (pond/rug), `Root3`, `Card` (characters/props), lights in `LIGHTS`
   (day, storm, golden, dusk, divine, court).
6. **Checks before any render (numbers, not images):** bundle each tool with esbuild and run it in node:
   `npx esbuild tools/<t>.ts --bundle --platform=node --format=cjs --loader:.js=jsx --outfile=/tmp/<t>.cjs && node /tmp/<t>.cjs`
   - `motion.ts`: max camera speed ≤ 30 units/frame, **0 y-bobs**, 0 shots < 0.8 s.
   - `audit.ts`: faces cut by the frame edge during holds, faces > 72 % of the height, cards crossing the camera,
     actors inside houses/hill, same-depth overlaps, walls filling the frame, camera against a house.
   - `emptyshots.ts`: no stretch > 1.5 s without a character unless it is a planned establishing/transition shot.
   Fix by editing that shot's keys or actor positions; re-run until clean (a few brief edge cuts on background animals
   are acceptable; list them for the user).
7. **One look sheet:** 24 stills at scale 0.25 across the video (`GL=swangle node stills.mjs <Comp> <prefix> f1,f2,... 0.25`),
   tiled 6x4 with ffmpeg into ONE image. Check: subjects framed, no empty sky, no walls in the face, nothing floating
   or see-through. Show the user the first Krishna/Radha stills of a new look before the full render.
8. **Sound:** `audio/score.py` (tanpura, bansuri motif, tabla, storm drums, SFX from the events, ducking under the
   voice) → `mix.wav` at -14 LUFS, true peak ≤ -1 dBTP. Lock picture timing first.
9. **Render (1080p):** three resumable background jobs, ~2.5 h total for 5.8 min on 4 CPUs:
   `tools/render3d.sh 0 3499 e1`, `tools/render3d.sh 3500 6999 e2`, `tools/render3d.sh 7000 10494 e3`
   (start them 20 s apart, `run_in_background`, timeout 7200000). Jobs stop at the 2-hour limit: just start the same
   three commands again; the script resumes at the first missing frame. Wait for the notifications; do not poll.
10. **Join + verify:** `P=e tools/assemble3d.sh` → mp4 with the mix; check frame count and duration; make one sheet at
    1 frame/second of any range the user complained about before, plus one 1-frame-per-10-s overview.
11. **Deliver** (SendUserFile): final MP4, thumbnail, SCRIPT.md with sources, title + description text, short honest
    list of anything still imperfect. Then add what was learned to the Training log.

## Camera system (framing.ts: `fixActors`, `shotKeys`)
- Keys joined by a small move (< 260 units and < 8°) form a hold; a move to a nearby framing (< 650 units, < 14°)
  becomes a smootherstep glide timed so its PEAK speed stays ≤ ~28 units/frame (1° of turn counts as 40 units);
  anything bigger, or a glide that cannot get enough time, becomes a **clean cut** in the middle of the old move.
- No shot shorter than 20 frames; no cut within 12 frames of a segment start/end.
- One framing pull-back per hold (straight back only). The shot's subjects (actors ≥ 50 % visible in the written
  framing) must stay fully in frame, so the fix can never aim the camera at empty sky.
- `fixActors` pushes anyone standing inside a house to its front, anyone inside the meadow hill to its foot, and
  separates two cards at the same depth.
- Characters fade out when the camera passes within ~450 units (`nearFade`), so a face never fills the screen.
- NEVER add automatic mid-move arcs/crane bumps or per-key offsets: they made the camera bob (v2 feedback).

## Never again (mistakes already made, with the fix)
| Mistake | Fix |
|---|---|
| World built from CSS-3D painted cards: transparent roofs, ground vanishing under the hill, trees/people/hill disappearing, floating roof planes | Solid three.js meshes (`stage.tsx`), depth buffer, ink hulls |
| Lens/DOF and motion blur: blurry faces, blurry hill | No blur at all; only a ≤4-frame whip between scenes |
| Camera flew through characters → giant half face on screen | `nearFade` + check `card crosses the camera` in audit |
| Gopi standing inside a house, cow cut by a plane | `fixActors` + audit `inside a house` |
| Auto "arc over the crowd" + per-key pull-backs → camera bobbing up and down (0:39-0:50) | `shotKeys`: holds, slow glides, clean cuts |
| Pull-back search pointed the camera at sky to avoid faults | subjects must stay fully in frame |
| Fast moves strobing at 30 fps | peak-speed limit, else cut |
| Character SVGs did not load as textures (duplicate attributes) | `dedupAttrs` in `stage.tsx` (strict XML) |
| Hill faces culled (wrong triangle winding → black blob) | fixed in `hillGeometry`; check a still of any new mesh |
| Rendering was slow (one software-GPU process per Chrome, 120 % CPU) | 3 separate render processes, texture cache ≤ 80, no mipmaps on big textures, PCF shadows 1536 |
| Resume script re-rendered everything (`ls \| grep -q` under `pipefail`) | `[ -f ]` per frame in `render3d.sh` |
| Join script failed silently (`ls \| head` under `pipefail`) | `\|\| true` in `assemble3d.sh` |
| 1440p renders too slow, not wanted | Always 1080p |

## Token budget (user's rule: keep credits low)
- Check framing and motion with the numeric tools; read only their summary lines.
- Look at images only as one small tiled sheet per check (24 stills at 0.25 scale, or 1 frame/s strips).
- Read only the parts of files you need (grep / sed ranges); edit with small targeted replacements.
- One speed test at most; long renders in the background with notifications, no polling; short status replies.

## Files in this skill
| Path | Use |
|---|---|
| `templates/project/` | The full working project (copy it): `src/govinda/{stage.tsx, framing.ts, sets.tsx, chars.js, paint.ts, video.tsx, thumbnail.tsx}`, `tools/{audit,motion,emptyshots}.ts`, `tools/render3d.sh`, `tools/assemble3d.sh`, `stills.mjs`, `voice/align.py`, `audio/score.py` (+ dsp.py, instruments.py), `make_script.py`, `package.json` |
| `references/script-bored.md` | BORED formula, timing, titles/thumbnails, ElevenLabs tag format |
| `references/sources.md` | Which text says what; attribution and controversy rules |
| `references/visual-style.md` | 16:9 framing, pace and camera, cast, 3D worlds, light presets, sound palette |
| `references/qa-checklist.md` | The checks in order, with pass criteria |
| `scripts/qa_longform.py` | Optional pixel QA on the final file (flicker per tile, pops, freezes, loudness) |
| `templates/SCRIPT_TEMPLATE.md` | The script file layout |

**Setup in a fresh session:** Node + `npm i` in the project (remotion 4.0.290, react 19, typescript 5 (not 7),
three 0.169, @remotion/three, @react-three/fiber 9), Python 3 with numpy + Pillow, ffmpeg, openai-whisper. Chromium
headless shell from `/opt/pw-browsers`, render with `--gl=swangle`.

## Training log (append every new rule the user gives, with the date)
- 2026-11-25: Channel brief: Hindi mythology (Krishna-Radha, Vrindavan, Vishnu, gods), 5-6 min 16:9, BORED scripts
  verified on original sources, ElevenLabs tags, fast pace, motion with deliberate cuts, frame-checked before render.
- 2026-11-25: Characters are **chibi** (approved cast sheet v1: Krishna, Radha, 3 gopis, Yashoda, Balarama, gwal-bal,
  Kansa, Ravana + expressions; source character_sheet.html).
- 2026-11-25: Render final videos in **1080p**.
- 2026-11-25: After v1: the world must be **real 3D**, nothing blurred, no character inside objects, no half faces.
  Also: keep token use low.
- 2026-11-26: After v2: camera motion must be smooth everywhere; cuts are fine. Give the user a correct video the first
  time: run all checks and look at the ranges that failed before, before delivering.
