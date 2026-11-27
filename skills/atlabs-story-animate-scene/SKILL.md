---
name: atlabs-story-animate-scene
description: Animates a scene in the user's Atlabs story with scene_edit_motion, after reading the story. Use when the user says animate scene 3, make this shot move, or bring my story to life.
license: MIT
compatibility: "Needs the Atlabs MCP connector (https://mcp.atlabs.ai/mcp) and an Atlabs account with credits."
metadata:
  author: Atlabs
  version: 0.3.0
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

### Step 4: Build the motion and the prompt with the user

1. **Work out the options.** With `references/scene-motion.md`, turn what you
   read into 2 or 3 motion options for this shot, best first, each fitting the
   scene's position, its neighbours, the voiceover and the picture. Give each
   a camera move.
2. **Find what's missing.** If the user already said what moves, the camera or
   the mood, use it and don't offer options for that part.
3. **Write the enhanced prompt** for the best option, with
   `references/prompting.md` ("Enhancing the user's idea"). When the user picks
   another option or edits ("2", "slower", "drone shot"), rewrite the prompt
   with their choice.

Prompt rules for story shots:

- Don't mention the start frame; describe the movement in words.
- Name who moves by what they are, every time.
- Use a cast member's `@mention` only when their portrait is one of the
  references and the model takes reference images; otherwise write the name
  without `@`. Point at other reference files by their chips in order
  (@Image1, @Image2, @Video1). Mention every reference you pass.

### Step 5: Work out the settings

- **Model:** leave `model` out to keep the default: the model the story's own
  workflow animates this shot with. It is not `list_models`' first entry.
  Offer it as "the story's own model"; the result names the model that ran.
  Call `list_models(tool="scene_edit_motion")` to name an alternative the user
  might prefer, and to read the options below for a model the user picks.
- **Start frame:** with the story's own model, pass the shot's picture as
  `start_frame_media_id`. For a model the user picks: `start_frame` is
  `required` or `optional` → the same; `none` → it is a reference model: pass
  the picture in `reference_image_ids`.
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
2. **The motion options** (step 4), best first, with one line on why the best
   one fits the story.
3. **The enhanced prompt** for the best option.
4. **The references** by name ("Mia's portrait").
5. **The model:** "the story's own model (default). Or [other title]
   ([why])?", with one or two alternatives that fit this shot (longer, end
   frame, more references), named by their `title` and `description` from
   `list_models`.
6. **The settings** the user hasn't given, with choices and the default
   marked: "Duration: 5s or 10s (default 5s)?". A setting they leave to you
   takes your suggestion.
7. **Credits:** "This uses Atlabs credits; I'll tell you exactly how many, and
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
4. In one line, say what changed and the model that ran (the result names
   it). If a character speaks on screen in this scene, mention lip sync (the
   atlabs-story-lip-sync skill) as a next step;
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
4. The story's own model animates from the shot's picture (start frame);
   `list_models(tool="scene_edit_motion")` gives one alternative to offer.
5. Propose. Motion: 1) Finn's ears perk up and the camera tilts up to the
   scarf (best: it's the story's turn, and the voiceover names the scarf),
   2) slow push in on Finn's surprised face, 3) the scarf flutters while Finn
   stays still. Prompt for 1: "Finn, the small orange fox with a white-tipped
   tail, stops and looks up, ears perking up and tail wagging. The camera
   tilts up slowly to a red scarf fluttering on an oak branch. Soft morning
   light, gentle and playful." Model: the story's own model, with one
   alternative. Settings: duration (suggest the scene's 5s), audio off
   (voiceover). Credits: shown as it starts.
6. User says "yes" → `scene_edit_motion` → "Started: [credits_required]
   credits, [credits_balance] left." → `get_result`.

Result: scene 4's shot is now a 5 second clip, with the credits reported.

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
