# PR-01 / D-03 — Momentum and Constraint Trade-offs: Evidence Packet

**Research pass:** 2026-09-01

**Question:** Is reaction-wheel momentum management a recurring, consequential, still-human decision with a specific AI advantage over rules and optimization?

## Narrowed decision episode

When a planned attitude sequence will push reaction-wheel momentum toward a limit, a mission-planning or flight-dynamics engineer evaluates predicted momentum, candidate slews, spacecraft constraints, ground constraints, and science observations; then chooses whether and where to insert a momentum-lowering slew or unload. The choice affects propellant use, science time, control authority, and mission lifetime over the next planning cycle.

This is narrower than asking an AI to choose freely among imaging, charging, downlink, and desaturation. Those are mission-tasking decisions with a much larger state and buyer surface.

## Observed evidence

| Observation | What it establishes | Boundary |
|---|---|---|
| NASA's Lunar Reconnaissance Orbiter work says propulsive momentum unloads are its principal fuel use. Its process evaluates many candidate momentum-lowering slews against spacecraft, ground, and science constraints and then down-selects them. The work projects that saved fuel can extend the mission by years. [NASA LRO paper](https://ntrs.nasa.gov/api/citations/20240009215/downloads/LRO_Momentum_Management.pdf) | The decision can be physically and economically consequential, and at least one current operational process contains human analysis and down-selection. | One aging lunar science mission is not evidence of a commercial market or common workflow. |
| The same LRO paper says the planning process had been used since May 2023 and that future work would make it more efficient and transition it from analysis to an operational process. | The workflow is repeated rather than a one-off invention. | It also signals that ordinary software automation is already the natural next step. |
| ESA reports that convex optimization can plan constrained attitude guidance onboard, use more of the actuator envelope, produce faster slews, and increase time on target compared with heritage approaches. [ESA on-board attitude optimization](https://www.esa.int/Enabling_Support/Space_Engineering_Technology/Shaping_the_Future/Attitude_guidance_using_on-board_optimisation) | Complex attitude constraints are already tractable with conventional optimization. | This strongly weakens a generic AI-agent claim. |
| Spire markets smart scheduling, constellation optimization, automated fault recovery, and lights-out operation for fleets exceeding 100 satellites. [Spire Constellation Management Platform](https://spire.com/space-services/constellation-management-platform/) | Routine scheduling and threshold-style operations are already productized. | Marketing claims do not reveal optimizer quality, exceptions, or internal overrides. |
| NASA's 2024 small-spacecraft review describes periodic reaction-wheel desaturation using thrusters or magnetic torquers and notes common fault-tolerant wheel arrangements. [NASA Small Spacecraft Technology State of the Art](https://ntrs.nasa.gov/api/citations/20250000142/downloads/SOA_2024_final.pdf?attachment=true) | The physical problem is common to wheel-controlled spacecraft. | A common physical mechanism does not imply a recurring human decision; many spacecraft handle it automatically. |

## Existing automation and strongest cheap baseline

The strongest cheap baseline is not an LLM choosing a mode. It is:

1. threshold-triggered desaturation or momentum unloading;
2. constraint filtering for unsafe or infeasible actions;
3. high-fidelity momentum prediction;
4. mixed-integer, nonlinear, convex, or model-predictive optimization over feasible slews;
5. operator review only for model mismatch, unusual constraints, or mission exceptions.

The ESA result is direct evidence that convex optimization can already solve highly constrained attitude-guidance cases. The LRO process also uses a high-fidelity simulator and evaluates a large candidate set. A venture probe must therefore beat an optimizer on a named failure mode, not merely produce a plausible recommendation.

## Public probe access

- [Basilisk](https://avslab.github.io/basilisk/) can simulate spacecraft dynamics, reaction wheels, disturbances, and desaturation.
- [BSK-RL](https://github.com/AVSLab/bsk_rl) exposes Gymnasium environments for spacecraft planning and scheduling.
- The [BSK-RL safety-shield example](https://avslab.github.io/bsk_rl/examples/training_with_shield.html) supplies a rule baseline using battery and wheel-speed thresholds.

This is enough to build a simulator benchmark, but it is not enough to show that the benchmark represents a buyer's operational decision. Simulator access is currently stronger than market access.

## Could current AI have a specific edge?

### Weak standalone claim

`state -> AI chooses image/downlink/charge/desaturate`

This claim is weak because search, optimization, model-predictive control, and trained policies have explicit objectives, constraints, and reproducibility. A language-model agent has no demonstrated advantage.

### Narrower surviving possibility

AI may add value *around* the optimizer when the model is incomplete or operational evidence is fragmented:

- reconcile telemetry with the momentum model;
- identify which model parameter or disturbance assumption is wrong;
- retrieve configuration and prior anomaly context;
- generate candidate constraint sets or safe what-if runs;
- explain why the optimizer's recommendation conflicts with an operator expectation.

That is a model-reality reconciliation or commissioning/diagnosis problem. It belongs inside D-01 or D-02 rather than making D-03 the first standalone probe.

## Hard-gate assessment

| Gate | Verdict | Evidence |
|---|---|---|
| Bounded decision | **PASS** | LRO offers a precise planning/down-selection episode. |
| Consequence | **PASS** | Propellant, mission lifetime, science time, and loss of control authority are measurable. |
| Recurrence | **WEAK PASS** | Repeated on LRO and physically common, but human involvement varies strongly by mission. |
| Human-owned gap | **WEAK** | Human down-selection exists in the LRO case; routine desaturation and fleet scheduling are substantially automated elsewhere. |
| Named baseline/evaluation | **PASS** | Threshold rules, high-fidelity simulation, and constrained optimization provide strong baselines. |
| Public probe access | **PASS** | Basilisk and BSK-RL support a falsifiable simulator test. |
| Specific AI edge | **FAIL** | No sourced reason yet that an AI agent should beat conventional optimization for the bounded action. |
| External judge | **WEAK PASS** | Mission planners, flight-dynamics engineers, AVS Lab, and the LRO operations authors are plausible judges; no willing validator is confirmed. |

## Verdict

**PARK D-03 as the first standalone venture probe.**

The decision is real and consequential, but the most important technical competition is mature optimization, not manual work. A BSK-RL agent could become an attractive simulator demo while teaching us little about a defensible company wedge.

Preserve momentum constraints as an evaluation dimension inside D-01 or D-02. Reopen D-03 only if a practitioner supplies a case where an optimizer repeatedly fails because telemetry, configuration, objectives, or model assumptions are incomplete and engineers spend material time reconciling them.

## Remaining unknowns and next access question

- How often commercial operators override automated momentum-management plans.
- Whether a common exception class exists across similar buses or fleets.
- Whether model correction, rather than optimization, consumes the engineering time.

Ask a mission-planning engineer:

> Tell us about the last time the scheduler or momentum predictor produced a plan you rejected. What evidence exposed the mismatch, what was changed, and what did the delay or extra unload cost?
