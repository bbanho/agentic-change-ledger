# risks.md — CHG-NEXUS-ENERGY

## R1 — Limiares fixos geram falsos positivos
- Probabilidade: média
- Impacto: baixo
- Mitigação: Φ é alerta, não bloqueio; limiares calibrados no primeiro run real.

## R2 — Divisão por zero em density para grafos pequenos
- Probabilidade: alta
- Impacto: baixo
- Mitigação: validar node_count > 0 antes de calcular; adicionar clamp/epsilon.

## R3 — Persistência ausente quebra replay
- Probabilidade: média
- Impacto: alto
- Mitigação: REQ-PHI-005 exige queryável; validar em TASK-PHI-003.
