# Agent Task — TASK-001

You are implementing one isolated task. Do not expand scope.

## Change

CHG-EXAMPLE — Example agentic change.

## Your task

Implement exactly the behavior required by `TASK-001` and its linked requirements.

## Source of truth

Read these first:

1. `../../change.yaml`
2. `../../spec.md`
3. `../../context.lock.json`
4. `task.yaml`
5. `context.md`

The prompt is derived from those artifacts. If this prompt conflicts with them, stop and report the conflict.

## Allowed files

See `task.yaml` → `scope.allowed_paths`.

## Forbidden files

See `task.yaml` → `scope.forbidden_paths`.

## Required process

1. Inspect relevant files from `context.lock.json`.
2. Write or update a focused failing test when applicable.
3. Run the focused test and capture the failure.
4. Implement the minimal code needed.
5. Run focused verification commands.
6. Run broader safety checks listed in `task.yaml` when feasible.
7. Write `output.md` and `evidence.md`.

## Output contract

Return:

- changed files;
- tests run;
- real command output summary;
- failures encountered;
- unresolved risks;
- evidence location.
