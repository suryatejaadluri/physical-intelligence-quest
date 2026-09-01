# PR-01 / PH-01 — Mechanism Foothold

**Status:** Complete

The foothold covered the causal attitude-control loop, reaction-wheel torque and momentum limits, actuator roles, representative Basilisk plots, and the Kepler-to-K2 degraded-mode recovery.

```text
target attitude
→ sensors observe orientation and rotation
→ estimator forms state
→ controller requests torque
→ reaction wheels change speed
→ spacecraft body rotates oppositely
→ sensors observe the result
→ repeat
```

Fast estimation and pointing control are already engineered autonomous loops. The earned question is whether a slower human decision above that loop is recurring, consequential, and probeable.

See the [phase receipt](receipts/mechanism-foothold.md).

