---
name: month-end-close
description: >
  Run a monthly bookkeeping close checklist with reconciliation.
---

> Modified by AgentTask on 2026-12-31: removed the Wilson finance app; the skill now works from your own bank or card export. See AGENTTASK-CHANGES.md.

# Month-End Close

## Overview
A structured checklist for closing your books each month. Ensures all transactions are categorized, anomalies are reviewed, accounts reconcile, and reports are generated before moving on.

## What You Need

- A CSV export of the month's transactions for each account being closed, with a category column if the user keeps one.
- The bank statement for the same month, with its starting and ending balance.
- Write results to a new file. Do not change the user's original export.
- Do the adding up with a spreadsheet or a short script where you can, and show which rows went into each total so the user can check them.

## Workflow
1. Ask which month is being closed (defaults to previous month).
2. Run the close checklist in order:

**Step 1: Pull all transactions**
Read the export for the full month. Check that its first and last dates cover the whole month.

**Step 2: Find uncategorized transactions**
Find the transactions without categories. Report the count and total dollar amount uncategorized.

**Step 3: Categorize outstanding items**
Suggest a category for each uncategorized transaction, in a new column or file. Ask the user to confirm any ambiguous ones.

**Step 4: Detect anomalies**
Flag duplicates, unusually large transactions, and amounts that deviate significantly from patterns.

**Step 5: Generate monthly summary**
Total income and expenses for the month. Add the net change to the statement's starting balance and compare the result with its ending balance.

**Step 6: Reconciliation check**
Present the reconciliation:

```
MONTH-END CLOSE — [Month Year]
═══════════════════════════════════════
Checklist                        Status
───────────────────────────────────────
Transactions imported            ✓ 247 transactions
Uncategorized resolved           ✓ 0 remaining
Anomalies reviewed               ✓ 3 flagged, 3 resolved
Duplicates checked               ✓ None found

RECONCILIATION
Bank Statement Ending Balance    $XX,XXX
Calculated Balance               $XX,XXX
Difference                            $0
Status                           RECONCILED

MONTHLY SUMMARY
Total Income                     $XX,XXX
Total Expenses                  ($XX,XXX)
Net Income                        $X,XXX
═══════════════════════════════════════
```

**Step 7: Archive**
Confirm the month is closed. Recommend exporting a PDF or CSV snapshot for records.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after Step 7, once the reconciliation and monthly summary have
been delivered and the user has confirmed the month is closed. If the
calculated balance and the bank statement still differ, finish that first.
With several accounts, run it once, after the combined summary.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the month-end close summary. If there is one,
   offer to update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the month-end close summary as a note, its title, the space
   (`list_spaces`; suggest one, let the user pick), and who will be able to
   see it. A new note is private to the user unless the tool is told
   otherwise: say so. If the user already answered the AgentTask question
   for this job earlier in this session, use that answer and don't ask
   again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the month-end close summary as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Doing It by Hand in a Spreadsheet
1. Download your bank statement PDF for the month (Chase: Statements & Documents; Amex: Statements; most banks: Settings > Documents > Statements).
2. Export the month's transactions as CSV from your bank.
3. Open the CSV in a spreadsheet. Check for blank categories — filter the Category column for blanks.
4. Manually categorize each blank row.
5. Check for duplicates: sort by Amount, then by Date, and look for identical rows.
6. Sum all transactions: `=SUM(Amount)`. Compare to the net change on your bank statement (ending balance minus starting balance).
7. If there is a difference, sort by date and compare line-by-line against the bank statement PDF.
8. Common discrepancies: pending transactions that posted the next month, bank fees not yet downloaded, or split transactions.
9. Save the reconciled spreadsheet with the naming convention: `YYYY-MM-close.xlsx` (e.g., `2026-03-close.xlsx`).

## Important Notes
- Close the books within the first 5 business days of the following month while transactions are fresh.
- The reconciliation step is critical. If the calculated balance and your bank statement do not match, do not skip it. Track down every dollar of difference.
- Keep a running list of recurring items that need manual attention each month (owner draws, transfers between accounts, reimbursements).
- If you have multiple bank accounts or credit cards, close each one separately, then do a combined summary.
