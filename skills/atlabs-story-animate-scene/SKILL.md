---
name: atlabs-story-animate-scene
description: Animates a scene in the user's Atlabs story with scene_edit_motion, after reading the story. Use when the user says animate scene 3, make this shot move, or bring my story to life.
license: MIT
compatibility: "Needs the Atlabs MCP connector (https://mcp.atlabs.ai/mcp) and an Atlabs account with credits."
metadata:
  author: Atlabs
  version: 0.2.0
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
- The settings are the user's call, because the clip changes their story.
  Propose, then wait for a yes before calling `scene_edit_motion`.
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
   didn't say which, ask.

If the Atlabs tools are missing, the user hasn't connected Atlabs in this app.
Tell them to add it as a custom connector and sign in.

### Step 2: Read the story around the shot

Read `references/story-context.md` and gather everything in its "Gather the
story" table: the story's idea and style, scene N of M, the scenes before and
after, the voiceover, the scene's length, and the cast in the shot
(`get_story`, `get_story_assets`, and `get_screenplay` when the story has one).

### Step 3: Look at the pictures

Look at the shot, the last shot of the previous scene, the first shot of the
next scene, and the cast portraits, as "Look at the pictures" in
`references/story-context.md` describes: open each `url`, else `view_media`
(up to 4 `media_id`s), else ask the user. Don't describe a picture you
haven't seen.

### Step 4: Decide the motion and write the prompt

Use `references/scene-motion.md` to turn what you read into motion that fits
the scene's position, its neighbours, the voiceover and the picture. Then
write the prompt with `references/prompting.md`:

- Don't mention the start frame; describe the movement in words.
- Name who moves by what they are, every time.
- Use a cast member's `@mention` only when their portrait is one of the
  references and the model takes reference images; otherwise write the name
  without `@`. Point at other reference files by their chips in order
  (@Image1, @Image2, @Video1). Mention every reference you pass.

### Step 5: Work out the settings

Leave `model` out: Atlabs uses its default. Call
`list_models(tool="scene_edit_motion")`; the default comes first
(`is_default: true`). From its entry:

- **Start frame:** `start_frame` is `required` or `optional` → pass the shot's
  picture as `start_frame_media_id`. `none` → it is a reference model: pass the
  picture in `reference_image_ids`.
- **End frame:** only with `has_end_frame`. The next shot's picture as
  `end_frame_media_id` makes the cut seamless.
- **References:** cast portraits in `reference_image_ids`, within the model's limits.
- **Duration:** suggest the scene's `duration_seconds`. A length between the
  model's lengths runs, and is charged, as the next one up: say so.
- **Audio:** suggest `generate_audio` off when the scene has a voiceover.
- **Resolution:** the model's default unless the user asks.

### Step 6: Propose and wait for yes

Send one message with:

1. **What changes:** "Scene 3, shot 1: the picture becomes a 5s clip."
2. **The motion** in plain words, and one line on why it fits.
3. **The exact prompt.**
4. **The references** by name ("Mia's portrait").
5. **The model**, always named by its `title` with what it is good at (its
   `description` in `list_models`), and one or two others that fit this shot
   (longer, end frame, more references): "Model: [default title], [what it
   is good at] (default). Or [other title] ([why])?", filled in from
   `list_models`.
6. **The settings** the user hasn't given, with choices and the default
   marked: "Duration: 5s or 10s (default 5s)?". A setting they leave to you
   takes your suggestion.

A reply that changes something gets an updated proposal and a new yes.

### Step 7: Run and deliver

1. Call `scene_edit_motion` with the `aroll_id`, frames, references, prompt
   and confirmed settings. It charges at once and returns a `request_id`;
   tell the user its `summary_for_user`.
2. Call `get_result` with that `request_id` until it is done. Its answer says
   whether to call again or stop.
3. In one line, say what changed, with the model and credits spent. If a
   character speaks on screen in this scene, mention lip sync as a next step;
   don't run it unless asked.

## Examples

**Example 1: animate one scene**

User says: "Animate scene 4 of my fox story"

Actions:
1. `list_stories` → the fox story; `get_story` → `COMPLETED`, 6 scenes; scene
   4's text is "And there, caught on the old oak, was his scarf!"
2. `get_story_assets` → scene 4 has one shot; scene 3 shows the fox walking
   right; scene 5 shows him jumping.
3. Open the shot: the fox looks up at a red scarf on a branch.
4. `list_models(tool="scene_edit_motion")` → the default takes a start frame.
5. Propose: the fox's ears perk up and his tail wags, the camera tilts up to
   the scarf fluttering; it's the story's turn, so a clear reveal. Prompt:
   "Finn, the small orange fox with a white-tipped tail, stops and looks up,
   ears perking up and tail wagging. The camera tilts up slowly to a red scarf
   fluttering on an oak branch. Soft morning light, gentle and playful."
   Model: the default named by its title, with one alternative that fits.
   Settings asked: duration (suggest the scene's 5s), audio off (voiceover).
6. User says "yes" → `scene_edit_motion` → `get_result`.

Result: scene 4's shot is now a 5 second clip; model and credits reported.

**Example 2: the whole story**

User says: "Bring my storyboard to life"

Actions: confirm which story, then work scene by scene: read, look, and
propose each shot (or a batch of shots in one message, with one settings
question for all), and run each only after the user's yes.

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
