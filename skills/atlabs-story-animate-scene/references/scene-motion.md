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
- **Speed fits the length:** 2-3 seconds holds one small action and a static
  camera or slight push; 5 seconds one gesture and one camera move; 10
  seconds an action that develops, such as a walk that ends in a turn (the
  table in `references/cinematography.md`).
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

Name one move, its direction, its speed and the shot size, and keep the
angle the shot starts from. Read `references/cinematography.md`:

- **"How far a move goes in the clip's length":** the move must fit the
  seconds. A 3-second clip holds a static camera or a slight push in, never
  a wide-to-close-up move: squeezed in, it comes out as a jump.
- **"The story's pace":** a story set to Slow gets very slow moves and small
  actions.
- **"Choosing by the story beat"** and **"Across the cut"** for which move.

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

For a story shot, write the prompt frame by frame: a keyframe for every
half second of the clip, saying what the viewer sees at that instant, from
which angle, in which light. Take the facts from the story, not from memory:
the shot's own `prompt` (its `[SUBJECT]`, `[LOCATION]`, `[COMPOSITION]`), the
picture, the continuity notes, the voiceover and its word timings.

This is the plan of the clip. The prompt you send is written in the shape of
the model's family (`references/motion-models.md`: MiniMax H3, Seedance 2 or
Generic), with these half-second times kept in it in that family's notation.

```
[SHOT] shot size, camera height and angle, lens feel; where the camera stands
[SCENE] the place, time and set: what is in the foreground, middle, background
[CAST] each person: who they are (cast mention when a reference), where in
       frame (left third, centre), pose, what they hold, which way they face
[FIRST FRAME 0.0s] exactly what the opening frame shows: framing, each
       person's pose and place, the light. It is the shot's picture, and
       continues the previous shot's last frame
[0.0-0.5s] VIEW: what the frame shows at 0.5s: shot size, who and what is in
           frame, where | ANGLE: camera height and angle, and how far the
           move has got | LIGHT: on the subjects at that instant: direction,
           colour, shadow | ACTION: body, hands, weight | FACE: eyes,
           eyeline, expression | WORLD: what else moves (rain, smoke, cloth)
[0.5-1.0s] VIEW | ANGLE | LIGHT | ACTION | FACE | WORLD, each carrying on
...        one keyframe per half second, to the clip's length
[LAST FRAME Ns] exactly what the closing frame shows: framing, each person's
       pose and place, the light. It is where the next shot starts
[LIGHT] the light over the whole clip: source, direction, colour; steady, or
       how and when it changes
[MOTION] one continuous shot, smooth and steady, natural movement; the mood
```

- **One keyframe per half second:** 6 for 3 seconds, 10 for 5 seconds, 20
  for 10 seconds. The last keyframe ends at the duration you pass.
- **Keyframes are steps of one action, not new actions.** Each says how far
  the action and the camera have got ("the push in is a quarter of the way",
  "his hand is halfway to the cup"), so the motion spreads evenly over the
  clip instead of bunching into one jump. Two keyframes in a row differ only
  a little.
- **Every keyframe names VIEW, ANGLE and LIGHT,** even when they barely
  change ("ANGLE: still low, the push a little closer"; "LIGHT: steady red
  from the left"), plus ACTION, FACE (skip it when no face is on screen) and
  WORLD.
- **Fit the model:** how much each half second says, and the prompt's
  total length, follow the model's limit ("Clip lengths and prompt limits"
  in `references/motion-models.md`: one short clause each under 1,200
  characters, the full keyframe under 3,500-4,500). Plain phrases, nothing
  repeated. Its rules for every family apply too: open with the medium, no
  mouths or speech (unless in dialogue mode), no lens terms.
- **Tie it to the words:** when the voiceover lands on a word ("company." at
  2.2s), put the matching look or gesture in that half second.
