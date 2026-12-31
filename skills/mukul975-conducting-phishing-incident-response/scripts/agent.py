#!/usr/bin/env python3
"""Phishing Incident Response Agent - Analyzes a phishing email file on this computer. No network calls."""

import json
import re
import email
import hashlib
import logging
import argparse
from email import policy
from datetime import datetime

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


def parse_email_file(eml_path):
    """Parse an EML file and extract header and body information."""
    with open(eml_path, "rb") as f:
        msg = email.message_from_binary_file(f, policy=policy.default)
    parsed = {
        "subject": msg["Subject"],
        "from": msg["From"],
        "to": msg["To"],
        "date": msg["Date"],
        "message_id": msg["Message-ID"],
        "return_path": msg["Return-Path"],
        "reply_to": msg["Reply-To"],
        "received_headers": msg.get_all("Received", []),
        "authentication_results": msg.get("Authentication-Results", ""),
        "spf": "",
        "dkim": "",
        "dmarc": "",
    }
    auth_results = parsed["authentication_results"]
    if "spf=pass" in auth_results:
        parsed["spf"] = "pass"
    elif "spf=fail" in auth_results:
        parsed["spf"] = "fail"
    if "dkim=pass" in auth_results:
        parsed["dkim"] = "pass"
    elif "dkim=fail" in auth_results:
        parsed["dkim"] = "fail"
    if "dmarc=pass" in auth_results:
        parsed["dmarc"] = "pass"
    elif "dmarc=fail" in auth_results:
        parsed["dmarc"] = "fail"

    logger.info("Parsed email: Subject='%s' From='%s'", parsed["subject"], parsed["from"])
    return parsed, msg


def extract_urls(msg):
    """Extract all URLs from email body."""
    body = ""
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() in ("text/plain", "text/html"):
                body += part.get_content()
    else:
        body = msg.get_content()
    urls = re.findall(r'https?://[^\s"\'<>]+', body)
    unique_urls = list(set(urls))
    logger.info("Extracted %d unique URLs", len(unique_urls))
    return unique_urls


def extract_attachments(msg):
    """Extract and hash email attachments."""
    attachments = []
    for part in msg.walk():
        if part.get_content_disposition() == "attachment":
            filename = part.get_filename()
            content = part.get_payload(decode=True)
            if content:
                sha256 = hashlib.sha256(content).hexdigest()
                md5 = hashlib.md5(content).hexdigest()
                attachments.append({
                    "filename": filename,
                    "content_type": part.get_content_type(),
                    "size": len(content),
                    "sha256": sha256,
                    "md5": md5,
                })
                logger.info("Attachment: %s (SHA256: %s)", filename, sha256[:16])
    return attachments


def assess_phishing_severity(parsed_email, url_results, attachment_results):
    """Assess overall severity of the phishing email."""
    severity = "Low"
    indicators = []
    if parsed_email.get("spf") == "fail":
        indicators.append("SPF failed")
        severity = "Medium"
    if parsed_email.get("dkim") == "fail":
        indicators.append("DKIM failed")
        severity = "Medium"
    if parsed_email.get("dmarc") == "fail":
        indicators.append("DMARC failed")
        severity = "Medium"
    for url_result in url_results:
        if url_result.get("malicious", 0) > 0:
            indicators.append(f"Malicious URL: {url_result['url'][:50]}")
            severity = "Critical"
    for att_result in attachment_results:
        if att_result.get("malicious", 0) > 0:
            indicators.append(f"Malicious attachment: {att_result['hash'][:16]}")
            severity = "Critical"
    return {"severity": severity, "indicators": indicators}


def generate_phishing_report(parsed_email, urls, attachments, url_results, att_results, assessment):
    """Generate phishing incident response report."""
    report = {
        "timestamp": datetime.utcnow().isoformat(),
        "email_headers": parsed_email,
        "urls_found": urls,
        "attachments": attachments,
        "url_analysis": url_results,
        "attachment_analysis": att_results,
        "severity_assessment": assessment,
    }
    print(f"PHISHING IR REPORT - Severity: {assessment['severity']}")
    print(f"URLs: {len(urls)}, Attachments: {len(attachments)}, Indicators: {len(assessment['indicators'])}")
    return report


def main():
    parser = argparse.ArgumentParser(description="Phishing Incident Response Agent")
    parser.add_argument("--eml", required=True, help="Path to EML file")
    parser.add_argument("--verdicts", help="Optional JSON with your own scanner results: "
                        '{"urls": [{"url": "...", "malicious": 1}], "attachments": [{"hash": "...", "malicious": 1}]}')
    parser.add_argument("--output", default="phishing_ir_report.json")
    args = parser.parse_args()

    parsed, msg = parse_email_file(args.eml)
    urls = extract_urls(msg)
    attachments = extract_attachments(msg)

    verdicts = {}
    if args.verdicts:
        with open(args.verdicts) as f:
            verdicts = json.load(f)
    url_results = verdicts.get("urls", [])
    att_results = verdicts.get("attachments", [])

    assessment = assess_phishing_severity(parsed, url_results, att_results)
    report = generate_phishing_report(parsed, urls, attachments, url_results, att_results, assessment)

    with open(args.output, "w") as f:
        json.dump(report, f, indent=2)
    logger.info("Report saved to %s", args.output)


if __name__ == "__main__":
    main()
