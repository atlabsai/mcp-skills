# Atlabs skills

Skills that teach your AI assistant to work with [Atlabs](https://atlabs.ai):
which Atlabs tool fits your request, what to check first, and how to get a good
result. They follow the open [Agent Skills](https://agentskills.io) format, so
they work in Claude, ChatGPT, Codex, Cursor, Gemini CLI, GitHub Copilot and any
other app that supports skills.

```
   your AI app
   ├── Atlabs connector (MCP)   ← the tools: make a video, edit a story, ...
   └── Atlabs skills            ← the know-how to use those tools well
```

A skill doesn't connect to Atlabs by itself: connect Atlabs first (Step 1),
then install the skills (Step 2).

## Skills

| Skill | What it does |
|---|---|
| [`minitool-create-video`](skills/minitool-create-video) | Turns a photo, an idea or reference images into a video clip in your Atlabs library |
| [`story-animate-scene`](skills/story-animate-scene) | Brings a scene of your Atlabs story to life, with motion that fits the scenes around it and the voiceover |

Install all of them, or only the ones you want.

## Step 1: connect Atlabs

You need an Atlabs account with credits. Open **[app.atlabs.ai/mcp](https://app.atlabs.ai/mcp)**
for a one-click link for your app, or add this MCP server in your app's
connector settings and sign in to Atlabs:

```
https://mcp.atlabs.ai/mcp
```

From a terminal:

```bash
claude mcp add --transport http --scope user atlabs https://mcp.atlabs.ai/mcp   # Claude Code, then /mcp to sign in
codex mcp add atlabs --url https://mcp.atlabs.ai/mcp && codex mcp login atlabs  # Codex
```

## Step 2: install the skills

In the commands below, `<skill>` is a name from the table above.

### Coding agents (Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, Windsurf, ...)

```bash
npx skills add atlabsai/mcp-skills -g                   # all skills
npx skills add atlabsai/mcp-skills -g --skill <skill>   # one skill
```

It asks which agents to install to (add `-a <agent>` to choose one, and leave
out `-g` to install into the current project only). Needs Node.js 22.20 or
later.

In Claude Code you can also install every skill as one plugin:

```
/plugin marketplace add atlabsai/mcp-skills
/plugin install atlabs@atlabs
```

### Claude (web and desktop)

Download from the [Releases](https://github.com/atlabsai/mcp-skills/releases)
page:

- **All skills:** `atlabs.zip`, then **Customize > Plugins > Add > Upload plugin**.
- **One skill:** `<skill>.zip`, then **Customize > Skills > + > Create skill > Upload a skill**.

### ChatGPT and other apps

Download `<skill>.zip` from the
[Releases](https://github.com/atlabsai/mcp-skills/releases) page and upload it
where your app takes skills (in ChatGPT: **Plugins > Skills**). Do this for each
skill you want. In an app without skills, paste the skill's `SKILL.md` and its
`references/` files into your project or custom instructions.

## Use it

Ask in your own words; the assistant picks the skill. Every generation uses
your Atlabs credits, and the assistant tells you what it will make before it
spends any.

## Contributing

To add or change a skill, see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
