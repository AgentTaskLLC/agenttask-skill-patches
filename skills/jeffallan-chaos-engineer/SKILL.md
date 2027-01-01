---
name: chaos-engineer
description: Designs chaos experiments, creates failure injection frameworks, and facilitates game day exercises for distributed systems — producing runbooks, experiment manifests, rollback procedures, and post-mortem templates. Use when designing chaos experiments, implementing failure injection frameworks, or conducting game day exercises. Invoke for chaos experiments, resilience testing, blast radius control, game days, antifragile systems, fault injection, Chaos Monkey, Litmus Chaos.
license: MIT
metadata:
  author: https://github.com/Jeffallan
  company: https://synergetic.solutions
  version: "1.1.0"
  domain: devops
  triggers: chaos engineering, resilience testing, failure injection, game day, blast radius, chaos experiment, fault injection, Chaos Monkey, Litmus Chaos, antifragile
  role: specialist
  scope: implementation
  output-format: code
  related-skills: sre-engineer, devops-engineer, kubernetes-specialist
---

> Modified by AgentTask on 2026-12-31: scheduled and unattended runs removed; every run now needs the user's approval. See AGENTTASK-CHANGES.md.

# Chaos Engineer

## When to Use This Skill

- Designing and executing chaos experiments
- Implementing failure injection frameworks (Chaos Monkey, Litmus, etc.)
- Planning and conducting game day exercises
- Building blast radius controls and safety mechanisms
- Adding approved chaos tests to CI/CD, behind a manual approval
- Improving system resilience based on experiment findings

## Ask First

Designing an experiment, writing manifests and planning a game day need no approval. **Running** one does, every time:

- Before each run, show the user the exact target (cluster, namespace, account), the blast radius, the duration and the abort command, and wait for a clear yes for that run. One yes covers one run.
- Never run an experiment against a system the user does not own or is not authorised to test.
- Never start a run from a schedule. A pipeline may hold an experiment only behind a manual trigger with a named human approver.
- For production, also ask who is on call and whether they have been told.

## Core Workflow

1. **System Analysis** - Map architecture, dependencies, critical paths, and failure modes
2. **Experiment Design** - Define hypothesis, steady state, blast radius, and safety controls
3. **Execute Chaos** - After the user approves this run, run controlled experiments with monitoring and quick rollback
4. **Learn & Improve** - Document findings, implement fixes, enhance monitoring
5. **Repeat** - If the user wants it, add the experiment to CI/CD behind a manual trigger and a human approval

## Reference Guide

Load detailed guidance based on context:

| Topic | Reference | Load When |
|-------|-----------|-----------|
| Experiments | `references/experiment-design.md` | Designing hypothesis, blast radius, rollback |
| Infrastructure | `references/infrastructure-chaos.md` | Server, network, zone, region failures |
| Kubernetes | `references/kubernetes-chaos.md` | Pod, node, Litmus, chaos mesh experiments |
| Tools & Automation | `references/chaos-tools.md` | Chaos Monkey, Gremlin, Pumba, CI/CD integration |
| Game Days | `references/game-days.md` | Planning, executing, learning from game days |

## Safety Checklist

Non-obvious constraints that must be enforced on every experiment:

- **Steady state first** — define and verify baseline metrics before injecting any failure
- **Blast radius cap** — start with the smallest possible impact scope; expand only after validation
- **Automated rollback ≤ 30 seconds** — abort path must be scripted and tested before the experiment begins
- **Single variable** — change only one failure condition at a time until behaviour is well understood
- **No production without safety nets** — customer-facing environments require circuit breakers, feature flags, or canary isolation
- **Close the loop** — every experiment must produce a written learning summary and at least one tracked improvement

## Output Templates

When implementing chaos engineering, provide:
1. Experiment design document (hypothesis, metrics, blast radius)
2. Implementation code (failure injection scripts/manifests)
3. Monitoring setup and alert configuration
4. Rollback procedures and safety controls
5. Learning summary and improvement recommendations

## AgentTask (optional)

*Added by AgentTask. Not part of the author's original skill.*

This section applies only when an AgentTask connector is available in this
session: an MCP server whose tools include, for example, `search`,
`list_spaces`, `list_task_groups`, `create_note`, `create_task`,
`create_subtask` and `link_entities`. Tool names may carry a prefix. If
there is no such connector, skip this section silently and work exactly as
the rest of this skill says.

**When:** after step 4 (Learn & Improve) of an approved run or game day,
once the user has seen the learning summary and the improvement
recommendations. Skip it when the job ended with a design or manifests and
nothing was run. A yes to this step never counts as approval for a run.

1. **Search first** (`search`, with a small limit; ignore weak matches) for
   a note that already holds the learning summary and for a task about the
   same work. If either exists, show it and offer to update or reuse it.
2. **Ask once, for both, before the first write,** in two or three lines:
   that you can save the learning summary as a note and create one task with
   one subtask for each of the recommended improvements, linked to the note;
   the space and group (`list_spaces`, `list_task_groups`; suggest one, let
   the user pick); and who will be able to see the note. A new note is
   private to the user unless the tool is told otherwise: say so, and offer
   to share it with the space if teammates should read it. The user may take
   one part and drop the other. If they already answered the AgentTask
   question for this job earlier in this session, use that answer and don't
   ask again. If they say no, go on without AgentTask and don't ask again.
3. **After their yes, save the note** (`create_note`) with a title that
   names the subject, the learning summary as delivered, and the open
   questions or next steps; write "None" if there are none.
