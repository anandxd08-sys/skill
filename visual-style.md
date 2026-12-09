# Visual style: the reference look, adapted to Krishna-Radha long form (16:9)

The look: chibi character cards (approved cast in `templates/project/src/govinda/chars.js`) standing in a SOLID,
lit 3D world built with the parts in `templates/project/src/govinda/stage.tsx` (three.js inside Remotion). The
user's style study (`references/style-study/`) still guides colour, framing and pace, but where it mentions depth of
field or blur, this channel's rule wins: **nothing is ever blurred.** The reference channel is private study material:
never copy its characters, props, scripts or shots, never name it, never upload its frames anywhere.

What this channel changes: **16:9 long form, Hindi mythology, our own divine cast and Indian worlds, more motion
and fewer cuts, very fast visual pace.**

## Format
- **1920x1080, 30 fps** working size and final export (1080p, user's rule), H.264 CRF 16-18, yuv420p,
  AAC 48 kHz.
- Ink outlines are world-space hulls (3-5 units) on meshes; character cards carry their own plum outline.
- No captions unless the user asks (same rule as their shorts). Titles/text only on the thumbnail.

## Framing for 16:9 (starting values; confirm on the first stills)
- Horizon at 0.40-0.55 of frame height. Character placement on thirds (x ~0.33 / 0.67).
- CU: head 40-50 % of frame height, eyes around y 0.38. MS: head top at y 0.15-0.22, cut at the hips.
  FS: whole figure 55-70 % of the height, feet near y 0.85. WS: figures 15-30 %.
- Landscape lets two characters share a frame: use it for Radha-Krishna moments and glide between them.
- Camera height 0.7-1.0 x character height by default (reference median 0.79); low angles only for divine or
  heroic beats (Govardhan lifted, Vishwaroop), high angles for smallness (a gopi alone at the Yamuna).
- Foreground framing objects (kadamba leaves, a pillar, a pot, a cow's ear) in about 1/3 of MS/CU, kept sharp.
- Head+shoulders never taller than 62 % of the frame; no face ever cut by the frame edge while the camera holds;
  the camera never flies through a character (arc over the crowd, or the character fades out when passed).

## Pace and motion: the channel's signature
- **Never hold one subject more than ~2 s.** A new subject, angle or action every 1-2 s. In a 5.5 min video
  that is roughly 170-300 visual beats. Plan them in `plan.json` "beats" so QA can check the gaps.
- **Move, don't cut.** Going from Krishna to Radha is a camera move, not a cut: a smootherstep glide or truck
  (12-30 f), a clean cut (for any big jump), following an object (a flute note, a peacock feather, a ball,
  butter falling, a ripple on the Yamuna, a lotus petal on the wind) from one subject to the next, a crane up over
  a roof, a fly-through (a jharokha window, a temple arch, kadamba branches), or a focus pull.
- Inside a beat the camera never stops: creeping push-ins 0.15-0.35 %/f, 0.6 %/f on punch words; ease-out bursts
  (fast start, settle over ~8-10 f); flip shakes decaying over 7 f only on real impacts.
- **Cuts are rare and deliberate:** entering or leaving a flashback (push into the eyes → 8-12 f white or
  golden dissolve → the past; the past is graded warmer, slightly softer, stronger vignette), a jump across
  realms (Vrindavan → Vaikuntha), or a big time jump. Every planned cut goes in `plan.json` "cuts"; QA flags any
  other cut.
- Every visual reaction lands 0-3 frames before its word in the voiceover (Whisper word timings).

## Characters (2D cards in a 3D world)
Construction follows characters.md (bean heads h/w ~0.94, 3.5 head-heights, stick limbs with ink-dot hands,
plum thick-thin outline #241726, soft crescent face shading, faces bright ~0.93, no blush). Cards are LIT by the
scene (cardshade.ts: no emissive), cast real shadows plus a soft contact blob, blink every 0.5-2.3 s.

**Divine and main characters get their own, more graceful face set** (the user wants the main characters
different from the reference's deadpan people). Starting design, to confirm with the user on the first stills:
- **Shri Krishna**: shyam (deep blue) skin, e.g. lit #4f7fd6 → shade ×[0.80,0.84,0.95] (never navy-black); bright
  yellow pitambar #f4c430; gold mukut with ONE peacock feather (teal-green-blue eye); bansuri always on him;
  vaijayanti mala; small urdhva-pundra tilak. Default expression: gentle closed-mouth smile, almond (lotus) eyes,
  calm brows; mischief for bal-leela; never deadpan or goofy in serious or sacred beats.
- **Radha Rani**: warm golden-fair skin #ffe0b8; lehenga-choli in red/pink #d8344f / #f07aa0 with gold border;
  odhni (veil) over the head in a contrasting colour; small nath, bindi, jhumke; gentle smile; graceful hands.
- Bal Krishna is the kid build (2.85 HH) with a short pitambar and a little crown; Kishore Krishna is the adult build.
- Other people (gopis, gwal-bal, Yashoda, Nanda Baba, villagers, Mathura citizens) may use the reference-style
  faces and comedy timing, in traditional Braj clothes: dhoti-kurta, angavastram, pagdi, lehenga-odhni, simple
  jewellery dots. Balarama: fair skin, blue clothes, plough on the shoulder.
- Gods: Vishnu (four arms with shankh, chakra, gada, padma; on Sheshnag in Kshirsagar), Shiva, Brahma (four
  heads), Lakshmi, etc. Correct iconography always (see sources.md). Divine figures may carry a soft aura: an
  emissive HDR ring behind the head, the only place bloom shows on a character.
- Respect: no slapstick on divine or tragic moments, no romantic intimacy beyond traditional imagery (holding
  hands, jhoola, raas, sitting together under the kadamba), no comic distortion of deities' faces.
- Max ~5 clothing details per torso (style rule). Keep jewellery as small flat dots/strokes, not textures.

## Worlds (SOLID 3D meshes with ink outlines: never flat cards)
Solid meshes with painted wall/roof/ground textures, saturated colour, ink hulls on edges, fog = horizon colour,
scene lights from `LIGHTS`. Never flat cards for buildings, ground, hills, trees or clouds. Our sets:
- **Vrindavan / Gokul / Nandgaon / Barsana**: mud-and-lime houses with thatched or tiled roofs, courtyards with
  tulsi chaura, cow sheds, earthen pots (matki), swings on kadamba trees, peacocks, cows with bells, dusty lanes.
- **Yamuna**: ghats with steps, blue-green water with painted ripples, lotus, boats, sand banks.
- **Govardhan**, Nidhivan forest, kunj groves, Raas mandal under the moon.
- **Mathura** (Kamsa's stone palace, dungeons), **Dwarka** (golden city on the sea), **Kurukshetra**.
- **Divine realms**: Vaikuntha / Kshirsagar (milk ocean, Sheshnag), Goloka, Kailash. Use emissive light sources
  here; bloom only on emissives (threshold 1.0).
Never lemon-yellow walls or lavender-lit faces; coloured darks instead of black areas (grade.md).

## Light presets (extend lights.ts)
- **day** and **golden** (godhuli: the cow-dust hour, perfect for cows returning home): `LIGHTS.day` / `LIGHTS.golden` in stage.tsx.
- **moonlit night** (Raas, Sharad Purnima, Krishna's birth): deep blue-violet ambient, warm diya/lamp pools,
  the moon as an HDR emissive with halo sprite; grade from the reference night cluster in grade.md (median Y'
  ~0.24, black point ~(9,10,38), stronger vignette ~0.46 corner/centre). Faces stay readable: give main characters
  a soft warm key from a lamp or the moon.
- **divine** (Vaikuntha, Vishwaroop): soft high-key light, gold and white emissives, gentle bloom, pastel-blue
  shadows, no harsh contrast.
- **flashback**: warmer grade, slightly lower saturation in the shadows, stronger vignette, slight softness.
Sun/moon direction frozen per shot and camera-relative (no light swimming during moves).

## Sound (templates/project/audio/score.py, Indian palette)
Original or properly licensed music only: bansuri (Krishna's instrument: give him a recurring flute motif),
tabla/dholak, manjira, santoor/sitar, tanpura drone, ghungroo for dance, temple bells for divine reveals. No film
songs, no copyrighted bhajans, no invented Sanskrit chants. SFX tied to visible actions (cow bells, pot breaking,
anklets, river, birds, conch). Mix: voice dominant, music ~18-24 dB under the voice with ducking, final
-14 LUFS integrated, true peak ≤ -1 dBTP.
