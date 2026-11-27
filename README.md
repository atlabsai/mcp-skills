# Atlabs skills

Skills that teach AI assistants to make videos with [Atlabs](https://atlabs.ai).
They follow the open [Agent Skills](https://agentskills.io) format, so they work
in Claude, ChatGPT, Codex, Cursor, Gemini CLI, GitHub Copilot and any other app
that supports skills.

```
   your AI app
   ├── Atlabs connector (MCP)   ← the tools: make a video, read a story, ...
   └── Atlabs skills            ← the know-how: which tool, what to check,
                                   how to write a prompt that moves
```

A skill doesn't connect to Atlabs by itself. Do **Step 1** (connect Atlabs)
and **Step 2** (install the skills). You can install every skill, or only the
ones you want.

## Skills

| Skill | What it does | Atlabs tool |
|---|---|---|
| [`generate-motion`](plugins/atlabs-video/skills/generate-motion) | Makes a video clip on its own: animates a photo, a text idea, or reference images | `generate_video` |
| [`story-shot-motion`](plugins/atlabs-video/skills/story-shot-motion) | Makes a shot in one of your Atlabs stories move, with motion that fits the story | `scene_edit_motion` |

More skills are coming. Each new one is a new row here and installs the same
way.

## Step 1: connect Atlabs to your app

You need an Atlabs account with credits. Every app uses the same server:

```
https://mcp.atlabs.ai/mcp
```

The quickest way is the connect page, **[app.atlabs.ai/mcp](https://app.atlabs.ai/mcp)**,
which has a ready-made link for each app. Or add it by hand:

| App | How |
|---|---|
| Claude (web and desktop) | **Customize > Connectors > Add custom connector**. Name it `Atlabs`, paste the URL above, then Connect, sign in to Atlabs and Allow. |
| ChatGPT | Open the Atlabs plugin from [chatgpt.com/plugins](https://chatgpt.com/plugins), add it, then Connect, sign in to Atlabs and Allow. Availability depends on your ChatGPT account and workspace. |
| Grok | **Connectors > New Connector > Custom**. Name it `Atlabs`, paste the URL above, then Connect, sign in and Allow. Needs a plan with custom connectors. |
| Claude Code | `claude mcp add --transport http --scope user atlabs https://mcp.atlabs.ai/mcp`, then run `/mcp` in Claude Code to sign in. |
| Codex | `codex mcp add atlabs --url https://mcp.atlabs.ai/mcp`, then `codex mcp login atlabs` to sign in. |
| Any other app with MCP | Add a remote (HTTP) MCP server with the URL above, and sign in when asked. |

To check it worked, ask your assistant *"what can you do with Atlabs?"*. It
should list Atlabs tools such as `generate_video` and `get_story`.

## Step 2: install the skills

Pick your app. Each one shows how to install **all skills** or **one skill**.
For one skill, use its name from the table above (for example
`story-shot-motion`).

### Codex, Cursor, Gemini CLI, GitHub Copilot, Windsurf and other coding agents

Use the [`skills`](https://github.com/vercel-labs/skills) installer (needs
Node.js 22.20 or later):

```bash
# all skills
npx skills add atlabsai/mcp-skills -g

# one skill
npx skills add atlabsai/mcp-skills -g --skill story-shot-motion
```

It asks which agents to install to. To pick one directly, add `-a` with its
name: `codex`, `cursor`, `gemini-cli`, `github-copilot`, `windsurf`,
`claude-code`. Leave out `-g` to install into the current project only.

Or copy the skill folder yourself, the whole folder and not only `SKILL.md`:

| Agent | Copy into (all projects) |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex, Cline, Zed, Warp | `~/.agents/skills/` |
| Cursor | `~/.cursor/skills/` |
| Gemini CLI | `~/.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` |
| Windsurf | `~/.codeium/windsurf/skills/` |

### Claude Code

```
# all skills
/plugin marketplace add atlabsai/mcp-skills
/plugin install atlabs-video@atlabs
```

For one skill, use the `npx skills` command above with `-a claude-code`.
Get new versions with `/plugin marketplace update atlabs`.

### Claude (web and desktop)

Download the files from this repo's
[Releases](https://github.com/atlabsai/mcp-skills/releases) page.

- **All skills:** download `atlabs-video.zip`, then in **Customize > Plugins**
  choose **Add > Upload plugin**.
- **One skill:** download that skill's zip (for example
  `story-shot-motion.zip`), then go to **Customize > Skills**, click **+**,
  choose **Create skill > Upload a skill**, and pick the zip.

Custom skills need **Code execution and file creation** turned on in
**Settings > Capabilities**. On Team and Enterprise plans, an owner can turn
off uploading skills.

### ChatGPT

Download the skill zips from the
[Releases](https://github.com/atlabsai/mcp-skills/releases) page. In ChatGPT,
open **Plugins > Skills**, create a skill and upload a zip: upload every zip
for **all skills**, or just one for **one skill**. Skills in ChatGPT depend on
your plan and workspace.

### Any other app

Open the skill's folder, then paste its `SKILL.md` and the files in its
`references/` folder into your app's project or custom instructions. Do this
for each skill you want.

## Step 3: use it

Ask in your own words. You don't need to name the skill:

- *"Bring this photo of my grandmother to life."*
- *"Make a 5 second vertical clip of my sneaker rotating, for Reels."*
- *"Animate scene 3 of my fox story."*
- *"The opening shot of my story feels static, make it move."*

Every video uses your Atlabs credits. The assistant says what it will make
before it spends any, and how many credits it used afterwards.

To look at your pictures before writing a prompt, the assistant first opens the
file's link itself (apps that can download files, such as Claude Code, or Codex
with network access). If it can't, it uses the Atlabs `view_media` tool, and if
that doesn't reach it either, it asks you what the picture shows.

## Troubleshooting

| Problem | Fix |
|---|---|
| The assistant says it has no Atlabs tools | Step 1 isn't done, or the connector is off in this chat. Turn it on in the app's connector or tools menu. |
| It asks you to sign in again | Your Atlabs login expired. Reconnect the connector. |
| "Not enough credits" | Top up in Atlabs, or ask for a shorter clip, a lower resolution or no audio. |
| "This story's shots are animated by its own workflow" | That story picks its own motion. Animate the shot in the Atlabs story editor. |
| The skill doesn't seem to be used | Check it's installed (Claude Code: `/plugin`; coding agents: `npx skills list`). Mentioning "Atlabs" in your request also helps. |

## For maintainers

Skills live in `plugins/atlabs-video/skills/<skill>/`. To add a skill:

1. Add its folder with a `SKILL.md` and any `references/`. Each skill folder
   must stand alone, so copy shared files such as `prompting.md` into it.
2. Add its path to `skills` in `.claude-plugin/marketplace.json`, or
   `npx skills` won't find it.
3. Add a row to the **Skills** table above.
4. Run `claude plugin validate .` and `claude plugin validate ./plugins/atlabs-video`.
5. Attach the new zips to a release:

```bash
cd plugins && zip -r ../atlabs-video.zip atlabs-video && cd ..
cd plugins/atlabs-video/skills && for s in */; do zip -r "../../../${s%/}.zip" "$s"; done && cd ../../..
```

## License

[MIT](LICENSE)
