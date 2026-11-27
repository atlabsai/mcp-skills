---
name: atlabs-story-create-cast
description: Creates and edits an Atlabs story's cast (characters, locations, products) from the story, with voices and library picks. Use when the user says add a character, create the cast, or make Mia older.
license: MIT
compatibility: "Needs the Atlabs MCP connector (https://mcp.atlabs.ai/mcp) and an Atlabs account with credits."
metadata:
  author: Atlabs
  version: 0.4.0
  mcp-server: atlabs
---

# Create and edit a story's cast in Atlabs

Builds the cast of the user's Atlabs story: its **characters**, **locations**
and **products** (objects), each with a portrait Atlabs draws in the story's
style. Scenes then tag each one by its `@mention`, and its portrait keeps it
looking the same in every scene.

Tool names below are the Atlabs MCP's own. Your app may show them with the
server's name in front (for example `Atlabs:create_character`).

## Important

- The Atlabs server sends its own rules with every tool. Where this skill and
  the server disagree, follow the server.
- Read the story first (step 2). The cast comes from the story: never invent
  details the story or the user already gave, and never invent a real person.
- A character's `visual_appearance` and `clothing` are copied into every scene
  they're in: only what they always look like and wear. Read
  `references/cast-writing.md` before writing any field.
- Library picks are the user's choice: list them, let the user choose by name,
  never pick one for them.
- Say before saving when a save draws a portrait that costs credits (step 7),
  and wait for a yes.
- Delete only on the user's clear yes: it can't be undone.
- Never show file URLs or ids to the user unless they ask for a link.

## Instructions

### Step 1: Find the story, and which tools apply

Find the story (`list_stories`, `get_story`). Then:

| The story is | Use |
|---|---|
| A workflow story waiting on its **Cast screen** (`wait_for_workflow_step` says step `cast`) | the cast screen tools: `show_workflow_step`, `cast_save_element`, `cast_list_library`, `cast_generate_images`, `cast_retry_image`, `cast_delete_element` |
| `COMPLETED` or `NOT_STARTED` (finished, or built in the editor) | the editor tools: `create_character`, `create_location`, `create_product`, `list_library_*`, `assign_library_*`, `edit_character`, `edit_location`, `edit_product` |
| `IN_PROGRESS`, or `PAUSED` on another screen | tell the user; offer to wait (`wait_for_story` or `wait_for_workflow_step`) |

Both use `list_voices`, then `set_character_voice` and `set_narrator_voice`.

### Step 2: Read the story and the cast it has

1. Read the story as `references/story-context.md`, "Gather the story",
   describes: the idea and style (`get_story` → `inputs`), each scene's text,
   and `get_screenplay` when it has one (it names speakers and locations).
2. Read the cast it already has: `list_story_characters`,
   `list_story_locations`, `list_story_products` (or the cast screen's
   `show_workflow_step`). Don't add what exists.
3. Work out what the story needs: every character who appears or speaks,
   every place a scene happens, and every object that recurs and must look
   the same.

### Step 3: Choose a source for each element

| Source | When | How |
|---|---|---|
| **Create** | a new element drawn from its details | editor: `create_*`; cast screen: `cast_save_element` source `create` |
| **Library** | the user wants one they made before, or an Atlabs actor | `list_library_characters` / `_locations` / `_products` (or `cast_list_library`) with `search` = the name the user gave; one match → use it, several → ask, none → say so. Editor: `assign_library_*`; cast screen: `cast_save_element` source `library`, `fields.mapped_story_element_id` |
| **Upload** | the user has a photo (characters and products) | only on the cast screen: `upload_from_browser` → `get_upload_result`, then `cast_save_element` source `upload`, `fields.media_id`. In the editor, offer to create from a description instead |

### Step 4: Look at what exists

Look at the portraits of existing cast members and library options before
comparing or editing: open `portrait_url`, else `view_media` with the
`portrait_media_id`s (up to 4), else ask. `show_media` shows them to the user.

### Step 5: Build the details with the user

With `references/cast-writing.md`:

1. Take what the story says as fact (names, ages, places, objects).
2. For each element, offer 2 or 3 options for what the story doesn't say,
   best first, fitting the story's genre and style: a character's look and
   clothing, a location's light and mood, a product's material and colour.
3. Write the fields: a character's `visual_appearance` (only what never
   changes), `clothing`, `age`, `gender`, `ethnicity`, `motivations`; a
   location's `description` (place, light, mood); a product's
   `visual_appearance`. Names: at most 64 characters, new in this story.
4. **Voices:** call `list_voices` once and suggest a voice for each character
   from each voice's language, gender and description, fitting their age and
   personality. The user can pick another in the list.

### Step 6: Propose the cast

Send one message with a table: each element, its kind, its source, the scene
it's needed for, its fields (with the options), and each character's voice.
Add what the save will cost (step 7). Wait for a yes; a pick or an edit
updates the table.

### Step 7: Know what costs credits

