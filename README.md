# Atlabs skills

Skills that teach AI assistants to make videos with [Atlabs](https://atlabs.ai).
They work in Claude, ChatGPT, Codex, Cursor, Gemini CLI and any other app that
supports [Agent Skills](https://agentskills.io) (a folder with a `SKILL.md`).

```
   your AI app
   ├── Atlabs connector (MCP)   ← the tools: make a video, read a story, ...
   └── Atlabs skills            ← the know-how: which tool, what to check,
                                   how to write a prompt that moves
```

A skill doesn't connect to Atlabs by itself. You need both parts: **Step 1**
connects your app to Atlabs, and **Step 2** installs the skills.

## Skills

| Skill | Use it for | Atlabs tool |
|---|---|---|
| [`generate-motion`](plugins/atlabs-video/skills/generate-motion) | A video clip on its own: animate a photo, a text idea, or reference images | `generate_video` |
| [`story-shot-motion`](plugins/atlabs-video/skills/story-shot-motion) | Make a shot in one of your Atlabs stories move, with motion that fits the story | `scene_edit_motion` |

Both live in the plugin [`atlabs-video`](plugins/atlabs-video). More skills
(story creation, lip sync, voice and music) are coming.

## Step 1: connect Atlabs to your app

You need an Atlabs account with credits. Every app uses the same server:

```
https://mcp.atlabs.ai/mcp
```

The easiest way is the connect page, **[app.atlabs.ai/mcp](https://app.atlabs.ai/mcp)**,
which has a one-click link for each app. Or do it by hand:

| App | How |
|---|---|
| Claude (web and desktop) | Customize > Connectors > Add custom connector. Name it `Atlabs`, paste the URL above, then Connect, sign in to Atlabs, and Allow. |
| ChatGPT | Open the Atlabs plugin from [chatgpt.com/plugins](https://chatgpt.com/plugins), add it, Connect, sign in to Atlabs, and Allow. Availability depends on your ChatGPT account and workspace. |
| Grok | Connectors > New Connector > Custom. Name it `Atlabs`, paste the URL above, Connect, sign in, Allow. Needs a plan with custom connectors. |
| Claude Code | `claude mcp add --transport http --scope user atlabs https://mcp.atlabs.ai/mcp`, then run `/mcp` in Claude Code to sign in. |
| Codex | `codex mcp add atlabs --url https://mcp.atlabs.ai/mcp`, then `codex mcp login atlabs` to sign in. |
| Any other MCP app | Add a remote (HTTP) MCP server with the URL above and sign in when asked. |

Check it worked: ask your assistant *"what can you do with Atlabs?"*. It should
list Atlabs tools such as `generate_video` and `get_story`.

## Step 2: install the skills

### Claude Code

```
/plugin marketplace add atlabsai/mcp-skills
/plugin install atlabs-video@atlabs
```

Run `/plugin marketplace update atlabs` later to get new versions.

### Claude (web and desktop)

1. Download `atlabs-video.zip` from this repo's
   [Releases](https://github.com/atlabsai/mcp-skills/releases) page.
2. In Claude, choose **Add > Upload plugin** and pick the zip.

### Codex, Cursor, Gemini CLI, GitHub Copilot, Windsurf and others

Use the [`skills`](https://github.com/vercel-labs/skills) installer (needs
Node.js 22.20 or later). It asks which skills and which agents to install to:

```bash
npx skills add atlabsai/mcp-skills -g
```

`-g` installs them for every project; leave it out to install into the current
project only. To choose for one agent directly, add `-a`, for example
`-a codex`, `-a cursor`, `-a gemini-cli`, `-a github-copilot` or
`-a windsurf`.

Or copy the skill folders by hand into your agent's skills folder:

| Agent | Skills folder (all projects) |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex, Cline, Zed, Warp | `~/.agents/skills/` |
| Cursor | `~/.cursor/skills/` |
| Gemini CLI | `~/.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` |
| Windsurf | `~/.codeium/windsurf/skills/` |

Copy the whole folder of each skill (`generate-motion/`,
`story-shot-motion/`), not just `SKILL.md`: the `references/` inside it are
part of the skill.

### ChatGPT

1. Download `generate-motion.zip` and `story-shot-motion.zip` from the
   [Releases](https://github.com/atlabsai/mcp-skills/releases) page.
2. In ChatGPT, open **Plugins > Skills**, create a skill and upload each zip.

Skills in ChatGPT depend on your plan and workspace. If you don't have them,
use the next option.

### Any other app

Open the skill's `SKILL.md` and paste it, with the files in its `references/`
folder, into your app's project or custom instructions.

## Step 3: use it

Just ask in your own words; you don't name the skill. For example:

- *"Bring this photo of my grandmother to life."*
- *"Make a 5 second vertical clip of my sneaker rotating, for Reels."*
- *"Animate scene 3 of my fox story."*
- *"The opening shot of my story feels static, make it move."*

What the assistant does:

```
generate-motion                        story-shot-motion
───────────────                        ─────────────────
gets your file in (or text only)       finds your story and the shot
looks at the picture                   reads the story: scene N of M, the scenes
writes a motion prompt                   before and after, the voiceover, the cast
says what it will make → you say yes   looks at the shot, its neighbours, the cast
makes the clip in your library         proposes the motion, the exact prompt and
                                         the settings → you say yes
                                       puts the clip into the shot
```

Every video uses your Atlabs credits. The assistant tells you what it will make
before it spends any, and how many credits it used afterwards.

## How the assistant sees your pictures

Good motion needs the assistant to look at the picture first. It tries, in
order:

1. Opening the file's link itself (works in apps that can download files, such
   as Claude Code, and Codex with network access).
2. The Atlabs `view_media` tool, which sends the pictures to it directly.
3. Asking you what the picture shows.

## Troubleshooting

| Problem | Fix |
|---|---|
| The assistant says it has no Atlabs tools | Step 1 isn't done, or the connector is switched off in this chat. Turn it on in the app's connector or tools menu. |
| It asks you to sign in again | Your Atlabs login expired. Reconnect the connector. |
| "Not enough credits" | Top up in Atlabs, or ask for a shorter clip, a lower resolution or no audio. |
| "This story's shots are animated by its own workflow" | That story picks its own motion. Animate the shot in the Atlabs story editor. |
| The skill doesn't seem to be used | Check it's installed (Claude Code: `/plugin`; other agents: `npx skills list`). Mentioning "Atlabs" in your request also helps. |

## For maintainers

```
.claude-plugin/marketplace.json                the marketplace (name: atlabs) and its skill paths
plugins/atlabs-video/.claude-plugin/plugin.json
plugins/atlabs-video/skills/<skill>/SKILL.md
plugins/atlabs-video/skills/<skill>/references/
```

- Each skill folder stands alone, so it can be uploaded on its own. That is why
  `references/prompting.md` is copied into both skills: edit one, copy it to
  the other.
- Base every tool name, field and rule on the Atlabs MCP's own code and tool
  descriptions. When they change, update the skills.
- Check before you push: `claude plugin validate .` and
  `claude plugin validate ./plugins/atlabs-video`.
- A new skill must also be added to `skills` in
  `.claude-plugin/marketplace.json`, or `npx skills` won't find it.

Make the release zips (attach them to a GitHub release):

```bash
cd plugins && zip -r ../atlabs-video.zip atlabs-video && cd ..
cd plugins/atlabs-video/skills && zip -r ../../../generate-motion.zip generate-motion \
  && zip -r ../../../story-shot-motion.zip story-shot-motion && cd ../../..
```

## License

[MIT](LICENSE)
