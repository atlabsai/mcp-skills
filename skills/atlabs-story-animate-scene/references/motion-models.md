# Motion models: how long, how much, how to write for each

Each motion model takes its own clip lengths and prompt size, and some want a
particular prompt shape. Find the model the shot will use
(`list_models(tool="scene_edit_motion", aroll_id=...)`: its default, or the
one the user picked), then follow its row here and the rules for every
model below. Where the model's entry from `list_models` says otherwise, the
entry wins.

## Contents

- Each model
- Fitting the half-second keyframes to the model
- Rules for every model
- Style: open with the medium
- Stick figure and whiteboard stories

## Each model

| Model (name in the picker) | Clip length | Prompt at most | Notes |
|---|---|---|---|
| MiniMax H3 | 4-15s | not stated: keep to 2,500 characters | The usual model of story workflows (its id has "minimax" or "heygen") |
| MiniMax H3 Max, MiniMax H3 Pro | 5-15s | not stated: keep to 2,500 characters | A scene under 5s still makes and pays for a 5s clip, or fails |
| Kling 3.0 Pro | 3-15s | 2,500 characters | Short keyframes |
| Happy Horse 1.0 | 3-15s | 2,500 characters | Short keyframes |
| Grok Imagine Video 1.5 | 1-15s | 4,000 characters | |
| Gemini Omni Flash | 3-10s | 5,000 characters | |
| Google Veo 3.1 Fast | 4, 6 or 8s only | 5,000 characters | Round the scene to one of these |
| Seedance 2.0 / 2.5 | 4-15s | 10,000 characters; aim under 3,800 | Takes labelled blocks and timed beats well (below) |
| Seedance 2.0 mini | as its entry says | as Seedance 2.0 | Cartoon and stick-figure workflows |
| A model not listed here (e.g. a reference model) | its entry's durations | keep to 2,500 characters | Follow its entry; rules for every model apply |

**A scene shorter than the model's shortest clip** (a 3s scene on MiniMax
H3 Max): tell the user the clip will be longer than the scene and cost the
longer length. Still offer only the default model; name another (Kling 3.0
Pro, Happy Horse, Gemini Omni Flash, Grok take 3s or less) only if the user
asks to change the model.

## Fitting the half-second keyframes to the model

The prompt keeps one keyframe per half second at every length. What changes
is how much each keyframe says, so the whole prompt fits the model:

| Prompt at most | Each keyframe |
|---|---|
| 2,500 characters | short: 8-15 words, one clause each for view, angle, light and action; FACE and WORLD only when they change |
| 4,000-5,000 characters | full: view, angle, light, action, face, world, 15-30 words |
| Seedance | full, as labelled blocks: STYLE, INITIAL STATE, BEATS in half-second windows from 0 to the clip length, CAMERA AND LIGHT, SOUND, FINAL STATE, LOCKS |

Count the characters before sending. Over the limit: shorten the keyframes,
`[SCENE]` and `[CAST]` first; never drop a keyframe or `[LAST FRAME]`.

## Rules for every model

- **The picture is the first frame and controls everything visible.**
  Animate only what it shows: add no person, prop or place; change no
  clothes, light, weather or time of day (unless the user asked).
- **Beats:** anticipation, the main action, the reaction or follow-through,
  then a living settle (breathing, a blink, cloth settling), not a freeze.
  Short present-tense sentences, one action per clause.
- **One camera move per shot,** in plain words with its speed and size:
  static, slow push in, pull back, pan, tilt, track alongside, handheld,
  crane, slow orbit.
- **One continuous shot** by default. Cut only in clips of 7s or more (at
  most two shots up to 10s, three up to 15s, each at least 3s), and only to
  a closer or re-framed view of what the first frame shows.
- **People by what they look like,** "the man in the grey waistcoat", not
  by name. A cast @mention goes in only where the model takes reference
  images (Seedance: in its REFERENCES block, mapped "@Mia is the girl in the
  yellow raincoat"); elsewhere use the description.
- **No speech:** no dialogue, speech verbs, captions or on-screen text. Don't
  mention mouths or lips (no smile, no talking): show emotion with the eyes,
  brows, head and posture. Lip sync is a separate step.
- **Sound,** if named, is natural and not a voice: footsteps, cloth, wind,
  rain, room tone. No music, voices, breaths or laughs.
- **No lens or frame-rate terms** (35mm, 24fps) and no empty praise
  ("cinematic", "stunning"): describe what is seen ("the background soft
  behind her").
- No studio, artist, film or brand names. No em dashes.

## Style: open with the medium

Start the prompt with the medium in plain words and how it moves, taken from
the story's style:

| Style | Opening line | Motion |
|---|---|---|
| Photoreal | "Photoreal live action with restrained, natural movement." | real weight, small motions |
| Stylized 3D | "Stylized 3D animation with clear anticipation and soft follow-through." | anticipation, arcs, a firm settle |
| 2D or anime | "2D animation that snaps into held poses." | hair and cloth trailing |
| Clay or stop-motion | "Clay stop-motion with small, stepped movement." | a small wobble on the settle |
| Painterly or storybook | "Painterly storybook animation, gentle and breeze-driven." | slow, drifting |

## Stick figure and whiteboard stories

- Open with "Rough hand-drawn stick figure animation, 2D marker style." and
  end with "Black lines on white paper background, crude drawing style."
- Motion words: jittery, scratchy, wiggly, vibrating (line boil).
- At most 2 shots, the same character in both, and repeat its marker (the
  red tie) in each. Cuts that work: a hard cut to an extreme close-up for a
  realisation, a jump cut to a new pose for a mood change, a sudden cut to
  chaos, a pop cut to a prop appearing in the hand. Never cut to a character
  who isn't in the picture.
