# Edgeless Skills — Deprecated

> **This repository is deprecated and archived.** All skills here have been
> consolidated into **[edgeless-stack](https://github.com/thedavidmurray/edgeless-stack)**,
> which is now the single canonical home for the Edgeless Labs skills catalog
> (92+ skills + memory/hooks/cron/templates infra).
>
> Use **edgeless-stack** for everything new. This repo is preserved for history.

## What moved where

The six skills that lived here are now in `edgeless-stack` at
`skills/domains/<name>.md` (single-file format, see that repo's
`skills/_manifest.md` for the full index):

| Skill (here) | Now in `edgeless-stack` | Domain |
|---|---|---|
| `deep-technology-research` | `skills/domains/deep-technology-research.md` | knowledge |
| `dispatch-handoff` | `skills/domains/dispatch-handoff.md` | product |
| `hermes-agent` | `skills/domains/hermes-agent.md` | kernel |
| `system-health` | `skills/domains/system-health.md` | tooling |
| `telegram-ops-alerting` | `skills/domains/telegram-ops-alerting.md` | tooling |
| `soul-extraction` | `skills/domains/soul-extraction.md` | knowledge |

## Format change

The skills were converted from the agentskills.io dir-per-skill format used
here (`skills/<category>/<name>/SKILL.md` + per-skill `triggers`) to the
edgeless-stack single-file format (`skills/domains/<name>.md` with
`metadata.{tags,tier,domain}` + `when_to_apply`). Body content was preserved
verbatim during the move.

## License

MIT — Edgeless Labs.
