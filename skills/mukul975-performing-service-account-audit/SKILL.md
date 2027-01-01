---
name: performing-service-account-audit
description: Audit service accounts across enterprise infrastructure to identify orphaned,
  over-privileged, and non-compliant accounts. This skill covers discovery of service
  accounts in Active Directory, cloud pl
domain: cybersecurity
subdomain: identity-access-management
tags:
- iam
- identity
- access-control
- service-accounts
- audit
- governance
version: '1.0'
author: mahipal
license: Apache-2.0
nist_csf:
- PR.AA-01
- PR.AA-02
- PR.AA-05
- PR.AA-06
mitre_attack:
- T1078
- T1110
- T1556
- T1098
- T1069
---

> Modified by AgentTask on 2026-12-31: an optional AgentTask step was added. See AGENTTASK-CHANGES.md.

# Performing Service Account Audit

## Overview
Audit service accounts across enterprise infrastructure to identify orphaned, over-privileged, and non-compliant accounts. This skill covers discovery of service accounts in Active Directory, cloud platforms, databases, and applications, assessing privilege levels, identifying missing owners, and enforcing lifecycle policies.


## When to Use

- When conducting security assessments that involve performing service account audit
- When following incident response procedures for related security events
- When performing scheduled security testing or auditing activities
- When validating security controls through hands-on testing

## Prerequisites

- Familiarity with identity access management concepts and tools
- Access to a test or lab environment for safe execution
- Python 3.8+ with required dependencies installed
- Appropriate authorization for any testing activities

## Objectives
- Discover all service accounts across AD, cloud, databases, and applications
- Identify orphaned accounts with no valid owner or associated application
- Assess privilege levels and flag over-privileged service accounts
- Check for non-rotating passwords and weak authentication
- Map service account dependencies for safe remediation
- Generate compliance reports for SOX, PCI DSS, and HIPAA audits

## Key Concepts

### Service Account Types
1. **AD Service Accounts**: Windows services, scheduled tasks, IIS app pools
2. **Managed Service Accounts (gMSA)**: AD-managed automatic password rotation
3. **Cloud IAM Service Accounts**: AWS IAM roles/users, Azure service principals, GCP service accounts
4. **Database Service Accounts**: Application connection accounts, replication accounts
5. **Application Service Accounts**: API keys, bot accounts, integration accounts

### Audit Dimensions
- **Ownership**: Who is responsible for this account?
- **Purpose**: What application/service uses this account?
- **Privileges**: What permissions does this account have?
- **Authentication**: How does this account authenticate (password, key, certificate)?
- **Rotation**: When was the credential last changed?
- **Activity**: When was this account last used?

## Workflow

### Step 1: Discovery - Active Directory
1. Query AD for all service accounts (filter by description, OU, naming convention)
2. Identify accounts with `ServicePrincipalName` set
3. List accounts in privileged groups (Domain Admins, Enterprise Admins)
4. Check for gMSA vs traditional service accounts
5. Identify accounts with `PasswordNeverExpires` flag

### Step 2: Discovery - Cloud Platforms
- **AWS**: List IAM users with access keys, check last used date, identify unused roles
- **Azure**: Enumerate service principals, app registrations, managed identities
- **GCP**: List service accounts, check key age, identify unused permissions

### Step 3: Assessment
- Flag accounts with admin/privileged group membership
- Check password age against rotation policy (90 days max)
- Identify accounts with no login activity in 90+ days
- Verify account ownership against CMDB/asset inventory
- Check for shared credentials (same password hash across accounts)

### Step 4: Risk Classification
- **Critical**: Domain/cloud admin privileges, no password rotation
- **High**: Access to sensitive data, no identified owner
- **Medium**: Standard service permissions, password older than 90 days
- **Low**: Read-only access, managed credentials (gMSA, managed identity)

### Step 5: Remediation
- Disable orphaned accounts after validation with application teams
- Convert traditional service accounts to gMSA where possible
- Rotate credentials older than policy threshold
- Reduce privileges to minimum required
- Assign owners and document dependencies

## Security Controls
| Control | NIST 800-53 | Description |
|---------|-------------|-------------|
| Account Management | AC-2 | Service account lifecycle |
| Account Review | AC-2(3) | Periodic review of accounts |
| Least Privilege | AC-6 | Minimum service account permissions |
| Authenticator Management | IA-5 | Service credential rotation |
| Audit Review | AU-6 | Review service account activity |

## Common Pitfalls
- Disabling service accounts without verifying application dependencies first
- Not discovering service accounts outside of Active Directory
- Missing cloud service principals and managed identities
- Not checking for interactive logon rights on service accounts
- Failing to document dependencies before remediation

## Verification
- [ ] Service accounts inventoried across all platforms
- [ ] Each account has assigned owner
- [ ] Privileged service accounts documented with justification
- [ ] Password rotation compliance checked
- [ ] Orphaned accounts flagged for remediation
- [ ] gMSA migration candidates identified
- [ ] Compliance report generated

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after the audit findings with their risk classification and the
Step 5 remediation list have been delivered as the compliance report, and
the user has seen them. Creating a task does not approve disabling or
changing any account.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the service account audit report and for a task
   about the same work. If either exists, show it and offer to update or
   reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the service account audit report as a note and create
   one task with one subtask for each of the remediation actions, linked to
   the note; the space and group (`list_spaces`, `list_task_groups`; suggest
   one, let the user pick); and who will be able to see the note. A new note
   is private to the user unless the tool is told otherwise: say so. The
   user may take one part and drop the other. If they already answered the
   AgentTask question for this job earlier in this session, use that answer
   and don't ask again. If they say no, go on without AgentTask and don't
   ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the service account audit report as delivered, and the
   open questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   remediation actions, in the order and with the titles used in the service
   account audit report), with one sentence on the goal in its description,
   and link the note to it (`link_entities`). When reusing a task, add only
   the subtasks it lacks. If the note is private and the task is not, say
   so: teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This skill's results can hold personal, legal or financial details. Keep the
note private, leave names and identifying details out of task and subtask
titles, and say so in your question. This step changes nothing else in this
skill: it comes after the skill's own result and does not replace any file
or message the skill asks for. If a call to AgentTask fails, say so in one
line and carry on.
