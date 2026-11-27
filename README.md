# Atlabs skills

Skills that teach your AI assistant to use [Atlabs](https://atlabs.ai) well.
They work in Claude, ChatGPT, Codex, Cursor and any app that supports
[Agent Skills](https://agentskills.io).

## Skills

**MiniTools** make one file in your Atlabs library.

| Skill | What it does |
|---|---|
| [`minitool-create-video`](skills/minitool-create-video) | Turns a photo, an idea or reference images into a video clip |

**Story** skills change a story you built in Atlabs.

| Skill | What it does |
|---|---|
| [`story-animate-scene`](skills/story-animate-scene) | Brings a scene of your story to life, with motion that fits the story |

## Install

**1. Connect Atlabs** to your app: open [app.atlabs.ai/mcp](https://app.atlabs.ai/mcp),
or add this MCP server in your app's connectors and sign in.

```
https://mcp.atlabs.ai/mcp
```

**2. Add the skills.** All of them, or one by name:

```bash
npx skills add atlabsai/mcp-skills -g                   # all skills
npx skills add atlabsai/mcp-skills -g --skill <skill>   # one skill
```

- **Claude Code:** `/plugin marketplace add atlabsai/mcp-skills`, then `/plugin install atlabs@atlabs`
- **Claude (web and desktop):** download a zip from [Releases](https://github.com/atlabsai/mcp-skills/releases),
  then upload `atlabs.zip` in **Customize > Plugins**, or one `<skill>.zip` in **Customize > Skills**
- **ChatGPT:** upload a `<skill>.zip` from [Releases](https://github.com/atlabsai/mcp-skills/releases) in **Plugins > Skills**

Then just ask, for example *"animate scene 3 of my story"*.

## License

[MIT](LICENSE)
