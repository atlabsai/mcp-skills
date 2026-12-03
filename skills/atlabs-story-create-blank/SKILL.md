---
name: atlabs-story-create-blank
description: Builds a new Atlabs story from scratch with the user, planning its cast, scenes, dialogue, voice and music first. Use when the user says start from scratch, make a blank story, or build my story.
license: MIT
compatibility: "Needs the Atlabs MCP connector (https://mcp.atlabs.ai/mcp), an Atlabs paid plan and credits. Works best with the whole Atlabs plugin installed."
metadata:
  author: Atlabs
  version: 0.2.1
  mcp-server: atlabs
---

# Build a story from scratch in Atlabs

Turns the user's idea into a finished Atlabs story, built scene by scene with
`create_blank_story`. This skill plans the story with the user and runs the
build in order. The jobs other Atlabs skills already do, it hands to them:

| Job | Skill |
|---|---|
| The cast: characters, locations, products | atlabs-story-create-cast |
| Each scene's picture | atlabs-story-edit-image |
| Making a shot move | atlabs-story-animate-scene |
| Lip sync | atlabs-story-lip-sync |

If one of them isn't installed, follow that tool's own description instead,
and tell the user the full Atlabs plugin gives better results.

Tool names below are the Atlabs MCP's own. Your app may show them with the
server's name in front (for example `Atlabs:create_blank_story`).

## Important

- The Atlabs server sends its own rules with every tool. Where this skill and
  the server disagree, follow the server.
- A blank story is never the first offer: before `create_blank_story`,
  recommend the workflow that fits the idea and ask "that workflow, or a blank
  story built scene by scene?" (step 1).
- Never pick the aspect ratio: ask, unless the user gave it or named where it
  goes (TikTok, Reels, Shorts: 9:16; YouTube: 16:9).
- The plan is the user's: show it once with options (steps 3 to 5) and wait
  for one yes. That yes covers the build: don't stop again, and don't ask the
  other skills' per-edit questions during it.
- The image style can't be changed after `create_blank_story`.
- Never call a paid tool again to retry a slow run: that charges again. Keep
  calling `get_result` with the first `request_id`.
- Never show file URLs or ids to the user unless they ask for a link.

## Instructions

### Step 1: Check, and ask the opening questions

1. `get_account`: a blank story needs a paid plan (`plan.is_premium`).
   Without one, say so and offer a workflow story instead.
2. Read `start_workflow`'s description (don't call it: that starts a story)
   and pick the workflow that fits the idea.
3. In one message ask: that workflow (one line why), or a blank story built
   scene by scene? The aspect ratio, unless known. The idea, if there is none.
   Go on only on "blank"; on the workflow, go on with `start_workflow`.

### Step 2: Analyse the idea

With `references/story-planning.md`, work out: the genre, tone and audience;
the length; the main beats (opening, middle, turn, closing); who appears or
speaks; where it happens; and which objects recur.

### Step 3: Plan the cast

Follow the atlabs-story-create-cast skill, steps 5 and 6 (the details with
options, and a voice for each speaking character from `list_voices`). Don't
save anything yet: the cast table goes in the plan (step 5).

### Step 4: Write the screenplay

With `references/story-planning.md`, write one row per scene: what it shows
(using the cast's names), the line spoken, and who speaks it (the narrator or
a character). A blank story has no screenplay screen: this table is the
screenplay, saved scene by scene in step 7.

### Step 5: Settings, then one plan

1. **Style:** `list_image_styles`; offer 2 or 3 that fit, best first, with a
   preview (`preview_url`).
2. **Voice:** the narrator's voice from `list_voices` (2 or 3 that fit, best
   first), and each speaking character's voice from step 3. Offer a
   `speaking_rate` only if the tone needs it (slow and calm, fast and lively).
3. **Music:** `list_music` (no `story_id` yet); offer 2 or 3 tracks by their
   genre, mood and length, best first. Volume stays at the editor's default
   under a voiceover.
4. **Stills or motion:** stills get a free slow zoom; motion animates each
   shot and is charged per shot.
5. Send **one message**: the screenplay table, the cast table, the style,
   voices, music and stills or motion, each with its options; and the
   credits: "Voiceovers, pictures and motion use Atlabs credits; I'll tell you
   what each one used, and what's left, as it starts." Wait for a yes. A pick
   or an edit updates the plan.

