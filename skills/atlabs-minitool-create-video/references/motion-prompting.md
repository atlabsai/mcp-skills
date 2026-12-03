# Writing a motion prompt: frame by frame

How to turn a picture and an idea into smooth, natural motion, and into a
prompt planned half second by half second. Shared by the story motion skill
and the video MiniTool skill: each keeps an identical copy. In a story,
`references/scene-motion.md` adds what the story around the shot asks for.

## Contents

- Smooth motion
- People that move naturally
- Camera
- Light
- From the picture
- The timed prompt
- Example
- Check the result
- Before you send it, check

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
- **Small life:** breathing shown in the chest and shoulders, a blink, hair
  or clothes moving after the body (follow-through).
- **Hands:** relaxed, and they touch or hold something; a gesture starts from
  rest and returns to it.
- **Eyeline:** looking at something in the frame, not into the camera unless
  asked.
- **Expression:** one, and it changes slowly, shown through the eyes, brows,
  head and posture.
- **Speaking:** nobody speaks unless the clip is in dialogue mode
  (`references/dialogue.md`).

## Camera

Name one move, its direction, its speed and the shot size, and keep the
angle the picture starts from. Read `references/cinematography.md`:

- **"How far a move goes in the clip's length":** the move must fit the
  seconds. A 3-second clip holds a static camera or a slight push in, never
  a wide-to-close-up move: squeezed in, it comes out as a jump.
- **"Pace":** a slow pace or a calm mood gets very slow moves and small
  actions.
- **"Choosing by the beat"** for which move fits the moment.

## Light

The light at the start is the light of the picture: name it in a few words
and say it stays ("warm window light from the left stays steady"). Change it
only when asked or when the action does (a door opens, the sun sets), and
let it change gradually over the clip.

## From the picture

Move what is there: a face can blink, breathe and look up; a product can
turn; a landscape can drift. A head-and-shoulders crop can't walk. An empty
place comes alive with small natural movement: wind, water, light changing.
With no picture (text to video), the prompt describes the whole first frame.

## The timed prompt

Plan the clip frame by frame: a keyframe for every half second, saying what
the viewer sees at that instant, from which angle, in which light. Take the
facts from what you have seen (the picture, the references) and what the
user asked, never from memory.

This is the plan of the clip. The prompt you send is written in the shape of
the model's family (`references/motion-models.md`: MiniMax H3, Seedance 2 or
Generic), with these half-second times kept in it in that family's notation.

