# Reference: Phishing Email Analysis Script

## Overview

Reads one .eml file on this computer: headers, SPF/DKIM/DMARC results, URLs and attachment hashes, and a severity rating. It makes no network calls and opens no URL or attachment.

## Dependencies

Python 3 standard library only.

## Usage

```bash
python3 "<this skill's folder>/scripts/agent.py" --eml suspicious_email.eml --output report.json
```

To include results from your own scanner, save them as JSON and add `--verdicts verdicts.json`:

```json
{"urls": [{"url": "https://example.test/login", "malicious": 1}],
 "attachments": [{"hash": "<sha256>", "malicious": 0}]}
```

## Key Functions

- `parse_email_file(eml_path)`: Subject, From, To, Return-Path, Reply-To, Received headers and SPF/DKIM/DMARC results.
- `extract_urls(msg)`: all URLs in the plain text and HTML parts.
- `extract_attachments(msg)`: file names, types, sizes and SHA-256/MD5 hashes.
- `assess_phishing_severity(parsed_email, url_results, attachment_results)`: Low; Medium when SPF, DKIM or DMARC failed; Critical when a scanner result marks a URL or attachment as malicious.

## Email Authentication Checks

| Check | Pass | Fail | Impact |
|-------|------|------|--------|
| SPF | Sender IP authorized | Possible spoofing | At least Medium |
| DKIM | Signature valid | Message may be tampered | At least Medium |
| DMARC | Policy enforced | SPF+DKIM alignment failed | At least Medium |
