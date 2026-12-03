# Prompting a picture for a story shot

A story shot is one frame in a cut, not a picture alone. Its prompt carries
four things a single image doesn't need: where the shot sits, what it must
match, how the camera sees the people, and where the light comes from.

## Contents

- The shape of a shot prompt
- Continuity notes
- Camera: shot size and angle
- Light
- People that look natural
- Cinematic composition
- Examples
- Check the result
- Before you send it, check

## The shape of a shot prompt

```
[who + what they do] + [setting] + [camera] + [light] + [continuity] + [mood]
```

- **`scene_edit_new_image`:** all six parts. The model sees no other shot,
  only the words and the cast portraits, so continuity lives in the prompt.
- **`scene_edit_image`:** the change, then what stays. Name the camera and the
  light in "what stays" ("keep the low angle and the warm window light from
  the left"), or name the new ones when they are the change.

Keep it to 3-5 sentences. "Cinematic" here means framing, light and pose, not
a photo style: leave the art style out, the story's own style is added. In an
animated or cartoon story, skip lens and film words (35mm, grain, bokeh).

## Continuity notes

Before writing, note from the neighbouring shots (step 3) in one line each:

| Note | Example |
|---|---|
| Look of each person | Mia: yellow raincoat, hair in a ponytail, wet from the rain |
| Props and set | the red umbrella; the café's green awning |
| Time and light | dusk, warm street lamps, light from the right |
| Facing and direction | Mia faces right, walking right |
| Camera distance | previous shot wide, next shot close-up |

Put every note that applies to this shot into the prompt. Change one only
when the story changes it here (a new day, a new place), and say so.

## Camera: shot size and angle

Pick one shot size and one angle, and name them in the prompt.

| The beat | Shot size | Angle |
|---|---|---|
| Opening, a new place | wide or extreme wide | eye level or high |
| Middle, action | medium or full body | eye level, over the shoulder |
| Emotion, a reveal | close-up | eye level, slightly low |
| Power, a hero, a threat | medium or full body | low angle |
| Small, lost, alone | wide | high angle, overhead |
| Closing | wide, a lasting image | eye level or high, pulling back |

- Vary it across the cut: after a wide shot, go closer; avoid two shots in a
  row with the same size and angle.
- Two people talking: over the shoulder, or a two-shot at eye level.
- Eye level is the camera at the subject's eyes. For a child or an animal,
  lower the camera to their height.

## Light

Name the light's source, direction and quality, and match the neighbours.

- **Source:** what makes it, seen or implied: the window, the sun, a street
  lamp, a fire, a phone screen.
- **Direction:** from the left, from behind (rim light), from above, from below.
- **Quality and colour:** soft or hard; warm, cool, golden hour, blue hour.
- **Mood:** high-key and bright for joy; low-key, deep shadows for tension.

"Soft warm light from the window on the left, the room behind in shadow" beats
"good lighting".

## People that look natural

- **Doing, not posing:** caught mid-action, the action the voiceover names.
  "Mia reaches for the letter", not "Mia stands and smiles".
- **Eyeline:** looking at something in the scene (another person, the object,
  out of a window), not into the camera, unless the story asks.
- **Body:** weight on one leg, shoulders turned slightly, relaxed hands that
  hold or touch something.
- **Face:** one clear expression that fits the line: a hesitant smile, worried
  eyes, quiet focus.
- **Groups:** people at different depths, turned toward each other.
- **Who they are:** name each person by what they are, every time ("Mia, the
  girl in the yellow raincoat"), with their cast mention when it is a reference.

## Cinematic composition

- Subject on a third, not dead centre; leave room in front of where they face.
- Depth: something in the foreground (a doorframe, leaves, a shoulder), the
  subject in the middle, the setting behind.
- Lines in the setting (a road, a hallway) lead to the subject.
- In realistic stories: shallow depth of field on close-ups.

## Examples

**`scene_edit_new_image`**, scene 3 of 6, the middle; the previous shot is
wide, Mia walking right at dusk:

"@Mia, the girl in the yellow raincoat with her hair in a ponytail, stops
under the café's green awning and reaches for the letter on the wet table,
looking down at it with a hesitant smile. Medium shot at eye level, Mia on the
right third, the empty street behind her. Warm street-lamp light from the
right, cool blue dusk sky, wet reflections on the pavement. Quiet and
hopeful."

**`scene_edit_image`:** "Make @CurrentFrame night under a full moon, soft blue
moonlight from the left; keep @Finn facing right, the oak tree, the low angle
and the framing the same."

## Check the result

When `get_result` is done, look at the new picture (its `url`, else
`view_media`) next to the previous and next shots and the cast portraits,
before you tell the user it's finished:

| Check | A problem looks like |
|---|---|
| The change | not what the prompt asked, or more changed than asked |
| The people | a face or outfit unlike the portrait, warped hands, a stiff pose |
| Continuity | props, light, time of day or facing unlike the continuity notes |
| Camera | the wrong shot size or angle; the same as the shot before |
| Style | not the story's art style |

All fine: say so in one line ("matches shots 1 and 3; Mia keeps her yellow
raincoat"). A problem: name it plainly ("her coat came out red") and offer
what would fix it (a change with `scene_edit_image`, a redo with a changed
prompt). A fix costs credits again: run it only on the user's yes.

## Before you send it, check

- Is every continuity note that applies in the prompt?
- Is one shot size and one angle named, and different from the shot before?
- Does the light have a source, a direction and a colour that match the neighbours?
- Is each person doing something, with an eyeline and an expression?
- Is the art style left out?
