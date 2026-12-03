# Motion models: how to write the prompt for each

## Contents

- Which family
- Clip lengths and prompt limits
- Rules for every family
- MiniMax H3
- Seedance 2
- Generic (every other model)
- Style: the medium and how it moves
- Stick figure and whiteboard stories

Atlabs writes motion prompts in a different shape for each model family:
MiniMax H3, Seedance 2, and one generic shape for every other model. This
guide follows those house specs. Find the model that will run
(`list_models` for your tool: `scene_edit_motion` with the shot's `aroll_id`
in a story, `generate_video` for a clip on its own; its default, or the one
the user picked), pick its family below, and write the prompt in that
family's shape only: never mix the notation of two families.

The half-second plan (`references/motion-prompting.md`, "The timed prompt") is
what happens; this guide is how it is written for the model. Every family
keeps the half-second times in the prompt, in its own notation.

## Which family

| Model id contains | Family | Shape |
|---|---|---|
| `minimax`, `h3_`, `heygen`, `hailuo`, `director_mode_minimax` | MiniMax H3 | six structured sections, numbered pictures and subjects |
| `seedance` | Seedance 2 | labelled blocks, references by @handle |
| anything else (`wan`, `kling`, `google_veo`, `happy_horse`, `grok`, `gemini_omni`, `flux`, `ltx`, ...) | Generic | one paragraph of plain prose, no tags |

## Clip lengths and prompt limits

| Model | Clip length | Prompt at most |
|---|---|---|
| MiniMax H3 | 4-15s | 4,500 characters (H3 Lite: at most 4 pictures; others 9) |
| MiniMax H3 Max, H3 Pro | 5-15s | 4,500 characters |
| Seedance 2.0, 2.0 Fast, 2.0 mini, 2.5 | 4-15s | 3,500 characters (at most 9 pictures) |
| Generic family | as its `list_models` entry: Kling 3-15s, Happy Horse 3-15s, Gemini Omni Flash 3-10s, Grok 1-15s, Veo 4, 6 or 8s | 1,200 characters |

A clip asked shorter than the model's shortest (a 3s scene on MiniMax H3
Max) still makes and pays for the shortest clip: say so before the call.
Offer only the default model; others only if the user asks to change it.

**Half seconds at every limit:** the prompt keeps a mark for every half
second; what shrinks is how much each says. Under 1,200 characters each half
second gets one short clause; under 3,500-4,500 the full keyframe. Count the
characters before sending; if over, cut restated look, duplicate adjectives,
then secondary motion. Never cut a time mark, a camera move, the sound line
or the closing line.

## Rules for every family

- **The picture is the first frame and controls everything visible.**
  Animate only what it shows; add no person, prop or place; change no
  clothes, light, weather or time of day unless the user asked.
- **Performance in order:** the eyes lead, then the head, then the body;
  anticipation, the action at its peak, follow-through, then a living
  settle (a blink, cloth settling, a slow exhale shown as body motion).
- **One camera move per shot,** in plain words with speed and size: static,
  slow push in, pull back, pan, tilt, track alongside, handheld drift,
  crane, slow orbit.
- **One continuous shot** by default; cuts only in clips of 7s or more (two
  shots up to 10s, three up to 15s, each at least 3s), to a closer or
  re-framed view of what the first frame shows.
- **No speech** unless the clip is in dialogue mode
  (`references/dialogue.md`): no spoken words, quotes, speech verbs or
  implied conversation; no vocal sounds (no sighs, gasps, laughs, hums,
  breaths); no animal calls. Breathing is shown as body motion only.
- **Sound** is diegetic and tied to the action: footsteps, cloth, a cup on
  a saucer, rain, room tone. No music.
- **No lens or frame-rate terms, no empty praise** ("cinematic",
  "stunning"), no studio, artist, film or brand names, no em dashes.

## MiniMax H3

The model always makes an audio track, and any mouth, voice or vocal-sound
word makes it generate speech or lip flap. It is strict about faces.

- **Pictures:** the shot's picture is `<Picture 1>`, the first frame; each
  reference image is the next `<Picture N>` in the order you pass them.
- **Subjects:** every character, every prop the action moves, and the place
  is a `<Subject N>`, defined once, then written as its label plus a short
  visible descriptor. Never an @handle, a name, or `[Image N]`.
- **No mouth words:** never lips, mouth, teeth, smile, grin, frown, jaw,
  talking. Emotion through eyes, brows, eyelids, cheeks, forehead, head,
  posture.

Six sections, plain text, each field name on its own line:

