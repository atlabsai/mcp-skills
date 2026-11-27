# Writing a story's cast

## Contents

- How Atlabs uses each field
- Characters
- Locations
- Products
- Building the details with the user
- Example: from a story to its cast
- Before you save, check

Atlabs draws each element's portrait from the fields you send, in the story's
own art style, and then reuses that portrait whenever a scene tags the element
by its mention. So the fields decide how the element looks in every scene.
Write them for a picture, not for a biography.

## How Atlabs uses each field

| Kind | Field | Used for |
|---|---|---|
| Character | `visual_appearance` | the portrait, and copied into every scene they are tagged in |
| Character | `clothing` | the portrait's outfit |
| Character | `age`, `gender`, `ethnicity` | the portrait |
| Character | `motivations` | who they are; not drawn |
| Character | `voice_code` | the voice they speak with (from `list_voices`) |
| Character | `height_cm` | only in stories that size characters |
| Location | `description` | the portrait, and the zones (areas) scenes are placed in |
| Product | `visual_appearance` | the portrait, and how it looks in every scene |
| All | `name` | the `@mention` (spaces removed: "Mateo Ruiz" becomes `@MateoRuiz`) |

## Characters

**visual_appearance: only what they always look like.** Face, hair, build,
skin, eyes, marks, and colours that never change. It is copied into every
scene, so never put in something the story changes or takes away: a bag they
lose, a wound they get, a hat they take off. Those go in the scene's prompt.

- Good: "Slim, tall woman with short silver hair, sharp grey eyes, a small
  scar through her left eyebrow."
- Bad: "Holding the stolen map, soaked from the rain, looking worried." (an
  object, a state and an emotion, all of which change)

**clothing:** the outfit they wear in most of the story, with colours: "a long
navy wool coat over a white shirt, black boots". Scenes use it too, so leave
out anything they lose or take off; if they change outfits between parts of
the story, use the main one and mention the others in scene prompts.

**age, gender, ethnicity:** say them plainly when the story implies them; they
shape the face. Ask when the story doesn't say and it matters.

**motivations:** one or two lines on who they are and what they want: "A
retired detective who can't let go of her last unsolved case." It shapes how
other steps write them, not how they are drawn.

**voice:** call `list_voices` and suggest one that fits the character's age,
gender and personality, from each voice's language, gender and description.
The user can pick another in the list.

## Locations

**description: what the place looks like, with light and atmosphere.** The
portrait and the scenes placed there come from it.

- Say the kind of place, its main features, the time of day, the light and the
  mood: "A narrow cobblestone alley in an old European town at night, wet
  stones reflecting yellow street lamps, laundry hanging between balconies,
  quiet and mysterious."
- Describe the place as it usually is. A change that happens in one scene (a
  fire, a party) goes in that scene's prompt.
- Changing a description later redraws the location and drops the areas
  (zones) Atlabs made from the old one until they are made again: get it right
  the first time.

## Products

**visual_appearance: shape, material, colour, label, size.** Whatever must
stay the same in every scene: "A square glass perfume bottle, amber liquid, a
heavy gold cap, a small black label reading 'NOIR' in gold letters."

- Put label text in quotes, short.
- A product is anything that recurs and must look the same: a logo item, a
  magic sword, a phone, a car.

## Building the details with the user

1. **Take what the story already says.** Names, ages, places and objects in the
   script, the screenplay or the user's idea are facts: use them as written.
2. **Offer options for what's missing,** in the proposal, never as a separate
   round of questions: 2 or 3 concrete options per element, best first, that
   fit the story's genre and style. For example, for a hero with no described
   look: "1) short curly black hair, warm brown eyes, freckles (best: playful
   kids story), 2) long braided red hair, green eyes, 3) shaved head, bright
   smile."
3. **Never invent a person the user named as real** (themselves, a client, a
   celebrity): ask for a photo (on a workflow's Cast screen) or a description.
4. **Keep the cast consistent:** different faces and outfits for different
   characters, so they are easy to tell apart, and the same era and setting.

## Example: from a story to its cast

Story idea: "A kids story about Finn, a little fox who loses his red scarf in
the forest and asks his friend Ollie the owl for help. They find it on the old
oak by the river."

| Element | Kind | Fields |
|---|---|---|
| Finn | character | `visual_appearance`: "A small young fox with bright orange fur, a white chest and a white-tipped bushy tail, big amber eyes." No `clothing`: the scarf is lost in the story, so it is a product, tagged only in the scenes where he has it. `age`: 6. `motivations`: "A curious, brave little fox who loves his grandmother's scarf." Voice: a young, bright voice. |
| Ollie | character | `visual_appearance`: "A plump brown owl with round golden eyes, soft cream chest feathers and tufted ears." `motivations`: "A wise, patient friend who helps others." Voice: a calm, older voice. |
| The Old Oak | location | `description`: "A huge ancient oak beside a slow forest river, roots twisting into the water, soft morning light through the leaves, peaceful and magical." |
| Red Scarf | product | `visual_appearance`: "A bright red hand-knitted wool scarf with white stripes at both ends and small tassels." |

## Before you save, check

- Does every `visual_appearance` describe only what never changes?
- Does every location description have the place, the light and the mood?
- Is every name new in this story and at most 64 characters?
- Did the user get options for what the story didn't say, and are their picks in?
- Did every character get a suggested voice?
