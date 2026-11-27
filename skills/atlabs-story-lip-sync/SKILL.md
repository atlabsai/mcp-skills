---
name: atlabs-story-lip-sync
description: Syncs a character's lips to a scene's voiceover in the user's Atlabs story with scene_edit_lipsync. Use when the user says lip sync scene 3, make her talk, or match the mouth to the voice.
license: MIT
compatibility: "Needs the Atlabs MCP connector (https://mcp.atlabs.ai/mcp) and an Atlabs account with credits."
metadata:
  author: Atlabs
  version: 0.1.0
  mcp-server: atlabs
---

# Lip sync a scene in an Atlabs story

Makes a character in one shot of the user's Atlabs story speak the scene's
voiceover, with the Atlabs MCP tool `scene_edit_lipsync`. A picture becomes a
talking clip; a clip has its lips re-synced. The result replaces the shot.

Terms used here: a story has **scenes** in order. Each scene has a voiceover
and one or more **shots** (a picture or a clip). The story's **cast** is its
characters, products and locations.

Tool names below are the Atlabs MCP's own. Your app may show them with the
server's name in front (for example `Atlabs:scene_edit_lipsync`).

## Important

- The Atlabs server sends its own rules with every tool. Where this skill and
  the server disagree, follow the server.
- The audio is always the scene's voiceover. A scene without one needs it
  first (`scene_edit_voiceover`).
- Lip sync is the last step on a shot: a new picture or new motion afterwards
  loses it. Say so, and suggest finishing the picture and motion first.
- The settings are the user's call. Propose, then wait for a yes; afterwards
  report the exact credits used and left.
- Never call `scene_edit_lipsync` again to retry a slow run: that charges
  again. Keep calling `get_result` with the first `request_id`.
- Never show file URLs or ids to the user unless they ask for a link.

## Instructions

### Step 1: Find the story and the shot

Follow "Gather the story" in `references/story-context.md`: find the story
(`list_stories`), check its `status` (`get_story`), and find the shot's
`aroll_id` (`get_story_assets`). If the scene has several shots and the user
didn't say which, ask which shows the speaker.

### Step 2: Check the voiceover and who speaks

1. `get_story_assets` lists the scene's voiceover (`role: voiceover`). None?
   Offer to make one first with `scene_edit_voiceover`.
2. The scene's `text` is what is said. `get_screenplay` (when the story has
   one) names who speaks; otherwise match the cast to the text, or ask.
3. If the speaker is a narrator who isn't on screen, lip sync doesn't fit:
   say so.

### Step 3: Look at the shot

Open the shot's `url`, else `view_media`, else ask the user. Check:

- the face is clear and facing the camera (a side profile or a tiny face
  syncs badly: say so before spending credits);
- whether several people are in it (then the speaker must be named, step 5);
- whether it is a picture (it becomes a talking clip) or a clip (its lips are
  re-synced).

### Step 4: Work out the settings

- **`source_media_id`:** the shot's own file, the face.
- **Model:** leave `model` out to keep the default: the story's own lip-sync
  model for a picture face, or the video default for a clip. It is not
  `list_models`' first entry. Offer it as "the story's own model"; call
  `list_models(tool="scene_edit_lipsync")` only to name an alternative the
  user might prefer. The result names the model that ran.
- **Prompt:** only when the model `has_prompt`. It describes the performance
  (step 5), never the words.
- **Who speaks** with several people: tag the speaker by their cast mention
  (`@Mia`) in the prompt on a model with `has_speaking_character`, or set
  `auto_detect_speaker` on a model with sync options.
- **`sync_mode`:** on a model with sync options, from its choices, with the
  default marked.

### Step 5: Build the performance prompt with the user

For a model that takes a prompt, offer 2 or 3 performance options in the
proposal, best first, taken from the voiceover's mood and the scene's place in
the story: for example 1) warm, gentle smile, small nods (best for a calm
line), 2) excited, wide eyes, lively head movement, 3) serious, still, direct
to camera. When the user picks or edits, rewrite the prompt.

### Step 6: Propose and wait for yes

Send one message with:

1. **What changes:** "Scene 3, shot 1: Mia speaks the scene's line."
2. **The line** (the scene's `text`), so the user knows what will be said.
3. **The performance options** and the prompt (models with a prompt).
4. **Who speaks** when several people are in the shot.
5. **The model:** "the story's own model (default). Or [other title] ([why])?"
6. **The settings** the user hasn't given (`sync_mode`), with the default marked.
7. **A note** that a new picture or motion on this shot later loses the lip sync.
8. **Credits:** "This uses Atlabs credits; I'll tell you exactly how many, and
   what's left, as soon as it starts."

### Step 7: Run and deliver

1. Call `scene_edit_lipsync` with the `aroll_id`, `source_media_id`, prompt
   and settings. It charges at once. Its answer has `credits_required`,
   `credits_balance`, `summary_for_user` and a `request_id`.
2. Tell the user right away: its `summary_for_user`, and "[credits_required]
   credits, [credits_balance] left."
3. Call `get_result` with that `request_id` until it is done.
4. In one line, say what changed and the model that ran.

## Examples

**Example 1: lip sync one scene**

User says: "Make Mia talk in scene 3"

Actions:
1. Find the story; scene 3 has one shot; its voiceover exists; the text is
   "I can't believe we finally made it!"; the screenplay says Mia speaks.
2. Look at the shot: Mia facing the camera, alone. A picture, so it becomes a
   talking clip.
3. The model takes a prompt → options: 1) excited, wide smile, lively nods
   (best: the line is a happy turn), 2) tearful and quiet, 3) laughing.
4. Propose: the line, the options, the model (the story's own), the note that
   later motion loses the lip sync, credits shown as it starts.
5. User says "1" → `scene_edit_lipsync` → "[credits_required] credits,
   [credits_balance] left." → `get_result`.

Result: Mia speaks scene 3's line.

**Example 2: no voiceover yet**

User says: "Lip sync scene 5"

Actions: scene 5 has no voiceover, so offer to write and make one with
`scene_edit_voiceover` first; after it's done, continue from step 2.

## Troubleshooting

**Error:** the scene has no voiceover
**Cause:** lip sync needs the scene's audio.
**Solution:** make one first with `scene_edit_voiceover`, then lip sync.

**Error:** the wrong person talks, or the mouth drifts
**Cause:** several people in the shot, or an unclear face.
**Solution:** name the speaker (`@Name` on a model with
`has_speaking_character`, or `auto_detect_speaker`), or suggest a clearer shot.

**Error:** "Not enough credits"
**Cause:** the user's balance is below the run's price.
**Solution:** say what it needs and what they have. Don't retry.

**Error:** "The generation failed"
**Cause:** the provider failed the run.
**Solution:** tell the user plainly; the reason is on the Atlabs web app.
Don't paste raw error text.
