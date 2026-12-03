---
name: atlabs-story-write-music-storyline
description: Turns an idea or rough storyline into a lyric-anchored storyline for an Atlabs music video. Use when the user says write my music video storyline, fix my storyline, or plan a song video.
license: MIT
compatibility: "Writing the storyline needs no connector. Starting the video needs the Atlabs MCP connector (https://mcp.atlabs.ai/mcp) and an Atlabs account with credits."
metadata:
  author: Atlabs
  version: 0.2.1
  mcp-server: atlabs
---

# Write a storyline for an Atlabs music video

The storyline gives the most control over a music video. This skill takes
whatever the user has, such as a one-line idea, a messy paste or a scene list
numbered their own way, and returns a storyline that Atlabs follows closely.
The story stays entirely the user's. It works for any music video: a kids
song, a religious song or any other song.

The storyline goes into the Music Video workflow: `start_workflow` with
`workflow: "music_video"` and the answer `{"step": "music", ..., "storyline"}`.
Tool names are the Atlabs MCP's own. Your app may show them with the server's
name in front (for example `Atlabs:start_workflow`).

Before writing, read [references/storyline-guide.md](references/storyline-guide.md).
It explains how Atlabs reads a storyline, the shape to return and the fixes to
make.

## Important

- The Atlabs server sends its own rules with every tool. Where this skill and
  the server disagree, follow the server.
- Keep every element the user wrote, with its original strength. Don't invent
  plot turns, names or an ending they didn't give. Fill gaps only with
  connecting action, and say what you filled.
- Anchor each part of the storyline to an exact quoted lyric. You can't anchor
  without the lyrics, so ask for them if they are missing.
- Don't paraphrase, correct or translate lyric quotes or cast names.
- Don't add camera directions the user didn't ask for. Never leave an orbit,
  crane or aerial shot on a line where someone sings to camera.
- Writing the storyline is free. Starting the video is a separate step. The
  Lip Sync or No Lip Sync mode is always the user's choice, as
  `start_workflow` says. Never pick it from the storyline.
- Don't promise exact results. Generation varies between runs, so suggest
  testing one scene before using an approach everywhere.

## Instructions

1. **Collect inputs.** Get the user's storyline or idea and the lyrics. If the
   lyrics are missing, ask for them. Also get the video type (kids song,
   religious song or other) and, if the project already has a cast, the cast
   names.
2. **Pull out what they wrote.** List the characters, places, objects and
   events in order, plus the ending, word bindings, camera requests and rules
   for the whole video. Everything you pull out must survive into the result.
   If they wrote "Scene N" sections, match each one to the lyric line it was
   meant for, and ask if that is unclear. Then rewrite its anchor as the
   quoted lyric.
3. **Ask only for what is missing and would change the result.** Ask at most
   3 or 4 questions at once, for example:
   - How does it end?
   - On which lines does someone sing to camera, and who? On which lines does
     the story move on without singing?
   - What do the other characters do while the lead sings?
   - Is there a line where something must happen on a specific word?
   - Are there camera moments that matter (an orbit, an aerial shot, a
     close-up), and on which line?
   If the user says to go ahead, make sensible choices and say which ones you
   made.
4. **Write the storyline** in the shape from the guide: story summary,
   characters, rules for the whole video, then the lyric-by-lyric progression.
   Make the guide's fixes and explain each one in one line.
5. **Check before returning.** Confirm that:
   - every element the user wrote is still there, with its original strength;
   - every paragraph starts with a lyric that is really in the song;
   - names match the cast;
   - no camera request sits on a sung line it would break;
   - the ending lands on the last lines.
   Then give the storyline, followed by a short list of what you changed or
   decided and why.
6. **Hand it to Atlabs, only if the user wants the video now.** Follow
   `start_workflow`'s own steps for the song, the mode and the part of the
   song. Put the storyline in `storyline` and set `category` to `kids` or
   `religious` for such a song. Names in the storyline must match the cast
   screen when it comes, so check them there.

## Examples

**Example 1: a kids song from a one-line idea**

User says: "Kids song video: a bunny looking for her lost carrot. Here are
the lyrics: ..."

Actions:
1. Read the lyrics and ask how it ends and whether the bunny sings to camera
   on the chorus.
2. The user says: "she finds it in the garden; yes, she sings every chorus".
3. Write the summary, the characters ("Bella, a small white bunny with a pink
   bow"; "the carrot, a big orange carrot with three green leaves"), then one
   paragraph per lyric, starting with each quoted line. On the chorus, Bella
   faces the camera.

Result: a storyline anchored to the lyrics, followed by a short list of the
choices made.

**Example 2: fixing a numbered storyline**

User says: "Fix my storyline. Scene 1: ... Scene 7: drone orbit around Maya
as she sings the bridge"

Actions: match each scene to its lyric line, and ask where it is unclear.
Rewrite each anchor as the quoted lyric. Move the orbit to the instrumental
after the bridge, or soften it to a push-in, and explain the fix in one line.

Result: the user's story, unchanged in content, with lyric anchors and one
camera fix.

## Troubleshooting

**Error:** a character's actions show up on someone else in the video.
**Cause:** the name in the storyline doesn't match a cast entry.
**Solution:** use the exact names from the cast screen.

**Error:** a scene lands on the wrong part of the song.
**Cause:** it was anchored by a scene number or by position, not by a lyric.
**Solution:** start that paragraph with the exact quoted lyric.

**Error:** an object looks different from scene to scene.
**Cause:** it was described in different words in different places.
**Solution:** describe it once, then reuse exactly those words.

**Error:** a singer turns away mid-line.
**Cause:** an orbit, a ring dance or a pan around them on a sung line.
**Solution:** move the move to a line with no singing, or soften it to a
push-in or a short arc.
