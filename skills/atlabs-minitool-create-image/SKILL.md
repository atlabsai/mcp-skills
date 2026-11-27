---
name: atlabs-minitool-create-image
description: Makes images with the Atlabs generate_image MiniTool, from a prompt or reference photos. Use when the user says create an image, make a picture, edit this photo, or a product shot.
license: MIT
compatibility: "Needs the Atlabs MCP connector (https://mcp.atlabs.ai/mcp) and an Atlabs account with credits."
metadata:
  author: Atlabs
  version: 0.3.0
  mcp-server: atlabs
---

# Create an image with the Atlabs MiniTool

Makes one or more images with the Atlabs MCP tool `generate_image`. They land
in the user's Atlabs library as files. It never changes a story.

Tool names below are the Atlabs MCP's own. Your app may show them with the
server's name in front (for example `Atlabs:generate_image`).

## Important

- The Atlabs server sends its own rules with every tool. Where this skill and
  the server disagree, follow the server.
- Every generation spends the user's credits, and each extra image in
  `outputs` multiplies the cost. Show the enhanced prompt and wait for a yes
  before the first paid call; afterwards report the exact credits used and left.
- The prompt is the biggest quality lever. Build it with the user (step 5):
  offer options for what's missing, then enhance their idea.
- Never call `generate_image` again to retry a slow run: that charges again.
  Keep calling `get_result` with the first `request_id`.
- Never show file URLs or ids to the user unless they ask for a link.

## Instructions

### Step 1: Check this is the right tool

| The user wants | Tool |
|---|---|
| A picture on its own ("a poster of…", "edit this photo") | `generate_image` (this skill) |
| To change or redraw a shot in one of their Atlabs stories | `scene_edit_image` / `scene_edit_new_image` (the atlabs-story-edit-image skill) |
| A moving clip | `generate_video` (the atlabs-minitool-create-video skill) |

If it's unclear whether they mean a story or a file, ask: "your story, or a
file in your library?" If the Atlabs tools are missing, tell the user to add
Atlabs as a custom connector and sign in.

### Step 2: Get the reference files in (if any)

References keep a face, a product or a style; a photo to edit is a reference
too. Each goes in `reference_media_ids` as a `media_id`:

- A file made earlier in this chat: reuse its `media_id`.
- A file already in their library: find it with `list_media`.
- A file attached in the chat, or a shared link: call `upload_from_browser`,
  then `get_upload_result` right away. If no file picker appears, ask the user
  to upload it on the Atlabs web app, then find it with `list_media`.
- A local file path (in an app that can read files): `start_upload`, then PUT
  the bytes. If the PUT can't connect, use `upload_from_browser`.

### Step 3: Look at the references

1. Open each file's `url` by downloading or fetching it.
2. If your app can't, call `view_media` with up to 4 `media_id`s. It is free
   and hands you each image.
3. If neither works, ask the user what each reference shows and what to take
   from it (the face, the product, the style). Don't guess.

### Step 4: Check the options

Leave `model` out: Atlabs picks its default. Name a model only when the user
asked for one, or when the default can't take what they gave.

Call `list_models(tool="generate_image")` once. Note the default model's
`title` and `description`: the proposal names it. From the model's entry:

- **References:** at least `min_references` and at most `max_references`.
  Pick a model that takes as many as the user gave.
- **Aspect ratio:** from `aspect_ratios` (or `aspect_ratios_with_references`
  when there are references). Match the use: 9:16 for Reels, Shorts and
  stories; 16:9 for YouTube; 1:1 or 4:5 for a feed post.
- **Number of images:** `outputs`, at most `max_outputs`. More images cost more.
- **Style:** from `styles`, when the model has them.
- Leave `resolution` and `quality` out unless the user asks, so the model's
  defaults apply.

### Step 5: Build the prompt with the user

Read `references/image-prompting.md`, "Enhancing the user's idea". Then:

1. **Find what's missing:** subject, setting, framing, light, style and mood.
   Mark what the user already gave.
2. **Offer options for what's missing,** in the proposal (step 6), never as a
   separate round of questions: 2 or 3 concrete options each, best first.
3. **Write the enhanced prompt** from the best options. For a photo the user
   wants changed, describe only the change and what stays.
4. **When the user picks or edits** ("2", "warmer", "add a headline"),
   rewrite the prompt with their choice and use it.

### Step 6: Propose, run and deliver

1. **Send one proposal** and wait for the user's reply:
   - **Size:** aspect ratio and how many images.
   - **Options** for each missing part, best first.
   - **The enhanced prompt**, written from the best options.
   - **Model:** "Model: [default title], [what it is good at]. Prefer
     [other title] ([why])?", filled in from `list_models`.
   - **Credits:** "This uses Atlabs credits (more images cost more); I'll tell
     you exactly how many, and what's left, as soon as it starts."

   A plain yes runs the proposal as it is; a pick or an edit updates the
   prompt first.
2. Call `generate_image`. It charges at once. Its answer has
   `credits_required` (what this run costs), `credits_balance` (what's left)
   and a `request_id`.
3. Tell the user right away: "Started: [credits_required] credits,
   [credits_balance] left."
4. Call `get_result` with that `request_id` until it is done. Its answer says
   whether to call again or stop.
5. In one line, say what was made and the model used. Offer 2 or 3 next
   steps: `upscale_media`, `reframe_media` for another size, animate it with
   `generate_video`, or put it in a story.

## Examples

**Example 1: a product ad from a photo**

User says: "Make an ad image of this perfume" (with a photo attached)

Actions:
1. `upload_from_browser`, then `get_upload_result` → the photo's `media_id`.
2. Open its `url`: a square glass bottle with a gold cap and amber liquid.
3. `list_models(tool="generate_image")` → the default takes references; note
   its aspect ratios and `max_outputs`.
4. Propose: "1 image, 4:5. Setting: 1) wet black stone (best), 2) marble
   counter with flowers, 3) floating among orange blossoms. Framing: close-up,
   slightly low angle. Light: dark studio, one warm spotlight. Prompt: '…'.
   Model: the default's title, plus one alternative. Credits: shown as it starts."
5. User says "2 for setting" → the prompt now puts the bottle on a marble
   counter with flowers.
6. `generate_image` with `reference_media_ids` and that prompt → "Started:
   [credits_required] credits, [credits_balance] left." → `get_result`.

Result: an ad image of the user's bottle, built from their choices.

**Example 2: an idea only**

User says: "A cosy reading nook for my blog header"

Actions: no references; `list_models` → a wide ratio for a header; propose
options for the setting details, light (rainy-day window light first) and
style; enhanced prompt; `generate_image`; report credits; `get_result`.

## Troubleshooting

**Error:** "Not enough credits"
**Cause:** the user's balance is below the run's price.
**Solution:** say what it needs and what they have; suggest fewer images or a
lower resolution. Don't retry.

**Error:** the call refuses the references or an option
**Cause:** the model takes fewer references, or doesn't offer that option.
**Solution:** the error names what to change and which models fit. Switch
model or fix it, and call again.

**Error:** "The generation failed"
**Cause:** the provider failed the run.
**Solution:** tell the user plainly; the reason is on the Atlabs web app.
Don't paste raw error text.

**Error:** the Atlabs tools aren't available
**Cause:** the Atlabs connector isn't added, or is switched off in this chat.
**Solution:** ask the user to connect Atlabs (https://mcp.atlabs.ai/mcp) and sign in.
