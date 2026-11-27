# atlabs-video

Skills that teach your AI assistant to make video with Atlabs. They work in
Claude and in any app that supports Agent Skills.

You need the Atlabs connector (MCP) added to your app and an Atlabs account
with credits. The skill doesn't connect anything by itself: it tells the
assistant how to use the Atlabs tools well.

## Install (Claude Code)

```
/plugin install atlabs-video --marketplace atlabsai/mcp-skills
```

## Skills

| Skill | What it does |
|---|---|
| `generate-motion` | Makes a standalone clip: animates a photo, turns a text idea into a clip, or builds a video from reference images. It looks at your files, writes a motion prompt that actually moves, and shows you the result. |
| `story-shot-motion` | Makes a shot in your Atlabs story move. It reads the story first (where the scene sits, the scenes before and after, the voiceover, the cast), looks at the pictures, then proposes the motion, the prompt and the settings for you to approve. |

## Example requests

- "Bring this photo of my grandmother to life."
- "Make a 5 second vertical clip of my sneaker rotating, for Reels."
- "Animate scene 3 of my fox story."

## Seeing your pictures

The skills ask the assistant to open each file's link to look at it before
writing a prompt. Apps that can download files (Claude Code, Codex with
network access) can do this. If your app can't, the assistant uses the Atlabs
`view_media` tool, which sends the pictures to it directly. If even that
doesn't reach it, it asks you what the picture shows.