```
subject_definitions:
<Picture 1> is the first frame of [Shot 1], showing <one clause>.
<Subject 1> is the <descriptor> in <Picture 1>, whose identity follows <Picture 2>, with <2-4 traits>.
<Subject 2> is the <place> environment in <Picture 1>, with <2-4 features and the light>.

summary:
[keyframe completion] <one or two sentences, labels only>
(use [keyframe completion + reference generation] with more than one shot or any reference picture)

retention_analysis:
<Picture 1> ([Shot 1] first frame): fully_preserved - composition, light, palette and style are held.
<Subject 1> (appears in [Shot 1]): fully_preserved - <what stays>.

detailed_description:
The target video is in <medium>, with <motion quality> and the <light> held from <Picture 1>.
[Shot 1] The shot begins from <Picture 1>, <framing>. At 00:00.500, <...>. At 00:01.000, <...>. ...
[Shot 2] At 00:05.000, the shot cuts to <framing> ... (only with a cut)

overall_soundscape:
<one sentence: the place's ambient bed and one small texture, non-vocal>

non_diegetic_music:
N/A. No dialogues. No voiceovers. No music.
```

- Each half second in `detailed_description` opens with its time, `At
  00:01.500,`, then the framing or how far the camera move has got, the
  action, the face, the world, and any action sound at that moment.
- `detailed_description` about 120-200 words for 4-6s, 180-280 for 7-10s,
  240-340 for 11-15s. Whole prompt at most 4,500 characters.

## Seedance 2

Reads labelled blocks, binds images by @handle, follows second ranges
closely, and remembers nothing between clips, so identity is bound in every
prompt.

- **@handles appear once,** in REFERENCES only. Everywhere after, use the
  plain name (`@GrandpaWalt` is "Grandpa Walt").
- Tag only cast members with a portrait you pass; at most 8 besides
  `@Image1`, characters first, then props, then the place.

```
REFERENCES: @Image1 is the first frame. @Mia is the character Mia, @Kitchen is the location; each matches its reference exactly in every shot.
STYLE: <medium and motion quality>; every frame keeps the exact rendering, palette, lighting and character design of the first frame.
SCENE: <one sentence: what happens, its arc and tone>
SHOT 1 (0-3s): <shot size, angle>. 0.0-0.5s: <...>. 0.5-1.0s: <...>. ... Camera: <one move>.
SHOT 2 (3-6s): Cut to <size, angle>. <place everyone visible>. 3.0-3.5s: <...>. ... Camera: <one move>.
SOUND: <diegetic sound in time order, tied to the actions, and the ambience>
CONSTRAINTS: <name> matches the reference exactly in every shot; only <names> appear; clean cuts with no morphing; real-time motion; no on-screen text, captions or subtitles; no speech.
No dialogues. No voiceovers. No music.
```

- SHOT ranges are whole seconds from 0 to the clip length; the half-second
  marks sit inside each SHOT.
- SHOT 1 continues from `@Image1` without redescribing it.
- Faces: a non-speaking face may act with its mouth (a gasp, pressed lips,
  a grin) but never mouths words. If `@Image1` catches a mouth open as if
  talking, ease it closed in the first second.
- About 90-200 words for one shot, 180-420 for several; at most 3,500
  characters.

## Generic (every other model)

Assumes the model sees only the first frame, reads one short paragraph,
binds no tags, and may cut long prompts.

- No tags, labels, handles or picture numbers. Every character by a short
  visible descriptor, the same every time ("the girl in the green
  overalls").
- One paragraph of plain prose, no line breaks:
  1. The medium and motion quality, ending "keeping the exact look, palette
     and light of the first frame."
  2. The half seconds in order: "From 0 to 0.5 seconds, ... From 0.5 to 1
     second, ..." each a short clause with the framing or camera, the
     action and the face; a cut opens its range with "cut to a close-up of
     ...".
  3. One sentence of natural sound.
  4. Close with exactly: "No dialogue, no voiceover, no music, no on-screen
     text."
- Keep mouths out entirely.
- Aim for 500-900 characters, never over 1,200.
- A reference model in this family (e.g. `wan_3_ref_to_video`) builds the
  shot from references and words: spend the first sentence on the layout
  and who is where, and pass the shot's picture in `reference_image_ids`.

## Style: the medium and how it moves

| Style | Medium line | Motion |
|---|---|---|
| Photoreal | "photoreal live action, with restrained natural motion and real inertia" | real weight, small motions |
| Stylized 3D | "stylized 3D animation, with clear anticipation, generous arcs and overlapping follow-through" | anticipation, arcs, a firm settle |
| 2D or anime | "2D animation that snaps into held poses, hair and cloth trailing" | snaps, holds |
| Clay or stop-motion | "stop-motion clay animation, with slightly stepped handmade motion and tiny holds" | a small wobble on the settle |
| Painterly or storybook | "painterly storybook animation, gentle and breeze-driven" | slow, drifting |

## Stick figure and whiteboard stories

- Open with "Rough hand-drawn stick figure animation, 2D marker style." and
  end with "Black lines on white paper background, crude drawing style."
- Motion words: jittery, scratchy, wiggly, vibrating (line boil).
- At most 2 shots, the same character in both, with its marker (the red
  tie) repeated in each. Cuts: a hard cut to an extreme close-up for a
  realisation, a jump cut to a new pose for a mood change, a sudden cut to
  chaos, a pop cut to a prop appearing in the hand. Never cut to a
  character who isn't in the picture.
