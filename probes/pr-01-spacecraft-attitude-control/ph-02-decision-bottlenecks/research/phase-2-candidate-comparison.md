# PR-01 / PH-02 — Candidate Comparison

**Research synthesis:** 2026-09-01

**Phase status:** Active at the founder/correction gate

**Current decision:** D-01 and D-02 are evidence-level peers. D-01 is the provisional conversation-magnet preference because it creates stronger founder return-pull; no product, novelty, or market claim has been earned.

## Locked question

Which human-owned decision above the autonomous spacecraft attitude-control loop is consequential, recurring, evaluable, accessible enough for a one- or two-day technical test, and plausibly better served by current AI than by rules, estimation, search, or optimization?

## What the search changed

The broad “AI for satellite operations” surface is already occupied:

- fast attitude control and anticipated fault containment are autonomous;
- commercial mission-control platforms automate routine fleet workflows;
- Planet has automated nominal fleet commissioning;
- ESA already operates search/correlation, telemetry forecasting, and LLM-assisted root-cause tools;
- estimation, simulation, fault trees, dependency matrices, model-based/Bayesian active diagnosis, recovery planning, and constrained optimization are strong incumbents.

The surviving boundary is narrower:

> When routine automation encounters a model–reality mismatch, can a current agent make model-based diagnosis materially cheaper to construct and maintain, combine it with changing procedures/configuration/history, and choose a safe evidence-producing action when the encoded model is incomplete?

That is a plausible expression of the broader quest. It is not yet a company.

## Hard-gate comparison

| Gate | D-01: ambiguous fault / next safe test | D-02: calibration release / next evidence | D-03: momentum trade-off |
|---|---|---|---|
| Bounded decision | **Weak pass**; synthesized pending correction | **Pass** | **Pass** |
| Physical/economic consequence | **Pass** | **Pass** | **Pass** |
| Commercial recurrence | **Weak pass** | **Weak** for off-nominal cases | **Weak pass**; human cadence varies |
| Human-owned gap | **Weak pass** after routine FDIR | **Weak** after automated nominal commissioning | **Weak**; much is automatable with optimization |
| Strong baseline | **Pass** | **Pass** | **Pass** |
| Public falsifiable test | **Weak pass** via Basilisk | **Pass synthetic / weak real** | **Pass** via Basilisk/BSK-RL |
| Specific AI edge | **Very weak but testable**; active diagnosis is prior art | **Weak but testable** | **Fail** for the core action |
| Plausible technical-judge role | **Found** | **Found** | **Found** |
| Confirmed willing validator | **Fail so far** | **Fail so far** | **Fail so far** |
| Named economic owner/budget | **Fail so far** | **Fail so far** | **Fail so far** |
| Current verdict | **Provisional founder preference** | **Evidence peer; retain** | **Park** |

## Candidate verdicts

### D-01 — provisional conversation-magnet preference

The strongest evidence for a human-owned gap is after known FDIR and safe mode fail to explain or resolve the behavior. Airbus documented one AOCS anomaly recurring on four constellation spacecraft; current Spire and Loft roles still own fleet anomaly investigation and recovery judgment; Axelspace lost one satellite's availability after a 2024 attitude-control malfunction and later terminated it after a separate 2026 two-wheel failure.

Generic anomaly detection or LLM root-cause summarization is not the wedge. Nor are hypothesis tracking and active test selection new: NASA's Remote Agent/Livingstone and HyDE, spacecraft active-diagnosis literature, and ESA AFDIR already cover substantial parts of that loop. The narrower claim worth falsifying is:

> Given two or more observationally confounded physical causes, can a current agent build or update the diagnostic harness with less engineering effort, join the physical model with changing procedures/configuration/history, and remain useful under model incompleteness—while matching the safety of a purpose-built active-diagnosis planner?

Public evidence does not make D-01 technically or commercially stronger than D-02. It is preferred only as a one-day conversation object because the ambiguous physical-failure puzzle currently creates stronger founder return-pull. Practitioner correction may reverse that choice.

Full evidence: [D-01 fault diagnosis packet](D-01-fault-diagnosis-evidence.md).

### D-02 — evidence peer; retain for practitioner correction

Commissioning is recurrent and economically connected to first light and service readiness. Planet's nominal flow, however, is already highly automated, and mature least-squares, Kalman, Gauss–Newton, residual, observability, simulation, and HIL baselines exist.

The surviving question is off-nominal:

> After a calibration maneuver, should the engineer accept and upload, repeat, choose a different data window or maneuver, or abstain because telemetry, model, or configuration evidence conflicts?

This may fit the founder's interest in experimental design, but public evidence does not establish the frequency of these exception decisions or an AI edge over deterministic observability and optimal experiment design.

Full evidence: [D-02 commissioning and calibration packet](D-02-commissioning-calibration-evidence.md).

### D-03 — park

Momentum management can materially affect fuel, mission lifetime, and science yield. The core action is nevertheless well matched to threshold rules, high-fidelity prediction, MPC, search, and constrained optimization. ESA has already demonstrated onboard convex optimization for constrained attitude guidance.

Reopen only if a practitioner identifies a recurring case where planners reject the optimizer because telemetry or model assumptions are wrong. That exception would likely become D-01 or D-02 model-reality reconciliation rather than a standalone scheduling product.

Full evidence: [D-03 momentum packet](D-03-momentum-constraints-evidence.md).

## Why PH-02 remains open

Public research has reached its useful limit. It established the decision shapes, consequences, automation boundary, baselines, and synthetic test routes. It did not establish:

1. annual incident/exception cadence in a target commercial fleet;
2. engineer-hours or calendar delay attributable to diagnosis and evidence selection;
3. a public action-to-outcome replay with physical semantics;
4. a willing practitioner who recognizes and will score the decision;
5. a named budget owner or buy-versus-build path;
6. an acceptable route through proprietary telemetry/configuration, spacecraft-safety, and export-control constraints.

More generic web searching is unlikely to answer those questions. They require a small boundary object and practitioner correction.

## Next earned move

Prepare, but do not overinterpret, one D-01 conversation magnet:

`confounded Basilisk trace -> ranked physical hypotheses -> one safe discriminating test -> predicted response -> simulated outcome -> comparison with model-based active-diagnosis and runbook baselines`

Before implementation, PH-03 must predeclare:

- two or three confounded fault families;
- exact telemetry and configuration inputs;
- allowed diagnostic actions and abort constraints;
- deterministic and model-based active-diagnosis baselines;
- unsafe-action and abstention metrics;
- success and kill thresholds;
- one named technical correction route;
- the exact request for one de-identified real case.

The artifact earns nothing commercially unless a practitioner corrects the decision or permits a real replay.

## Founder synthesis gate

Before changing the active phase, the founder should interrogate the two surviving mechanisms:

1. **Ambiguous failure:** What physical evidence would distinguish actuator degradation, sensor error, external disturbance, and configuration mismatch?
2. **Calibration mismatch:** What new maneuver or data window makes a hidden bias, misalignment, thermal effect, or version mismatch observable?
3. Which of those puzzles creates genuine return-pull after seeing the incumbent baseline and boring residue?

If D-01 still pulls, authorize it as a one-day technical conversation magnet while keeping PH-02 open for practitioner correction; do not interpret that founder choice as evidence that D-01 wins. Keep D-02 as the first practitioner contrast question. Do not reopen D-03 without new external evidence.
