---
name: atlabs-minitool-create-video
description: Makes a standalone video clip with the Atlabs generate_video MiniTool. Use when the user says animate this photo, make a clip, or image or text to video, outside an Atlabs story.
license: MIT
compatibility: "Needs the Atlabs MCP connector (https://mcp.atlabs.ai/mcp) and an Atlabs account with credits."
metadata:
  author: Atlabs
  version: 0.2.0
  mcp-server: atlabs
---

# Create a video with the Atlabs MiniTool

Makes one video clip with the Atlabs MCP tool `generate_video`. The clip lands
in the user's Atlabs library as a file. It never changes a story.

Tool names below are the Atlabs MCP's own. Your app may show them with the
server's name in front (for example `Atlabs:generate_video`).

## Important

- The Atlabs server sends its own rules with every tool. Where this skill and
  the server disagree, follow the server.
- Every generation spends the user's credits. Show the enhanced prompt and
  wait for a yes before the first paid call; afterwards report the exact
  credits used and left.
- The prompt is the biggest quality lever. Build it with the user (step 5):
  ask for what's missing, then enhance their idea; never send their raw words.
- Never call `generate_video` again to retry a slow run: that charges a second
  run. Keep calling `get_result` with the first `request_id`.
- Never show file URLs or ids to the user unless they ask for a link.

## Instructions

### Step 1: Check this is the right tool

| The user wants | Tool |
|---|---|
| A clip on its own ("animate this photo", "a clip of a fox in snow") | `generate_video` (this skill) |
| A scene in one of their Atlabs stories to move ("make scene 2 move") | `scene_edit_motion` (the atlabs-story-animate-scene skill) |
| A character in their image to copy the moves of another video (a dance) | `motion_control` |

If it's unclear whether they mean a story or a file ("make my video move"),
ask: "your story, or a file in your library?" Most Atlabs users mean a story.

If the Atlabs tools are missing, the user hasn't connected Atlabs in this app.
Tell them to add it as a custom connector and sign in.

When the user asks for a second or third clip of the same thing (one ad, one
character), offer once to make it a Story instead, so the shots end up in
order with voiceover, music and one export.

### Step 2: Get the files in

The user's input decides the kind of video:

```
an image to animate          -> start_frame_media_id
an image it should end on    -> end_frame_media_id (with a start frame)
a text idea, no files        -> no files
people, products or a voice  -> reference_image_ids / reference_video_ids /
that must appear in it          reference_audio_ids
```

Each tool takes a `media_id`:

- A file made earlier in this chat: reuse its `media_id`. Don't upload it again.
- A file already in their library: find it with `list_media`.
- A file attached in the chat, or a shared link: call `upload_from_browser`,
  then `get_upload_result` right away. If no file picker appears, ask the user
  to upload it on the Atlabs web app, then find it with `list_media`.
- A local file path (in an app that can read files): `start_upload`, then PUT
  the bytes. If the PUT can't connect, use `upload_from_browser`.

### Step 3: Look at the files

Look at every picture before writing a prompt about it:

1. Open the file's `url` (from `list_media`, `get_upload_result` or an earlier
   result) by downloading or fetching it.
2. If your app can't, call `view_media` with up to 4 `media_id`s. It is free
   and hands you each image, or a video's first frame.
3. If neither works, ask the user what the picture shows and what should
   happen in it. Don't guess.

### Step 4: Check the options

Leave `model` out: Atlabs picks its default. Name a model only when the user
asked for one, or when the first call says the default can't take the files
and names models that can.

Call `list_models(tool="generate_video")` once. Note the default model's
`title` and `description` (what it is good at): the proposal names it. Only
promise the durations, aspect ratios, resolutions and audio the model lists. A duration between two
of its lengths runs, and is charged, as the next one up: say so before the call.

If the files don't fit, the call says how to fix them (trim, upscale,
reframe). Fix them yourself; only a trim needs the user, to choose the part.

### Step 5: Build the prompt with the user

Read `references/prompting.md`, "Enhancing the user's idea". Then:

1. **Find what's missing.** A good prompt has five parts: subject, what moves,
   camera, setting and light, pace and mood. Mark which the user already gave.
