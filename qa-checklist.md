# QA: the checks, in order, with pass criteria

The user's rule: no flicker, no half/incomplete characters, no half faces, no overlapping or intersecting subjects
(no spoon inside a person), no broken or bobbing camera, nothing blurred, nothing see-through or floating. Never report
a check as done if it was not run. All tools are in `templates/project/tools/`; run them with
`npx esbuild tools/<t>.ts --bundle --platform=node --format=cjs --loader:.js=jsx --outfile=/tmp/<t>.cjs && node /tmp/<t>.cjs`.

## 1. Camera motion: `motion.ts`
- max speed ≤ 30 units/frame (position + 40 × degrees of turn), outside cuts.
- y-bobs = 0 (camera going up and down repeatedly).
- shots < 0.8 s = 0.

## 2. Framing and overlaps: `audit.ts` (every 2nd frame, every actor)
- `face cut by frame edge` while the camera holds: none on main characters; a few brief ones on background animals are
  acceptable and must be listed for the user.
- `face too close` (head+shoulders > 72 % of the frame): none.
- `card crosses the camera` / `very close to camera`: none (nearFade must cover any pass).
- `inside a house` / `inside the hill` / `head touches the lifted hill`: none.
- `overlap at same depth`: none longer than 10 frames.
- `a house wall fills the frame` / `camera against a house`: none.

## 3. Empty shots: `emptyshots.ts`
- No stretch > 1.5 s without a character, except planned establishing or transition shots (name them).

## 4. One look sheet (images, cheap)
- 24 stills at scale 0.25 spread over the video (more density on any range the user complained about), tiled 6x4.
- Look for: see-through or missing geometry, floating objects, wrong lighting (too dark), wrong iconography (missing
  flute/feather, wrong clothes), empty sky, walls in the face.
- For a new mesh or set: one still before using it everywhere (winding/culling and lighting mistakes show at once).

## 5. After the render
- Frame count and duration match the timeline; audio -14 LUFS, true peak ≤ -1 dBTP.
- One 1-frame-per-second sheet of every range the user flagged before + one 1-frame-per-10-s overview.
- Optional: `python scripts/qa_longform.py final.mp4 qa/ plan.json` for pixel flicker/freeze checks (slow; its
  per-minute contact sheet fails on long videos, use the ffmpeg `fps=1/10,tile` sheet instead).

## Anti-flicker by construction (already in the engine)
- Sun fixed per scene, shadow camera snapped to a 400-unit grid; PCF shadows with bias/normalBias.
- Card textures rasterised once per unique SVG (cache), never toggled on/off; all randomness seeded (`rnd`).
- Decals on the ground (blobs, ponds) use polygonOffset; no coplanar faces.
- Diyas and fire animate smoothly (sin curves), never per-frame noise.
