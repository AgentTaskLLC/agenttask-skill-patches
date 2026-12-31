# Longer Unattended Runs (Optional)

This is not needed for normal use. By default the assistant works turn by turn and reports back. Use this page only when the user has asked for research to continue while they are away.

## Agree First

Ask the user for, and write into `research-state.yaml` under `limits`:

| Limit | Example |
|---|---|
| Interval | every 60 minutes |
| End | 08:00 tomorrow, or after 12 experiments, whichever comes first |
| Budget | this computer only, nothing paid |
| May do without asking | edit files in this project folder, run the agreed experiment scripts, commit locally |
| Must wait for the user | paid or cloud jobs, installs, large downloads, pushing, sending messages, changing the question, writing the paper |

Show the exact recurring prompt you will use and wait for a clear yes.

## Set Up the Check-in

Use whatever recurring prompt feature the user's assistant has (in Claude Code this is `/loop`). Example prompt, with the user's own interval and end:

```
/loop 60m Continue autoresearch until 08:00 or 12 experiments. Read research-state.yaml (including limits) and findings.md. If a limit is reached, stop the loop and write a report in to_human/. Otherwise check: is the current experiment done? Are there errors? Is progress stalling? If on track, continue. If something needs a decision or approval, note it and wait.
```

Tell the user how to stop it.

## What Happens on Each Check-in

1. **Read state** — `research-state.yaml` and `findings.md` to remember where you are and what you've learned
2. **Check limits** — end reached, budget used, or the user said stop: end the loop and report
3. **Check health** — is the current experiment running? Did it error? Is training diverging?
4. **If on track** → continue whatever you were doing (don't restart or re-plan)
5. **If stuck or broken** → step back and diagnose; if it needs the user, write the question down and wait
6. **If the last experiment finished** → pick the next hypothesis, if it fits the limits

### When Experiments Run Longer Than the Interval

This is normal and expected. At the next check-in:
- Check if the experiment finished
- If still running: monitor for errors, do lightweight work (update notes, search papers)
- Don't restart or duplicate the experiment

### Context Recovery

Your primary memory between check-ins is `research-state.yaml` and `findings.md`. Keep them updated after every experiment and reflection. If you lose context, read both files plus `research-log.md` to reconstruct where you are.

## Progress Reports

Save reports in `to_human/` and tell the user the path. Do not send them through a messaging app unless the user has asked for that and named the channel.

## Research State as Ground Truth

| File | Purpose | Update Frequency |
|---|---|---|
| `research-state.yaml` | Machine-readable state | After every experiment and reflection |
| `research-log.md` | Decision timeline | After every significant action |
| `findings.md` | Narrative understanding + project memory | After every outer loop |
| `experiments/*/results/` | Raw experimental data | After every experiment |

The check-in is just the trigger. The workspace files are the memory. Keep them current.
