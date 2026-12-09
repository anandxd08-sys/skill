# Script: the BORED formula, length, and ElevenLabs format

## Length and pace
- Target **5-6 minutes** of narration (hard ceiling about 7 unless the user asks for longer).
- Hindi narration for this channel is fast: plan **800-1,000 words** for 5-6 minutes (about 2.6-3 words/s).
  After the user sends the real voiceover, the audio's own length is the truth; never pad or trim their recording.
- Short spoken sentences: 8-16 words. One idea per sentence. Every sentence must be drawable (the picture
  illustrates each line literally; if a line can't be shown, rewrite it).
- Never describe on screen what the viewer already sees.

## BORED: the structure of every video

| Letter | Part | Time in a ~5.5 min video | What it must do |
|---|---|---|---|
| **B** | Beginning curiosity | title + thumbnail + first 5 s | Plant ONE curiosity or conflict in the viewer's mind before the story starts. It is the same question in the title, the thumbnail and the first spoken line. Example shapes: "Why did Krishna leave Radha and never return to Vrindavan?", "Was Krishna selfish to leave Radha?", "Why did Krishna, who lifted Govardhan, run from a battle?" |
| **O** | Open the loop | 0:05-0:40 | Start the story (a concrete scene, a time of day, a person), and tell the viewer the answer is coming: tie the opening scene back to the question so the loop is clearly open. No long introduction, no "namaskar doston, aaj hum...". |
| **R** | Recurring stages | 0:40-4:45, 3-5 stages of 45-70 s | Each stage gives a small satisfaction (something is revealed, a scene resolves) and then adds a new "but..." / "if so, then why...?" that pulls toward the end. The viewer must always have one unanswered question. End every stage on a turn, never on a full stop. |
| **E** | End | 4:45-5:30 | The final answer to the B question, clearly and explicitly (say the question again in different words, then answer it). Either a satisfying resolution ("so that is why...") or an honest, thought-provoking conflict where the scriptures themselves leave tension. The answer must be the real one from the sources, never invented to sound clever. |
| **D** | Direct | last 10-15 s | Like, subscribe, comment. Make it fit the mood: e.g. ask viewers to write "Radhe Radhe" or "Jai Shri Krishna" in the comments, and name the next story as a teaser. Warm and short. |

Rules that keep BORED honest:
- The curiosity must be answered by the end. A title that the video never resolves is clickbait and loses trust.
- A conflict topic ("Is Krishna selfish?") is allowed, but the video answers it with what the scriptures actually
  say. Never mock a deity, a tradition or a sampradaya; never end on an insult or a provocation.
- Each R-stage "but..." must also be true to the sources (a real twist in the story, not a made-up cliffhanger).

## Title and thumbnail (deliver 3 options each)
- Title: Hindi (Devanagari) or Hinglish, under ~60 characters, the B question itself or a sharp statement of it.
  Add a short English sub-phrase only if the user wants it.
- Thumbnail: 1280x720. One strong emotional moment from OUR video (rendered from the 3D scene, not generated
  separately), the main character(s) large, faces fully visible, max 3-4 big words of text in bold Devanagari
  (Noto Sans Devanagari Black/Bold) with a dark outline. The text and the title must ask the same question.

## Voice: the ElevenLabs script format
The user generates the voice in ElevenLabs from our script and sends the audio back. So the script file is
written to be pasted straight into ElevenLabs:

- Narration in **Hindi, Devanagari script** by default (switch to Roman Hinglish only if the user asks).
  Sanskrit names spelled properly: श्रीकृष्ण, राधा रानी, वृंदावन, यशोदा, नंद बाबा, बलराम, गोवर्धन, यमुना.
- Emotion / delivery cues go in **square brackets, in English, before the words they colour**:
  `[softly]`, `[sweetly]`, `[warm]`, `[curious]`, `[mysterious]`, `[whispers]`, `[excited]`, `[loud]`,
  `[dramatic]`, `[serious]`, `[sad]`, `[emotional]`, `[sighs]`, `[laughs softly]`, `[devotional]`, `[proud]`.
  Use one cue per sentence at most, only where the feeling changes.
- Pauses: write them with `...` or a line break, not with a tag.
- Audio tags like these are read as directions only by ElevenLabs' **Eleven v3** model. Older models (e.g.
  Multilingual v2) may speak the bracket words aloud: remind the user to pick v3, or give a clean copy without
  tags (the template has both).
- Character dialogue: put the speaker's mood in the cue and keep it short: `[sweetly, as Radha] कान्हा...`.
  One narrator voice reads everything unless the user says otherwise.

## Script file layout (SCRIPT.md)
Use `templates/SCRIPT_TEMPLATE.md`. Sections:
1. Topic, the B question, 3 titles, 3 thumbnail concepts.
2. Sources table (see sources.md): every story beat → text → section → type.
3. The script, split by BORED part, each line numbered (L01, L02 ...) so shots can point at lines.
   Each line: the ElevenLabs line (with tags) and, under it, a one-line English visual note.
4. A clean copy for ElevenLabs: all lines with tags, no numbers or notes, ready to paste.
5. Word count and estimated duration.

Stop after the script and wait for the user's approval / voiceover before building the video.
