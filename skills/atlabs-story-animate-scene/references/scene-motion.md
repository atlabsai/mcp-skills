# Choosing motion for a story shot

Once the story is read (scene position, neighbours, voiceover, cast, style),
this guide turns it into motion and into a timed prompt.

## Contents

- By position
- Continuity notes
- Across the cut
- Smooth motion
- People that move naturally
- Camera
- Light
- From the voiceover
- From the picture
- The timed prompt
- Example
- Check the result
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
  turn.

## Smooth motion

Video models jerk when the prompt asks for too much, too fast, or several
things at once.

- **One continuous shot:** one main action, one camera move, no cuts.
- **Ease in and out:** the action starts from rest and settles at the end;
  the camera starts gently, moves at a steady speed and eases to a stop.
- **Speed fits the length:** 5 seconds holds one gesture and one camera move;
  10 seconds holds an action that develops, such as a walk that ends in a turn.
- **Say it positively:** "smooth, steady, continuous motion", not "no jerks".

## People that move naturally

- **Weight and balance:** a step shifts the weight; a turn starts with the
  eyes, then the head, then the shoulders.
- **Small life:** breathing, a blink, hair or clothes moving after the body
  (follow-through).
- **Hands:** relaxed, and they touch or hold something; a gesture starts from
  rest and returns to it.
- **Eyeline:** looking at something in the scene, not into the camera unless
  the story asks.
- **Expression:** one, and it changes slowly: a smile that grows, a frown that
  softens.
- **Speaking:** if a character on screen says the line, keep their mouth
  movement small; lip sync is a separate step.

## Camera

Name one move, its speed and the shot size, and keep the angle the shot
starts from.

| The beat | Camera |
|---|---|
| A new place | slow push in, drone rise, slow pan |
| Following action | tracking alongside, at the subject's eye level |
| Emotion, a reveal | slow push in to a close-up; a tilt to what is revealed |
| Dialogue, a product | static, or a very slow push in |
| Closing | slow pull out, tilt up to the sky |

For a child or an animal, the camera is at their height.

## Light

The light at the start is the light of the picture: name it in a few words
and say it stays ("warm window light from the left stays steady"). Change it
only when the story does (a door opens, the sun sets), and let it change
gradually over the clip.

## From the voiceover

- Calm narration: slow, smooth moves. Excited or comic lines: livelier
  motion, still smooth. Tense lines: a slow push in, little else moving.
- Size the action to the scene's length: a long line over a tiny action looks
  slowed down.

## From the picture

Move what is there: a face can blink, breathe and smile; a product can turn; a
landscape can drift. A head-and-shoulders crop can't walk. An empty location
comes alive with small natural movement: wind, water, light changing.

## The timed prompt

For a story shot, write the prompt as a short opening line and one line per
beat of the clip, with the seconds. Each beat says what the people do, where
they are, and what the camera does. A last line keeps the light and the mood.

```
[shot size, angle, who is in it, where they are, what light]
0-2s: [the action starts from rest] [camera starts]
2-4s: [the main action] [camera continues, steady]
4-5s: [the action settles in the next shot's starting position] [camera eases to a stop]
[light stays ...; smooth, continuous, natural motion; mood]
```

- Beats are parts of one action, not new actions: 2 beats for a short clip,
  3 for 5 seconds, 3 or 4 for 10 seconds. The last beat ends at the duration
  you pass.
- Describe positions and directions, not appearance: the start frame already
  shows how everyone looks ("from the doorway to the table", "turns to face
  right"). Name people by what they are, every time.
- Keep it under about 100 words.

## Example

A kids story about a fox looking for his lost scarf. Scene 4 of 6 is the turn:
"And there, caught on the old oak, was his scarf!" The previous shot shows Finn
walking right, wide, the camera panning with him; the next shows him jumping
for the scarf. Soft morning light.

Why: the turn gets a clear reveal; the tilt points at what the voiceover names;
Finn keeps facing right, continuing the previous shot's movement; and he ends
crouched, ready for the jump in the next shot.

Prompt (5s): "Medium shot at Finn's eye level: Finn, the small orange fox with
a white-tipped tail, walking right through the forest in soft morning light.
0-2s: Finn slows to a stop and looks up, ears perking up; the camera, still
drifting right, eases to a stop. 2-4s: the camera tilts up slowly to a red
scarf fluttering on an oak branch above him. 4-5s: Finn's tail wags and he
crouches, ready to jump; the camera settles. Soft morning light through the
leaves stays steady; smooth, continuous, natural motion; gentle and playful."

## Check the result

When `get_result` is done, watch the new clip ("Watch a clip" in
`story-context.md`) before you tell the user it's finished. If you can run
code, two ffmpeg checks point at where to look:

```
# held, frozen frames (1s or longer); a freeze at the very end is a frozen tail
ffmpeg -hide_banner -i clip.mp4 -vf "freezedetect=n=0.01:d=1" -map 0:v -f null - 2>&1 | grep -o "freeze_[a-z]*: [0-9.]*"
# sudden jumps: times where the picture changes at once, a jerk or a cut
ffmpeg -hide_banner -i clip.mp4 -vf "select='gt(scene,0.15)',showinfo" -map 0:v -f null - 2>&1 | grep -o "pts_time:[0-9.]*"
```

A time from either is a hint: look at the frames around it before calling it
a problem. Then check, against the prompt and the continuity notes:

| Check | A problem looks like |
|---|---|
| Smooth | a jump, a cut, a frozen stretch, a sudden speed change |
| The people | a face or outfit unlike the portrait, warped hands, stiff or floating movement |
| The action | not what the prompt asked, or not finished by the end |
| Across the cut | moving against the previous shot; the last frame far from where the next shot starts |
| Light | a jump in brightness or colour the story doesn't ask for |

All fine: say so in one line ("smooth, ends crouched, ready for scene 5").
A problem: name it plainly ("Finn's scarf turns blue at 3s") and offer what
would fix it (a redo with a changed prompt, another duration). A redo costs
credits again: run it only on the user's yes.

## Before you send it, check

- Does the first beat continue the previous shot, and the last beat lead into
  the next one?
- One main action and one camera move, with timed beats that add up to the
  duration?
- Does everything start from rest and settle at the end?
- Do the people move naturally: weight, eyeline, relaxed hands, one expression?
- Is the light named and kept, or changed gradually for a reason?
- Positions and directions, not appearance? Every instruction positive?
