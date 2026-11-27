---
name: atlabs-story-edit-image
description: Changes or redraws a shot's picture in the user's Atlabs story with scene_edit_image or scene_edit_new_image. Use when the user says change scene 2's image, make it night, or redraw this shot.
license: MIT
compatibility: "Needs the Atlabs MCP connector (https://mcp.atlabs.ai/mcp) and an Atlabs account with credits."
metadata:
  author: Atlabs
  version: 0.3.0
  mcp-server: atlabs
---

# Change or redraw a picture in an Atlabs story

Edits the picture of one shot in the user's Atlabs story, so it fits the
story. Two Atlabs MCP tools do this:

- `scene_edit_image` **changes** the shot's picture: same picture, something
  different ("make it night", "give her a red coat").
- `scene_edit_new_image` **draws a new** picture for the shot: an empty shot,
  or a different picture altogether.

Terms used here: a story has **scenes** in order. Each scene has a voiceover
and one or more **shots** (a picture or a clip). The story's **cast** is its
characters, products and locations.

Tool names below are the Atlabs MCP's own. Your app may show them with the
server's name in front (for example `Atlabs:scene_edit_image`).

## Important

- The Atlabs server sends its own rules with every tool. Where this skill and
  the server disagree, follow the server.
- Read the story and look at the pictures (steps 2 and 3) before proposing: a
  picture that doesn't match the shots around it looks wrong in the cut.
- The change and its settings are the user's call. Offer options, show the
  enhanced prompt, then wait for a yes; afterwards report the exact credits
  used and left.
- Never pass another shot's picture as the source to make a new one: use
  `scene_edit_new_image` instead.
- Never call either tool again to retry a slow run: that charges again. Keep
  calling `get_result` with the first `request_id`.
- Never show file URLs or ids to the user unless they ask for a link.

## Instructions

### Step 1: Find the story and the shot

Follow "Gather the story" in `references/story-context.md`: find the story
(`list_stories`), check its `status` (`get_story`), and find the shot's
`aroll_id` (`get_story_assets`). If the scene has several shots and the user
didn't say which, ask. For an empty shot, `create_scene` or `create_shot` may
have made it earlier in this chat.

### Step 2: Read the story around the shot

Gather what `references/story-context.md` lists: the story's idea and style,
scene N of M, the scenes before and after, the voiceover, and the cast in the
shot. A picture should match its neighbours: the same outfits, light, time of
day and art style.

### Step 3: Look at the pictures

Look at the shot, its neighbours and the cast portraits: open each `url`, else
`view_media` (up to 4 `media_id`s), else ask the user. Don't describe a picture
you haven't seen.

### Step 4: Change it, or draw a new one?

| The user wants | Tool | The prompt describes |
|---|---|---|
| The same picture with something different | `scene_edit_image` | only the change, and what stays |
| A picture for an empty shot, or a different picture | `scene_edit_new_image` | the whole picture |

If it's unclear ("fix scene 2's image"), ask which one in the proposal.

### Step 5: Gather the files

- **`scene_edit_image`:**
  - `source_media_id`: the shot's own picture (for a clip,
    `animated_from_media_id`, the picture behind it).
  - `reference_media_ids`: the `portrait_media_id` of each cast member in the
    shot (add these yourself), and any file of the user's they pick with
    `pick_media`. Never choose the user's own files for them, and ask what
    each one shows and what to take from it.
- **`scene_edit_new_image`:** no files. Tag each cast member in the prompt by
  their `mention` (@Mia) and their portrait is added for you.

### Step 6: Build the prompt with the user

Read `references/image-prompting.md`. Then:

1. **Offer options** for what the user didn't say, 2 or 3 each, best first,
   taken from the story and the picture:
   - a change: what exactly changes, and how much;
   - a new picture: framing, setting details and light, matching the shots
     around it.
