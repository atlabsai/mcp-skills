# Atlabs MCP skills

Skills that teach AI assistants (Claude, ChatGPT and other apps that support
Agent Skills) to make videos with [Atlabs](https://atlabs.ai) through the
Atlabs MCP connector.

A skill is a set of instructions the assistant loads when your request needs
it. These skills don't connect to Atlabs themselves: you add the Atlabs
connector to your app first, and the skill teaches the assistant to use its
tools well (the right tool, the right model, a good prompt).

## Step 1: connect Atlabs

Add the Atlabs MCP server as a custom connector in your app's connector
settings, then sign in with your Atlabs account.

## Step 2: install the skills

**Claude Code**

```
/plugin marketplace add atlabsai/mcp-skills
/plugin install atlabs-video@atlabs
```

**Claude (web and desktop)**

Download the plugin zip from this repo's Releases page, then upload it with
**Add > Upload plugin**.

**ChatGPT**

Download the skill folder zip from the Releases page, then go to
**Plugins > Skills > Create > Upload from your computer**.

**Other agents (Cursor, Codex, ...)**

```
npx skills add atlabsai/mcp-skills
```

## What's inside

| Plugin | Skills |
|---|---|
| [`atlabs-video`](plugins/atlabs-video) | `generate-motion`: a standalone clip (image to video, text to video, reference to video) · `story-shot-motion`: animate a shot in an Atlabs story, with motion that fits the story |

More skills (story creation, lip sync, voice and music) are coming.

## Layout

```
.claude-plugin/marketplace.json        the marketplace (name: atlabs)
plugins/<plugin>/.claude-plugin/plugin.json
plugins/<plugin>/skills/<skill>/SKILL.md
plugins/<plugin>/skills/<skill>/references/
```

## License

MIT
