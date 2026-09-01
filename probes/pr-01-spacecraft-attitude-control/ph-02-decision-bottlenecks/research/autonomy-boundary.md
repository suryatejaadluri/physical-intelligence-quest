# Autonomous and Human-Owned Boundary

**Accessed:** 2026-09-01

## Already substantially automated

**Observed:** Contemporary spacecraft guidance, navigation, and control stacks already perform fast attitude estimation, closed-loop torque commands, precision pointing, momentum handling, mode transitions, and predefined protective safing. Star trackers provide absolute attitude; gyro-aided estimators propagate state; reaction wheels, magnetorquers, and thrusters execute control actions.

Sources:

- [NASA Small Spacecraft State of the Art — Guidance, Navigation and Control](https://www.nasa.gov/smallsat-institute/sst-soa/guidance-navigation-and-control/)
- [NASA Software Engineering Handbook — flight-system safing](https://swehb.nasa.gov/pages/viewpage.action?navigatingVersions=true&pageId=85983433)
- [NASA: Operating Hubble with only one gyroscope](https://science.nasa.gov/mission/hubble/observatory/design/hubble-one-gyro-mode/)

## Publicly evidenced human boundary

**Observed in cited missions:** People handled ambiguous fault interpretation, chose discriminating maneuvers or mode changes, selected fallback hardware and resource trade-offs, validated recovery, and redesigned operating regimes.

- Hubble engineers tested whether an extreme gyro offset came from an internal blockage, commanded maneuvers and mode switches, collected calibration evidence, and decided when science operations could resume.
- Voyager engineers traded scarce power, heater availability, science-instrument restart risk, and degraded thruster branches before switching the attitude-control branch.
- Kepler engineers abandoned the original pointing regime and designed K2 around solar-pressure balance, surviving wheels, periodic thruster corrections, and a new observing geometry.

Sources:

- [NASA: Hubble returns to science operations](https://science.nasa.gov/missions/hubble/nasas-hubble-space-telescope-returns-to-science-operations/)
- [NASA/JPL: Voyager 1 thruster swap](https://www.jpl.nasa.gov/news/voyager-1-team-accomplishes-tricky-thruster-swap/)
- [NASA: end of Kepler wheel recovery attempts](https://www.nasa.gov/news-release/nasa-ends-attempts-to-fully-recover-kepler-spacecraft-potential-new-missions-considered/)
- [JPL: K2 mission](https://science.jpl.nasa.gov/projects/k2/)

## Existing AI boundary

**Observed:** Generic anomaly detection and root-cause assistance are not blank territory. ESA's Artificial Intelligence for Automation roadmap reports deployed monitoring, forecasting, and root-cause support across missions.

- [ESA A2I roadmap](https://esoc.esa.int/a2i-roadmap-esas-missions-operations)

**Inference:** A defensible future probe would need a more precise edge—such as physics-grounded discriminating-test choice, counterfactual recovery validation, calibration/reconfiguration reasoning, or resource-constrained mode recommendation—rather than another anomaly dashboard.

## What remains unknown

- How often these decisions occur in modern commercial fleets.
- Which portions are already encoded in vendor-specific FDIR and operations procedures.
- Operator-hours, mission downtime, propellant, service, or revenue consequences.
- Whether practitioners would trust or even recognize a simulator-derived recommendation task.

