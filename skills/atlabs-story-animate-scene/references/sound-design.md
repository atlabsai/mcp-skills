# Sound effects for an animated shot

After a clip is made, the scene can carry sound effects that match what the
viewer sees: rain on the windows, a teacup set down, footsteps. They play as
sound bands over the scene, under the voiceover. Suggest them from the
scene; add them only on the user's yes.

## Contents

- What the scene already has
- Listen to the scene
- Find a sound: theirs, the catalog, or a new one
- Place it
- Propose
- Add it
- Example

## What the scene already has

| What | Where |
|---|---|
| Sound bands already on the scene, the scene's length, its words with timings | `get_scene_brolls` → `brolls` (`AudioBRoll`), `computed_duration_in_ms`, `captions` (`[word, start, end]` in seconds) |
| Voiceover, music, and whether the clip plays its own sound | `get_scene_audio` → `is_voiceover_on`, `is_music_on`, `shots[].is_own_audio_on` |

If the clip plays its own sound (`is_own_audio_on` true and it was made with
sound), it may already have the rain or the footsteps: say so, and ask
whether to keep its sound or turn it off (`set_shot_audio`) and use effects
instead. Don't stack the same sound twice.

## Listen to the scene

Take the sounds from the story, not from guesses. One to three, best first:

| Kind | From | Example |
|---|---|---|
| Ambience: the place | `[LOCATION]` in the shot's prompt, the screenplay, the picture | rain on tall windows, a quiet ballroom, a city at night |
| Action: what moves | the clip's beats (`[0-2s]` ACTION and WORLD), the frames you watched | a teacup set on a saucer, a hand on carpet, a door |
| Accent: the beat | the voiceover's emotion tag and the scene's place in the story | a low drone under a reveal, a soft hit on the turn |

- Match the story's style and mood: noir and suspense want low, sparse
  sound; kids stories want light, playful sound; ads want clean, crisp sound.
- Keep it under the words: a sound never covers the voiceover.
- Continuity: an ambience in the previous scene (rain) usually carries on in
  this one, at the same level.

## Find a sound: theirs, the catalog, or a new one

Look in this order, and stop when one fits:

1. **Theirs:** `list_my_sound_effects`, the user's saved sound effects.
2. **The catalog:** `list_sound_effects(search=<one word>)`: "rain",
   "footsteps", "cup", "door", "drone". Try two or three words. Each has a
   `name` and `duration_in_ms`. Free.
3. **A new one:** `generate_sound_effect` when nothing fits. It costs
   credits: 0.5 when the model picks the length, or 0.1 per second when you
   set `duration_seconds` (set it to the band's length). `loop` true for an
   ambience. Write the prompt as the sound itself: "a porcelain teacup set
   gently on a saucer in a quiet ballroom, close and soft".

Never take a sound from `list_media`: a library file is not a sound effect
until `save_sound_effect` saves it.

## Place it

Times are milliseconds from the scene's start, inside its
`computed_duration_in_ms`.

| Kind | When | Volume (`audio_volume`) |
|---|---|---|
| Ambience | the whole scene: 0 to its length | 0.15-0.3 |
| Action | on its beat in the clip ("the teacup at 1.0s") | 0.4-0.6 |
| Accent | on the word it lands on, from `captions` ("company." at 2.24s) | 0.3-0.5 |

- `end_time - start_time` is no longer than the sound's `duration_in_ms`.
  For a long ambience, use only part: `audio_trim_in_ms` / `audio_trim_out_ms`.
- A short ambience under a longer scene: `is_looping` true.
- Lower than the voiceover always; the voiceover is at 1.

## Propose

One message, after the clip is done and checked:

1. **The sounds**, best first, each with why: "1) rain on the windows, the
   whole scene, soft (the ballroom's windows streak with rain), 2) a
   teacup set down at 1.0s, as Jane's hand settles, 3) a low drone under
   'company.'"
2. **Where each comes from:** "Rainfall On Porch Roof from the Atlabs
   catalog" (free) or "a new one I'd make" (its credits).
3. **The clip's own sound:** keep it, or turn it off for these.
4. "Add all, some (say which), or none?"

## Add it

On the user's yes, for each sound:

1. A new sound: `generate_sound_effect` → report the credits →
   `get_result` → `save_sound_effect` with its `media_id` (free; it is then
   in their sound effects for next time).
2. `add_broll(scene_id, b_roll_type="AudioBRoll", media_id=<the sound's
   media.id>, start_time, end_time, audio_volume)`; `is_looping` or a trim
   when needed. Free.
3. Say what was added, by name and time ("rain under the whole scene, soft"),
   never by id. If the story is open in the Atlabs editor, tell the user to
   reload it.

To change one later: `update_audio_broll` (volume, trim, loop) or
`update_broll_timing`; to remove: `delete_broll`.

## Example

Scene 1 of a noir story, 3.0s: "Someone wanted us to think he had company."
`[thoughtful]`. The clip: a slow push in across the ballroom; Jane's hand
settles by the teacup; rain on the tall windows. No sound bands yet; their
saved sound effects are empty; the clip plays its own sound.

Proposal: 1) rain on the windows, the whole scene at 0.2: "Rainfall On Porch
Roof" from the catalog, trimmed to 3s (free); 2) a teacup touched on its
saucer at 1.0s at 0.4: nothing in the catalog fits, a new one for about 0.5
credits; 3) the clip's own sound: turn it off, so the rain isn't doubled.
"Add all, some, or none?"
