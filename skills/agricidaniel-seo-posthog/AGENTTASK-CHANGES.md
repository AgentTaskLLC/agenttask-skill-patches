# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-seo
- Source: https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-posthog
- Licence: MIT (full text in LICENSE-UPSTREAM, copied from `LICENSE`)
- Date: 2026-12-31

The author does not endorse AgentTask or this copy. Nobody at AgentTask has run this skill or its scripts.

## What changed

- A one-line notice that AgentTask modified the file was added below the front matter of `SKILL.md`.
- Files the skill needs from elsewhere in the author's repository were added under `shared/`, in the same layout.
- File paths in the text were rewritten to those places. `${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo` is now `shared/scripts/claude-seo`, `${CLAUDE_PLUGIN_ROOT}/skills/<name>/` and `../<name>/` are now `shared/skills/<name>/` (or this skill's own folder), and `schema/` and `extensions/<name>/docs/` are under `shared/`. Paths that start with `references/` inside a file of `shared/skills/<name>/` belong to that folder.
- Sentences that told the user to run the author's install scripts, which are not in this copy, were replaced with the manual step or a note.

### Files added (2)

Copied from the same repository and commit unless the line says otherwise. A file listed under "Lines changed" was edited after copying.

| File in this copy | Original path |
|---|---|
| `shared/agents/seo-posthog.md` | `agents/seo-posthog.md` |
| `shared/extensions/posthog/docs/POSTHOG-SETUP.md` | `extensions/posthog/docs/POSTHOG-SETUP.md` |

### Lines changed

Line numbers are those of the original file.

`SKILL.md`

- line 8:

  ````text
  - compatibility: "Requires the PostHog MCP server (https://mcp.posthog.com/mcp) connected to Claude Code. No local credentials are stored by this extension. The skill and agent ship with the claude-seo plugin; extensions/posthog/install.sh registers the MCP server and, on a manual install, also copies both."
  + compatibility: "Requires the PostHog MCP server (https://mcp.posthog.com/mcp) connected to Claude Code. No local credentials are stored by this extension. Register the MCP server with: claude mcp add --transport http posthog https://mcp.posthog.com/mcp"
  ````

- after line 9: the notice line was added
- lines 19-21:

  ````text
  - - The skill and the `seo-posthog` agent ship with the claude-seo plugin. Run
  -   `extensions/posthog/install.sh` (or `install.ps1`) to register the MCP
  -   server; on a manual install it also copies the skill and agent.
  + - Register the MCP server once:
  +   `claude mcp add --transport http posthog https://mcp.posthog.com/mcp`.
  ````

- line 58: file paths only
- line 81: file paths only

`shared/agents/seo-posthog.md`

- line 42: file paths only

`shared/extensions/posthog/docs/POSTHOG-SETUP.md`

- lines 16-26:

  ````text
  - ```bash
  - ./extensions/posthog/install.sh
  - ```
  - 
  - On Windows, run `.\extensions\posthog\install.ps1` in PowerShell.
  - 
  - The `seo-posthog` skill and agent ship with the claude-seo plugin, so on a
  - plugin install the installer copies nothing; run it from the plugin or repository
  - folder. On a manual install (`~/.claude/skills/seo`) it copies the skill to
  - `~/.claude/skills/seo-posthog/` and the agent to `~/.claude/agents/seo-posthog.md`.
  - In both cases it then offers to register the MCP server with `claude mcp add`.
  + The author's install script is not in this copy and is not needed: connect the MCP
  + server as step 2 shows.
  ````

- line 30:

  ````text
  - Manual equivalent:
  + Run:
  ````

- line 42:

  ````text
  - above, and what the installer runs) it appears as `mcp__posthog__exec`;
  + above) it appears as `mcp__posthog__exec`;
  ````

- lines 68-73:

  ````text
  - ```bash
  - ./extensions/posthog/uninstall.sh
  - ```
  - 
  - On a manual install this removes the copied skill and agent. On a plugin install
  - both stay, because the plugin provides them. The MCP server registration is not
  + Remove this skill's folder. The MCP server registration is not
  ````


`LICENSE-UPSTREAM` and this file were added. Every other file is an unchanged copy.

## What was removed

Nothing was removed.

## Needs

- The PostHog MCP server, connected with your own account. It can also change data, so connect it with read-only access.