### Step 6: Create the story

`create_blank_story(image_style_id, language, aspect_ratio)`. Keep its
`story_id`, and scene 1's `scene_id` and `aroll_id`. Then
`set_narrator_voice` with the chosen narrator voice (free).

### Step 7: Save the script

Scene 1 exists. For each further scene, `create_scene(story_id)`, keeping
every `scene_id` and `aroll_id` in order. Save each scene's line with
`set_scene_text`.

### Step 8: Create the cast

Save the planned cast as the atlabs-story-create-cast skill, step 8, says.
Portraits take about a minute.

### Step 9: Voiceovers

For each scene in order, `scene_edit_voiceover(scene_id, text)` with its line.
A scene a character speaks: pass that character's `voice_code`. A narrated
scene: leave it out (the narrator's voice). After each call, tell the user
"[credits_required] credits, [credits_balance] left."

### Step 10: Pictures

Wait until every cast member shows in `get_story`'s `cast` with its
`mention`: a prompt tags the cast by it. Then, scene by scene from scene 1,
draw each scene's own shot as the atlabs-story-edit-image skill says
(`scene_edit_new_image` on the `aroll_id`, its prompt-writing steps,
`get_result`), with the plan's yes standing for its proposal. Add a shot
(`create_shot`) only for a second picture in a scene.

### Step 11: Motion or stills

- Stills: a slow zoom or pan from `list_shot_looks`, set once on every shot
  with `set_shot_image_animation(aroll_id, animation,
  apply_to_all_shots=true)` (free).
- Motion: each shot as the atlabs-story-animate-scene skill says.
- Lip sync, only if the user asked: the atlabs-story-lip-sync skill, last.

### Step 12: Finish and report

1. `set_captions_shown(story_id, is_shown=true)`.
2. `set_background_music(story_id, music_id)` with the chosen track.
3. `get_story` (`duration_seconds`) and `get_story_assets`: every shot has a
   picture and every scene a voiceover.
4. In a few lines: the title, scenes and length, style and ratio, stills or
   motion, and the credits used in total. Offer `export_story`; export only
   on a yes.

## Examples

**Example 1: a kids story**

User says: "Start from scratch: a story about Finn the fox who loses his red
scarf, for YouTube"

Actions:
1. `get_account` → paid. Recommend the workflow that fits; the user says
   "blank". Ratio: 16:9 (YouTube).
2. Analyse: a gentle kids story, about 45 seconds, 5 scenes; Finn and Ollie
   speak; the forest and the old oak; the scarf recurs.
3. Cast (from atlabs-story-create-cast): Finn, Ollie, The Old Oak, Red Scarf
   (a product), with look options and voices.
4. Screenplay: 5 rows, e.g. scene 3 "Finn asks Ollie for help", line "Ollie,
   have you seen my scarf?", spoken by Finn.
5. Plan: the screenplay, cast, 3 styles, narrator voice options, 3 calm music
   tracks, stills. User: "yes, style 2".
6. Build: `create_blank_story` → `set_narrator_voice` → `create_scene` ×4 and
   `set_scene_text` ×5 → cast → `scene_edit_voiceover` ×5 (Finn's voice on
   scene 3) → pictures → zoom → captions, music → report.

**Example 2: the user wants a workflow after all**

User says: "Make a blank story explaining how solar panels work"

Actions: recommend the explainer workflow in one line and ask; the user picks
it → go on with `start_workflow`, not this skill.

## Troubleshooting

**Error:** "Starting a story from scratch needs an Atlabs paid plan"
**Cause:** the account has no paid plan.
**Solution:** say so; offer a workflow story instead.

**Error:** a scene's line isn't saved (`is_saved` false)
**Cause:** the scene already has a voiceover.
**Solution:** change the line with `scene_edit_voiceover` (it saves both).

**Error:** "This scene's voice comes from its speaker"
**Cause:** a voice_code the scene's speaker overrides.
**Solution:** leave `voice_code` out, or change the speaker's voice with
`set_character_voice`.

**Error:** a character looks different in every scene
**Cause:** pictures were drawn before the portraits existed, or without the
`@mention`.
**Solution:** wait for the cast in `get_story`, then redraw those scenes.

**Error:** "Not enough credits"
**Cause:** the balance is below the call's price.
**Solution:** say what is done and what is left; they can top up in Atlabs.
Don't retry.
