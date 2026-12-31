# Data sources

Use `input-schema.md` for the normalized snapshot. When a connector or external acquisition workflow retains original responses, keep them with task artifacts outside the installed skill. Read `data-quality.md` for full-universe recovery and source-review procedures.

## Building the snapshot

Request roughly 18 months of daily history and check the 253-session requirement.
Fill `prices[symbol]` with dated closes, keep every intended symbol in the roster,
and record symbols without data in `fetch_errors`. Use the latest completed
benchmark session. Leave out today's provisional bar before US Eastern 17:00.

## Other providers and user CSVs

Establish adjustment basis, daily calendar, membership and coverage before normalizing another provider's data. Do not mix dividend-adjusted stocks with a price-only benchmark. A column named `close` does not prove split adjustment. Preserve dates/values and never forward-fill price gaps.
