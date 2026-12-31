# workflow +standup-report

> **PREREQUISITE:** Read `gws-shared.md` in this folder for auth, global flags, and security rules.

Today's meetings + open tasks as a standup summary

## Usage

```bash
gws workflow +standup-report
```

## Flags

| Flag | Required | Default | Description |
|------|----------|---------|-------------|
| `--format` | — | — | Output format: json (default), table, yaml, csv |

## Examples

```bash
gws workflow +standup-report
gws workflow +standup-report --format table
```

## Tips

- Read-only — never modifies data.
- Combines calendar agenda (today) with tasks list.

## See Also

- [gws-shared](gws-shared.md) — Global flags and auth
- gws-workflow — All cross-service productivity workflows commands
