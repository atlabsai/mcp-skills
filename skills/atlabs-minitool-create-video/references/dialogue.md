# Dialogue mode: characters speak in the clip

## Contents

- When to offer it
- Which models
- Gather the lines
- Time the lines
- Voices
- Write it: Seedance 2
- Write it: MiniMax H3
- Settings and audio
- Check the result

Normally a clip is silent of voices: in a story it plays under the scene's
voiceover. When two or more characters on screen speak to each other, the
clip can carry the voices itself: the model speaks each character's lines,
in their own voice, at their own time, with mouths that match. In a story
the scene's voiceover is then muted. Offer it; never switch to it on your
own. Shared by the story motion skill and the video MiniTool skill: each
keeps an identical copy.

Atlabs' own pipelines don't use this yet: they add voices later with lip
sync, one speaker per clip. Say it is new when you offer it, and run one
clip first.

## When to offer it

All of these are true:

- The lines are spoken by characters, not a narrator:
  - **In a story:** `get_screenplay` → the scene's `elements` with
    `element_type` DIALOGUE, each with its speaker
    (`character_story_element`), `dialogue` and `emotions`; or the
    voiceover text reads as a conversation.
  - **A clip on its own:** the user gives the lines, or asks for the people
    in it to talk. Ask for the exact words and who says each, if not given.
- Two or more of the speakers are visible (for one speaker, lip sync with a
  recorded voice is usually better: the atlabs-story-lip-sync skill in a
  story, the atlabs-minitool-lip-sync skill for a file).
- The model is in the Seedance 2 or MiniMax H3 family (below).

Propose it as an option next to the silent clip. In a story: "Scene 3 is a
conversation between Jane and Dexter. I can make the clip speak their lines
in their own voices, and mute the scene's voiceover, or keep the voiceover
and animate silently. Which?"

## Which models

| Family (`references/motion-models.md`) | Dialogue mode |
|---|---|
| Seedance 2 (2.0, 2.0 Fast, 2.0 mini, 2.5) | yes: it can generate its own voices; lines written in a DIALOGUE block |
| MiniMax H3 (H3, Max, Pro) | yes: it always makes audio; speakers tagged (S1), (S2) with `<d>` lines |
| Generic (Kling, Veo, Wan, Happy Horse, Grok, Gemini, ...) | no: no tested way to bind lines to speakers. Use lip sync instead |

If the default model is Generic, say so, and only on the user's request to
change the model list the Seedance or H3 models `list_models` offers.

## Gather the lines

For each line, in order: who says it, the exact words (never reworded, in
their language), and how (in a story, the `emotions` or the emotion tag in
the voiceover's `prompt`, `[nervous]`; otherwise as the user says, or ask). Note who is listening and where each
person stands in the picture (left, right, near, far).

## Time the lines

In a story, use the scene's own timing: `get_scene_brolls` → `captions`
gives each word's start and end in seconds. Otherwise allow about 2.5 words
a second, plus half a second between speakers.

- **Lead-in:** about 0.5s before the first word: the speaker's eyes find
  the listener, a small breath shown in the chest.
- Place each line in the half-second windows it covers ("1.0-3.0s"). One
  speaker at a time; no overlap.
- **Settle:** at least 0.5s after the last word.
- The clip must hold every line: the words, the gaps, lead-in and settle.
  If it can't within the model's longest clip, split it (another scene or
  clip) or cut lines, and ask the user which.

## Voices

The model makes the voices from words, so describe each speaker's voice
once, the same way in every clip they speak in: age, pitch, pace, texture,
accent if any ("a low, slow, dry older man's voice", "a bright, quick young
woman's voice with a light Irish accent"). Take it from who they are (in a
story, the cast: their age, their part; if the story already has a voice for
them, describe that voice), or ask the user. Keep a voice note per character
and reuse it for every clip, or the same person sounds different from clip
to clip.

## Write it: Seedance 2

Use the Seedance shape in `references/motion-models.md` with these changes:

- Add a **DIALOGUE** block after the SHOT blocks, one line per spoken line:
  `1.0-3.0s: Jane alone says, "Someone wanted us to think he had company."
  quietly, certain; clear intelligible speech, mouth synchronised. Her voice:
  a low, measured woman's voice.` The words in double quotes exactly, once.
- In the SHOT blocks, the half-second marks show the speaker's performance
  (eyes, brows, head, hands) and the listener's silent reaction: "Dexter
  listens, mouth closed and still, brows drawing together."
- SOUND: the voices plus the room: "Jane's and Dexter's voices only, over
  rain on the windows."
- CONSTRAINTS: add "only the lines in DIALOGUE are spoken, each by its
  speaker; every listener's mouth closed and still; lips closed before the
  first word, in pauses and after the last word".
- The last line, exactly: "Only the lines written above are spoken. No other
  voices. No music."

## Write it: MiniMax H3

Use the H3 shape in `references/motion-models.md` with these changes:

- Each speaker gets a speaker ID in `subject_definitions`: `<Subject 1> is
  the woman in the grey coat in <Picture 1>, with ..., speaker (S1), her
  voice low and measured.` `<Subject 2> ... speaker (S2), his voice dry and
  slow.`
- In `detailed_description`, each line at its time: `At 00:01.000, with quiet
  certainty, <Subject 1> (S1) says, <d>[English] Someone wanted us to think
  he had company.</d> <Subject 2> listens in silence, mouth closed and
  still.` The words exactly, in their language, inside `<d>[Language] </d>`.
- Mouth words are allowed only for the speaker on their line ("her lips
  sync to every syllable"); everyone else's mouth stays closed and still.
- `summary` says it is a dialogue between (S1) and (S2).
- `non_diegetic_music:` exactly: "N/A. No music. No voices beyond the lines
  in the <d> tags."
- Never use `<scenetrans>` or `<cutoff>`, and never split a line across a
  cut.

## Settings and audio

On the user's yes to dialogue mode, all in one confirmation.

**A clip on its own:** pass `generate_audio: true` to `generate_video` (the
user asked for sound); the model must list audio. Nothing else to mute.

**In a story:**

1. **Clip sound on:** pass `generate_audio: true` to `scene_edit_motion` (the
   user asked for sound).
2. **Voiceover off:** `set_scene_audio(scene_id, is_voiceover_on=false)`, so
   the scene's voiceover doesn't play over the voices. The server requires
   asking the user before muting one of two sounds; this is that question.
3. **The shot's own sound on:** `set_shot_audio(aroll_id, is_on=true)` if
   `get_scene_audio` shows it off.
4. **Music:** keep the story's music, lowered if needed
   (`set_scene_audio(music_volume=...)`), or off for the scene; ask.
5. **Captions** still follow the scene's text; if the lines differ from it,
   say so.

Order: run the clip first; mute the voiceover only when the clip is done and
checked, so a failed run never leaves the scene silent.

## Check the result

Before calling it finished, watch it ("Check the result" in
`references/motion-prompting.md`) and listen if you can (pull the audio with
`ffmpeg -i clip.mp4 -vn audio.wav` and transcribe it, if your app can):

- Every line spoken, word for word, by the right character, at about its time.
- The listener's mouth still while the other speaks; no lip flap after the
  last word.
- The voices match the voice notes, and the same characters in other clips.
- No extra voices, murmur or music.

A wrong speaker, missing words or an extra voice: name it and offer a redo
(it charges again; only on the user's yes), or fall back to a silent clip
(in a story, with the voiceover back on).
