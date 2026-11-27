# Reading the story for motion

A shot is one beat of a story. Its motion should do what that beat needs: open,
carry, turn or close. This guide shows how each part of the story context
changes the motion you choose.

## Where the scene sits

| Position | What the beat does | Motion that fits |
|---|---|---|
| Opening (scene 1, sometimes 2) | Sets the place, the mood, the main character | Slow establishing moves: push in, drone rise, slow pan across the location. Let the viewer arrive. |
| Middle | Carries the action, explains, builds | Motion that follows the action: tracking, a character doing the thing the voiceover says. Keep continuity with the neighbours. |
| Turn or climax (a reveal, a punchline, a problem) | Changes something | The strongest move in the story: a fast push in, a whip of the head, a sudden change of light. Contrast with the calmer shots around it. |
| Closing (last scene) | Resolves, leaves a feeling | Settle and release: pull out, a slow tilt up to the sky, a character turning away, motion slowing down. |

With only a few scenes, the first and last still matter most: open slowly,
close gently.

## The scenes before and after

The viewer sees the cut, not the shot alone. Look at the end of the previous
shot and the start of the next one.

- **Direction:** if the previous shot moves left to right, keep that
  direction. Reversing it feels like a jump unless the story turns there.
- **Pace:** match energy across a cut, then change it on purpose at a turn.
  A frantic shot between two calm ones looks like a mistake.
- **Camera distance:** after a wide shot, a push in toward a detail feels
  natural. Two pull-outs in a row feel like the story is ending twice.
- **Seamless cuts:** if the model takes an end frame, ending on the next
  shot's picture joins the two shots.
- **Same character, same look:** if the same person or product is in the
  neighbouring shots, describe them the same way so the model keeps them
  consistent.

## The voiceover

The scene's `text` is what the viewer hears while this shot plays.

- **Show what is said.** "She finally opened the letter" wants her hands and
  the letter moving, not a camera drifting over the room.
- **Match the mood.** Calm narration: slow, smooth moves. Excited or comic
  lines: quicker, bouncier motion. Tense lines: slow push in, little else
  moving.
- **Match the length.** The clip should last about as long as the scene. A
  long line over a short action makes the clip look slowed down; size the
  action to the time.
- **Speech on screen.** If a character on screen is the one speaking, keep
  their mouth movement small in the motion prompt. Lip sync is a separate step
  that matches the lips to the voiceover.
- **Language.** The voiceover may not be in English. Read it for meaning and
  mood all the same; write the motion prompt in plain, simple words.

## The cast: characters, products, locations

- **Characters:** the motion should fit who they are. A child moves with more
  energy than an old man; a villain moves slowly and deliberately. Name them by
  what they are in the prompt ("Toby, the red panda boy in the blue hoodie").
- **Products:** the product is the hero. Keep it sharp and in frame; turn it,
  light it, push in on its details. Don't distort its shape or label.
- **Locations:** the place can move too: wind, water, crowds, light changing.
  An empty location shot comes alive with small, natural movement.

## The story's style

Read `inputs` for the user's original idea and the story's visual style.

- **Animated or cartoon styles:** bolder, more expressive motion works.
- **Realistic or cinematic styles:** subtle, physical motion; real camera
  moves.
- **Kids stories:** gentle, playful, nothing scary or too fast.
- **Ads:** clear and confident, the product or message in focus at the end.
- **Explainers:** calm and clear; motion that points at what is being
  explained.
- **Horror or suspense:** slow creeping moves, held stillness, small sudden
  movements.
- **Music videos:** move on the beat; bigger, rhythmic motion.

## Putting it together: an example

Story: a 6-scene kids story about a fox looking for his lost scarf.
Scene 4 of 6, the turn: "And there, caught on the old oak, was his scarf!"
Previous shot: the fox walking right through the forest.
Next shot: the fox jumping to grab the scarf.
The shot: the fox looking up at a tree, a red scarf on a branch.

Motion: the fox stops, his ears perk up and his tail wags as he spots the
scarf; the camera tilts up from the fox to the scarf fluttering in the wind.
Why: it's the turn of the story, so it gets a clear reveal; the tilt up points
at what the voiceover names; the fox keeps facing right, matching the walk
before it; and it sets up the jump in the next shot.

Prompt: "Finn, the small orange fox with a white-tipped tail, stops and looks
up, ears perking up and tail wagging with excitement. The camera tilts up
slowly from Finn to a red scarf fluttering in the wind on an oak branch.
Soft morning light through the leaves, gentle and playful."