- **Which model it is changes the prompt:**
  - **Start-frame model** (`start_frame` required or optional): the clip
    starts from the shot's picture. `[SCENE]` and `[CAST]` are short: only
    who is where, to anchor the movement. Spend the words on the keyframes.
  - **Reference model** (`start_frame` none): the clip is built from the
    references and the words, not from the picture. Write `[SCENE]`,
    `[CAST]` and `[FIRST FRAME]` in full, close to the shot's own `prompt`:
    layout, positions, outfits, props, the art style. Without it the clip
    won't look like the shot.
- Name people by what they are, every time, with the cast mention when their
  portrait is a reference.

## Example

A kids story about a fox looking for his lost scarf. Scene 4 of 6 is the turn:
"And there, caught on the old oak, was his scarf!" It lasts 3 seconds. The
previous shot shows Finn walking right, wide; the next shows him jumping for
the scarf. Soft morning light; the story's pace is Normal.

Why: the turn gets a clear reveal; in 3 seconds the camera only pushes in a
little (`references/cinematography.md`); Finn keeps facing right, continuing
the previous shot; and he ends crouched, ready for the jump in the next shot.

Prompt (3s, a start-frame model):

```
[SHOT] Medium shot, camera low at Finn's eye level, beside the forest path.
[SCENE] A sunny forest path; ferns in the foreground, an old oak on the right,
a red scarf caught on its low branch in the upper right.
[CAST] @Finn, the small orange fox with a white-tipped tail, lower left third,
facing right.
[FIRST FRAME 0.0s] Finn mid-step, lower left, facing right; the scarf small in
the upper right; soft light from the left.
[0.0-0.5s] VIEW: Finn lower left, scarf upper right. ANGLE: low, eye level,
the push just starting. LIGHT: soft morning light from the left on his fur.
ACTION: his last slow step. FACE: looking ahead. WORLD: ferns sway.
[0.5-1.0s] VIEW: the same, a touch closer. ANGLE: low, the push a sixth of the
way. LIGHT: steady. ACTION: he stops, weight onto his front paws. FACE: eyes
lift toward the branch. WORLD: leaves sway.
[1.0-1.5s] VIEW: Finn and the scarf, slightly larger. ANGLE: low, a third of
the way. LIGHT: steady, the scarf glowing red in a sunbeam. ACTION: head
rises. FACE: ears perk up. WORLD: the scarf flutters.
[1.5-2.0s] VIEW: Finn's head and the scarf on one diagonal. ANGLE: low, half
way. LIGHT: steady. ACTION: he holds still, looking up. FACE: eyes wide.
WORLD: the scarf flutters.
[2.0-2.5s] VIEW: about 10% closer than the start. ANGLE: low, the push
slowing. LIGHT: steady. ACTION: his tail starts to wag. FACE: excited.
WORLD: leaves sway.
[2.5-3.0s] VIEW: Finn lower left, the scarf upper right. ANGLE: low, the push
eases to a stop. LIGHT: steady. ACTION: he crouches low, ready to jump.
FACE: eyes fixed on the scarf.
[LAST FRAME 3.0s] Finn crouched lower left, facing right; the scarf upper
right; about 10% closer than the first frame.
[LIGHT] Soft morning light through the leaves from the left, steady.
[MOTION] One continuous shot, smooth and natural; gentle and playful.
```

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

- Does `[FIRST FRAME]` continue the previous shot, and `[LAST FRAME]` lead
  into the next one?
- A keyframe for every half second, adding up to the duration?
- One main action and one camera move, spread evenly: does each keyframe say
  how far they have got, with no jump between two keyframes?
- Does every keyframe say VIEW, ANGLE and LIGHT, plus ACTION, FACE and WORLD?
- Does everything start from rest and settle at the end?
- Do the people move naturally: weight, eyeline, relaxed hands, one expression?
- Is the light named and kept, or changed gradually for a reason?
- For a reference model: are `[SCENE]`, `[CAST]` and `[FIRST FRAME]` full
  enough to rebuild the shot? Every instruction positive?
