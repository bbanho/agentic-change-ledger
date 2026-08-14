# Wave Plan — CHG-EXAMPLE

## Strategy

Execute independent work in precomputed waves to maximize parallelism while minimizing file conflicts and architectural drift.

## Wave 0 — Discovery / locking

Purpose:

- Freeze `context.lock.json`.
- Map relevant files and contracts.
- Calculate the task graph.
- Calculate expected conflict groups.

Outputs:

- `context.lock.json`
- `waves/wave-00.yaml`
- task packets under `tasks/`

No production code changes.

---

## Wave 1 — Foundations

Parallel tasks:

- TASK-001: first isolated, low-conflict task.

Merge policy:

- tests/evidence first;
- no scope expansion;
- no architecture decisions by fast coding agents.

---

## Wave 2 — Integration / verification

Tasks:

- independent review;
- full acceptance matrix;
- final evidence consolidation.