| Action | Credits |
|---|---|
| `create_character` / `_location` / `_product` | Atlabs says free, but the user needs credits available to start the portrait |
| `assign_library_location` | free: the image is copied |
| `assign_library_character` / `_product` | free if its portrait is already in the story's style; otherwise it is redrawn, charged like the web app's redraw |
| `edit_*` that changes the look | the portrait is redrawn, charged like the web app's redraw (a character's rename or voice alone doesn't redraw; a product's rename does) |
| Cast screen: `cast_save_element`, `cast_generate_images`, `cast_retry_image` | may draw an image, charged as the web app does: say so and get a yes |
| `set_character_voice`, `set_narrator_voice` | free; no audio is made |

### Step 8: Save

Save each element with the tool from step 1 and only the fields the user
gave or approved:

- **Editor:** `create_character(name, visual_appearance, clothing, age,
  gender, ethnicity, motivations, voice_code)`, `create_location(name,
  description)`, `create_product(name, visual_appearance)`, or
  `assign_library_*` with the picked id (and `name` to rename).
- **Cast screen:** `cast_save_element(kind, source, fields)`, with
  `element_id` to change an existing one; then `show_workflow_step` to show
  the cast again.

Each answer gives the element's `mention` (for example `@MateoRuiz`).

### Step 9: Check the portraits and hand over

Portraits take about a minute. Then read `list_story_characters` /
`_locations` / `_products` (or `show_workflow_step`):

- `GENERATED` → show the portraits (`show_media` with the
  `portrait_media_id`s) and list each element's `mention`, which scene prompts
  use to tag it.
- `IN_PROGRESS` → still drawing: say so, check again later.
- `NONE` → not drawn yet. On the cast screen, `cast_save_element` with its
  `element_id`, source `create` and `fields` `{}` draws it, or
  `cast_generate_images` draws all (both charge).
- `FAILED` → on the cast screen, offer `cast_retry_image` (it charges).

On a workflow's cast screen, the user approves the cast in the panel to move
the story on (`show_workflow_step`).

### Editing an existing element

1. Read it: `list_story_*` gives its fields, its `editable_fields` (what can
   change) and `is_shared` (an element from another story: edit it there).
2. Build the change with the user, as in step 5, and say whether it redraws
   the portrait (step 7).
3. Save with `edit_character` / `edit_location` / `edit_product` (only the
   fields that change), or `cast_save_element` with the `element_id`. A
   voice: `set_character_voice`.
4. Scenes already made keep the old look until they are made again: offer to
   redo them (the atlabs-story-edit-image and atlabs-story-animate-scene
   skills). A new voice doesn't remake voiceovers: offer
   `scene_edit_voiceover` for the scenes it speaks in.
5. A location's new description also drops the areas (zones) Atlabs made from
   the old one, until they are made again.

## Examples

**Example 1: create a cast from the story**

User says: "Create the characters and places for my fox story"

Actions:
1. `get_story` → `NOT_STARTED`, built in the editor; editor tools apply.
2. Read the scenes: Finn the fox, Ollie the owl, the forest, the old oak by
   the river, and Finn's red scarf, which he loses. `list_story_*` → empty.
3. Propose a table (see the example in `references/cast-writing.md`): Finn
   and Ollie (look options, voices from `list_voices`), The Old Oak (light
   options), Red Scarf as a product (tagged only in scenes where Finn has it).
   Credits: creating is free but needs available credits.
4. User picks options → `create_character` ×2, `create_location`,
   `create_product`.
5. A minute later, `list_story_*` → show the portraits and list `@Finn`,
   `@Ollie`, `@TheOldOak`, `@RedScarf`.

**Example 2: add from the library on a Cast screen**

User says: "Use Maya from my library as the lead"

Actions: `cast_list_library(kind=character, search="Maya")` → one match →
say whether it will be redrawn in the story's style (step 7) → on yes,
`cast_save_element(kind=character, source=library,
fields={mapped_story_element_id: …})` → `show_workflow_step`.

**Example 3: edit**

User says: "Make Mia older, around 60"

Actions: `list_story_characters` → Mia's `editable_fields` include `age` and
`visual_appearance` → propose: age 60, look "silver hair in a bun, smile
lines, the same green eyes" (options), and that this redraws her portrait
(charged) and earlier scenes keep the old look → on yes, `edit_character` →
offer to redo her scenes.

## Troubleshooting

**Error:** the name is refused
**Cause:** it is over 64 characters, or another element in the story has it.
**Solution:** shorten it or pick a new one, and save again.

**Error:** "Not enough credits" (402)
**Cause:** the user has no credits available to start a portrait.
**Solution:** say so; they can top up in Atlabs. Don't retry.

**Error:** a field can't be changed
**Cause:** it isn't in the element's `editable_fields`, or the element
`is_shared` from another story.
**Solution:** say which fields can change, or edit it in its own story.

**Error:** "A location can't take an uploaded image in chat"
**Cause:** chat uploads are for characters and products only.
**Solution:** create it from a description or the library, or upload its
image on the Atlabs web app.

**Error:** a portrait stays `IN_PROGRESS` or shows `FAILED`
**Cause:** still drawing, or the draw failed.
**Solution:** wait a minute and check again; on the cast screen, a `FAILED`
one can be retried with `cast_retry_image` (it charges).
