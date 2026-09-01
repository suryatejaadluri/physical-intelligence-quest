# Primary Source Register

**Last checked:** 2026-09-01

| Source | What it supports | Boundary |
|---|---|---|
| [NASA Small Spacecraft GNC](https://www.nasa.gov/smallsat-institute/sst-soa/guidance-navigation-and-control/) | Current sensors, estimators, actuators, pointing and momentum-management stack | Does not establish commercial pain |
| [NASA Hubble gyro recovery](https://science.nasa.gov/missions/hubble/nasas-hubble-space-telescope-returns-to-science-operations/) | Human diagnosis, test sequencing, calibration and return-to-service decision | One aging flagship incident |
| [NASA/JPL Voyager thruster swap](https://www.jpl.nasa.gov/news/voyager-1-team-accomplishes-tricky-thruster-swap/) | Cross-subsystem resource trade-off and fallback reconfiguration | Exceptional deep-space mission |
| [NASA Kepler recovery decision](https://www.nasa.gov/news-release/nasa-ends-attempts-to-fully-recover-kepler-spacecraft-potential-new-missions-considered/) | Failed-wheel investigation and decision to seek a new regime | Does not quantify labor or budget |
| [JPL K2 mission](https://science.jpl.nasa.gov/projects/k2/) | Degraded-mode operating strategy and mission outcome | Historical mission |
| [ESA routine operations](https://www.esa.int/About_Us/ESOC/Routine_operations) | Ground teams stabilize, isolate cause, devise recovery, and rehearse on simulators | General institutional description |
| [ESA A2I roadmap](https://esoc.esa.int/a2i-roadmap-esas-missions-operations) | Existing operational AI monitoring and root-cause tooling | Does not prove the candidate gap is solved |
| [JPL Deep Space 1 Remote Agent](https://www.jpl.nasa.gov/nmp/ds1/tech/autora.html) | Flight-demonstrated model-based diagnosis, replanning, and recovery prior art | Selected subsystems and a bounded demonstration, not a current commercial workflow |
| [NASA Hybrid Diagnosis Engine](https://ntrs.nasa.gov/citations/20120007370) | Hybrid physical-model candidate diagnosis prior art | User-built models remain a major engineering requirement |
| [NASA spacecraft electrical-power fault diagnosis](https://ntrs.nasa.gov/citations/20210020739) | Explicit active probing to separate overlapping fault hypotheses | Electrical power case, not ADCS market evidence |
| [ESA SMART-FDIR and AFDIR](https://www.esa.int/TEC/Software_engineering_and_standardisation/TEC4WBUXBQE_0.html) | Bayesian/model-based diagnosis, recovery selection, and graceful reconfiguration prior art | Older study; current commercial deployment not established |
| [ESA Anomaly Dataset and benchmark](https://github.com/esa/anomaly-dataset) | Real multi-mission telemetry, expert anomaly annotations, telecommands, and current detection baselines | Mission and channel semantics are anonymized; no recovery-action outcome labels |
| [Airbus/ESA ADAP study](https://nebula.esa.int/sites/default/files/neb_tec_studies/3133/public/ADAP-ADSF-RP-23000051149_Executive_Summary_Report.pdf) | One recurrent four-spacecraft AOCS anomaly, fixed-limit FDIR blind spot, and ML detection/localization results | Does not evaluate recovery-test selection or commercial frequency |
| [Axelspace GRUS-1E commercial resumption](https://www.axelspace.com/news/grus-1e_commercial_operations/) | Recent commercial availability consequence after an attitude-control malfunction | Root cause, labor, and financial loss are undisclosed |
| [Axelspace GRUS-1E commercial termination](https://www.axelspace.com/news/grus1e_termination_of_commercial_operations/) | Separate 2026 event likely failed two reaction wheels and ended commercial service | One spacecraft; no avoidable-delay or market-cadence evidence |
| [Basilisk framework](https://avslab.github.io/basilisk/) | Public high-fidelity simulation and Monte Carlo access | Simulated evidence only |
| [Basilisk fault scenario](https://avslab.github.io/basilisk/_modules/scenario_FaultList.html) | Injected reaction-wheel and sensor fault path | Faults may be unrealistically clean |
| [BSK-RL shield tutorial](https://avslab.github.io/bsk_rl/examples/training_with_shield.html) | Resource observations and safe mode-selection baseline | Synthetic objectives and constraints |
| [NASA LRO momentum-slew study](https://ntrs.nasa.gov/citations/20240009215) | Momentum planning can trade science constraints against propulsive unloads | Requires practitioner confirmation of workflow |
| [ESA onboard attitude optimization](https://www.esa.int/Enabling_Support/Space_Engineering_Technology/Shaping_the_Future/Attitude_guidance_using_on-board_optimisation) | Convex optimization is an existing strong baseline for constrained guidance | Weakens a generic agentic scheduler claim |
| [Planet automated commissioning paper](https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/Automated%20Fleet%20Commissioning%20Workflows%20at%20Planet.pdf) | Nominal fleet commissioning, ACS calibration workflow, contacts and time-to-first-light improvement | Does not reveal exception cadence or external buying behavior |
| [NASA Attitude Ground System](https://ntrs.nasa.gov/citations/20250000951) | Mature mission-specific estimators, calibration workflows, and recent operational examples | Does not quantify a commercial software opportunity |
| [GOMX-4 commissioning report](https://digitalcommons.usu.edu/smallsat/2018/all2018/296/) | Multi-week ADCS activation, characterization, and in-orbit calibration sequence | One older mission |
| [Loft Orbital attitude guidance role](https://jobs.lever.co/loftorbital/7e444994-afab-443b-b7eb-4ed6f745bf6a) | Current human work in calibration, performance, common guidance, anomaly diagnosis | Job description is not pain or budget evidence |
| [Lynk mission operations GNC role](https://jobs.ashbyhq.com/Lynk/4f150bb6-824f-4257-9e4e-3200a6987835/) | Telemetry review, deviation identification, corrective action and automation for a constellation | Job description is not recurrence or purchasing proof |
| [NewOrbit AOCS role](https://jobs.ashbyhq.com/neworbit/7d8bad9d-1728-43e8-8653-3a9b1d28add9/) | On-orbit calibration, maneuver planning, troubleshooting and commissioning | Role may change or close |
