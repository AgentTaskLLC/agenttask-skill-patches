---
name: debt-payoff
description: >
  Build avalanche or snowball debt payoff plans with payment schedules.
---

> Modified by AgentTask on 2026-12-31: removed the Wilson finance app; the skill now works from your own bank or card export. See AGENTTASK-CHANGES.md.

# Debt Payoff Plan

## Overview
Helps you create a structured debt payoff plan using either the avalanche method (highest interest rate first) or snowball method (smallest balance first). Identifies your current debt payments, calculates extra payment capacity from your budget, and generates a month-by-month payoff schedule.

## What You Need

- A CSV export of the last 3 months from the user's bank and card accounts, or typed-in monthly income, expenses and debt payments.
- For each debt: current balance, interest rate (APR) and minimum payment.
- Do the adding up with a spreadsheet or a short script where you can, and show which rows went into each total so the user can check them.

## Workflow
1. Search the last 3 months of the export for descriptions containing "payment", "loan", "credit card", "interest" or "minimum" to identify recurring debt payments.
2. Group the results by creditor/lender to determine your current monthly payment for each debt.
3. Ask the user to provide for each debt: current balance, interest rate (APR), and minimum payment. Balances cannot be worked out from transactions alone.
4. From the same 3 months, calculate average monthly income and average monthly expenses.
5. Compute extra payment capacity: `(average monthly income) - (average monthly expenses) - (sum of minimum payments already in expenses)`. If this is negative, flag that the user is overspending.
6. Generate an **Avalanche Plan** — order debts by interest rate descending. Apply all extra payment capacity to the highest-rate debt while paying minimums on all others.
7. Generate a **Snowball Plan** — order debts by balance ascending. Apply all extra payment capacity to the smallest balance while paying minimums on all others.
8. For each plan, produce a month-by-month schedule in this format:

   ```
   Month | Debt Name     | Payment | Principal | Interest | Remaining Balance
   ------+---------------+---------+-----------+----------+------------------
   1     | Credit Card A | $350    | $320.83   | $29.17   | $1,679.17
   1     | Student Loan  | $150    | $112.50   | $37.50   | $14,887.50
   ```

9. Calculate and display: total months to payoff, total interest paid, and total cost for each method.
10. Compare the two methods side by side and recommend the one that saves more in interest (avalanche) or provides faster psychological wins (snowball).

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `create_note` and `update_note`. Tool names may carry a
prefix. If there is no such connector, skip this section silently and work
exactly as the rest of this skill says.

**When:** after step 10, once both payoff plans, their month-by-month
schedules and the comparison with its recommendation have been delivered and
the user has seen them.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the debt payoff plan. If there is one, offer to
   update it (`update_note`) instead of making a second one.
2. **Ask once, before the first write,** in two or three lines: that you can
   save the debt payoff plan as a note, its title, the space (`list_spaces`;
   suggest one, let the user pick), and who will be able to see it. A new
   note is private to the user unless the tool is told otherwise: say so. If
   the user already answered the AgentTask question for this job earlier in
   this session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the debt payoff plan as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Say what was saved,** with its link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, and say so in your question. This step changes nothing else in
this skill: it comes after the skill's own result and does not replace any
file or message the skill asks for. If a call to AgentTask fails, say so in
one line and carry on.

## Doing It by Hand in a Spreadsheet
1. List all your debts in a spreadsheet with columns: Creditor, Balance, APR, Minimum Payment.
2. Calculate your monthly extra payment: check your bank statement, sum income deposits, subtract all non-debt expenses. Whatever remains beyond minimum payments is your extra payment.
3. For the **avalanche method**: sort the spreadsheet by APR descending. For **snowball**: sort by Balance ascending.
4. In a new sheet, build a payoff schedule. For each month and each debt:
   - Monthly interest = `Balance * (APR / 12)`
   - Payment = minimum payment (+ extra for the target debt)
   - Principal paid = Payment - Interest
   - New Balance = Old Balance - Principal Paid
5. Use these Google Sheets formulas for a single debt amortization:
   - Interest: `=B2*(C2/12)` where B2 is balance, C2 is APR as decimal
   - Principal: `=D2-E2` where D2 is payment, E2 is interest
   - New Balance: `=B2-F2`
6. When one debt reaches $0, redirect its full payment amount to the next debt in your priority order.
7. Free calculators: unbury.me, powerpay.org, or the NerdWallet debt payoff calculator.
8. Total interest comparison: sum the Interest column for each method to see which saves more.

## Important Notes
- Avalanche saves the most money in interest. Snowball provides faster wins by eliminating small debts quickly. Both are valid — choose the one you will stick with.
- This plan assumes fixed interest rates. Variable-rate debts may change your optimal strategy.
- If extra payment capacity is less than $50/month, focus on increasing income or cutting expenses before accelerating debt payoff.
- Do not reduce emergency fund contributions to zero to accelerate debt payoff. A $1,000 starter emergency fund is recommended while paying off debt.
