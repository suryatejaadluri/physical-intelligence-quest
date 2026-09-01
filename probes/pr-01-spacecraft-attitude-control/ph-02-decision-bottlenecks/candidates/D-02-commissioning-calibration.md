# PR-01 / D-02 — Commissioning and Calibration

**Current verdict:** Retain for practitioner correction; nominal commissioning is already heavily automated.

**Deep evidence:** [Commissioning and calibration evidence packet](../research/D-02-commissioning-calibration-evidence.md)

## Normalized decision

During on-orbit commissioning or later pointing-performance drift, an ADCS/GNC engineer compares flight telemetry with simulation, calibration models, performance budgets, and component expectations; then chooses calibration updates, parameter changes, additional maneuvers, or acceptance tests. The decision affects time-to-service, pointing quality, customer readiness, and engineering effort over days to weeks.

## Evidence status

- **Observed:** Current spacecraft roles at Loft Orbital, Lynk, and NewOrbit explicitly include on-orbit calibration, performance reconciliation, telemetry deviation analysis, corrective recommendations, commissioning, troubleshooting, and common guidance across missions.
- **Inferred:** Multi-platform or constellation operators may repeat this workflow often enough for tooling to matter.
- **Unknown:** Exact cadence, time lost, internal scripts, data portability across buses, and whether an economic owner would fund improvement.

## Existing baseline

Performance budgets, deterministic configuration/version compatibility checks, calibration campaigns, parameter estimation, SIL/HIL simulation, Monte Carlo analysis, vendor support, custom notebooks, plots, checklists, and engineering review.

The candidate is only interesting where evidence is fragmented across telemetry, configuration, models, tests, and incident history, and where a system can recommend a discriminating maneuver or parameter update more reliably than existing scripts.

## Probe access

- Basilisk can generate biases, actuator differences, sensor errors, and pointing-performance traces.
- A synthetic commissioning case could test whether a system identifies model mismatch and proposes the next calibration maneuver.
- **Boundary:** Public evidence currently does not provide a realistic commissioning log, acceptance workflow, or economic baseline.

## Hard-gate status

| Gate | Status | Missing evidence |
|---|---|---|
| Bounded decision | Needs narrowing | One calibration decision |
| Consequence | Plausible | Quantified delay/performance cost |
| Recurrence | Stronger hypothesis | Practitioner-confirmed cadence |
| Human-owned uncertainty | Plausible | Current automation boundary |
| Baseline/evaluation | Weak-to-medium | Real acceptance metric and trace |
| Specific AI edge | Unresolved | Advantage over estimation/scripts |
| Plausible judge role | Pass | Current ADCS technical-authority roles |
| Willing validator | Fail so far | Named practitioner who agrees to score it |
| Economic owner | Fail so far | Named accountable buyer and delay cost |

## Next evidence request

Ask a commissioning engineer for the last pointing-performance discrepancy: expected versus observed behavior, evidence reviewed, maneuver chosen, acceptance threshold, number of iterations, and what consumed the most calendar time.
