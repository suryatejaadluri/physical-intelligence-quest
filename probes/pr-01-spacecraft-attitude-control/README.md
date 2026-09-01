# PR-01 — Spacecraft Attitude Control

## Why this probe exists

The initial learning encounter produced real return-pull around spacecraft recovery: fast control may already be autonomous, while people still interpret unusual behavior, choose safe tests, trade resources, and redesign operating regimes.

## Current state

- `PH-01 — Mechanism Foothold`: complete.
- `PH-02 — Decision Bottlenecks`: active.
- No product, buyer, repeated pain, data access, or commercial opportunity has been established.

## Locked Phase 2 question

> Which human-owned decision above the autonomous attitude-control loop recurs across spacecraft programs, materially affects a physical or economic outcome, has an explicit current baseline, can be evaluated with accessible evidence, and has a reachable practitioner who can correct us?

## Current belief

The most promising boundary is slower than the flight controller: ambiguous diagnosis, commissioning/calibration, safe test selection, degraded-mode reconfiguration, and cross-subsystem resource trade-offs.

## Falsifiers

- The apparent gap is already handled adequately by onboard FDIR, operations tooling, or conventional optimization.
- The decision occurs only in exceptional flagship incidents and has no recurring commercial workflow.
- No credible baseline or observable outcome exists.
- Public simulation creates an artificial task that practitioners do not recognize.
- Required telemetry, models, or review access are structurally unavailable.
- A simple rule, estimator, search, or optimizer matches the proposed AI contribution.

## Phase folders

- [`PH-01 — Mechanism Foothold`](ph-01-mechanism-foothold/README.md)
- [`PH-02 — Decision Bottlenecks`](ph-02-decision-bottlenecks/README.md)

