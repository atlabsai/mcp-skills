---
name: atlabs-minitool-lip-sync
description: Makes a face speak an audio track with the Atlabs lip_sync MiniTool. Use when the user says make this photo talk, lip sync this video, or a talking avatar, outside an Atlabs story.
license: MIT
compatibility: "Needs the Atlabs MCP connector (https://mcp.atlabs.ai/mcp) and an Atlabs account with credits."
metadata:
  author: Atlabs
  version: 0.1.0
  mcp-server: atlabs
---

# Lip sync with the Atlabs MiniTool

Makes a face speak an audio track with the Atlabs MCP tool `lip_sync`: a photo
becomes a talking video, or a video's lips are re-synced to new audio. The
result lands in the user's Atlabs library. It never changes a story.

Tool names below are the Atlabs MCP's own. Your app may show them with the
server's name in front (for example `Atlabs:lip_sync`).

## Important

- The Atlabs server sends its own rules with every tool. Where this skill and
  the server disagree, follow the server.
- `lip_sync` has no text-to-speech: it needs an audio file. If the user only
  has words, make the voice first with `generate_voice`.
- Every run spends the user's credits, and the output is about as long as the
  audio, so a longer audio costs more. Propose and wait for a yes before the
  paid call; afterwards report the exact credits used and left.
- Never call `lip_sync` again to retry a slow run: that charges again. Keep
  calling `get_result` with the first `request_id`.
- Never show file URLs or ids to the user unless they ask for a link.

## Instructions

### Step 1: Check this is the right tool

| The user wants | Tool |
|---|---|
| A photo or video of theirs to speak an audio ("make this photo talk") | `lip_sync` (this skill) |
| A character in a scene of their Atlabs story to speak its voiceover | `scene_edit_lipsync` (the atlabs-story-lip-sync skill) |
| A voice recording from text | `generate_voice` |

If it's unclear whether they mean a story or a file, ask. If the Atlabs tools
are missing, tell the user to add Atlabs as a custom connector and sign in.

### Step 2: Get the face and the audio in

- **The face** (`face_media_id`): an image or a video with the face.
- **The audio** (`audio_media_id`): only the speech they want.
  - Only words, no audio: offer `generate_voice` first, then use its output.

Each is a `media_id`: reuse one made earlier in this chat; find one with
`list_media`; for a file attached in the chat or a link, call
`upload_from_browser`, then `get_upload_result` right away (if no file picker
appears, ask the user to upload it on the Atlabs web app); with a local file
path, `start_upload` and PUT the bytes.

### Step 3: Look at the face

1. Open the face file's `url`, else call `view_media` with its `media_id` (a
   video gives its first frame).
2. Check it suits lip sync: a clear, forward-facing face and a still
   background sync best. A side profile, a tiny face or a busy scene won't.
   Say so before spending credits.
3. Several people in it? Ask who speaks.

### Step 4: Check the options

Leave `model` out: the face decides it (Atlabs has one default for a video
face and one for an image face). Call `list_models(tool="lip_sync")` once and note, for that
model and any alternative that fits:

- **Length:** `min_seconds` and `max_seconds`. Audio longer than the maximum
  must be cut first: `trim_media` when the user gives exact times,
  `trim_in_browser` when they need to pick the part.
- **Prompt:** only when `has_prompt` (required when `is_prompt_required`).
- **Sync options:** `sync_mode` and `auto_detect_speaker` when
  `has_sync_options`.
- **Who speaks:** `speaking_character_media_id` (a picture of the speaker)
  when `has_speaking_character`, for a face with several people.

### Step 5: Build the performance prompt with the user

Only for a model that takes a prompt. The prompt describes the performance,
not the words (the audio has them). Offer 2 or 3 options in the proposal,
best first, taken from the face and the audio's mood: for example 1) warm and
smiling, small head nods (best), 2) serious and direct to camera, 3) excited,
lively expressions. When the user picks or edits, rewrite the prompt.

### Step 6: Propose, run and deliver

1. **Send one proposal** and wait for the user's reply:
   - **What it makes:** "Your photo speaks your 12 second audio" (or "the
     lips in your video are re-synced").
   - **Performance options** and the prompt (models with a prompt).
   - **Who speaks** (several people) and `sync_mode` (when offered).
   - **Model:** "Model: [title], [what it is good at]. Prefer [other title]
     ([why])?", filled in from `list_models`.
   - **Credits:** "This uses Atlabs credits; I'll tell you exactly how many,
     and what's left, as soon as it starts."
2. Call `lip_sync`. It charges at once. Its answer has `credits_required`,
   `credits_balance` and a `request_id`.
3. Tell the user right away: "Started: [credits_required] credits,
   [credits_balance] left."
4. Call `get_result` with that `request_id` until it is done. Its answer says
   whether to call again or stop.
5. In one line, say what was made and the model used. Offer next steps:
   `upscale_media`, `reframe_media`, or put it in a story.

## Examples

**Example 1: a talking photo**

User says: "Make this photo of me say this" (a photo and a voice memo attached)

Actions:
1. `upload_from_browser` twice → the photo's and the audio's `media_id`.
2. Look at the photo: a forward-facing woman, plain background. Good for lip sync.
3. `list_models(tool="lip_sync")` → find the model for an image face; check
   the audio fits its `max_seconds` and whether it takes a prompt.
4. Propose: "Your photo speaks your 9 second memo. Performance: 1) warm,
   smiling, small nods (best), 2) calm and direct, 3) lively. Model: its
   title, plus one alternative. Credits: shown as it starts."
5. User says yes → `lip_sync` → "Started: [credits_required] credits,
   [credits_balance] left." → `get_result`.

Result: a talking video of the user's photo in their library.

**Example 2: words but no audio**

User says: "Make my product mascot say 'Welcome to our store!'"

Actions: there's no audio, so offer `generate_voice` with those words first
(the voice is the user's choice); then continue from step 3 with the mascot
image and the new audio.

## Troubleshooting

**Error:** the audio is too long
**Cause:** it is over the model's `max_seconds`.
**Solution:** cut it: `trim_media` with exact times, or `trim_in_browser` so
the user picks the part. Then call again with the trimmed `media_id`.

**Error:** "Not enough credits"
**Cause:** the user's balance is below the run's price.
**Solution:** say what it needs and what they have; suggest shorter audio. Don't retry.

**Error:** the result looks wrong (the mouth drifts, the wrong person talks)
**Cause:** the face isn't clear or forward-facing, or several people are in it.
**Solution:** suggest a clearer face, or set who speaks
(`speaking_character_media_id`, or `auto_detect_speaker` on a model with
sync options).

**Error:** "The generation failed"
**Cause:** the provider failed the run.
**Solution:** tell the user plainly; the reason is on the Atlabs web app.
Don't paste raw error text.
