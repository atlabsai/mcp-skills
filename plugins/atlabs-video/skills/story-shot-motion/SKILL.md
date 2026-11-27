---
name: story-shot-motion
description: Make a shot in the user's Atlabs story move (scene_edit_motion), with a motion that fits the story. Reads the story first - where the scene sits, the scenes before and after, the voiceover, the characters, products and locations - looks at the shot and cast images, then proposes the motion, the exact prompt and the settings for the user to approve. Use this skill whenever the Atlabs tools are connected and the user wants anything in one of their Atlabs stories to move or be animated - "animate scene 3", "make this shot move", "bring my storyboard to life", "add motion to the opening", "the hero shot feels static" - even if they don't say "motion". For a clip that is not part of a story, use the generate-motion skill.
---

# Animate a story shot with Atlabs

The user has a story in Atlabs: scenes in order, each with shots (pictures or
clips), a voiceover, and a cast of characters, products and locations. This
skill turns one shot's still picture into a clip that fits that story, using
the Atlabs MCP tool `scene_edit_motion`. The clip lands straight in the shot.

A shot animated in isolation looks wrong in the cut: the camera swings left
when the next shot moves right, or a calm scene gets a frantic motion. So the
work here is mostly reading and looking. The generation itself is one call.

The Atlabs server sends its own rules with every tool. They win if anything
here seems to disagree: the server knows the live product, this file does not.

## 0. Is Atlabs connected?

Look for `get_story`, `get_story_assets`, `scene_edit_motion`, `list_models`
and `get_result`. If they are missing, tell the user to add Atlabs as a custom
connector in the app's connector settings, sign in, and come back.

## 1. Find the story and the shot

- **Which story:** the one the user named, else one made or opened earlier in
  this chat, else ask. `list_stories` lists them, newest first.
- **Check it can be edited:** `get_story` returns `status`.
  `COMPLETED` or `NOT_STARTED`: go on. `IN_PROGRESS`: it is still generating;
  offer to wait (`wait_for_story`). `PAUSED`: it waits on a workflow screen.
  `FAILED`: tell the user, and only edit on their yes.
- **Which shot:** `get_story_assets` lists each scene's visuals. Each visual
  has the `aroll_id` and `shot_number` of its shot. A scene can hold several
  shots, so a scene number alone may not be enough: if the scene has more than
  one and the user didn't say which, ask.

## 2. Understand the story around the shot

Gather this before deciding anything. The full guide to what each part means
for the motion is in `references/story-context.md`.

