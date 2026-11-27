---
name: generate-motion
description: Make a standalone AI video clip with Atlabs (the generate_video MiniTool) - animate a photo, turn a text idea into a clip, or build a video from reference images of people or products. The clip lands in the user's Atlabs library as one file. Use this skill whenever the Atlabs tools are connected (generate_video, list_models, get_result) and the user wants moving footage that is not a shot inside one of their Atlabs stories, even if they never say "video" - "bring this photo to life", "make it move", "animate my product shot", "a 5 second clip of...", "a cinematic shot for my ad". For making a shot of an existing Atlabs story move, use the story-shot-motion skill instead.
---

# Generate a motion clip with Atlabs

This skill is the playbook for making a single video clip with the Atlabs MCP
tool `generate_video`. The Atlabs server already sends rules with its tools
(what to confirm, how billing works, how to show results). Those rules win if
anything here seems to disagree: the server knows the live product, this file
does not.

What this skill adds is the judgment around the tool: what to gather before
spending the user's credits, how to look at their files, and how to write a
motion prompt that gives a moving video instead of a still one.

## 0. Is Atlabs connected, and is this the right skill?

Look for the Atlabs tools (`generate_video`, `list_models`, `get_result`).
If they are not there, the user hasn't connected Atlabs in this app. Tell them
in plain words: add Atlabs as a custom connector in the app's connector
settings, sign in, and come back. Don't try to make the video another way.

This skill is for a clip on its own. Pick the tool by what the user wants:

| The user wants | Tool |
|---|---|
| A clip on its own ("animate this photo", "a clip of a fox in snow") | `generate_video` (this skill) |
| A shot in one of their Atlabs stories to move ("make scene 2 move") | `scene_edit_motion` (the story-shot-motion skill) |
| A character in their image to copy the moves of another video (a dance, a gesture) | `motion_control` |

If it's unclear whether they mean a story or a file ("make my video move"),
ask: "your story, or a file in your library?" Most Atlabs users mean a story.

When the user asks for a second or third clip of the same thing (one ad, one
short film, one character), offer once to turn it into a Story instead, so the
shots end up in order with voiceover, music and one export. If they want
separate files, carry on and don't offer again.

## 1. Work out what they gave you

The user's input decides what kind of video can be made:

```
an image to animate          -> start_frame_media_id
an image it should END on    -> end_frame_media_id (with a start frame)
a text idea, no files        -> no files at all
people / products / a voice  -> reference_image_ids / reference_video_ids /
  that must appear in it        reference_audio_ids
```

Every file must be in the user's Atlabs library first. Each tool takes a
`media_id`:

- A file made earlier in this chat: reuse its `media_id`. Never re-upload it.
- A file already in their library: find it with `list_media`.
- A file the user attached in the chat, or a shared link: these can't be
  imported directly. Call `upload_from_browser` so they pick it in their own
  browser, then call `get_upload_result` right away. If no file picker
  appears, ask them to upload it on the Atlabs web app, then find it with
  `list_media`.
- An app that can read local files and has a file path: `start_upload`, then
  PUT the bytes. If the PUT can't connect, fall back to `upload_from_browser`.

## 2. Look at the files before you write anything

A motion prompt for a picture you haven't seen is a guess. Atlabs tools
return each file with a `url` (from `list_media`, `get_upload_result`, or an
earlier result). Open that URL to look at the image yourself: download it and
view it, or fetch it, whichever your app allows. Files the user attached in
the chat you can already see.

If your app can't open the URL, or it opens as text and not an image, call
`view_media` with the file's `media_id` (up to 6 at once). It is free, the user
sees nothing, and it hands you each image (or a video's first frame) to look
at. If that still doesn't reach you, don't guess at faces, products or places:
ask the user what the picture shows and what should happen in it, in one short
question.

Opening a URL to look is fine. Pasting it into your reply is not: never show
file URLs or ids to the user unless they ask for a link.

## 3. Leave the model to Atlabs

Atlabs picks a sensible default model, so call `generate_video` without a
`model` unless one of these is true:

- the user named a model;
- the default can't take what the user gave (the first call says so, and
  names the models that can).

Call `list_models(tool="generate_video")` once to learn what the default model
takes: its durations, aspect ratios, resolutions, audio, start/end frame and
reference limits. Only promise options it lists. Durations snap upward: a
length between two of the model's lengths runs, and is charged, as the next
one up. Say so before the call.

If the files don't fit a model, the call says why, which models take them, and
how to fix the files (trim, upscale, reframe). Fix the files or use one of the
named models. Only a trim needs the user, because only they know which part to
keep.

## 4. Write the motion prompt

This is the biggest quality lever. Read `references/prompting.md` before
writing one. The short version:

- Say what **moves**, not what is in the frame. A description of a still scene
  gives a still-looking video.
- One main action per clip. Three actions in five seconds come out rushed or
  muddled.
- With a start frame, don't re-describe the picture: the model already sees it.
  Describe only the movement and the camera.
- Name the camera: slow push in, orbit left, handheld follow, static.
- Write the prompt yourself: the user gives the idea, you turn it into a
  prompt the model can follow.

## 5. Confirm, run, deliver

1. **Confirm what you'll make, once.** Before the first paid call, say in one
   or two lines what the user will get ("a 5 second 9:16 clip of your
   sneaker rotating on a pedestal, with a slow push in") and wait for yes.
   This confirms the request, not the price or the settings.
2. **Run it.** `generate_video` charges at once and returns a `request_id`.
3. **Wait with `get_result`.** Each call waits up to about 45 seconds. If it's
   still processing, call it again with the same `request_id`, for up to 10
   minutes. After that, tell the user it is still running and will appear in
   their Atlabs library.
4. **Deliver.** The chat shows the result itself where the app can. Add one
   line on what was made, which model and options were used, and the credits
   spent. Then offer 2 or 3 next steps that fit: upscale it, reframe it for
   another platform, put it in a story.

## When things go wrong

- **Not enough credits:** tell the user what it needs and what they have, and
  suggest a cheaper setup (shorter, lower resolution, no audio) or topping up.
  Don't retry.
- **Refused options:** the error names what to fix. Fix it and call again;
  don't ask the user about something you can fix yourself.
- **Generation failed:** tell them plainly. The reason is on the Atlabs web
  app, and they can try again. Don't paste raw error text.
- **Never call `generate_video` again to "retry" a slow run:** that starts and
  charges a second one. Keep polling the first `request_id`.
