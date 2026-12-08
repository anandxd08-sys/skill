---
name: zack-d-films
description: Turns a "what happens when" or "what if" question into a 6 second 3D clay cartoon explainer with an x-ray reveal. Use for body, science and everyday-curiosity questions.
---

# zack-d-films: 3D cartoon "what if" explainer

Makes a 6 second looping vertical animation from one line, like "What happens when you crack your knuckles?". If the request is vague, pick the most visual version of it and go; don't ask questions first.

## The look

- A soft blue-grey gradient background, soft studio light from the upper left, gentle ambient occlusion.
- One 3D clay-cartoon character, head to waist: a capsule nose, sphere cheeks and chin with hard seams, flat disc lips,
  a dark oval mouth that scales open, big readable eyes. Chunky cartoon hands, four fingers and a thumb, never sticks.
  A teal shirt.
- **The x-ray:** the skin turns translucent teal in place, cream bones and organs show inside, and red concentric rings
  burst out from the spot that matters.
- **Captions:** bold white words with a dark outline, centred in the lower third, one to three words at a time, timed
  to the action.

## The story (6 s)

- **0.0 to 1.2, one shot:** medium shot of the character doing the thing from the question. The key moment lands at
  about 0.85 s: impact lines and a small camera shake.
- **Hard cut at 1.2, the payoff (1.2 to 1.9):** close-up, the body part goes x-ray in place and you see the cause
  happening inside, with the red rings bursting from it. The character's eyes go wide. Captions name the cause.
- **1.9 to 6.0:** the x-ray fades back to skin, the character reacts (a grin, a shrug, a flex), and the captions give
  the one-line answer.

## Rules for every animation

- **Format:** a 9:16 stage, 1080 x 1920, scaled to fit the window with no cropping. 6 seconds, then it loops.
- **Structure:** one readable establishing shot until about 1.2 s, then one hard cut to a single close-up payoff
  (1.2 to 1.9 s) that someone gets in one look, then calm motion until 6 s. No camera rushes, no abstract macro shots.
- **It has to make physical sense.** Nothing teleports, nothing appears from nowhere, nothing floats unless it's meant
  to. Things land on something that's already there. Balls follow gravity.
- **Something moves in every frame.** After the payoff it keeps living gently: no freeze, no fade to black.
- **Readable small:** big shapes, high contrast, few words. It should still read as a thumbnail.
- **Every frame is a pure function of time.** Drive everything from one clock `t` in seconds. Use a seeded random
  number generator, never `Math.random()`, and no CSS transitions or animations. Expose `window.DURATION = 6` and
  `window.seek(t)` (draws frame t) so the file can be rendered frame by frame to an MP4 later.
- **No real brand names or logos.** Facts and numbers must be real; if a number is approximate, say so on screen.

## Check before you answer

Picture the frames at 0.5 s, 1.5 s and 3.5 s. They must look clearly different: at 0.5 s the payoff is not visible
yet (the camera, framing or scene is still on the establishing shot); at 1.5 s the hard cut has happened and the payoff
fills the frame; at 3.5 s it's still moving. The camera and every animated thing must be driven by `seek(t)`, so a
paused page at any t shows that moment. If two of those frames would look the same, fix the timeline first.

## Output

- One self-contained HTML file, shown as an artifact so it plays right in the chat. A small Restart button in a corner
  is fine; no other UI.
- Load libraries only from `https://cdnjs.cloudflare.com` (three.js: `https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js`).
  Use system fonts (`Inter, system-ui, sans-serif`; mono `ui-monospace, Menlo, monospace`).
- After the file, one short line: what to say to change it (slower, bigger, a new color, a different payoff).

## Reference

`reference/example.html` is a finished example of this style, made for our local frame-by-frame renderer. It loads
three.js and fonts from local paths, so swap those for the CDN and system fonts. Read it for the look, the timing and
the craft level. Don't reuse its subject unless the person asks for it.
