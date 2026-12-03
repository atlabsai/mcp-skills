# Motion models: how to write the prompt for each

## Contents

- The model's facts come from the MCP
- Which family
- Prompt length
- Rules for every family
- MiniMax H3
- Seedance 2
- Generic (every other model)
- Style: the medium and how it moves
- Stick figure and whiteboard stories

Atlabs writes motion prompts in a different shape for each model family:
MiniMax H3, Seedance 2, and one generic shape for every other model. This
guide follows those house specs. It is guidance for writing only: which
models exist and what each takes come from the Atlabs MCP, never from here.

The half-second plan (`references/motion-prompting.md`, "The timed prompt") is
what happens; this guide is how it is written for the model. Every family
keeps the half-second times in the prompt, in its own notation.

## The model's facts come from the MCP

Read the model that will run from `list_models` for your tool
(`scene_edit_motion` with the shot's `aroll_id` in a story,
`generate_video` for a clip on its own): its default, or the one the user
picked. Its entry is the only source for:

| Field | Use it for |
|---|---|
| `title`, `description` | its name, what it is good at, and its family (below) |
| `durations`, `durations_by_resolution` | the clip lengths it makes; a length between two runs, and is charged, as the next one up |
| `prompt_max_chars` | the prompt's hard limit |
| `start_frame` (`required`, `optional`, `none`), `has_end_frame` | whether it animates a picture or builds from references |
| `references`, `max_references_combined` | how many images, videos and audio it takes |
| `audio` | whether it makes sound (`always`, optional, or none); dialogue mode needs sound |
| `resolutions`, `aspect_ratios` | the settings it offers |

Never promise a length, setting or limit the entry doesn't list.

## Which family

Tell the family from the entry's `title` and `model`:

| The model is | Family | Shape |
|---|---|---|
| a MiniMax, H3, HeyGen or Hailuo model | MiniMax H3 | six structured sections, numbered pictures and subjects |
| a Seedance model | Seedance 2 | labelled blocks, references by @handle |
| any other | Generic | one paragraph of plain prose; references by their chip or mention |

Write the prompt in that family's shape only: never mix the notation of
two families.

## Prompt length

Each family has a house length (below): MiniMax H3 about 4,500 characters,
Seedance about 3,500, Generic about 1,200. Write to the shorter of the house
length and the entry's `prompt_max_chars`. Longer adds no control: models
drop what they can't use.

**Half seconds at every length:** the prompt keeps a mark for every half
second; what shrinks is how much each says. At the Generic length each half
second gets one short clause; at the H3 and Seedance lengths the full
keyframe. Count the characters before sending; if over, cut restated look,
duplicate adjectives, then secondary motion. Never cut a time mark, a camera
move, the sound line or the closing line.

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
  240-340 for 11-15s. Whole prompt about 4,500 characters at most ("Prompt
  length").

## Seedance 2

Reads labelled blocks, binds images by @handle, follows second ranges
closely, and remembers nothing between clips, so identity is bound in every
prompt.

- **@handles appear once,** in REFERENCES only. Everywhere after, use the
  plain name (`@GrandpaWalt` is "Grandpa Walt").
- Tag only cast members with a portrait you pass, within the entry's
  reference limit; characters first, then props, then the place.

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
- About 90-200 words for one shot, 180-420 for several; about 3,500
  characters at most ("Prompt length").

## Generic (every other model)

Reads one short paragraph of prose and may cut long prompts.

- **Tags for references, simply:** each file passed as a reference is named
  once, at its first mention, by its chip (`@Image1`, `@Image2`, `@Video1`,
  `@Audio1`, in the order passed) or by its cast mention (`@KodaFox`), with a
  short visible descriptor: "@KodaFox, the small orange fox". After that, the
  descriptor alone, the same every time. Every reference is mentioned.
- **No tag for the start frame:** never mention it; describe the movement.
  With only a start frame, there are no tags at all.
- No other labels: no `<Picture N>`, `<Subject N>`, `[Shot N]` or block
  names.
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
- Aim for 500-900 characters, about 1,200 at most ("Prompt length").
- A reference model in this family (e.g. `wan_3_ref_to_video`) builds the
  shot from references and words: pass the shot's picture in
  `reference_image_ids` and spend the first sentence on the layout and who
  is where, tagging each reference there ("@Image1 sets the room and the
  framing; @KodaFox, the small orange fox, sits at frame left...").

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
