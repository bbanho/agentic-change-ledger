# Agentic Change Ledger

A minimal, auditable operating system for AI-assisted software changes.

It turns a human brief into a versioned **Change Ledger** with traceability from:

```text
intent → requirement → task → agent prompt → diff → tests → evidence → decision
```

The goal is not more documentation. The goal is to make planning, parallel execution, review, and merge governance executable by humans and agents.

## Core pattern

```text
changes/<change-id>/
├── change.yaml
├── proposal.md
├── spec.md
├── waveplan.md
├── context.lock.json
├── decisions.md
├── risks.md
├── evidence.md
├── tasks/
│   └── <task-id>/
│       ├── task.yaml
│       ├── prompt.md
│       ├── context.md
│       ├── output.md
│       ├── evidence.md
│       ├── review.md
│       └── handoff.patch
├── waves/
│   └── wave-01.yaml
└── runs/
    └── <timestamp>-<agent>/
```

## Operating principles

1. **No operational artifact lives only in chat.**
2. **Prompts are derived artifacts, not the source of truth.**
3. **Fast coding agents use disposable memory.**
4. **Architecture, decisions, evidence, and context locks are durable.**
5. **No task is done without evidence.**
6. **No fast agent decides architecture.**
7. **No context is injected unless it is frozen in `context.lock.json`.**
8. **Parallel work is governed by precomputed waves and worktree boundaries.**

## Roles

| Role | Model class | Memory | Responsibility |
|---|---|---|---|
| Human | n/a | durable intent | goal, constraints, evidence that convinces |
| Conductor | strong reasoning | session/context aware | spec, task graph, wave plan, context lock |
| Coder | fast precise | disposable | isolated implementation task |
| Reviewer | strong reasoning | task-local | spec compliance, architecture compliance, security |
| Verifier | strong reasoning/tooling | task/change-local | real command evidence and acceptance matrix |
| Integrator | strong reasoning | change-local | wave merge, conflict handling, final ledger update |

## Quick start

1. Copy `templates/change/` into your repo as `changes/<change-id>/`.
2. Fill `change.yaml` from the human brief.
3. Write requirements in `spec.md`.
4. Lock repo context in `context.lock.json`.
5. Split tasks under `tasks/<task-id>/`.
6. Calculate waves under `waves/`.
7. Run agents per task/worktree.
8. Merge only tasks with `evidence.md` and `review.md` passing.

## Suggested workflow

```mermaid
flowchart TD
  A[Human brief] --> B[Conductor]
  B --> C[change.yaml]
  B --> D[spec.md]
  B --> E[context.lock.json]
  B --> F[task graph]
  F --> G[wave planner]
  G --> H1[Task worktree A]
  G --> H2[Task worktree B]
  H1 --> I1[Fast coder]
  H2 --> I2[Fast coder]
  I1 --> J[Evidence]
  I2 --> J
  J --> K[Strong reviewer/verifier]
  K --> L[Integrator]
  L --> M[decisions.md / ADR / knowledge base]
```

## Repository contents

- `templates/change/`: canonical change ledger template.
- `schemas/`: JSON Schemas for machine validation.
- `scripts/validate-ledger.py`: lightweight structural validator.
- `AGENTS.md`: operational contract for AI agents using this repository.

## Status

Initial consolidation of the agentic planning and execution pattern. This repo is intentionally small: it should be copied into product repositories, not become a heavy framework.
