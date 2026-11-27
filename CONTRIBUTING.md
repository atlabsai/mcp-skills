# Adding or changing a skill

Every skill is one folder in `skills/`. The plugin (`atlabs`) and the
`npx skills` installer find skills by that folder, so there is no list of
skills to update anywhere else.

The rules below come from Anthropic's
[skill best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
and [The Complete Guide to Building Skills for Claude](https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf).
`scripts/check.py` enforces the ones a script can check.

```
skills/<skill>/
├── SKILL.md          frontmatter + the instructions (under 500 lines)
├── references/       longer guides the skill reads only when it needs them
└── evals/            test cases (left out of the release zips)
```

## Add a skill

1. **Name it** `<area>-<verb>-<object>`, in kebab-case, where the area is the
   Atlabs MCP area it works in: `minitool-create-video`,
   `story-animate-scene`, later `minitool-create-image`, `story-create`. The
   folder name and `name` are the same. Never use "claude" or "anthropic".
2. **Write `SKILL.md`** with this frontmatter:
   ```yaml
   ---
   name: story-animate-scene
   description: Animates a scene in ... Use when the user says ...
   license: MIT
   compatibility: "Needs the Atlabs MCP connector (https://mcp.atlabs.ai/mcp) and an Atlabs account with credits."
   metadata:
     author: Atlabs
     version: 0.1.0
     mcp-server: atlabs
   ---
   ```
   - `description`: third person, what it does plus when to use it, with the
     words a user would say. At most 200 characters (Claude's upload limit).
     No `<` or `>`; quote it if it contains `: `.
   - Body, in this order: what the skill does, `## Important` (the rules that
     must not be missed), `## Instructions` (numbered steps), `## Examples`
     (User says / Actions / Result), `## Troubleshooting` (Error / Cause /
     Solution).
3. **Put long guides in `references/`**, linked from `SKILL.md` and one level
   deep (a reference never points to another). Start any reference over 100
   lines with a `## Contents` list.
4. **Share a guide between skills by copying it.** Each skill must stand alone,
   because it can be uploaded on its own. `check.py` fails if two copies with
   the same name differ, so edit one and copy it over the others. The shared
   guides today:
   - `story-context.md`: how to read a story before changing a shot. Every
     `story-*` skill (motion, picture, lip sync, voice) copies it.
   - `prompting.md`: how to write a motion prompt. Every skill that makes
     motion copies it.
5. **Add at least 3 test cases** in `evals/<case>/`, in the skill-creator
   format: `prompt.md`, `case.yaml` and one file per check in `graders/`.
   Cover a normal request, a reworded one, and one the skill must not act on
   alone (an unclear or off-topic request).
6. **Add one row** to the Skills table in `README.md`.
7. **Check it:**
   ```bash
   python3 scripts/check.py     # the rules above
   claude plugin validate .     # the plugin and marketplace (needs Claude Code)
   ```
8. **Open a pull request.** The `check` workflow runs the same checks.

## Writing a skill

- Take every tool name, field and rule from the Atlabs MCP's own code and tool
  descriptions. The MCP's rules win where a skill disagrees.
- Don't write model names, durations, prices or timings into a skill: read
  them from the MCP (`list_models`, `get_result`'s answer) so the skill doesn't
  go stale.
- Say only what Claude doesn't already know, and use one word for one thing
  throughout (for example "scene" and "shot" mean different things).

## Run the test cases

These are real runs against the Atlabs MCP and can spend credits. From a skill
folder, with Claude Code and the Atlabs connector added as `atlabs`:

```bash
claude plugin eval . --allow-tools Write,Edit,Bash
```

## Release

Bump `version` in `.claude-plugin/plugin.json` (and in each changed skill's
`metadata`), then publish a GitHub release, for example tag `v0.2.0`. The
`release` workflow builds `atlabs.zip` and one zip per skill and attaches them.
To build them locally: `python3 scripts/build_zips.py` (into `dist/`).
