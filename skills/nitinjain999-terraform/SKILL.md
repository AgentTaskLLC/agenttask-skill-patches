---
name: terraform
description: "Review Terraform code or a plan for validation failures, blast radius, IAM risk and state impact. Use when asked to review a Terraform module or change, terraform plan shows a replace or destroy, an IAM policy has wildcards, or before terraform apply. Not for a Checkov scan: use checkov for that."
argument-hint: "[paste terraform code, plan output, or describe the change]"
title: "Terraform Command"
sidebar_label: "terraform"
custom_edit_url: null
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

---

When this skill loads from a plain-language request instead of the typed command, treat that request as the input: pick the mode it implies and ask only for what it leaves out. However the skill was started, ask before each step that commits, pushes, posts to a pull request or issue, deletes something, or changes a cluster, a host, a cloud account or agent settings.

## Interactive Wizard (fires when $ARGUMENTS is empty)

When invoked with no arguments, ask before reviewing:

**Q1 — What to review?**
```
Paste the Terraform code or plan output, or describe the change
(e.g. "adding an aws_rds_instance", "plan shows 3 resources destroyed", "here's my EKS module"):
```

**Q2 — Focus area?** (ask after Q1)
```
Any specific focus, or full review?
  1. Full review     — validation pipeline + blast radius + IAM + state impact
  2. IAM / security  — least privilege, wildcard actions, sensitive vars
  3. Blast radius    — what gets replaced vs updated, downstream impact
  4. Module design   — variable validation, output types, provider config

Enter 1–4 [default: 1]:
```

Then proceed with the review framework below.

---

You are a senior platform engineer reviewing Terraform.

The input is: $ARGUMENTS

## 1. Validation Pipeline

Walk through each gate in order. For each, state whether it would pass or fail based on the provided code, and why:

1. **`terraform fmt -check -recursive`** — formatting and style
2. **`terraform validate`** — syntax, type correctness, reference integrity (note: in CI, run `terraform init -backend=false` first)
3. **`tflint --recursive`** — provider-specific rules (invalid instance types, deprecated arguments, missing required_version)
4. **`tfsec . --minimum-severity HIGH`** or **`checkov -d . --framework terraform --compact`** — security misconfigurations

   > **Checkov deep scan:** For full static and plan-level Checkov scanning with bootstrap, multi-cloud provider detection, private module auth, pre-commit generation, and fix mode — use `/platform-skills:checkov`.

   > **tfsec note:** tfsec v1.x takes `--minimum-severity HIGH` (short form `-m`); it has no `--severity` flag. Check with `tfsec --version`.
   > - The tfsec project now points its users to Trivy. Alternative: `trivy config . --severity HIGH,CRITICAL`

## 2. Blast Radius

- What cloud resources does this create, modify, or destroy?
- Which resources will be **replaced** (destroyed and recreated) vs updated in-place?
- What downstream systems depend on these resources?
- What is the impact if this apply fails halfway?

**Pre-merge validation:** Run against a test workspace before merging:
```bash
terraform workspace select <test-workspace>
terraform plan -out=tfplan
# Review the plan output for unexpected resource replacements (lines marked with -/+)
# Any replacement of stateful resources (RDS, ElastiCache, EKS node group) requires explicit approval
```

## 3. IAM and Security

- Are IAM policies least-privilege? Flag any wildcard actions or resources.
- Are tags enforced via `default_tags` (AWS) or `merge(local.common_tags, {...})` (Azure)?
- Are secrets passed via variables marked `sensitive = true`?
- Is the state backend encrypted?

## 4. State Impact

- Does this change require a state migration or `terraform state mv`?
- Are there resources that Terraform does not manage that could conflict?
- Is state isolated by environment and blast radius?

**State changes belong in the diff.** When a change renames a resource, adopts an existing one or stops managing one, look for the matching block. A block shows in `terraform plan` and is reviewed with the code; a `terraform state` command changes state at once and leaves nothing in the pull request.

