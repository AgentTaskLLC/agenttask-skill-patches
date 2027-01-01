---
name: writing-guidelines
description: Review docs/prose for Writing Guidelines compliance. Use when asked to "review my docs", "check writing style", "audit prose", "review docs voice and tone", or "check this page against the writing handbook".
metadata:
  author: vercel
  version: "1.0.0"
  argument-hint: <file-or-pattern>
---

> Modified by AgentTask on 2026-12-31: the rules are included in `references/command.md` as a fixed copy, so the skill no longer fetches them from the web on each run. See AGENTTASK-CHANGES.md.

# Writing Guidelines

Review files for compliance with Writing Guidelines.

## How It Works

1. Read the guidelines in `references/command.md`
2. Read the specified files (or prompt user for files/pattern)
3. Check against all rules in those guidelines
4. Output findings in the terse `file:line` format

## Guidelines Source

The rules are in `references/command.md`. They are a fixed copy of the author's `command.md`, not fetched from the web. The file contains all the rules and output format instructions.

## Usage

When a user provides a file or pattern argument:
1. Read the guidelines in `references/command.md`
2. Read the specified files
3. Apply all rules from those guidelines
4. Output findings using the format specified in the guidelines

If no files specified, ask the user which files to review.
