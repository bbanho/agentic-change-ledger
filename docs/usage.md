# Agentic Change Ledger — Usage Guide

## Human brief format

The human should only provide what only a human can decide:

```md
# Intent
I want to prove or deliver X.

# Constraints
Do not violate Y.

# Convincing evidence
I will believe this is done when Z is true and measured.
```

## Conductor responsibilities

The conductor uses strong reasoning to produce:

- `change.yaml`
- `proposal.md`
- `spec.md`
- `context.lock.json`
- task packets
- wave plan

It does not implement production code.

## Fast coder responsibilities

The fast coder receives a single task packet and disposable context. It returns:

- patch or committed diff;
- `output.md`;
- `evidence.md`;
- unresolved risks.

It does not make architecture decisions or expand scope.

## Reviewer responsibilities

The reviewer checks:

- spec compliance;
- architecture compliance;
- forbidden paths;
- security issues;
- real evidence quality.

## Integrator responsibilities

The integrator merges by wave order, preferring small patches and evidence-backed tasks.

## Durable vs disposable memory

| Artifact | Durable? | Location |
|---|---:|---|
| Human intent | yes | `change.yaml` / `proposal.md` |
| Requirements | yes | `spec.md` |
| Prompt text | log only | `tasks/<id>/prompt.md` |
| Agent chain-of-thought | no | do not store |
| Decisions | yes | `decisions.md` or ADR |
| Evidence | yes | `evidence.md` |
| Context lock | yes | `context.lock.json` |
| Raw run logs | optional | `runs/` |
