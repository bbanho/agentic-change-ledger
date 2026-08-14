# Spec — CHG-EXAMPLE

Requirements are not tasks. A requirement states what must be true; tasks describe how agents change files.

---

## REQ-001 — First required behavior

Given some relevant system state,
when an action occurs,
then the system must produce the required observable behavior.

Acceptance:

- AC-001

Evidence:

- Focused test output.
- Diff summary showing the implementation path.

---

## REQ-002 — Second required behavior

Given the change has been applied,
when it is exercised repeatedly or under edge conditions,
then it must remain correct and reproducible.

Acceptance:

- AC-002

Evidence:

- Idempotency/regression test output.
- Verification command output.
