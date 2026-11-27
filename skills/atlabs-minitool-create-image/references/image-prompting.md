# Writing image prompts

## Contents

- Enhancing the user's idea
- A new picture or a change
- References
- Framing, light and style vocabulary
- Text in the image
- Before you send it, check

Image models do best with a clear subject, a setting, a framing, a light and a
mood, in a few sentences. They do worst with a list of keywords or with a
long paragraph that tries to say everything.

## Enhancing the user's idea

Users give a rough idea ("a picture of my product", "make it look better").
Turn it into a full prompt with them, never by sending their words as they are.

**1. Check the parts.** A good image prompt has:

| Part | Question it answers | Taken from |
|---|---|---|
| Subject | Who or what, and what are they doing? | the user, the references |
| Setting | Where? | the user, or options you offer |
| Framing | How close, from which angle? | options you offer |
| Light | What time, what light? | options you offer |
| Style and mood | Photo, illustration, 3D? How should it feel? | the user, the story, or options you offer |

**2. Offer options for the parts the user didn't give.** Two or three each,
concrete, best first. Not "what lighting do you want?" but "1) soft window
light, 2) golden hour outdoors, 3) dark studio with one spotlight". Offer
options for the setting, framing, light and mood; take the subject from the
user and their references.

**3. Write the prompt from the choices.** Subject first, then setting, framing,
light, style and mood. A pick ("2") or an edit ("brighter") changes only that
part of the prompt.

**Example.** The user uploads a photo of a perfume bottle and says "make an ad
image of this".

- From the reference: a square glass bottle with a gold cap and amber liquid.
- Options offered:
  - Setting: 1) on wet black stone with water drops (best), 2) on a marble
    counter with flowers, 3) floating among orange blossoms.
  - Framing: 1) close-up, slightly low angle (best), 2) centred, straight on.
  - Light: 1) dark studio with one warm spotlight (best), 2) soft morning light.
- The user answers "2 for setting".
- Prompt: "The square glass perfume bottle with a gold cap and amber liquid
  from the reference, standing on a white marble counter beside a few fresh
  white flowers. Close-up from a slightly low angle. Dark studio with one warm
  spotlight from the side, glowing through the liquid. Luxurious, elegant
  product photography."

## A new picture or a change

- **A new picture** describes the whole image: subject, setting, framing,
  light, style. The model has nothing else to go on.
- **A change to an existing picture** describes only the change, and says
  what stays: "Make it night with a full moon; keep the people, the house and
  the framing the same." A full description of the picture invites the model
  to redraw what the user liked.

## References

- Say what each reference is for: the face, the product, the place, the style
  or the light. "The woman from the first reference holds the bottle from the
  second" is clearer than listing the files.
- A reference keeps a face, product or style the same across pictures; without
  one, the model invents a new one every time.
- If you can't see a reference the user gave, ask what it shows and what to
  take from it. Don't guess.
- Story edit tools point at references by chip (`@CurrentFrame`, `@Image1`) or
  cast mention (`@Mia`); follow the tool's own description for which to use.

## Framing, light and style vocabulary

- **Framing:** extreme close-up, close-up, medium shot, full body, wide shot,
  overhead (flat lay), low angle, eye level, over the shoulder.
- **Light:** soft window light, golden hour, blue hour, overcast, harsh noon
  sun, studio softbox, single spotlight, neon, candlelight.
- **Style:** photograph, cinematic still, illustration, watercolour, 3D render,
  anime, flat vector. In a story, leave the style out: the story's own style
  is used.
- **Mood:** calm, joyful, dramatic, mysterious, cosy, luxurious, playful.

## Text in the image

Put the exact words in quotes and say where they go: a sign that reads
"OPEN", a headline "Summer Sale" at the top. Keep it short; long text often
comes out wrong. Pick a model whose description mentions text when it matters.

## Before you send it, check

- Is the subject clear, with what it is doing?
- Did the user get options for what they didn't say, and are their picks in?
- For a change: does the prompt describe only the change and what stays?
- Is every reference given a role?
- Is any text in quotes, short, with a place?
