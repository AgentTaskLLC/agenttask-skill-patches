---
name: sales-tax-nexus
description: >
  Determine sales tax obligations by state based on economic nexus thresholds.
---

> Modified by AgentTask on 2026-12-31: removed the Wilson finance app; the skill now works from your own bank or card export. See AGENTTASK-CHANGES.md.

# Sales Tax Nexus Analysis

## Overview

Analyzes your revenue and transaction volume by state to determine where you have economic nexus and are required to collect and remit sales tax. After the 2018 Supreme Court decision in South Dakota v. Wayfair, most states impose sales tax obligations on remote sellers exceeding certain thresholds.

## What You Need

- A sales export for the year with the customer's state on each sale, usually from the payment processor or online shop. A bank export alone rarely shows the state.
- Do the adding up with a spreadsheet or a short script where you can, and show which rows went into each total so the user can check them.

## Workflow

1. Read the export and take all revenue (income) transactions for the current or prior calendar year.
2. Group revenue by customer state (based on the shipping or billing address). List any sale with no state separately; do not guess.
3. Total revenue and count transactions per state.
4. Compare each state's totals against that state's economic nexus thresholds.
5. Flag any state where you exceed the threshold -- you likely have a collection obligation.
6. Write a state-by-state report for your tax advisor or sales tax software.

### Common Economic Nexus Thresholds

Most states use one or both of these triggers (exceed **either** to create nexus):

| Threshold Type | Most Common Level | Notes |
|---------------|-------------------|-------|
| Revenue | $100,000 in sales | Some states use $500K (CA, NY, TX) |
| Transactions | 200 transactions | Not all states use a transaction count |

**States with no sales tax:** AK (no state tax, but local taxes exist), DE, MT, NH, OR.

**Notable exceptions to the $100K / 200 threshold:**
- California: $500,000 revenue only (no transaction count)
- New York: $500,000 revenue AND 100 transactions (must meet both)
- Texas: $500,000 revenue only

### Key Dates

- Nexus is typically measured on a rolling 12-month or prior calendar year basis.
- Once nexus is established, you must register, collect, and remit until you fall below the threshold for a specified period (varies by state).

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after step 6, once the state-by-state report for the tax advisor
or sales tax software has been delivered and the user has seen it, including
any sales listed without a state.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the sales tax nexus report. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the sales tax nexus report as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so. If the user already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the sales tax nexus report as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Doing It by Hand in a Spreadsheet

1. Export all revenue transactions from your payment processor (Stripe, PayPal, Shopify, etc.).
2. Add a "Customer State" column based on shipping address or billing address.
3. Create a pivot table: State vs. Sum of Revenue and Count of Transactions.
4. Download the current nexus threshold table from your state's Department of Revenue or a resource like the Sales Tax Institute.
5. Compare each state's revenue and transaction count to the threshold.
6. For any state where you exceed the threshold, register for a sales tax permit and begin collecting.
7. Consider using automated sales tax software (e.g., TaxJar, Avalara) if you have nexus in multiple states.

## Important Notes

- Physical presence (office, warehouse, employee, inventory) still creates nexus regardless of revenue thresholds.
- SaaS and digital goods have different taxability rules by state. Some states tax them, others do not.
- Marketplace facilitators (Amazon, Etsy, eBay) typically collect and remit sales tax on your behalf for sales through their platforms. Those sales may still count toward your nexus threshold in some states.
- Filing frequency (monthly, quarterly, annually) depends on the state and your volume.
- Penalties for not collecting sales tax can include back taxes, interest, and fines. Some states offer voluntary disclosure agreements (VDAs) to limit lookback periods.
- This is not tax advice. Consult a CPA or tax professional for filing decisions.
