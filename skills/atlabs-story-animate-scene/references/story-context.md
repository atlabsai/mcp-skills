# Reading an Atlabs story before changing it

Every `story-*` skill reads the story the same way before it changes a shot:
animating it, changing its picture, adding lip sync or a new voice line. A
change made without the story around it looks wrong in the cut. This guide is
shared: each story skill keeps an identical copy.

## Contents

- Terms
- Gather the story
- Look at the pictures
- Where the scene sits
- The scenes before and after
- The voiceover
- The cast
- The story's style
- Example

## Terms

A **story** has **scenes** in order. Each scene has a voiceover and one or more
**shots** (a picture or a clip). The **cast** is the story's characters,
products and locations. The story edit tools (`scene_edit_*`) change one shot.

## Gather the story

| What | Where it comes from |
|---|---|
| Whether it can be edited | `get_story` → `status`: `COMPLETED` or `NOT_STARTED` can be edited; `IN_PROGRESS` is still generating (`wait_for_story`); `PAUSED` waits on a workflow screen; `FAILED` only on the user's yes |
| What the story is about, its style and tone | `get_story` → `inputs` (the user's prompt, script, style) and `name` |
| The story's settings | `get_story` → `aspect_ratio`, and `inputs.steps[].inputs[]` by `label`: Resolution (e.g. 768p), Scene Pace (e.g. Slow), Image Style, Video Model and Image Model ("Automatic" means the editor picks per shot). They are the starting point for every edit's settings |
| Where the scene sits | `get_story` → `scenes[]` in order: scene N of M |
| The scenes before and after | `get_story` → their `text` and `duration_seconds` |
| What is said over the shot | `get_story` → the scene's `text` (its voiceover) |
| How long the scene lasts | `get_story` → the scene's `duration_seconds` |
| The shots | `get_story_assets` → each visual's `aroll_id`, `shot_number`, `media_type` (image or video), `media_id`, `url`, and `animated_from_media_id` when the shot is a clip made from a picture |
| How each shot was made | `get_story_assets` → each visual's `prompt`: its subject, action, location, composition (shot size, angle) and style, often in labelled parts (`[ACTION]`, `[COMPOSITION]`). It can be empty, for an uploaded file |
| How the voiceover is spoken | `get_story_assets` → the voiceover's `prompt`: its words with emotion tags (`[nervous]`, `[playful]`) |
| Who and what is in the shot | `get_story` → `cast[]`: `name`, `kind`, `mention` (@Name), `portrait_media_id`; match them to the names in the scene's text |
| Location, time of day, action, who speaks, emotion | `get_screenplay`, only if the story has a screenplay |

If the scene has several shots and the user didn't say which, ask. If it isn't
clear which cast members are in the shot, ask.

**Take every file from the story, never from the library.** A shot's picture
or clip, its neighbours and their earlier versions come from
`get_story_assets` and `get_scene_assets`; cast portraits from `get_story` →
`cast[]`. Don't use `list_media` to find them: the library holds every file
the user ever made, and a file there may be an old version or belong to
another story. A library file goes in only when the user picks it with
`pick_media`.

## Look at the pictures

Look at only what the change needs: the shot, its previous and next shots, and
the portraits of the cast in it. The previous shot is the one before it in the
same scene, else the last shot of the previous scene; the next shot is the one
after it in the same scene, else the first shot of the next scene.

1. Open each `url` by downloading or fetching it.
2. If your app can't, call `view_media` with up to 4 `media_id`s a call (call
   again for more). It is free and hands you each image, or a video's first
   frame.
3. If neither works, say so, work from the text and the cast, and ask the user
   what the shot shows. Never describe a picture you haven't seen.

Then read each neighbour's `prompt` for what it was made to show: its action,
its composition, its camera. Where the prompt and the picture differ, the
picture is what the viewer sees.

### Watch a clip

A first frame shows where a clip starts, not how it moves or where it ends,
and the next shot starts from where it ends. If you can run code with network
access, download the clip and pull frames from it with ffmpeg:

