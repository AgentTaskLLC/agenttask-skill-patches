---
title: FinOps
custom_edit_url: null
---

# FinOps Reference

Covers all `/finops` mode logic: cost estimates of a Terraform change, in-cluster cost allocation with OpenCost, and a tag-enforcement pattern that holds across Terraform, CI, the AWS account and Kubernetes.

**Verified against:** OpenCost chart 2.5.33 (OpenCost 1.121.3), AWS Config managed rule `REQUIRED_TAGS`, Kyverno `policies.kyverno.io/v1`. Working example: `examples/finops`.

## Ownership boundary

| Question | Authoritative skill |
|---|---|
| What will this change cost, where is spend going, why are resources untagged | **`/finops`** |
| Cost as one dimension of a PR review | `/platform-skills:pr-review` (cost mode points here for the tooling) |
| Writing or testing the Rego policy itself | `/platform-skills:opa` |
| Writing or testing the Kyverno policy itself | `/platform-skills:kyverno` |
| Right-sizing nodes and Spot strategy | `/platform-skills:karpenter` |
| Capacity planning | `/platform-skills:product` |

## Tag enforcement in four layers

One layer is never enough: each misses a path the next one catches.

| Layer | Mechanism | Misses |
|---|---|---|
| 1. Terraform provider | `default_tags` from a validated `required_tags` variable | Resources outside Terraform; resources whose own `tags` override a default with an empty value |
| 2. CI | Conftest on `terraform show -json` output, checking `tags_all` (or `tags`) of every created or updated `aws_*` resource | Anything not deployed through that pipeline |
| 3. AWS account | AWS Config `REQUIRED_TAGS` (up to six keys, `tag1Key`…`tag6Key`) | Resource types the rule does not support, and any type the Config recorder is not recording; it also detects after the fact, so pair it with remediation or a report. Cover the gap with the Resource Groups Tagging API or Cost Explorer's untagged-spend view |
| 4. Kubernetes | Kyverno `ValidatingPolicy` on namespaces (and workloads if you allocate by workload) | Cloud resources |

Keep the key list identical in all four. Start the Kyverno policy in `Audit`; promote to `Deny` once PolicyReports show zero violations (`/platform-skills:kyverno`).

AWS Organizations tag policies and service control policies can enforce tags at creation time across accounts; they are the next step when Config detection is not enough, and they belong to the account-level governance owner.

## Cost of a change

No pricing service is called. Work from the plan:

```bash
terraform plan -out tfplan && terraform show -json tfplan > plan.json
```

1. From `resource_changes`, list every resource that is created, updated, replaced or deleted, with the fields that set its price (type, size, storage, region, count).
2. Look up each unit price on the cloud provider's public price page, or in a price list or billing export the user supplies. Note the page and the date.
3. Show a table: resource, before per month, after per month, difference, price source. Use 730 hours per month.
4. Mark a price that could not be found as unknown and leave it out of the total.

Show the table to the user. Post it to a pull request only if they ask.

Read the estimate as a direction, not an invoice: usage-based costs (data transfer, requests, Lambda invocations) depend on usage you have not described.

## In-cluster allocation (OpenCost)

OpenCost reads usage from Prometheus and prices it, then allocates cost by namespace, label, controller and pod. It needs a Prometheus that scrapes the cluster (`opencost.prometheus.internal` for an in-cluster service, `external.url` otherwise). Set `opencost.exporter.defaultClusterId` per cluster so multi-cluster data stays separable. Allocation by label only works if the labels exist, which is what layer 4 enforces.

## Rollback

| Change | Rollback |
|---|---|
| A tag rule blocks a legitimate change | Fix the tags in the change; if the rule itself is wrong, revert it in Git. Never bypass the gate for one PR |
| Kyverno promoted to `Deny` too early | Set `validationActions` back to `[Audit]` |
| OpenCost misbehaves | Revert or suspend its HelmRelease; it is read-only and affects no workload |
