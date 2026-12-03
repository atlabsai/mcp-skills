---
name: atlabs-story-animate-scene
description: Animates a scene in the user's Atlabs story with scene_edit_motion, after reading the story. Use when the user says animate scene 3, make this shot move, or bring my story to life.
license: MIT
compatibility: "Needs the Atlabs MCP connector (https://mcp.atlabs.ai/mcp) and an Atlabs account with credits."
metadata:
  author: Atlabs
  version: 0.2.1
  mcp-server: atlabs
---

# Animate a scene in an Atlabs story

Turns a still picture in the user's Atlabs story into a clip that fits the
story, with the Atlabs MCP tool `scene_edit_motion`. The clip replaces the
picture in the story.

Terms used here: a story has **scenes** in order. Each scene has a voiceover
and one or more **shots** (a picture or a clip). This skill animates one shot
at a time. The story's **cast** is its characters, products and locations.

Tool names below are the Atlabs MCP's own. Your app may show them with the
server's name in front (for example `Atlabs:scene_edit_motion`).

## Important

- The Atlabs server sends its own rules with every tool. Where this skill and
  the server disagree, follow the server.
- A shot animated without its story looks wrong in the cut. Read the story and
  look at the pictures (steps 2 and 3) before proposing anything.
- The motion and settings are the user's call, because the clip changes their
  story. Offer options, show the enhanced prompt, then wait for a yes before
  calling `scene_edit_motion`. Afterwards report the exact credits used and left.
- The prompt is the biggest quality lever. Build it with the user from the
  story and the picture (step 4); never send their raw words.
- Never call `scene_edit_motion` again to retry a slow run: that charges
  twice. Keep calling `get_result` with the first `request_id`.
- Never show file URLs or ids to the user unless they ask for a link.

## Instructions

### Step 1: Find the story and the shot

1. **Story:** the one the user named, else one opened earlier in this chat,
   else ask. `list_stories` lists them, newest first.
2. **Status:** `get_story` returns `status`. `COMPLETED` or `NOT_STARTED`: go
   on. `IN_PROGRESS`: offer to wait (`wait_for_story`). `PAUSED`: it waits on a
   workflow screen. `FAILED`: tell the user and edit only on their yes.
3. **Shot:** `get_story_assets` lists each scene's visuals with the `aroll_id`
   and `shot_number` of its shot. If the scene has several shots and the user
   didn't say which, ask. Note where it sits: scene N of M, and shot K of the
   scene's shots.

If the Atlabs tools are missing, the user hasn't connected Atlabs in this app.
Tell them to add it as a custom connector and sign in.

### Step 2: Read the story around the shot

Read `references/story-context.md` and gather everything in its "Gather the
story" table: the story's idea and style, scene N of M, the scenes before and
after, the voiceover, the scene's length, and the cast in the shot
(`get_story`, `get_story_assets`, and `get_screenplay` when the story has one).
Then find the shot's two neighbours in the cut:

- **Previous shot:** the shot before it in the same scene, else the last shot
  of the previous scene.
- **Next shot:** the shot after it in the same scene, else the first shot of
  the next scene.

The clip starts where the previous shot leaves off and ends where the next one
begins.

### Step 3: Look at the pictures and note the continuity

Look at the shot, its previous and next shots, and the cast portraits, as
"Look at the pictures" in `references/story-context.md` describes: open each
`url`, else `view_media` (up to 4 `media_id`s a call; call it again for more,
it is free), else ask the user. Don't describe a picture you haven't seen.
Read each neighbour's `prompt`, and watch a neighbour that is a clip ("Watch
a clip" in `references/story-context.md`): its last frame is where this clip
picks up.

Then write the continuity notes in `references/scene-motion.md`: each
person's look, where they are and face, where the action goes, the
neighbours' camera, and the light. They shape the motion and the prompt in
step 4.

### Step 4: Build the motion and the prompt with the user

1. **Work out the options.** With `references/scene-motion.md`,
   `references/motion-prompting.md` and `references/cinematography.md`, turn what you read into 2 or 3 motion
   options for this shot, best first, each fitting the scene's position, its
   neighbours, the voiceover, the picture, the clip's length and the story's
   pace. Give each
   a camera move, and say how it continues the previous shot and leads into
   the next.
2. **Find what's missing.** If the user already said what moves, the camera or
   the mood, use it and don't offer options for that part.
3. **Find the model first** (`list_models`, step 5): a start-frame model
   animates the shot's picture; a reference model (`start_frame` none)
   rebuilds the shot from references and words, so its prompt must describe
   the whole shot. The model's facts (lengths, `prompt_max_chars`, start
   frame, references, audio) come from its `list_models` entry; then read
   `references/motion-models.md` for its family (MiniMax H3, Seedance 2 or
   Generic) and the prompt shape to write in.
   **A conversation** (two or more characters on screen speaking their
   lines): offer dialogue mode as an option, `references/dialogue.md`: the
   model speaks each line in the character's voice and the voiceover is
   muted. Only on the user's yes.
