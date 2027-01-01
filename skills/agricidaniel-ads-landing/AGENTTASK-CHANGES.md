# Changes made by AgentTask

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/AgriciDaniel/claude-ads
- Source: https://github.com/AgriciDaniel/claude-ads/tree/660b53340df3a0fb58347d3b4ea5bd4feff3145b/plugins/paid-ads/skills/ads-landing
- Upstream revision copied: 660b53340df3
- Licence: MIT (see LICENSE-UPSTREAM)
- Date: 2026-12-31

## What changed

- shared/claude_ads_core/ and shared/control-plane/: copied unchanged from the author's repository, because the page scripts load them.
- shared/scripts/: analyze_landing.py, capture_screenshot.py, fetch_page.py, url_utils.py copied unchanged from the author's repository.
- SKILL.md, step 1: script paths now point to this folder; the link to the author's SECURITY.md was removed because the rules are already written in the step.
- SKILL.md, step 1: added that the user is asked before any Python package is installed, and what to do without them.
- SKILL.md: added a 'Bundled files' section and changed script paths to `shared/`.

The licence file, the upstream third-party notices and this file were also added.

## What the skill can no longer do

- Hand work over to the author's other `ads-*` skills, unless those are installed too.
- Use the author's managed installer, command menu or cockpit.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Landing-Page Audit". With an AgentTask connector in the session, it offers to save the landing-page audit as a note and to create one linked task with one subtask for each of the experiment-ready recommendations, after a search for existing ones and one question to the user. Without a connector the section is skipped. Nothing else was changed or removed for this.