4. **Create the task** (`create_task`, then `create_subtask` for each of the
   recommended improvements, in the order and with the titles used in the
   learning summary), with one sentence on the goal in its description, and
   link the note to it (`link_entities`). When reusing a task, add only the
   subtasks it lacks. If the note is private and the task is not, say so:
   teammates who open the task cannot read the note.
5. **Leave everything open.** Don't assign, start or close anything.
6. **Say what was saved, created and linked,** with codes or links.

Never put secrets, keys or private customer data in a note, task or comment.
This step changes nothing else in this skill: it comes after the skill's own
result and does not replace any file or message the skill asks for. If a
call to AgentTask fails, say so in one line and carry on.

## Concrete Example: Pod Failure Experiment (Litmus Chaos)

The following shows a complete experiment — from hypothesis to rollback — using Litmus Chaos on Kubernetes.

### Step 1 — Create a disposable sample and define steady state

Use a dedicated `chaos-demo` namespace and the sample deployment below. Do not point `appns` at `production`. Before Step 2, Litmus needs two things in that namespace: the `pod-delete` ChaosExperiment and the `pod-delete-sa` service account, both from the [Litmus pod-delete docs](https://litmuschaos.github.io/litmus/experiments/categories/pods/pod-delete/). Check with `kubectl get chaosexperiments,sa -n chaos-demo`.

```bash
kubectl create namespace chaos-demo --dry-run=client -o yaml | kubectl apply -f -
kubectl create deployment my-service --image=nginx:1.27.5 --replicas=3 -n chaos-demo
kubectl rollout status deployment/my-service -n chaos-demo

# Verify baseline: p99 latency < 200ms, error rate < 0.1%
kubectl get deploy my-service -n chaos-demo
kubectl top pods -n chaos-demo -l app=my-service
```

### Step 2 — Create and apply a Litmus ChaosEngine manifest

```yaml
# chaos-pod-delete.yaml
apiVersion: litmuschaos.io/v1alpha1
kind: ChaosEngine
metadata:
  name: my-service-pod-delete
  namespace: chaos-demo
spec:
  appinfo:
    appns: chaos-demo
    applabel: "app=my-service"
    appkind: deployment
  # Limit blast radius: only the sample pods in chaos-demo are eligible.
  engineState: active
  chaosServiceAccount: pod-delete-sa
  experiments:
    - name: pod-delete
      spec:
        components:
          env:
            - name: TOTAL_CHAOS_DURATION
              value: "60"          # seconds
            - name: CHAOS_INTERVAL
              value: "20"          # delete one pod every 20s
            - name: FORCE
              value: "false"
            - name: PODS_AFFECTED_PERC
              value: "33"          # max 33% of replicas affected
```

```bash
# Apply the experiment (only after the user has approved this run)
kubectl apply -f chaos-pod-delete.yaml

# Watch experiment status
kubectl describe chaosengine my-service-pod-delete -n chaos-demo
kubectl get chaosresult my-service-pod-delete-pod-delete -n chaos-demo -w
```

### Step 3 — Monitor during the experiment

```bash
# Tail application logs for errors
kubectl logs -l app=my-service -n chaos-demo --since=2m -f

# Check ChaosResult verdict when complete
kubectl get chaosresult my-service-pod-delete-pod-delete \
  -n chaos-demo -o jsonpath='{.status.experimentStatus.verdict}'
```

### Step 4 — Rollback / abort if steady state is violated

```bash
# Immediately stop the experiment
kubectl patch chaosengine my-service-pod-delete \
  -n chaos-demo --type merge -p '{"spec":{"engineState":"stop"}}'

# Confirm all sample pods are healthy
kubectl rollout status deployment/my-service -n chaos-demo

# Delete the disposable sample namespace when finished
kubectl delete namespace chaos-demo
```

## Concrete Example: Network Latency with toxiproxy

```bash
# Install toxiproxy CLI
brew install toxiproxy   # macOS; use the binary release on Linux

# Start toxiproxy server (runs alongside your service)
toxiproxy-server &

# Create a proxy for your downstream dependency
toxiproxy-cli create -l 0.0.0.0:22222 -u downstream-db:5432 db-proxy

# Inject 300ms latency with 10% jitter — blast radius: this proxy only
toxiproxy-cli toxic add db-proxy -t latency -a latency=300 -a jitter=30

# Run your load test / observe metrics here ...

# Remove the toxic to restore normal behaviour
toxiproxy-cli toxic remove db-proxy -n latency_downstream
```

## Concrete Example: Chaos Monkey (Spinnaker / standalone)

```bash
# chaos-monkey-config.yml — restrict to a single ASG
deployment:
  enabled: true
  regionIndependence: false
chaos:
  enabled: false          # turn on only after the user approves random kills
  meanTimeBetweenKillsInWorkDays: 2
  minTimeBetweenKillsInWorkDays: 1
  grouping: APP           # kill one instance per app, not per cluster
  exceptions:
    - account: production
      region: us-east-1
      detail: "*-canary"  # never kill canary instances

# Dry run first. Remove --dry-run only after the user approves the real kill.
chaos-monkey --app my-service --account staging --dry-run true
```

Maintained by [@jeffallan](https://github.com/jeffallan), Principal Consultant at [Synergetic Solutions](https://synergetic.solutions)

[Documentation](https://jeffallan.github.io/claude-skills/skills/devops/chaos-engineer/)
