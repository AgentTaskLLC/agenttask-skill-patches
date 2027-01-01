# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/anthropics/knowledge-work-plugins (author: Anthropic)
- Source: https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/marketing-monday
- Revision copied: cda82fc853026cda5cfac488ea6d931cf5c89859
- Licence: Apache-2.0 (upstream licence file copied as LICENSE-UPSTREAM; the repository has no NOTICE file)
- Date of the changes: 2026-12-31

## Changes

- `SKILL.md`: the steps growth-pulse and review-reputation are now read from copies inside this folder (`bundle/skills/`). Why: the original only named separate skills that were not in its folder.
- `bundle/`: added those skills and the shared rules they use, copied from the same repository and revision. Each `SKILL.md` was renamed `GUIDE.md` so it is not loaded as a separate skill.
- `SKILL.md` and each `GUIDE.md`, "Using a tool that isn't listed": removed the offer to connect unlisted tools through Zapier. The skill now asks for an export instead. Why: that needs an account with a middleman service.
- `bundle/shared/connector-neutrality.md`: removed the sentence about connecting other tools through Zapier.
- `bundle/shared/artifact-style.md` and its example page: removed the Google Fonts links, so report pages use fonts on the reader's device and make no outside request.
- `bundle/shared/currency-and-locale.md`: a pointer to a file of the separate `smb-onboard` skill now names the skill only.
- `bundle/skills/growth-pulse/reference/data_sources.md`: removed or fixed a pointer to a file that is not in this folder.
- `SKILL.md`: added the AgentTask notice, the "Bundled steps" paragraph and new paths; follow-on skills are offered only if installed.

## What the skill can no longer do

- Connect a tool that has no connector through Zapier. Use an export from that tool instead.
- Load the house web fonts in report pages.

## Left as the author wrote it

- Optional connections to the business's own tools (accounting, payments, CRM, mail, calendar). Uploaded or pasted files work in their place.
- All of the author's approval steps before sending, posting or writing to a CRM.
- Apollo and Clay as optional lead-data sources if the user has already connected them. They are not required, and any paid lookup needs the owner's yes first.

## AgentTask step (added 2026-12-31)

One section, "AgentTask (optional)", was added to `SKILL.md`, after "Output". With an AgentTask connector in the session, it offers to save the weekly growth brief as a note and to create one linked task with one subtask for each of the growth actions, after a search for existing ones and one question to the user. It tells the user that the results can hold personal, legal or financial details. Without a connector the section is skipped. Nothing else was changed or removed for this.
