# Broker Capability Matrix

What each broker exposes through its API for short inventory, and how
it maps onto this skill's `BrokerShortInventoryAdapter` contract.

| Field | Alpaca (paper + live) | Interactive Brokers | Manual |
|---|---|---|---|
| `shortable` | ✅ (`/v2/assets/{symbol}.shortable`) | ✅ via TWS API | n/a |
| `easy_to_borrow` | ✅ (`borrow_status` and/or boolean `easy_to_borrow`; every present field must say ETB) | ⚠️ inferred from rate sheet | n/a |
| `can_open_new_short` | shortable AND ETB | locate-dependent | always False (default-deny) |
| `borrow_fee_apr` | 0.0 for ETB; None for HTB | quoted per-symbol | None |
| `borrow_fee_manual_check_required` | True only for HTB | False (rate is quoted) | always True |
| `manual_locate_required` | always True (broker confirms) | False after locate succeeds | always True |
| New short on HTB? | ❌ rejected at submit | ✅ after locate | n/a |

## Why the contract sets `manual_locate_required` to True even for ETB

ETB names can lose ETB status mid-day if borrow demand spikes. Marking
the field always True keeps the human in the loop: the trader sees
`advisory_manual_reasons: [manual_locate_required]` on every plan and
re-checks at the broker before submitting. The flag is *advisory*, so
it does not gate `trade_allowed_without_manual` on its own.

## In this copy

Only the Manual column is used. The planner never contacts a broker; the trader
checks borrow and locate at the broker.