```
ffprobe -v error -show_entries format=duration -of csv=p=0 clip.mp4   # length, e.g. 5.0
ffmpeg -v error -i clip.mp4 -vf "fps=6/5.0,scale=480:-1,tile=3x2" -frames:v 1 sheet.jpg
ffmpeg -v error -sseof -0.1 -i clip.mp4 -frames:v 1 last.jpg
```

Put the clip's length in place of 5.0. Look at `sheet.jpg` (6 frames, left to
right, top to bottom) and `last.jpg`, and note: what moves and which way, the
camera move and its speed, and where everyone is in the last frame. If you
can't run code, use the first frame and the clip's `prompt`, and ask the user
how it moves when it matters.

## Where the scene sits

A shot is one beat of the story. Its change should do what that beat needs.

| Position | What the beat does | For motion | For a picture | For voice and lip sync |
|---|---|---|---|---|
| Opening (scene 1, sometimes 2) | Sets the place, the mood, the main character | Slow, establishing | Wide, shows the place | Calm, inviting |
| Middle | Carries the action, explains, builds | Follows the action | Shows the action the line names | Steady, clear |
| Turn or climax (a reveal, a punchline, a problem) | Changes something | The strongest in the story | Closer, more dramatic | The most emotion |
| Closing (last scene) | Resolves, leaves a feeling | Settles and slows | Wide again, or a lasting image | Warm, final |

## The scenes before and after

The viewer sees the cut, not the shot alone.

- **Same look:** a character, product or place in the neighbouring shots keeps
  the same outfit, colours, art style, light and time of day.
- **Direction:** keep a character facing and moving the same way as the
  shots around it, unless the story turns there.
- **Pace:** match energy across a cut; change it on purpose at a turn.
- **Variety:** avoid two shots in a row that look or move the same way.

## The voiceover

The scene's `text` is what the viewer hears over the shot.

- **Show what is said.** "She finally opened the letter" wants her hands and
  the letter, not the room.
- **Match the mood:** calm narration wants calm shots; excited or comic lines
  want energy; tense lines want stillness.
- **Match the length:** the scene's `duration_seconds` is how long the shot is on screen.
- **Who speaks:** if a cast member on screen says the line, the shot is a
  candidate for lip sync (it needs the scene's voiceover).
- **Language:** the voiceover may not be in English. Read it for meaning and
  mood all the same.

## The cast

- **Characters** should look and act like who they are: a child has more
  energy than an old man; a villain moves slowly and deliberately.
- **Products** are the hero: sharp, in frame, shape and label never distorted.
- **Locations** can carry the mood: weather, light, crowds.
- **In a prompt**, name who is in the shot by what they are, every time:
  "Toby, the red panda boy in the blue hoodie", never just "the boy". The model
  sees only the picture and the words.
- **@mentions** follow the edit tool's description: a cast `mention` (@Name)
  points at that member's portrait, and other reference files are chips in
  order (@Image1, @Image2, @Video1).

## The story's style

Read `inputs` for the user's original idea and the visual style.

- **Animated or cartoon:** bolder, more expressive.
- **Realistic or cinematic:** subtle and physical.
- **Kids stories:** gentle and playful, nothing scary.
- **Ads:** clear and confident, the product or message in focus.
- **Explainers:** calm, pointing at what is being explained.
- **Horror or suspense:** slow, held stillness, small sudden changes.
- **Music videos:** on the beat, rhythmic.

## Example

Story: a 6-scene kids story about a fox looking for his lost scarf.
Scene 4 of 6, the turn: "And there, caught on the old oak, was his scarf!"
Previous shot: the fox walking right through the forest.
Next shot: the fox jumping to grab the scarf.
The shot: the fox looking up at a tree, a red scarf on a branch.
Cast: Finn, the small orange fox with a white-tipped tail (@Finn).

What the context says, whatever the change:

- It's the turn of the story: this shot should be the clearest, most excited one.
- The voiceover names the scarf on the oak: the scarf must be easy to see.
- Finn faces right before and after: keep him facing right.
- Kids style: gentle and playful, soft morning light like the shots around it.
