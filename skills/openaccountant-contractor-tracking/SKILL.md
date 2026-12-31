---
name: contractor-tracking
description: >
  Monitor 1099 contractor payments and flag $600 threshold.
---

> Modified by AgentTask on 2026-12-31: removed the Wilson finance app; the skill now works from your own bank or card export. See AGENTTASK-CHANGES.md.

# 1099 Contractor Payment Tracking

## Overview
Track payments to independent contractors throughout the tax year. Total payments by vendor, flag anyone approaching or exceeding the $600 IRS reporting threshold, and prepare data for 1099-NEC filing.

## What You Need

- A CSV export of the year's transactions from each bank or card account used to pay contractors, or a list of payments the user types in.
- Any contractor names the user already knows.
- Write results to a new file. Do not change the user's original export.
- Do the adding up with a spreadsheet or a short script where you can, and show which rows went into each total so the user can check them.

## Workflow
1. Ask for the tax year (defaults to current year) and any known contractor names or payment categories.
2. Read the export and find all outgoing payments that look like contractor, freelancer, consulting, or professional services. Ask the user about any payment that is unclear.
3. Also search the descriptions for specific vendor names if provided (e.g., "John Smith", "Design LLC").
4. Group results by vendor/payee and sum total payments per vendor for the year.
5. Generate the tracking report:

```
1099-NEC CONTRACTOR TRACKING — Tax Year [Year]
══════════════════════════════════════════════════
Contractor           Payments   YTD Total   Status
──────────────────────────────────────────────────
Jane Smith Design        8      $12,400     REPORTABLE
Mike's IT Services       4       $3,200     REPORTABLE
Sarah Copywriting        2         $550     APPROACHING
Tom Photography          1         $200     Under threshold
──────────────────────────────────────────────────
Total Contractors: 4
Reportable (>=$600): 2
Approaching ($400-$599): 1
Total Contractor Spend: $16,350
══════════════════════════════════════════════════
```

6. Flag contractors as:
   - **REPORTABLE**: Total >= $600 (1099-NEC required)
   - **APPROACHING**: Total $400-$599 (may cross threshold)
   - **Under threshold**: Total < $400
7. Write a new CSV of all contractor payments for tax preparation.

## Doing It by Hand in a Spreadsheet
1. Export your full year of bank transactions as CSV from your bank.
2. In a spreadsheet, filter for outgoing payments (negative amounts in Chase CSV, or debit transactions).
3. Add a "Contractor" column. Manually tag each contractor payment with the contractor's name.
4. Create a pivot table: Rows = Contractor name, Values = Sum of Amount (absolute value).
5. Add a status column: `=IF(ABS(Total)>=600,"REPORTABLE",IF(ABS(Total)>=400,"APPROACHING","Under threshold"))`.
6. For 1099-NEC filing, you need each contractor's legal name, address, and TIN/SSN. Keep a W-9 on file for every contractor you pay.
7. E-file 1099-NECs through IRS FIRE system (fire.irs.gov) or use a service like Tax1099.com, Track1099.com, or QuickBooks 1099 filing. Due date: January 31 of the following year.

## Important Notes
- The $600 threshold applies to payments for services, not goods. Payments to corporations (S-corp, C-corp) are generally exempt unless for legal or medical services.
- Collect W-9 forms from contractors BEFORE making the first payment. Backup withholding (24%) is required if no W-9 is provided.
- This tracks calendar year totals. If you need to check mid-year, specify the date range from January 1 through the current date.
- Payments made via credit card or payment processor (PayPal, Stripe) are reported by the processor on 1099-K, not by you on 1099-NEC.
