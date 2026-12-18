# Project Delivery

**Run any project from charter to close-out: RACI, risk registers, earned value, agile and Kanban, status reporting and change control.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Project management). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

## What's inside

```
project-delivery/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/agile-kanban.md` | Agile essentials |
| `references/change-control.md` | Change control |
| `references/charter.md` | One-page project charter |
| `references/closeout-lessons.md` | Close-out and lessons learned |
| `references/earned-value.md` | Earned value management |
| `references/frameworks-volatile.md` | Frameworks — current editions (checked December 2026) |
| `references/planning-wbs.md` | Planning |
| `references/risk-register.md` | Risk register |
| `references/sources.md` | Sources |
| `references/stakeholders-raci.md` | Stakeholders and RACI |
| `references/status-reporting.md` | Status reporting |

| Script | What it does |
|---|---|
| `scripts/evm.py` | Earned value management metrics: CV, SV, CPI, SPI, EAC, ETC, VAC, TCPI. |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/project-delivery ~/.claude/skills/project-delivery
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/project-delivery .claude/skills/project-delivery
```

**Claude.ai / Claude desktop app**: download [`dist/project-delivery.skill`](dist/project-delivery.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Write a one-page charter for this project.

> Build a RACI for our team of five.

> CPI is 0.83 and SPI 0.875 — what does it mean?

> Turn these worries into a proper risk register.

> Draft this week's status report.

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 SaifMHAlrefay
