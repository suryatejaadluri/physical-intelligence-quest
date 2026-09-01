# PR-01 / D-03 — Momentum and Constraint Trade-offs

**Current verdict:** Park as a standalone first probe; constrained optimization dominates the core action.

**Deep evidence:** [Momentum and constraint evidence packet](../research/D-03-momentum-constraints-evidence.md)

## Normalized decision

When reaction-wheel momentum approaches its operating limit while science targets, downlink windows, eclipse, battery state, thermal limits, and pointing constraints compete, a mission-planning or autonomy engineer chooses whether to continue the mission activity, repoint, charge, downlink, or desaturate. The decision affects science yield, fuel consumption, lifetime, availability, and safety over minutes to planning cycles.

## Evidence status

- **Observed:** NASA work on Lunar Reconnaissance Orbiter reports momentum-slew planning across spacecraft, ground, and science constraints and a reduction in propulsive unloads.
- **Observed:** BSK-RL provides a public simulated task with charge, downlink, image, and desaturate actions plus wheel-speed and resource observations.
- **Inferred:** A constrained recommender could help operators or onboard autonomy teams inspect trade-offs.
- **Unknown:** How often humans still make this decision manually and whether conventional planning/optimization already dominates.

## Existing baseline

Threshold rules, constraint masks, mission-planning software, greedy scheduling, model-predictive control, search, and optimization.

This candidate must beat or complement those approaches for a specific reason. “Use an LLM to choose a mode” is not an adequate claim.

## Probe access

- BSK-RL exposes stored charge, eclipse timing, reaction-wheel speed fractions, contact opportunities, target windows and priorities.
- The published safety shield provides a cheap baseline for charge and desaturation thresholds.
- A fixed-seed replay could compare science reward, resource violations, desaturation count, and shield overrides.
- **Boundary:** The objective and constraints are synthetic and developer-chosen.

## Hard-gate status

| Gate | Status | Missing evidence |
|---|---|---|
| Bounded decision | Provisional pass | Practitioner framing |
| Consequence | Technical pass | Commercial magnitude |
| Recurrence | Unresolved | Current workflow evidence |
| Human-owned uncertainty | Weak-to-medium | Automation boundary |
| Baseline/evaluation | Strong simulated path | Real planning trace |
| Specific AI edge | Weak | Must beat search/MPC/greedy policy |
| External judge | Plausible | Named willing operator and owner |

## Next evidence request

Ask a mission planner for one sequence where wheel momentum conflicted with payload, contact, power, or thermal objectives: available actions, planning horizon, current optimizer/rules, override reason, and outcome cost.