2. **Offer options for what's missing,** in the proposal (step 6), never as a
   separate round of questions. For each missing part that matters (usually
   what moves, the camera, and the mood), give 2 or 3 concrete options taken
   from the picture, best first. Don't ask about a part the user already gave.
3. **Write the enhanced prompt** from the best options: one main action, one
   named camera move, light and mood. With a start frame, describe only the
   movement and the camera, not the picture.
4. **When the user picks or edits** ("2", "drone shot", "make it festive"),
   rewrite the prompt with their choice and use it.

### Step 6: Propose, run and deliver

1. **Send one proposal** and wait for the user's reply:
   - **Length and shape:** duration and aspect ratio.
   - **Options** for each missing part (step 5), best first.
   - **The enhanced prompt**, written from the best options.
   - **Model:** "Model: [default title], [what it is good at]. Prefer
     [other title] ([why])?", filled in from `list_models`.
   - **Credits:** "This uses Atlabs credits; I'll tell you exactly how many,
     and what's left, as soon as it starts."

   A plain yes runs the proposal as it is; a pick or an edit updates the
   prompt first.
2. Call `generate_video`. It charges at once. Its answer has `credits_required`
   (what this run costs) and `credits_balance` (what's left), and a `request_id`.
3. Tell the user the cost right away: "Started: [credits_required] credits,
   [credits_balance] left."
4. Call `get_result` with that `request_id` until it is done. Its answer says
   whether to call again or stop; when it says stop, tell the user the clip
   will appear in their Atlabs library.
5. In one line, say what was made and the model and options used. Offer 2 or
   3 next steps: upscale, reframe for another platform, or put it in a story.

## Examples

**Example 1: animate a photo**

User says: "Bring this photo of my grandmother to life" (with a photo attached)

Actions:
1. `upload_from_browser`, then `get_upload_result` → the photo's `media_id`.
2. Open its `url` and look: an older woman smiling at a kitchen table.
3. `list_models(tool="generate_video")` → check the default takes a start frame, and which durations it offers.
4. Propose: "A 5 second clip. What moves: 1) she looks up and smiles
   (best), 2) she laughs, 3) a gentle breeze in her hair. Camera: 1) slow push
   in (best), 2) static, 3) slow orbit. Mood: warm and nostalgic. Prompt: 'She
   looks up from the table and smiles warmly, a strand of hair moving in a
   light breeze. Slow push in, soft morning light, warm and nostalgic.' Model:
   the default's title, plus one alternative. Credits: shown as it starts."
5. User says "2 for the camera" → the prompt now ends "Static camera, soft
   morning light, warm and nostalgic."
6. `generate_video` with `start_frame_media_id` and that prompt → "Started:
   [credits_required] credits, [credits_balance] left."
7. `get_result` until done.

Result: a 5 second clip in the user's library, built from the user's choices.

**Example 2: a clip from an idea only**

User says: "Make a 5 second vertical clip of a red sneaker rotating, for Reels"

Actions: no files; `list_models` → check 9:16 and 5s are offered; confirm;
`generate_video` with `aspect_ratio` 9:16, `duration` 5 and a prompt that
names the rotation, a slow orbit and studio light; `get_result`.

Result: a 9:16 product clip in the user's library.

## Troubleshooting

**Error:** "Not enough credits"
**Cause:** the user's balance is below the run's price.
**Solution:** tell them what it needs and what they have; suggest a shorter
clip, a lower resolution or no audio. Don't retry.

**Error:** the call refuses an option (duration, aspect ratio, resolution)
**Cause:** the model doesn't offer it.
**Solution:** the error names what to change. Fix it and call again; don't ask
the user about something you can fix.

**Error:** "The generation failed"
**Cause:** the provider failed the run.
**Solution:** tell the user plainly; the reason is on the Atlabs web app and
they can try again. Don't paste raw error text.

**Error:** the Atlabs tools aren't available
**Cause:** the Atlabs connector isn't added, or is switched off in this chat.
**Solution:** ask the user to connect Atlabs (https://mcp.atlabs.ai/mcp) and sign in.