4. **Write the enhanced prompt** for the best option, with
   `references/prompting.md` ("Enhancing the user's idea"), as a frame-by-frame
   timed prompt ("The timed prompt" in `references/motion-prompting.md`):
   `[SHOT]`, `[SCENE]`, `[CAST]`, `[FIRST FRAME]`, then a keyframe for every
   half second with its VIEW, ANGLE and LIGHT, ACTION, FACE and WORLD, and
   how far the move has got, then `[LAST FRAME]`, `[LIGHT]` and
   `[MOTION]`. Take the facts from the shot's own `prompt`, the picture and
   the voiceover's word timings.
   When the user picks another option or edits ("2", "slower", "drone shot"),
   rewrite the prompt with their choice.

Prompt rules for story shots:

- One continuous shot: one main action and one camera move, starting from
  rest and settling at the end, at a steady speed. People move naturally
  (weight, eyeline, relaxed hands, one expression); the light is named and
  kept unless the story changes it.
- Don't mention the start frame; describe the movement in words.
- Name who moves by what they are, every time.
- Use a cast member's `@mention` only when their portrait is one of the
  references and the model takes reference images; otherwise write the name
  without `@`. Point at other reference files by their chips in order
  (@Image1, @Image2, @Video1). Mention every reference you pass.

### Step 5: Work out the settings

Start every setting from the story (`get_story`: `aspect_ratio` and the
`inputs` settings in `references/story-context.md`) and the shot's model
entry, so the user only confirms:

- **Model:** call `list_models(tool="scene_edit_motion", aroll_id=<the shot>)`.
  Offer the model it marks as the default for this shot, by name: the story's
  own. Keep it by leaving `model` out. Don't recommend another; list the
  others only when the user asks to change the model, and read the options
  below from the entry of the model they pick. The result names the model
  that ran.
- **Start frame:** from the model's entry, the story's own model included:
  `start_frame` is `required` or `optional` → pass the shot's picture as
  `start_frame_media_id`; `none` → it is a reference model: pass the picture
  in `reference_image_ids`, and write the full `[SCENE]` and `[CAST]` (step 4).
- **End frame:** only with `has_end_frame`. The next shot's picture as
  `end_frame_media_id` makes the cut seamless.
- **References:** cast portraits in `reference_image_ids`, within the model's limits.
- **Duration:** suggest the scene's `duration_seconds`. A length between the
  model's lengths runs, and is charged, as the next one up, and one past them
  all as the longest: say so. The prompt's keyframes add up to this length, and
  the camera move fits it ("How far a move goes" in
  `references/cinematography.md`).
- **Resolution:** suggest the model's option closest to the story's
  Resolution (768p → 720p; on a tie, the higher), not the model's default.
  Say when it costs more than the default.
- **Pace:** the story's Scene Pace sets the speed of the motion ("Pace" in
  `references/cinematography.md`).
- **Aspect ratio:** the story's; the tool uses it.
- **Audio:** leave `generate_audio` out to keep the story's own setting; pass
  it only when the user asks for sound on or off. A clip plays silent under
  the scene's voiceover. In dialogue mode, `generate_audio: true` and the
  audio steps in `references/dialogue.md`.

### Step 6: Propose and wait for yes

Send one message with:

1. **What changes:** "Scene 3, shot 1: the picture becomes a 5s clip."
2. **The motion options** (step 4), best first, with one line on why the best
   one fits the story.
