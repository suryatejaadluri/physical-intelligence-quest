# PR-01 / D-01 — Fault Diagnosis and Safe Reconfiguration

**Current verdict:** Provisional conversation-magnet preference because of founder return-pull; D-01 is not an evidence winner or product claim.

**Deep evidence:** [Fault diagnosis evidence packet](../research/D-01-fault-diagnosis-evidence.md)

## Normalized decision

When attitude or rate error grows unexpectedly and actuator response disagrees with the model, an ADCS V&V engineer or mission operator interprets estimator residuals, wheel speed, commanded and achieved torque, current, temperature, and sensor validity; then chooses whether to isolate a component, run a safe discriminating test, or enter a degraded configuration. The decision affects recovery time, pointing availability, redundancy, and mission safety over hours to days.

## Evidence status

- **Observed:** Hubble, Kepler, Voyager, and other spacecraft recovery accounts show people interpreting ambiguous telemetry, sequencing tests, choosing fallback hardware, and approving recovery.
- **Inferred:** A similar workflow may recur in commercial small-satellite integration, commissioning, and fleet operations.
- **Unknown:** Frequency, operator-hours, financial consequence, current vendor tooling, and purchasing owner.

## Existing baseline

- Onboard FDIR, safe modes, limit checks, sensor voting, fault trees, procedures, plots, simulation, and specialist review.
- NASA Livingstone/HyDE-style and ESA AFDIR-style model-based diagnosis, active probing, and recovery selection are prior art.
- Existing AI anomaly and root-cause tools are already operational in parts of mission operations.

The candidate is only interesting if current agents make physical diagnostic models materially cheaper to build and maintain, integrate changing configuration/procedures/history, or reason usefully when the encoded model is incomplete.

## Probe access

- **Observed:** Basilisk exposes repeatable reaction-wheel power, friction, control-bit, sensor, and disturbance fault scenarios with simulated telemetry.
- **Possible evaluation:** blinded trace → fault/component diagnosis → isolate, abstain, or request one discriminating check → comparison with a deterministic residual rule.
- **Boundary:** A simulator result would test representation and evaluator design, not flight generalization or market value.

## Hard-gate status

| Gate | Status | Missing evidence |
|---|---|---|
| Bounded decision | Provisional pass | Practitioner wording |
| Consequence | Historical pass | Commercial magnitude |
| Recurrence | Unresolved | Recent commercial cases |
| Human-owned uncertainty | Provisional | Current FDIR/tool boundary |
| Baseline/evaluation | Strong simulated path | Real-case labels |
| Specific AI edge | Unresolved | Must beat purpose-built active diagnosis, not only residual rules |
| Plausible judge role | Pass | Current ADCS/mission-assurance roles |
| Willing validator | Fail so far | Named practitioner who agrees to score it |
| Economic owner | Fail so far | Named accountable buyer and cost |

## Next evidence request

Ask an ADCS V&V or mission-operations engineer for one de-identified historical case: observed channels, hypotheses considered, actions attempted, acceptance criterion, and which evidence was missing at the time.
