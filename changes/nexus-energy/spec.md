# Spec — CHG-NEXUS-ENERGY

Requirements are not tasks. A requirement states what must be true; tasks describe how agents change files.

---

## REQ-PHI-001 — Cálculo determinístico de Φ por run_id

Given a run_id and graph metrics already available from ingestion,
when compute_phi is invoked,
then it must return a deterministic EnergyResult with phi, delta_entropy_transport, delta_mi_memory_transport, delta_density, chaos_alert, thermal_death_alert.

Acceptance:
- AC-001
- AC-004

Evidence:
- Determinism test: same inputs → identical output.
- Unit tests for normal, chaos, thermal fixtures.

---

## REQ-PHI-002 — Alerta de caos por entropia do transporte

Given compute_phi has been executed,
when delta_entropy_transport >= chaos_threshold,
then chaos_alert must be true and the run must be marked unhealthy but not blocked.

Acceptance:
- AC-002

Evidence:
- Chaos fixture test.
- Evidence table showing alert flag set.

---

## REQ-PHI-003 — Alerta de morte térmica por mutual information

Given compute_phi has been executed,
when delta_mi_memory_transport < thermal_death_threshold,
then thermal_death_alert must be true and the run must be marked unhealthy but not blocked.

Acceptance:
- AC-003

Evidence:
- Degenerate fixture test.
- Evidence table showing alert flag set.

---

## REQ-PHI-004 — Replay determinístico

Given a previous EnergyResult was stored for run_id,
when compute_phi is re-executed with the same frozen inputs,
then the new EnergyResult must equal the previous one byte-for-byte.

Acceptance:
- AC-004

Evidence:
- Idempotency test with serialized JSON comparison.

---

## REQ-PHI-005 — Persistência mínima obrigatória

Given compute_phi has been executed,
when the result is stored,
then at least run_id, phi, alert flags, and payload hash must be persisted in a queryable store.

Acceptance:
- AC-001

Evidence:
- SQL/query output showing persisted row.
- context.lock.json contains the query used.