3. **How it joins the cut** in one line ("picks up Finn walking right from
   scene 3, ends crouched for the jump in scene 5, morning light kept").
4. **The enhanced prompt** for the best option, with its timed beats.
5. **The references** by name ("Mia's portrait"), and the end frame if one is
   used ("ends on scene 5's picture").
6. **The model:** the default for this shot, by name ("[title], the story's
   own model").
7. **The settings, filled in from the story** (step 5), in one block the
   user can accept with a yes: "Settings from your story: 3s (the scene's
   length) · 720p (your story is 768p; the model's default is 480p) · 16:9 ·
   slow pace · sound: the story's setting. Say yes, or change any." Give each
   setting's other choices when asked. A setting they leave to you takes your
   suggestion.
8. **Credits:** "This uses Atlabs credits; I'll tell you exactly how many, and
   what's left, as soon as it starts."

A plain yes runs the best option as proposed. A pick or an edit updates the
prompt; a change to anything else (a setting, the shot) gets an updated
proposal and a new yes.

### Step 7: Run and deliver

1. Call `scene_edit_motion` with the `aroll_id`, frames, references, prompt
   and confirmed settings. It charges at once. Its answer has
   `credits_required` (what this run costs), `credits_balance` (what's left),
   `summary_for_user` and a `request_id`.
2. Tell the user right away: its `summary_for_user`, and "[credits_required]
   credits, [credits_balance] left."
3. Call `get_result` with that `request_id` until it is done. Its answer says
   whether to call again or stop.
4. **Check the clip** before calling it finished: watch it and check it as
   "Check the result in a story" in `references/scene-motion.md` describes
   (smooth, the people, the action, across the cut, light). If you find a problem, name it
   and offer a fix; a redo charges again, so run it only on the user's yes.
5. In one line, say what changed, the model that ran (the result names it),
   and what the check found. If a character speaks on screen in this scene, mention lip sync (the
   atlabs-story-lip-sync skill) as a next step;
   don't run it unless asked.

### Step 8: Suggest sound effects

With the clip checked, suggest sound for the scene as
`references/sound-design.md` describes:

1. Read what the scene has: `get_scene_brolls` (sound bands, length, word
   timings) and `get_scene_audio` (voiceover, music, the clip's own sound).
2. Pick one to three sounds from the scene itself: the place (ambience), what
   moves in the clip (action), and the line's mood (accent).
3. Find each in the user's saved sound effects (`list_my_sound_effects`),
   then the Atlabs catalog (`list_sound_effects`, free); only when nothing
   fits, offer a new one (`generate_sound_effect`, costs credits).
4. Propose them with times, volumes and where each comes from; ask whether
   to keep the clip's own sound. Add, all free except a new sound, only on
   the user's yes, with `add_broll` (`AudioBRoll`).

## Examples

**Example 1: animate one scene**

User says: "Animate scene 4 of my fox story"

Actions:
1. `list_stories` → the fox story; `get_story` → `COMPLETED`, 6 scenes; scene
   4's text is "And there, caught on the old oak, was his scarf!"
2. `get_story_assets` → scene 4 has one shot (shot 1 of 1). Previous shot:
   scene 3's last, Finn walking right, wide, the camera panning with him.
   Next shot: scene 5's first, Finn jumping for the scarf.
3. Open the shot and its neighbours: the fox looks up at a red scarf on a
   branch, soft morning light. Continuity notes written.
4. `list_models(tool="scene_edit_motion", aroll_id=…)` → the story's own
   model, which animates from the shot's picture (start frame).
5. Propose. Motion (3s, so the camera moves only a little): 1) a slight push
   in as Finn stops, looks up at the scarf and crouches (best: it's the
   story's turn, the voiceover names the scarf, and it leads into the jump),
   2) static, Finn's ears perk up and his tail wags, 3) the scarf flutters
   while Finn stays still. Joins the cut: picks up Finn walking right, ends
   crouched for the jump. Prompt for 1: the six half-second keyframes in
   "Example" in `references/motion-prompting.md`. Settings from the story: the
   story's own model by name, 3s, its resolution and pace, sound as the
   story's. Credits: shown as it starts.
6. User says "yes" → `scene_edit_motion` → "Started: [credits_required]
   credits, [credits_balance] left." → `get_result`.

Result: scene 4's shot is now a 3 second clip, with the credits reported.

**Example 2: the whole story**

User says: "Bring my storyboard to life"

Actions: confirm which story, then work scene by scene: read, look, and
propose each shot (or a batch of shots in one message, with one settings
question for all), and run each only after the user's yes. **One shot
first:** run the first shot alone, check it, and show the user the result
and what the check found. Only on their yes run the rest, carrying any
change they asked for (a slower pace, another camera move) into every
prompt. Then check each clip as it finishes.

## Troubleshooting

**Error:** "This story's shots are animated by its own workflow"
**Cause:** the story's workflow picks the model and settings for each shot.
**Solution:** tell the user to animate the shot in the Atlabs story editor.

**Error:** the shot is still generating
**Cause:** an earlier motion run on this shot hasn't finished.
**Solution:** wait for it with `get_result`, or pick another shot.

**Error:** "Not enough credits"
**Cause:** the user's balance is below the run's price.
**Solution:** say what it needs and what they have; suggest a shorter clip, a
lower resolution or audio off. Don't retry.

**Error:** the call refuses an option
**Cause:** the model doesn't offer it.
**Solution:** the error names what to change. Fix it, and propose again if the
change affects what the user approved.

**Error:** "The generation failed"
**Cause:** the provider failed the run.
**Solution:** tell the user plainly; the reason is on the Atlabs web app.
Don't paste raw error text.
