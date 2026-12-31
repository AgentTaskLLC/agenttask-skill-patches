---
name: earnings-calendar
description: This skill retrieves upcoming earnings announcements for US stocks using user-supplied data files. Use this when the user requests earnings calendar data, wants to know which companies are reporting earnings in the upcoming week, or needs a weekly earnings review. The skill focuses on mid-cap and above companies (over $2B market cap) that have significant market impact, organizing the data by date and timing in a clean markdown table format. Supports multiple environments (CLI, Desktop, Web) with flexible market data folder management.
---

> Modified by AgentTask on 2026-12-31: removed the paid market-data connection; the scripts now read data files you supply. See AGENTTASK-CHANGES.md.

# Earnings Calendar

## Overview

This skill retrieves upcoming earnings announcements for US stocks using user-supplied data files. It focuses on companies with significant market capitalization (mid-cap and above, over $2B) that are likely to impact market movements. The skill generates organized markdown reports showing which companies are reporting earnings over the next week, grouped by date and timing (before market open, after market close, or time not announced).

**Key Features**:
- Uses local data files for reliable, structured earnings data
- Filters by market cap (>$2B) to focus on market-moving companies
- Includes EPS and revenue estimates
- Multi-environment support (CLI, Desktop, Web)
- Flexible market data folder management
- Organized by date, timing, and market cap

## Prerequisites

- **Market data folder** (required): CSV or JSON files the user supplies, passed as the third argument or in `MARKET_DATA_DIR`. File names and columns are in `references/local-data-files.md`. If the user has no files, ask them to paste or upload the data and write the files for them.
- Two files are enough: `earnings-calendar.csv` for the week and `profile.csv` for company size and sector.

## Core Workflow

### Step 1: Get Current Date and Calculate Target Week

**CRITICAL**: Always start by obtaining the accurate current date.

Retrieve the current date and time:
- Use system date/time to get today's date
- Note: "Today's date" is provided in the environment (<env> tag)
- Calculate the target week: Next 7 days from current date

**Date Range Calculation**:
```
Current Date: [e.g., November 2, 2025]
Target Week Start: [Current Date + 1 day, e.g., November 3, 2025]
Target Week End: [Current Date + 7 days, e.g., November 9, 2025]
```

**Why This Matters**:
- Earnings calendars are time-sensitive
- "Next week" must be calculated from the actual current date
- Provides the accurate date range for the script

**Format dates in YYYY-MM-DD** for the script.

### Step 2: Read the Data File Guide

Read `references/local-data-files.md` for the file names and columns.

### Step 3: Get the Data Folder

Use `MARKET_DATA_DIR` when it is set. Otherwise ask the user for an export, or build the two files from public earnings calendars with web search and name the pages used.

### Step 4: Read the Earnings Data

Use the Python script to read earnings data from the data folder.

**Script Location**:
```
scripts/fetch_earnings_local.py
```

**Execution**:

**Option A: With Environment Variable (CLI)**:
```bash
python scripts/fetch_earnings_local.py 2025-11-03 2025-11-09
```

**Option B: With the folder as an argument**:
```bash
python scripts/fetch_earnings_local.py 2025-11-03 2025-11-09 path/to/market-data
```

**Script Workflow** (automatic):
1. Validates the data folder and date parameters
2. Reads the earnings calendar rows in the date range
3. Reads company profiles (market cap, sector, industry)
4. Filters companies with market cap >$2B
5. Normalizes timing (BMO/AMC/TAS)
6. Sorts by date → timing → market cap (descending)
7. Outputs JSON to stdout

**Expected Output Format** (JSON):
```json
[
  {
    "symbol": "AAPL",
    "companyName": "Apple Inc.",
    "date": "2025-11-04",
    "timing": "AMC",
    "marketCap": 3000000000000,
    "marketCapFormatted": "$3.0T",
    "sector": "Technology",
    "industry": "Consumer Electronics",
    "epsEstimated": 1.54,
    "revenueEstimated": 123400000000,
    "fiscalDateEnding": "2025-09-30",
    "exchange": "NASDAQ"
  },
  ...
]
```

**Save to file** (recommended for use with report generator):
```bash
python scripts/fetch_earnings_local.py 2025-11-03 2025-11-09 path/to/market-data > earnings_data.json
```

Or capture to variable:
```bash
earnings_data=$(python scripts/fetch_earnings_local.py 2025-11-03 2025-11-09 path/to/market-data)
```

**Error Handling**:

If script returns errors:
- **No file ... in the data folder**: add the named file, or ask the user for it
- **Empty Result**: No earnings in date range → Expand date range or note in report

### Step 5: Process and Organize Data

Once earnings data is retrieved (JSON format), process and organize it: Read `references/data_processing_steps.md` when parsing and organizing the fetched earnings JSON (steps 5.1 to 5.6).

### Step 6: Generate Markdown Report

Use the report generation script to create a formatted markdown report from the JSON data.

**Script Location**:
```
scripts/generate_report.py
```

**Execution**:

**Option A: Output to stdout**:
```bash
python scripts/generate_report.py earnings_data.json
```

**Option B: Save to file**:
```bash
python scripts/generate_report.py earnings_data.json earnings_calendar_2025-11-02.md
```

**What the script does**:
1. Loads earnings data from JSON file
2. Groups by date and timing (BMO/AMC/TAS)
3. Sorts by market cap within each group
4. Calculates summary statistics
5. Generates formatted markdown report
6. Outputs to stdout or saves to file

