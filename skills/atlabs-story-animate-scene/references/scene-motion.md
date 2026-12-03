# Choosing motion for a story shot

Once the story is read (scene position, neighbours, voiceover, cast, style),
this guide adds what the story asks of the motion. The motion itself, the
half-second plan, the example and the result check are in
`references/motion-prompting.md`; how to write it for the model is in
`references/motion-models.md`.

## Contents

- By position
- Continuity notes
- Across the cut
- From the voiceover
- The timed prompt in a story
- Example
- Check the result in a story
- Before you send it, check

## By position

| Position | Motion that fits |
|---|---|
| Opening | Slow establishing moves: push in, drone rise, slow pan across the place. Let the viewer arrive. |
| Middle | Motion that follows the action: tracking, a character doing what the voiceover says. |
| Turn or climax | The strongest move in the story, still smooth: a quicker push in that eases to a stop, a head turning, light that shifts over a second or two. |
| Closing | Settle and release: pull out, a slow tilt up to the sky, a character turning away, motion slowing. |

## Continuity notes

Before writing, note from the previous and next shots (step 3) in one line each:

| Note | Example |
|---|---|
| Look of each person | Mia: yellow raincoat, ponytail, wet from the rain |
| Where they are and face | Mia at the café door, facing right |
| Where the action goes | previous shot: walking right; next shot: sitting at the table |
| Camera | previous shot: wide, slow pan right; next shot: close-up, static |
| Time and light | dusk, warm street lamps from the right |

Take each note from what you see, and the neighbour's `prompt` for its action
and composition. A neighbour that is a clip: watch it ("Watch a clip" in
`story-context.md`). Its last frame is where this clip picks up; this clip's
end is where the next shot starts.

## Across the cut

- **Start where the last shot left off:** the same direction of movement, and
  a camera move that continues or settles, not one that reverses.
- **End where the next shot begins:** finish the action in the position and
  facing the next shot starts from. On a model with `has_end_frame`, the next
  shot's picture as the end frame joins the two shots.
- **Camera distance:** after a wide shot, a push in toward a detail feels
  natural. Two pull-outs in a row feel like the story ends twice.
- **Pace:** match the energy of the shots around it; change it on purpose at a
  turn. The story's Scene Pace ("Pace" in `references/cinematography.md`)
  sets the speed of every move.

## From the voiceover

- Calm narration: slow, smooth moves. Excited or comic lines: livelier
  motion, still smooth. Tense lines: a slow push in, little else moving.
- Size the action to the scene's length: a long line over a tiny action looks
  slowed down.
- A character on screen who says the line keeps their mouth out of the
  prompt: lip sync is a separate step, or dialogue mode
  (`references/dialogue.md`) when several characters speak.

## The timed prompt in a story

Plan it as "The timed prompt" in `references/motion-prompting.md`, with the
story's facts:

- **Facts from the story:** the shot's own `prompt` (its `[SUBJECT]`,
  `[LOCATION]`, `[COMPOSITION]`), the picture, the continuity notes, the
  voiceover and its word timings (`get_scene_brolls` → `captions`).
- **`[FIRST FRAME]`** is the shot's picture and continues the previous
  shot's last frame; **`[LAST FRAME]`** is where the next shot starts.
- **`[CAST]`:** name each cast member by what they are, with their cast
  mention only where the model family takes @handles
  (`references/motion-models.md`).
- **Tie it to the words:** when the voiceover lands on a word ("company." at
  2.2s), put the matching look or gesture in that half second.
- **Reference model:** write `[SCENE]`, `[CAST]` and `[FIRST FRAME]` close to
  the shot's own `prompt`: layout, positions, outfits, props, the art style.

## Example

A kids story about a fox looking for his lost scarf. Scene 4 of 6 is the turn:
"And there, caught on the old oak, was his scarf!" It lasts 3 seconds. The
previous shot shows Finn walking right, wide; the next shows him jumping for
the scarf. Soft morning light; the story's pace is Normal.

Why: the turn gets a clear reveal; in 3 seconds the camera only pushes in a
little (`references/cinematography.md`); Finn keeps facing right, continuing
the previous shot; and he ends crouched, ready for the jump in the next
shot. The half-second plan and the prompt are the fox example in
`references/motion-prompting.md`, with Finn's name and cast in place of "the
fox".

## Check the result in a story

Check the clip as "Check the result" in `references/motion-prompting.md`,
plus:

| Check | A problem looks like |
|---|---|
| Across the cut | moving against the previous shot; the last frame far from where the next shot starts |
| Continuity | an outfit, prop or light unlike the continuity notes |

All fine: say so in one line ("smooth, ends crouched, ready for scene 5").

## Before you send it, check

The list in `references/motion-prompting.md`, plus:

- Does `[FIRST FRAME]` continue the previous shot, and `[LAST FRAME]` lead
  into the next one?
- Does every continuity note that applies appear in the prompt?
- Does the motion fit the scene's position and the voiceover's mood?