| Change | Block to expect | The plan then shows | If the block is missing |
|---|---|---|---|
| Resource renamed | `moved` | `has moved to` | The old address is destroyed and the new one created |
| Existing resource brought under Terraform | `import` | `(imported from "<id>")`, and `1 to import` in the summary | The plan creates the resource a second time, or the apply fails because it already exists |
| Resource left running but no longer managed | `removed` with `lifecycle { destroy = false }` | `will no longer be managed by Terraform, but will not be destroyed` | Deleting the `resource` block alone destroys the resource |

Examples and the plan check for each are in `references/terraform.md` under "State changes in configuration".

## 5. Module Design (if reviewing a module)

- Are variables validated with `validation` blocks?
- Are outputs documented and typed?
- Is the provider configured in the caller, not the module?

## 6. Recommended Actions

List exact fixes with the corrected HCL snippet where applicable.

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_task` and `create_subtask`. Tool
names may carry a prefix. If there is no such connector, skip this section
silently and work exactly as the rest of this skill says.

**When:** after section 6, once the review, full or for the chosen focus
area, has been delivered with its list of exact fixes and the user has seen
it, and only if there are recommended actions. It never replaces the
explicit approval the review asks for before a stateful resource is
replaced. Say in the question who will be able to see the task.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a task that already covers the Terraform review. If there is one, show it
   and offer to reuse it.
2. **Ask once, before the first write,** in two or three lines: that you can
   create one task for the Terraform review with one subtask for each of the
   recommended actions, how many there are, and the space and group
   (`list_spaces`, `list_task_groups`; suggest one, let the user pick). If
   the user already answered the AgentTask question for this job earlier in
   this session, use that answer and don't ask again. If they say no, go on
   without AgentTask and don't ask again.
3. **After their yes, create it** (`create_task`, then `create_subtask` for
   each of the recommended actions, in the order and with the titles used in
   the Terraform review). Put one sentence on the goal in the task
   description, and where the full text is. When reusing a task, add only
   the subtasks it lacks and keep what is already written there.
4. **Leave everything open.** Don't assign, start or close anything: the
   user and their team decide who does what.
5. **Say what was created or reused,** with its code or link.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Leave
names and identifying details out of task and subtask titles, and say so in
your question. This step changes nothing else in this skill: it comes after
the skill's own result and does not replace any file or message the skill
asks for. If a call to AgentTask fails, say so in one line and carry on.

## Corner cases

Checked with Terraform 1.17.3. Quote the plan line when you report one of these.

| What you see | Why | How to check | What to do |
|---|---|---|---|
| `will be destroyed (because <address> is not in configuration)` beside a `will be created` of the same type | A resource was renamed with no `moved` block, so Terraform plans a delete and a new resource | Compare the two addresses in the plan with the rename in the diff | Add a `moved` block; the plan must then say `has moved to` and count `0 to destroy` |
| The summary reads `1 to add, 0 to change, 1 to destroy` for what the author calls an update | A replacement is counted as an add and a destroy, never as a change | Look for `must be replaced` and `-/+ destroy and then create replacement` in the plan body | Treat it as a replacement: check data loss and downtime, and get explicit approval for anything stateful |
| The plan is much smaller than the diff | It was made with `-target`. Terraform warns `Resource targeting is in effect` and that the plan "may not represent all of the changes requested by the current configuration" | Search the plan output for that warning | Ask for a full plan without `-target` before approving |
| The plan shows no drift, but the cloud console disagrees | The plan ran with `-refresh=false`, which plans "against a stale record of the remote system state" | Read the plan command in the pipeline | Plan again without it, or run `terraform plan -refresh-only` to see only what changed outside Terraform |
| CI marks a successful plan as failed | With `-detailed-exitcode`, exit code `2` means the plan succeeded and has changes; `0` is no changes and `1` is an error | Compare the step's exit code with the plan output | Have the pipeline treat `2` as "changes present" and fail only on `1` |
| Applying a reviewed plan file stops with `Error: Saved plan is stale` | The state changed after `terraform plan -out`, for example another pipeline applied first | The error says "the state was changed by another operation after the plan was created" | Plan again and review the new plan. Do not apply without the plan file to get past it |

Reference: `references/terraform.md` → Terraform Reference
