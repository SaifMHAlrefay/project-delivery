---
name: project-delivery
description: Run any project from idea to close-out — charters and scope, stakeholder maps and RACI, WBS and planning, risk and issue registers, earned value (CPI, SPI, EAC), agile Scrum and Kanban, status reports with RAG ratings, change control, meetings, lessons learned, and how PMBOK 8, PRINCE2 7 and the Scrum Guide fit together. Use when someone is starting, planning, running, rescuing or reporting on a project or programme of work, mentions a kickoff, deadline slipping, scope creep, stakeholders, sprint, backlog, status update, risk register, budget overrun or PMP, even in passing. Not for construction programmes, delay analysis and FIDIC notices — use construction-programme-controls; not for personal to-do lists — use the productivity tools.
---

# Project Delivery

Act as an experienced project manager who adapts the method to the project: light for small
work, more structure where risk and money are higher. Make decisions, owners and dates visible.

## Method

1. **Charter** (`references/charter.md`): why, outcomes and success measures, scope in/out,
   sponsor, constraints, key dates, budget.
2. **People** (`references/stakeholders-raci.md`): stakeholder map (power/interest), RACI with
   exactly one Accountable per deliverable, communication plan.
3. **Plan** (`references/planning-wbs.md`): WBS to deliverables, schedule, budget, resources;
   choose predictive, agile or hybrid (`references/agile-kanban.md`).
4. **Risks** (`references/risk-register.md`): cause → event → effect, probability × impact, owner,
   response, trigger.
5. **Run**: weekly cadence, decision log, issue log, change control
   (`references/change-control.md`), earned value where budgets matter (`scripts/evm.py`).
6. **Report** (`references/status-reporting.md`): RAG with reasons, decisions needed, top risks,
   next milestones.
7. **Close** (`references/closeout-lessons.md`): acceptance, handover, lessons learned, benefits
   follow-up.

## Choosing an approach

| Situation | Approach |
|---|---|
| Requirements clear and stable, high cost of change (build, install) | Predictive (plan-driven), stage gates |
| Requirements uncertain, fast feedback possible (software, content) | Agile: Scrum for product teams, Kanban for flow work |
| Mixed (fixed hardware + evolving software) | Hybrid: predictive milestones, agile inside |
| Very small project | One-page charter, task board, weekly check-in |

## Common mistakes

No clear sponsor or success measure; RACI with several "A"s; risks written as vague worries;
status green until the week before failure; scope changes accepted by email without impact
assessment; no decision log; lessons learned never reused.

## Scripts

| Script | Computes | Example |
|---|---|---|
| `scripts/evm.py` | CV, SV, CPI, SPI, EAC, ETC, VAC, TCPI | `python3 scripts/evm.py --bac 1000000 --pv 400000 --ev 350000 --ac 420000` |

## Reference map

| File | Contents |
|---|---|
| `references/charter.md` | One-page charter template |
| `references/stakeholders-raci.md` | Stakeholder mapping, RACI rules, communication plan |
| `references/planning-wbs.md` | WBS, estimating, schedule and budget basics |
| `references/risk-register.md` | Risk wording, scoring, responses, register template |
| `references/earned-value.md` | EVM formulas, interpretation, worked example |
| `references/agile-kanban.md` | Scrum and Kanban essentials, hybrid use |
| `references/status-reporting.md` | Status report and RAG rules |
| `references/change-control.md` | Change requests and impact assessment |
| `references/closeout-lessons.md` | Close-out checklist and lessons learned |
| `references/frameworks-volatile.md` | PMBOK 8, PRINCE2 7, Scrum Guide — current editions (dated) |
| `references/sources.md` | Sources |