2. **Write the enhanced prompt** from the best options:
   - `scene_edit_image`: the change only, and what stays ("Make it night with
     a full moon; keep Mia, the house and the framing"). Name the source by
     its chip: `@CurrentFrame` when it is the shot's own picture (then
     references are `@Image1`, `@Image2`…), else `@Image1` (references from
     `@Image2`). Tag a cast member whose portrait is a reference by their
     mention (`@Mia`); name anyone else in words.
   - `scene_edit_new_image`: the whole picture (subject, setting, framing,
     light), with the cast tagged by mention. Leave the art style out: the
     story's style is added. To draw it in another style, only if the user
     asks, pass an `image_style_id` from `list_image_styles`.
3. **When the user picks or edits,** rewrite the prompt with their choice.

### Step 7: Work out the settings

- **Model:** leave `model` out to keep the story's own image model, the
  default here (it is not `list_models`' first entry). Offer it as "the
  story's own model"; call `list_models(tool="scene_edit_image")` (or
  `scene_edit_new_image`) only to name an alternative the user might prefer.
  The result names the model that ran.
- **Resolution and quality:** from the model's entry, with the default marked.

### Step 8: Propose and wait for yes

Send one message with:

1. **What changes:** "Scene 2, shot 1: the picture becomes a night version."
2. **The options** (step 6), best first, with one line on why the best fits.
3. **The enhanced prompt.**
4. **The references** by name ("Mia's portrait").
5. **The model:** "the story's own model (default). Or [other title] ([why])?"
6. **The settings** the user hasn't given, with the default marked:
   "Resolution: [choices] (default [default])?", filled in from the model's entry.
7. **Credits:** "This uses Atlabs credits; I'll tell you exactly how many, and
   what's left, as soon as it starts."

A plain yes runs it as proposed; a pick or an edit updates the prompt first.

### Step 9: Run and deliver

1. Call the tool with the `aroll_id`, files, prompt and settings. It charges
   at once. Its answer has `credits_required`, `credits_balance`,
   `summary_for_user` and a `request_id`.
2. Tell the user right away: its `summary_for_user`, and "[credits_required]
   credits, [credits_balance] left."
3. Call `get_result` with that `request_id` until it is done.
4. In one line, say what changed and the model that ran. If the shot was a
   clip, its old motion stays until it is animated again: offer to animate the
   new picture (the atlabs-story-animate-scene skill).

## Examples

**Example 1: change a picture**

User says: "Make scene 2 of my fox story at night"

Actions:
1. Find the story and scene 2's shot; `get_story` → scenes 1 and 3 are day.
2. Look at the shot: Finn by the oak tree in daylight.
3. It's a change → `scene_edit_image`, source = the shot's picture, Finn's
   portrait as a reference.
4. Propose. Night: 1) full moon, soft blue light (best: it stays gentle for a
   kids story), 2) starry sky, 3) lantern-lit. Prompt: "Make @CurrentFrame
   night under a full moon with soft blue light; keep @Finn, the oak tree and
   the framing the same." Model: the story's own model. Resolution asked.
   Credits: shown as it starts. Note: scenes 1 and 3 stay in daylight.
5. User says yes → `scene_edit_image` → "[credits_required] credits,
   [credits_balance] left." → `get_result`.

Result: scene 2's picture is now at night.

**Example 2: a new picture for an empty shot**

User says: "Draw a picture for the empty shot in scene 5"

Actions: read scene 5's voiceover and its neighbours; `scene_edit_new_image`;
offer framing and light options that match scene 4 and 6; prompt describes the
whole picture with the cast tagged (@Finn); propose; run; report credits.

## Troubleshooting

**Error:** "Not enough credits"
**Cause:** the user's balance is below the run's price.
**Solution:** say what it needs and what they have; suggest a lower
resolution or quality. Don't retry.

**Error:** the shot is still generating
**Cause:** an earlier run on this shot hasn't finished.
**Solution:** wait for it with `get_result`, or pick another shot.

**Error:** the call refuses an option or a reference
**Cause:** the model doesn't take it.
**Solution:** the error names what to change. Fix it, and propose again if the
change affects what the user approved.

**Error:** "The generation failed"
**Cause:** the provider failed the run.
**Solution:** tell the user plainly; the reason is on the Atlabs web app.
Don't paste raw error text.
