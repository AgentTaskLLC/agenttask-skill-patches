---
name: insurance-audit
description: >
  Find insurance payments, total annual premiums, and compare to benchmarks.
---

> Modified by AgentTask on 2026-12-31: removed the Wilson finance app; the skill now works from your own bank or card export. See AGENTTASK-CHANGES.md.

# Insurance Audit

## Overview
Identifies all insurance-related transactions in your history, calculates your total annual insurance spend, breaks it down by type (health, auto, home/renters, life, etc.), and compares your costs to typical ranges so you can spot overpaying.

## What You Need

- A CSV export of the last 12 months from the user's bank and card accounts, or a list of policies and premiums.
- Do the adding up with a spreadsheet or a short script where you can, and show which rows went into each total so the user can check them.

## Workflow
1. Search the last 12 months of the export for "insurance", "premium" and insurer names (for example Geico, State Farm, Allstate, Progressive, USAA, Liberty Mutual, Nationwide, MetLife, Aetna, UnitedHealth, Cigna, Blue Cross, Kaiser) to capture all insurance payments over the past year. Ask whether any insurer is missing.
2. Group results by merchant/description and classify each into an insurance type:
   - Auto insurance
   - Health insurance (if paid directly, not employer-deducted)
   - Homeowners / Renters insurance
   - Life insurance
   - Disability insurance
   - Umbrella / Liability insurance
   - Pet insurance
   - Other
3. For each type, calculate: payment frequency (monthly, quarterly, semi-annual, annual), per-payment amount, and total annual cost.
4. Present the insurance summary:

   ```
   INSURANCE AUDIT
   ══════════════════════════════════════════════════
   Type              Frequency    Payment    Annual
   ────────────────  ──────────   ────────   ────────
   Auto Insurance    Monthly      $145       $1,740
   Renters Ins.      Monthly      $18        $216
   Health (direct)   Monthly      $380       $4,560
   Life Insurance    Monthly      $42        $504
   ══════════════════════════════════════════════════
   TOTAL ANNUAL INSURANCE COST:              $7,020
   % of Annual Income:                       X.X%
   ```

5. Compare each line to typical cost ranges:
   - Auto: $1,400-$2,400/year (national average ~$1,900) depending on coverage, age, and location
   - Renters: $150-$300/year
   - Homeowners: $1,200-$2,500/year (varies heavily by location)
   - Term Life (30-year-old, $500k): $200-$500/year
6. Flag any insurance type significantly above the typical range.
7. Suggest action items: get comparison quotes for flagged policies, check for bundling discounts, review coverage levels and deductibles.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after step 7, once the insurance summary, the comparison with
typical ranges and the suggested action items have been delivered and the
user has seen them. Offer the task only if there are action items.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the insurance audit and for a task about the
   same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the insurance audit as a note and create one task with
   one subtask for each of the action items, linked to the note; the space
   and group (`list_spaces`, `list_task_groups`; suggest one, let the user
   pick); and who will be able to see the note. A new note is private to the
   user unless the tool is told otherwise: say so. The user may take one
   part and drop the other. If they already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the insurance audit as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   action items, in the order and with the titles used in the insurance
   audit), with one sentence on the goal in its description, and link the
   note to it (`link_entities`). When reusing a task, add only the subtasks
   it lacks. If the note is private and the task is not, say so: teammates
   who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, leave names and identifying details out of task and subtask
titles, and say so in your question. This step changes nothing else in this
skill: it comes after the skill's own result and does not replace any file
or message the skill asks for. If a call to AgentTask fails, say so in one
line and carry on.

## Doing It by Hand in a Spreadsheet
1. Gather your insurance information from these sources:
   - Auto: check your insurer's portal or your most recent declaration page (mailed every 6 months). Companies: geico.com, progressive.com, statefarm.com.
   - Health: check your pay stub for employer-deducted premiums, or your marketplace account at healthcare.gov.
   - Homeowners/Renters: check your mortgage escrow statement or insurer portal. If you pay directly, search bank statements for the insurer name.
   - Life: check your insurer portal or search bank/credit card statements for the premium.
2. In a spreadsheet, list: Insurance Type, Provider, Annual Premium, Coverage Amount, Deductible.
3. Total the Annual Premium column: `=SUM(C2:C7)`.
4. Calculate insurance as a percentage of income: `=TotalPremiums / AnnualIncome * 100`.
5. Get comparison quotes:
   - Auto: thezebra.com, policygenius.com, or call your current insurer and ask about discounts.
   - Home/Renters: policygenius.com, lemonade.com.
   - Life: policygenius.com, haven life.com, ladder.com.
6. Check for bundling: most insurers offer 5-15% discounts if you combine auto + home/renters.
7. Review deductibles: raising your auto deductible from $250 to $1,000 typically saves 15-30% on premiums. Only do this if you have enough in savings to cover the higher deductible.

## Important Notes
- Employer-subsidized health insurance premiums are deducted from your paycheck before it hits your bank account, so they will not appear in the bank export. Check your pay stub separately.
- Insurance costs vary dramatically by state, age, driving record, and credit score. National averages are rough benchmarks only.
- Do not drop coverage to save money without understanding the risk. Liability minimums are legal requirements, and going uninsured or underinsured can be financially catastrophic.
- Review insurance annually, especially after life changes: marriage, new home, new car, birth of a child.
