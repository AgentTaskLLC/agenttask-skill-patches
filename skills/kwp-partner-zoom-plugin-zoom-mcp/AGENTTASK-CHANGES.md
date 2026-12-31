# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/partner-built/zoom-plugin/skills/zoom-mcp
- Licence: MIT (full text in LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- `SKILL.md`: edited. The line at the top says the copy was modified.
- `concepts/oauth-setup.md`: edited. The `webhook.site` option, its line in the recommendation and the note about its captured requests were removed, because that outside site would receive the Zoom sign-in code; one comparison with it was reworded. The localhost and own-server options stay.
- `LICENSE-UPSTREAM`: added. True copy of the author's licence file (`partner-built/zoom-plugin/LICENSE` in the repository).
- `AGENTTASK-CHANGES.md`: added. This list.

## What this copy can no longer do

- It no longer describes catching the sign-in code on webhook.site.

## Left as the author wrote it

- The `ngrok` option for a local server stays; it is optional and needs your own ngrok account.
- Links to the plugin's other Zoom skills and to its connector settings file point outside this folder and are not included.