The script automatically handles all formatting including:
- Proper markdown table structure
- Date grouping and day names
- Market cap sorting
- EPS and revenue formatting
- Summary statistics calculation

**Report Structure**: Read `references/report_template.md` for the full markdown report structure.

**Formatting Best Practices**:
- Use markdown tables for clean presentation
- Bold important company names (mega-cap) if desired
- Include market cap in human-readable format ($3.0T, $150B, $5.2B) - already formatted by script
- Group logically by date then timing
- Include summary section at top for quick overview
- Add EPS and revenue estimates if available

### Step 7: Quality Assurance

Before finalizing the report, verify:

**Data Quality Checks**:
1. ✓ All dates fall within the target week (next 7 days)
2. ✓ Market cap values are present for all companies
3. ✓ Each company has timing specified (BMO/AMC/TAS)
4. ✓ Companies are sorted by market cap within each section
5. ✓ Summary statistics are accurate
6. ✓ Report generation date is clearly stated
7. ✓ EPS and revenue estimates included where available

**Completeness Checks**:
1. ✓ All days of the target week are included (even if no earnings)
2. ✓ Major known companies are not missing (verify against external sources if needed)
3. ✓ Sector information is included where available
4. ✓ Timing reference section is present
5. ✓ Data sources are credited (local data files)

**Format Checks**:
1. ✓ Markdown tables are properly formatted
2. ✓ Dates are consistently formatted
3. ✓ Market caps use consistent units (B for billions, T for trillions)
4. ✓ All sections follow template structure
5. ✓ No placeholder text ([PLACEHOLDER]) remains
6. ✓ EPS and revenue estimates properly formatted

### Step 8: Save and Deliver Report

Save the generated report with an appropriate filename:

**Filename Convention**:
```
earnings_calendar_[YYYY-MM-DD].md
```

Example: `earnings_calendar_2025-11-02.md`

The filename date represents the report generation date, not the earnings week.

**Delivery**:
- Save the markdown file to the working directory
- Inform the user that the report has been generated
- Provide a brief summary of key findings (e.g., "45 companies reporting next week, with Apple and Microsoft on Monday")

**Example Summary**:
```
✓ Earnings calendar report generated: earnings_calendar_2025-11-02.md

Summary for week of November 3-9, 2025:
- 45 companies reporting earnings
- 28 large/mega-cap, 17 mid-cap
- Peak day: Thursday (15 companies)
- Notable: Apple (Mon AMC), Microsoft (Tue AMC), Tesla (Wed AMC)

Top 5 by market cap:
1. Apple - $3.0T (Mon AMC)
2. Microsoft - $2.8T (Tue AMC)
3. Alphabet - $1.8T (Thu AMC)
4. Amazon - $1.6T (Fri AMC)
5. Tesla - $800B (Wed AMC)
```

## Fallback Mode (Step 8 Alternative): Manual Data Entry

If the user has no files and prefers to give the data directly:

**Provide Instructions for Manual Entry**:

```
You can gather the earnings data manually:

1. Visit Finviz: https://finviz.com/screener.ashx?v=111&f=cap_midover%2Cearningsdate_nextweek
2. Or Yahoo Finance: https://finance.yahoo.com/calendar/earnings
3. Note down companies reporting next week

Please provide the following information for each company:
- Ticker symbol
- Company name
- Earnings date
- Timing (BMO/AMC/TAS)
- Market cap (approximate)
- Sector

I will format this into the standard earnings calendar report.
```

**Process Manual Input**:
1. Parse user-provided earnings data
2. Organize by date, timing, and market cap
3. Generate report using same template
4. Note in report: "Data Source: Manual Entry"

## Use Cases and Examples

Read `references/use_cases.md` for four worked use cases: weekly review, a specific day, mega-cap focus, sector focus.

## Troubleshooting

### Problem: Data folder not found

**Solutions**:
- Check that the path exists and is a folder
- Check the file names against `references/local-data-files.md`

### Problem: Script returns empty results

**Solutions**:
- Verify date range is in future (not past dates)
- Check date format is YYYY-MM-DD
- Try wider date range (e.g., 14 days instead of 7)
- Verify companies actually have announced earnings dates for that week

### Problem: Missing major companies

**Solutions**:
- Company may not have announced earnings date yet
- Some companies announce dates very late (1-2 days before)
- Cross-reference with company investor relations website
- Market cap may have dropped below $2B threshold


### Problem: Script execution error

**Solutions**:
- Verify Python 3 is installed: `python3 --version`
- No Python packages are needed beyond the standard library
- Check script has execute permissions: `chmod +x fetch_earnings_local.py`
- Run with python3 explicitly: `python3 fetch_earnings_local.py ...`

## Best Practices

Read `references/best_practices_and_security.md` (section "Best Practices") for the Do's and Don'ts list.


## Resources

Read `references/resource_links.md` for supplementary sources and the skill resource list.

---

## Summary

This skill turns earnings data the user supplies into a weekly earnings calendar for US stocks, with EPS and revenue estimates when the files contain them.

**Key Workflow**: Date Calculation → Data Files → Reading → Processing → Report Generation → QA → Delivery

**Output**: Clean, organized markdown report with earnings grouped by date/timing/market cap, including summary statistics and trading considerations.