```
[SHOT] shot size, camera height and angle; where the camera stands
[SCENE] the place, time and set: what is in the foreground, middle, background
[CAST] each person or product: what they are, where in frame (left third,
       centre), pose, what they hold, which way they face
[FIRST FRAME 0.0s] exactly what the opening frame shows: framing, each
       person's pose and place, the light (the start picture, when there is one)
[0.0-0.5s] VIEW: what the frame shows at 0.5s: shot size, who and what is in
           frame, where | ANGLE: camera height and angle, and how far the
           move has got | LIGHT: on the subjects at that instant: direction,
           colour, shadow | ACTION: body, hands, weight | FACE: eyes,
           eyeline, expression | WORLD: what else moves (rain, smoke, cloth)
[0.5-1.0s] VIEW | ANGLE | LIGHT | ACTION | FACE | WORLD, each carrying on
...        one keyframe per half second, to the clip's length
[LAST FRAME Ns] exactly what the closing frame shows: framing, each person's
       pose and place, the light (the end picture, when there is one)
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
  total length, follow the model's length ("Prompt length" in
  `references/motion-models.md`: one short clause each at the Generic
  length, the full keyframe at the H3 and Seedance lengths). Plain phrases, nothing
  repeated. Its rules for every family apply too: open with the medium, no
  mouths or speech (unless in dialogue mode), no lens terms.
- **Tie it to the sound:** when a word, a beat or a sound lands at a time
  ("company." at 2.2s), put the matching look or gesture in that half second.
- **Which model it is changes the prompt:**
  - **Start-frame model** (`start_frame` required or optional): the clip
    starts from the picture. `[SCENE]` and `[CAST]` are short: only who is
    where, to anchor the movement. Spend the words on the keyframes.
  - **Reference model** (`start_frame` none) or text only: the clip is
    built from the references and the words. Write `[SCENE]`, `[CAST]` and
    `[FIRST FRAME]` in full: layout, positions, outfits, props, the art
    style. Without it the clip won't look like the picture.

## Example

A fox finds his lost red scarf caught on an oak branch: a start picture of
the fox on a forest path, 3 seconds, a gentle, playful mood, soft morning
light. Why this motion: in 3 seconds the camera only pushes in a little
(`references/cinematography.md`); the fox keeps facing right and ends
crouched, ready to jump.

Plan (3s, a start-frame model):

```
[SHOT] Medium shot, camera low at the fox's eye level, beside the path.
[SCENE] A sunny forest path; ferns in the foreground, an old oak on the right,
a red scarf caught on its low branch in the upper right.
[CAST] The small orange fox with a white-tipped tail, lower left third,
facing right.
[FIRST FRAME 0.0s] The fox mid-step, lower left, facing right; the scarf small
in the upper right; soft light from the left.
[0.0-0.5s] VIEW: fox lower left, scarf upper right. ANGLE: low, eye level,
the push just starting. LIGHT: soft morning light from the left on his fur.
ACTION: his last slow step. FACE: looking ahead. WORLD: ferns sway.
[0.5-1.0s] VIEW: the same, a touch closer. ANGLE: low, the push a sixth of the
way. LIGHT: steady. ACTION: he stops, weight onto his front paws. FACE: eyes
lift toward the branch. WORLD: leaves sway.
[1.0-1.5s] VIEW: fox and scarf, slightly larger. ANGLE: low, a third of the
way. LIGHT: steady, the scarf glowing red in a sunbeam. ACTION: head rises.
FACE: ears perk up. WORLD: the scarf flutters.
[1.5-2.0s] VIEW: his head and the scarf on one diagonal. ANGLE: low, half
way. LIGHT: steady. ACTION: he holds still, looking up. FACE: eyes wide.
WORLD: the scarf flutters.
[2.0-2.5s] VIEW: about 10% closer than the start. ANGLE: low, the push
slowing. LIGHT: steady. ACTION: his tail starts to wag. FACE: eager.
WORLD: leaves sway.
[2.5-3.0s] VIEW: fox lower left, scarf upper right. ANGLE: low, the push
eases to a stop. LIGHT: steady. ACTION: he crouches low, ready to jump.
FACE: eyes fixed on the scarf.
[LAST FRAME 3.0s] The fox crouched lower left, facing right; the scarf upper
right; about 10% closer than the first frame.
[LIGHT] Soft morning light through the leaves from the left, steady.
[MOTION] One continuous shot, smooth and natural; gentle and playful.
```

Written for a Generic-family model (one paragraph, about 1,200 characters at most):

"Stylized 3D animation with clear anticipation and soft follow-through,
keeping the exact look, palette and light of the first frame. From 0 to 0.5
seconds, the small orange fox takes his last slow step as a low camera
begins a very slow push in. From 0.5 to 1 second, he stops, weight on his
front paws, eyes lifting to the branch. From 1 to 1.5 seconds, his head
rises and his ears perk up; the red scarf flutters in a sunbeam. From 1.5 to
2 seconds, he holds still, eyes wide. From 2 to 2.5 seconds, his tail starts
to wag as the push slows. From 2.5 to 3 seconds, he crouches low, eyes on
the scarf, and the camera eases to a stop. Ferns sway, leaves rustle softly
and birds call in the distance. No dialogue, no voiceover, no music, no
on-screen text."

## Check the result

When `get_result` is done, watch the new clip before you tell the user it's
finished. If you can run code with network access, download it and pull
frames with ffmpeg:

```
ffprobe -v error -show_entries format=duration -of csv=p=0 clip.mp4   # length, e.g. 5.0
ffmpeg -v error -i clip.mp4 -vf "fps=6/5.0,scale=480:-1,tile=3x2" -frames:v 1 sheet.jpg
ffmpeg -v error -sseof -0.1 -i clip.mp4 -frames:v 1 last.jpg
# held, frozen frames (1s or longer); a freeze at the very end is a frozen tail
ffmpeg -hide_banner -i clip.mp4 -vf "freezedetect=n=0.01:d=1" -map 0:v -f null - 2>&1 | grep -o "freeze_[a-z]*: [0-9.]*"
# sudden jumps: times where the picture changes at once, a jerk or a cut
ffmpeg -hide_banner -i clip.mp4 -vf "select='gt(scene,0.15)',showinfo" -map 0:v -f null - 2>&1 | grep -o "pts_time:[0-9.]*"
```

Put the clip's length in place of 5.0. A time from the last two is a hint:
look at the frames around it before calling it a problem. If you can't run
code, look at the result's first frame (`view_media`) and ask the user how
it moves. Then check against the plan:

| Check | A problem looks like |
|---|---|
| Smooth | a jump, a cut, a frozen stretch, a sudden speed change |
| The people | a face or outfit unlike the picture or reference, warped hands, stiff or floating movement |
| The action | not what the prompt asked, or not finished by the end |
| Camera | a bigger or different move than planned |
| Light | a jump in brightness or colour nobody asked for |

All fine: say so in one line ("smooth, ends crouched under the scarf"). A
problem: name it plainly ("the scarf turns blue at 3s") and offer what would
fix it (a redo with a changed prompt, another duration). A redo costs
credits again: run it only on the user's yes.

## Before you send it, check

- A keyframe for every half second, adding up to the duration?
- One main action and one camera move, spread evenly: does each keyframe say
  how far they have got, with no jump between two keyframes?
- Does every keyframe say VIEW, ANGLE and LIGHT, plus ACTION, FACE and WORLD?
- Does everything start from rest and settle at the end?
- Do the people move naturally: weight, eyeline, relaxed hands, one expression?
- Is the light named and kept, or changed gradually for a reason?
- Is the prompt in the model family's shape, under its limit?
- For a reference model or text only: are `[SCENE]`, `[CAST]` and
  `[FIRST FRAME]` full enough to rebuild the picture? Every instruction
  positive?
