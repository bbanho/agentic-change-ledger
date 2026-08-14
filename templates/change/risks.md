# Risks — CHG-EXAMPLE

| ID | Risk | Impact | Mitigation | Status |
|---|---|---|---|---|
| R-001 | Agent edits files outside task scope | Architectural drift | `allowed_paths` / `forbidden_paths` enforced in task review | open |
| R-002 | Task marked done without real command output | False confidence | Evidence required before merge | open |
| R-003 | Context changes mid-wave | Inconsistent agent outputs | `context.lock.json` is frozen before execution | open |
