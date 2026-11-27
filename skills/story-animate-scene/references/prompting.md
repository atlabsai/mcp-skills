# Writing motion prompts

## Contents

- The shape of a good prompt
- Rules that matter most
- Camera vocabulary
- Common requests
- References and audio
- Before you send it, check

Video models turn the prompt into movement over a few seconds. They do best
with a clear subject, one action, a named camera move and a mood. They do
worst with a paragraph that describes a photograph.

## The shape of a good prompt

```
[subject] + [what it does] + [camera] + [setting / light] + [pace / mood]
```

| Part | Weak | Strong |
|---|---|---|
| Subject | a woman | a woman in a red raincoat |
| Action | standing in the rain | turns toward the camera and smiles as rain starts to fall |
| Camera | (none) | slow push in, eye level |
| Setting / light | a city | neon-lit street at night, reflections on wet asphalt |
| Pace / mood | (none) | calm, cinematic, shallow depth of field |

Together: *"A woman in a red raincoat turns toward the camera and smiles as
rain starts to fall. Slow push in at eye level. Neon-lit street at night,
reflections on wet asphalt. Calm and cinematic, shallow depth of field."*

Keep it to 1-4 sentences. A long prompt doesn't add control: the model drops
whatever it can't fit into the clip.

## Rules that matter most

**Describe motion, not stillness.** "A cup of coffee on a table" gives a
photograph that barely moves. "Steam curls up from a cup of coffee as a hand
slides it across the table" gives a video.

**One main action per clip.** Five seconds holds one clear action, maybe a
small second one. "He opens the door, walks in, sits down and picks up the
phone" comes out rushed. Split it into clips, or pick the moment that matters.

**Match the action to the duration.** A 5 second clip: one gesture or one
camera move. A 10 second clip: an action that develops, such as a walk that
ends in a turn. Don't stretch a tiny action over a long clip; it turns
slow-motion and floaty.

**With a start frame, describe only what changes.** The model already sees the
image. Re-describing it ("a blonde woman in a blue dress in a garden")
wastes the prompt and can make the model drift from the picture. Write what
moves: "she laughs and tucks her hair behind her ear; a breeze moves the
flowers; slow orbit right."

**With an end frame, describe the journey.** Start and end are fixed, so the
prompt is how you get from one to the other: "the camera glides forward
through the doorway into the bright kitchen."

**Say it positively.** Models often ignore "no" and "don't", and sometimes do
the very thing you named. "Static camera" works better than "the camera
doesn't move".

## Camera vocabulary

Pick one move per clip and name it plainly:

- **static / locked-off**: the camera doesn't move; good for product shots
  and dialogue.
- **push in / pull out**: moves toward or away from the subject (builds focus,
  or reveals the scene).
- **pan left / right, tilt up / down**: the camera turns in place.
- **orbit / arc around**: circles the subject; good for products and heroes.
- **tracking / follow shot**: moves alongside a moving subject.
- **handheld**: slight natural shake; feels documentary and real.
- **crane / drone rise**: lifts up and away for a big reveal.
- **slow motion**: for splashes, hair, fabric, sport.

Add framing when it matters: close-up, medium shot, wide shot, low angle,
overhead.

## Common requests

| The user says | Write something like |
|---|---|
| "bring this photo to life" (a portrait) | "She blinks, breathes, and a small smile forms; a light breeze moves her hair. Static camera, soft natural light." |
| "animate my product" | "The sneaker rotates slowly on a white pedestal as light sweeps across its surface. Slow orbit, clean studio light, premium ad feel." |
| "make the landscape move" | "Clouds drift across the sky and grass sways in the wind; golden hour light shifts across the hills. Slow pan right." |
| "cinematic shot for my ad" | Name the action, one camera move, the light and the mood. Ask what the ad sells if you don't know. |
| "make it dance" / copy a move from a video | That's `motion_control` with a driving video, not a prompt. |

## References and audio

**Reference files (people, products, places).** Say what each reference is
for, so the model knows what to take from it: "the woman from the first image
holds the bottle from the second image." In `scene_edit_motion`, point at each
reference by its chip in order (@Image1, @Image2, @Video1) or by a cast
member's mention (@KodaFox), and mention every reference. A motion prompt
never mentions the start frame itself.

**Audio.** If the model makes sound and audio is on, describe the sounds you
want: "rain on the window, distant thunder." For spoken lines, put the exact
words in quotes and say who speaks. In a story scene that already has a
voiceover, the clip plays silent under it, so turn audio off there.

## Before you send it, check

- Does the prompt say what **moves**?
- Is there **one** main action, sized to the duration?
- Is there one named **camera** move (or "static")?
- With a start frame: have you avoided re-describing the image?
- Is every instruction positive (no "don't", "no")?