| What | Where it comes from |
|---|---|
| What the story is about, its style and tone | `get_story` -> `inputs` (the user's original prompt, script, style) and `name` |
| Where this scene sits | `get_story` -> `scenes[]` (in order): scene N of M |
| The scenes before and after | `get_story` -> the neighbours' `text` and `duration_seconds` |
| What is said over this shot | `get_story` -> this scene's `text` (its voiceover script) |
| How long the shot must last | `get_story` -> this scene's `duration_seconds` |
| Who and what is in it | `get_story` -> `cast[]`: `name`, `kind` (character, product, location), `mention` (@Name), `portrait_media_id`. Match them to the names in the scene's text. |
| Location, time of day, action lines, who speaks, emotion | `get_screenplay`, only for stories that have a screenplay. Skip it if it has none. |

If the cast doesn't make it clear who is in the shot, ask the user rather than
guessing.

## 3. Look at the pictures

Read the images, don't imagine them. Open what the decision needs, no more:

- **This shot:** its visual's `url` in `get_story_assets`. If the shot is
  already a clip, `animated_from_media_id` is the picture it was made from.
- **The neighbours:** the last visual of the previous scene and the first
  visual of the next one, for continuity.
- **The cast in this shot:** call `show_media` with their
  `portrait_media_id`s. Its answer carries each file's `url`, and the user sees
  the portraits too, which doubles as showing them which references you'll use.

To see an image, open its `url` with whatever your app allows: download it and
view it, or fetch it. If your app can't open a URL as an image, call
`view_media` with the `media_id`s instead: up to 6 at once (this shot, the
neighbours, the portraits), free, and the user sees nothing. It hands you each
image, or a video's first frame, to look at. Portraits work there too, so you
can skip `show_media` if you'd rather not show them to the user.

If neither reaches you, say so in one line, then work from the scene text, the
screenplay and the cast names, and ask the user what the shot shows. Never
describe a picture you haven't seen.

Opening a URL to look is fine. Pasting it into your reply is not: never show
file URLs or ids to the user unless they ask for a link.

## 4. Decide the motion

Now decide what should move, and how, so the shot fits its place in the story.
`references/story-context.md` covers this in detail. The short version:

- **Position:** an opening scene establishes (slow reveal, push in); a middle
  scene carries the action and continuity; the last scene resolves (settle,
  pull out).
- **Neighbours:** keep the direction and pace consistent with the shots on
  either side, so the cut flows.
- **Voiceover:** its words and mood set the pace. A calm line gets a calm
  move; a punchline or a turn gets a stronger one. Motion should show what is
  being said, not fight it.
- **The picture:** move what is actually there. A face can blink, breathe and
  smile; a product can turn; a landscape can drift. Don't ask for something
  the frame can't support, like a full-body walk from a head-and-shoulders
  crop.

Then write the prompt. Read `references/prompting.md` for how. Rules specific to
story shots:

- Never mention the start frame in the prompt. Describe the movement in words.
- Name who moves by what they are, every time: "Toby, the red panda boy in the
  blue hoodie", never just "the boy". The model sees only the frame and your
  words.
- Use a cast member's `@mention` only when the model takes reference images
  and their portrait is one of the references. Otherwise write their name
  without `@`. Point at other reference files by their chips in order:
  @Image1, @Image2, @Video1. Every reference you pass must be mentioned.

## 5. Settings: let Atlabs pick the model, the user confirms

Leave `model` out: Atlabs then uses its default model. Call
`list_models(tool="scene_edit_motion")` to learn what that default takes. Its
entry comes first (`is_default: true`), and each model's `description` says
what it is good at. Use the entry to fill the call:

- **Start frame:** if the model's `start_frame` is `required` or `optional`,
  pass the shot's picture as `start_frame_media_id`. If it is `none`, it is a
  reference model: the shot's picture goes in `reference_image_ids` instead.
- **End frame:** only on a model with `has_end_frame`. Passing the next shot's
  picture as `end_frame_media_id` makes the cut seamless.
- **References:** cast portraits as `reference_image_ids`, within the model's
  reference limits.
- **Duration:** suggest the scene's `duration_seconds`. A clip longer than its
  scene is paid for and then cut off in the export. A length between the
  model's lengths runs, and is charged, as the next one up: say so.
- **Audio:** suggest `generate_audio` off when the scene has a voiceover. The
  clip plays silent under it anyway.
- **Resolution:** the model's default unless the user asks.

These settings change the user's story, so they are the user's call. Ask for
each one they haven't given, in the same message as the proposal below, with
the choices shown and the default marked, for example
"Duration: 5s or 10s (default 5s)?". A setting they leave to you ("you pick",
"defaults are fine") takes your suggestion.

## 6. Propose, wait, run

Send **one** message that says:

1. **What changes:** "Scene 3, shot 1: the still picture becomes a 5s clip."
2. **The motion, in plain words:** what moves and how the camera moves, and in
   one line why it fits (its place in the story, the neighbours, the
   voiceover).
3. **The exact prompt** you will send.
4. **The references** you'll use (by name, e.g. "Mia's portrait").
5. **The settings:** model (the Atlabs default, by its name), duration,
   resolution, audio. Show the choices, with defaults marked.

Wait for yes. A reply that changes something gets an updated proposal and a
new yes.

Then:

1. Call `scene_edit_motion` with the `aroll_id`, the frames and references,
   the prompt and the settings they confirmed. It charges at once and returns
   a `request_id`; tell the user its `summary_for_user`.
2. Wait with `get_result`: each call waits about 45 seconds. Call again with
   the same `request_id` while it's processing, for up to 10 minutes.
3. Deliver: the clip is now in the shot. Say in one line what was made, with
   the model and the credits spent. If a character speaks on screen in this
   scene, mention that lip sync is available as a next step; don't run it
   unless they ask.

## When things go wrong

- **"This story's shots are animated by its own workflow":** this story picks
  the model and settings for each shot itself, so this tool can't animate it.
  Tell the user to animate the shot in the Atlabs story editor.
- **The shot is still generating:** wait for it, or pick another shot.
- **Not enough credits:** say what it needs and what they have. Suggest a
  shorter clip, a lower resolution or audio off. Don't retry.
- **Refused options:** the error says what to fix. Fix it and propose again if
  the change affects what the user approved.
- **Generation failed:** tell them plainly. The reason is on the Atlabs web
  app. Don't paste raw error text.
- **Never call `scene_edit_motion` twice to "retry" a slow run:** that charges
  twice. Keep polling the first `request_id`.
