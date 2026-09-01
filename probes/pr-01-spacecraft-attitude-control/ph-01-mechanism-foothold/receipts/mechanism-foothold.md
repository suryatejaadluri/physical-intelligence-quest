# PR-01 / PH-01 Receipt

**Closed:** 2026-09-01  
**Evidence type:** learning encounter plus primary public sources

## Observed

- A reaction wheel applies body torque while its speed changes; constant wheel speed stores angular momentum without continuing body torque.
- Reaction wheels have separate torque and momentum/speed limits.
- External actuators such as magnetorquers or thrusters are required to exchange angular momentum with the environment.
- Routine sensing, estimation, pointing, torque allocation, momentum handling, and predefined safing are substantially automated.
- Kepler engineers created the K2 operating regime after two reaction-wheel failures by using solar pressure as a balancing constraint and accepting new fuel and pointing trade-offs.

## Behavior prediction

If a controller requests more wheel torque than the actuator limit, requested torque will exceed achieved torque, correction will take longer, and wheel speed will change at the capped rate. If the wheel reaches its momentum limit, internal control alone cannot restore authority; an external torque source or new operating regime is required.

## Belief change

Strengthened the hypothesis that the interesting AI boundary is not replacing the fast attitude controller. It may lie in physics-grounded diagnosis, safe test selection, calibration, reconfiguration, or operating-regime design.

## Sources

- [Basilisk attitude feedback with reaction wheels](https://avslab.github.io/basilisk/examples/scenarioAttitudeFeedbackRW.html)
- [NASA: Kepler's second light](https://science.nasa.gov/resource/keplers-second-light-how-k2-will-work/)
- [JPL: K2 technical overview](https://science.jpl.nasa.gov/projects/k2/)

## Next earned question

Which decision above the fast loop is repeated enough, consequential enough, and accessible enough to justify `PH-03 — Probe Design`?

