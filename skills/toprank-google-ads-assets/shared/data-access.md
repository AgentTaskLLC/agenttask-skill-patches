# Where the account data comes from

This copy does not use a hosted connection service. Work from one of these:

1. **A report the user supplies.** Ask the user to export the needed report from Google Ads and paste or upload it. Useful exports: campaigns, ad groups, search keywords with Quality Score columns, search terms, ads and assets, conversion actions, and change history, each with its date range.
2. **The user's own Google Ads connection**, if this workspace already has one. Use its current instructions and tool descriptions to choose tools, and confirm the account from what it returns. Do not suggest signing up for a third-party connector.

Ask for the smallest export that answers the question. An account-list request needs an account list, not a full audit.

With reports only, this skill is read-only. Every change becomes a written change list the user applies in Google Ads: object, current value, proposed value, reason, and how to undo it. Mark it `ready_for_review`, never `published`. After the user applies it, ask for a fresh report and check the result.

Wherever these files say "live connection", "connected server", "available read capability" or "read back", use the user's own connection if there is one, and the supplied report if there is not. State the report's date and never fill a gap with a guess.
