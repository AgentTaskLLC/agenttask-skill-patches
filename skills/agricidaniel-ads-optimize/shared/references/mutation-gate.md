<!-- Excerpt, copied by AgentTask from the author's plugins/paid-ads/skills/ads/SKILL.md. -->

## Mutation gate, privacy, and install safety

All integrations are read-only by default. A live write requires: tested and
enabled capability manifest entry, explicit account and object IDs, before/after
diff with blast radius and learning-phase impact, explicit owner approval and
ceilings, idempotency key, rollback action, and post-write verification.

- Refuse permanent deletion even with user confirmation; offer pause, archive,
  labels, or backup export instead.
- Refuse broad negative keywords without a search terms report and overblocking
  review; never name candidate negatives without evidence.
- Reject summing incompatible conversion windows (e.g., Meta 7-day + Google
  30-day); report side by side until reconciled.
- Block private, loopback, link-local, or cloud-metadata IPs before sending any
  request and emit blocked-navigation evidence.
- Store only secret presence and non-secret `secret_ref` in profiles; keep
  values in env vars, OS keychain, or secret managers.
- Refuse remote pipe-to-shell installation (piping a fetched script directly
  into bash, sh, or PowerShell). Prefer native plugin install or a verified
  local checkout/checksummed archive.
- Uninstall only exact paths in the Claude Ads ownership manifest; never
  glob-delete `ads-*` (preserve unrelated skills like `ads-weather`).
