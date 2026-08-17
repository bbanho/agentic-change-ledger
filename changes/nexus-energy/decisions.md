# decisions.md — CHG-NEXUS-ENERGY

## DEC-NEXUS-Φ-001 — Termostato por run_id
- Data: 2026-08-17
- Decisão: Φ é calculado por run_id, não global.
- Motivo: Permite replay, auditoria por run e alerta seletivo.
- Consequências: cada run carrega seu próprio EnergyResult; consulta filtrada por run_id.
- Requisitos relacionados: REQ-PHI-001, REQ-PHI-004
- Tarefas vinculadas: TASK-PHI-001, TASK-PHI-003

## DEC-NEXUS-Φ-002 — Alerta, não bloqueio
- Data: 2026-08-17
- Decisão: Φ apenas marca unhealthy; não bloqueia ingestão.
- Motivo: Evitar parada de produção por limiar inicial calibrado com dados pequenos.
- Consequências: operador deve definir política de bloqueio separada.
- Requisitos relacionados: REQ-PHI-002, REQ-PHI-003
- Tarefas vinculadas: TASK-PHI-002, TASK-PHI-003
