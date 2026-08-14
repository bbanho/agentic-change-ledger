# Context Packet — TASK-001

This file is compiled by the conductor from `context.lock.json`, ADRs, code search, and prior verified knowledge.

## Required reading

| Path | Reason | Symbols |
|---|---|---|
| `src/example.ts` | Existing implementation touched by this task | `ExampleService` |

## Architecture constraints

- Do not violate ADR-0000.
- Do not introduce secrets or environment-specific values.
- Do not expand task scope beyond `task.yaml`.

## Similar changes

| Reference | Reason |
|---|---|
| `commit:placeholder` | Example prior implementation pattern |

## Risk hints

- Avoid broad rewrites.
- Keep tests focused on linked acceptance criteria.
- Do not edit forbidden paths.
