# What AgentTask changed

Modified by AgentTask. This is not the author's original.

- Upstream repository: https://github.com/bagelhole/DevOps-Security-Agent-Skills
- Source: https://github.com/bagelhole/DevOps-Security-Agent-Skills/tree/0365f57a079b1332f95cf26e31dd2d5332a8399f/devops/observability/alerting-oncall
- Licence: MIT (LICENSE-UPSTREAM, copied from the repository root)
- Date of the changes: 2026-12-31

## Changes

- `SKILL.md`, Alertmanager example: the PagerDuty and Slack receivers were replaced with email through your own mail server and a webhook to your own on-call tool.
- `SKILL.md`, "PagerDuty Integration": removed. It was the service, escalation and schedule setup for a PagerDuty account.
- `SKILL.md`: the description, prerequisites and template names no longer name PagerDuty, Opsgenie, Slack or Datadog. The template text is the author's.
- `SKILL.md`, "Related Skills": removed. The links pointed to folders that are not here.
- `SKILL.md`: one line added at the top that says this copy was modified.
- `LICENSE-UPSTREAM` and `AGENTTASK-CHANGES.md`: added.

## What this copy can no longer do

- It no longer shows how to set up services, schedules or escalation policies in PagerDuty, or how to send alerts to Slack.
- Phone call and text message paging need an on-call tool that you run or choose yourself.
