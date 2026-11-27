# Atlabs skills

Skills for the [Atlabs MCP](https://mcp.atlabs.ai/mcp). They teach your AI
assistant how to get great results from Atlabs: which tool to use, what to
check before spending credits, and how to write prompts that work. So your
videos and stories come out right the first time.

They work in Claude, ChatGPT, Codex, Cursor and any app that supports
[Agent Skills](https://agentskills.io).

## Install

**1. Connect the Atlabs MCP** to your app. Open
[app.atlabs.ai/mcp](https://app.atlabs.ai/mcp), or add this server in your
app's connectors and sign in:

```
https://mcp.atlabs.ai/mcp
```

**2. Add the skills:**

```bash
npx skills add atlabsai/mcp-skills -g
```

- **Claude Code:** `/plugin marketplace add atlabsai/mcp-skills`, then `/plugin install atlabs@atlabs`
- **Claude (web and desktop):** download `atlabs.zip` from [Releases](https://github.com/atlabsai/mcp-skills/releases) and upload it in **Customize > Plugins**
- **ChatGPT:** download the zips from [Releases](https://github.com/atlabsai/mcp-skills/releases) and upload them in **Plugins > Skills**

Then just ask Atlabs for what you want, for example *"animate scene 3 of my story"*.

## License

[MIT](LICENSE)
