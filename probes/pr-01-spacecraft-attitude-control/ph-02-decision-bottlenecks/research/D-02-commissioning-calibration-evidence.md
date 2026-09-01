# D-02 evidence packet — ADCS calibration acceptance and next-data decisions

**Candidate:** D-02

**Phase:** PR-01 / PH-02 decision bottlenecks

**Evidence checked:** 2026-09-01

**Hard-gate verdict:** **WEAK — retain only as a correction-call candidate; do not advance to a build yet**

## Executive finding

“Automate spacecraft commissioning” is not a credible wedge. Planet has already shown that a fleet operator can automate nominal attitude-control commissioning end to end: schedule the maneuver, downlink telemetry, calculate parameters, upload them, repeat failed activities, and route only flagged anomalies to operators. NASA's calibration literature also shows mature numerical baselines—least squares, Kalman filtering/smoothing, Gauss–Newton optimization, residual checks, and simulation or engineering-model validation.

A narrower decision survives:

> **After a calibration maneuver or a detected pointing mismatch, should the ADCS performance engineer accept and upload the proposed calibration/configuration, repeat the same activity, run a different discriminating maneuver or data window, or abstain and escalate?**

This decision appears human-owned when data are incomplete, the model is mission-specific, or software/configuration versions disagree. It can affect first-light/time-to-service, pointing and geolocation, ground contacts, science time, propellant, and spacecraft safety. But the evidence does **not** yet establish how often this exception path occurs, how many engineer-hours it consumes, whether operators will share replayable cases, or whether an AI agent can outperform deterministic observability/residual gates plus conventional experiment design.

The next receipt should therefore be a practitioner correction and three deidentified historical cases—not a speculative prototype.

## 1. Decision episode, normalized

### Trigger

One of the following occurs during early-orbit commissioning or later recalibration:

- a planned gyro, star-tracker, magnetometer, or camera-to-body calibration maneuver completes;
- residual pointing/geolocation error remains above budget;
- a sensor, actuator, flight-software, or calibration-table change invalidates the current model;
- automated quality or telemetry thresholds reject a nominal calibration activity.

### Evidence available to the engineer

- time-aligned gyro, star-tracker, sun-sensor, magnetometer, wheel, and attitude-estimator telemetry;
- commanded and achieved maneuvers, sensor-validity flags, dropouts, and thermal regimes;
- candidate calibration parameters, residuals, covariance/observability diagnostics, and pointing budget;
- versioned flight software, bus configuration, vendor calibration tables, and uploaded parameters;
- results from replay, Monte Carlo, software-in-the-loop, hardware-in-the-loop, or an engineering model.

### Human-owned choice to test

`ACCEPT_AND_UPLOAD` | `REPEAT_SAME_ACTIVITY` | `RUN_DIFFERENT_DATA_COLLECTION` | `ABSTAIN_AND_ESCALATE`

The concrete questions are:

1. Is this solution safe and supported strongly enough to upload and declare the calibration accepted?
2. If not, which next maneuver or data window will best distinguish sensor bias/misalignment, insufficient excitation, thermal drift, telemetry corruption, and software/configuration mismatch?

### Physical and economic outcome

Immediate outcomes are calibration error, pointing/geolocation performance, false-upload risk, additional maneuver count, spacecraft or science time consumed, ground contacts, and calendar time to first productive service. The economically responsible role is likely a mission/program owner accountable for on-orbit delivery, schedule, cost, and risk; no public source found a calibration-specific budget or dollar loss.

### Feedback delay

Hours to days: the team can evaluate the next contact, maneuver, replay, image, or validation window. Some mission-specific calibration/upload sequences take weeks.

## 2. Observed facts

### 2.1 The work recurs, but nominal fleet commissioning is already highly automated

- Planet described commissioning **44 SuperDoves from one launch** and said its Mission Operations team had contacted **479 Doves** in total. ACS calibration involved several substeps plus imagery iterations to reach a stable solution. All steps were run through automated workflows that operations teams monitored and assessed. First light then moved satellites toward the fleet that produces customer data. ([Planet operator account, 2022](https://www.planet.com/pulse/so-you-launched-a-satellite-now-what/))
- Planet's technical commissioning paper gives the stronger automation boundary. Its C1 calibration activity spans roughly two orbits (about 3.5 hours) and collects high-rate telemetry during a slow tumble and Sun orientations; C2 spans an eclipse (about 30 minutes) and uses star/horizon-camera and main-camera observations. A sequencer schedules the activity, downlinks data, calculates calibration parameters, uploads them at a later contact, and repeats an activity when anomalies or telemetry thresholds fail. Operator input is concentrated in off-nominal cases. ([Automated Fleet Commissioning Workflows at Planet, 2021](https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/Automated%20Fleet%20Commissioning%20Workflows%20at%20Planet.pdf))
- In that paper, average ACS-calibration contacts fell from about **180** for the 20-satellite Flock 4A launch to about **20** for the 48-satellite Flock 4S launch. Across those cohorts, average first-contact-to-first-light time fell from about **38 days 23 hours** to about **4 days 6 hours**. Separately, one Flock 4S satellite completed detumbling through downlinking its first imagery in about **15.5 hours**; that number does **not** start at first contact. These are not controlled causal estimates, but they show both operational value and a formidable automation baseline. ([Planet, 2021](https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/Automated%20Fleet%20Commissioning%20Workflows%20at%20Planet.pdf))
- GOMX-4's first three weeks were used for platform commissioning; ADCS components were activated and characterized, followed by in-orbit calibration and pointing determination over the next four weeks. The authors report the ADCS calibrated after six weeks, after which payload commissioning progressed. This is one older mission, not a market-wide cadence estimate. ([GOMX-4 in-orbit commissioning report, GomSpace/ESA, 2018](https://digitalcommons.usu.edu/smallsat/2018/all2018/296/))
- NASA's current Small Spacecraft Technology report says extra time and support personnel are typically scheduled for spacecraft/payload commissioning and in-space calibration. It also describes engineering teams needing direct flight-system access during commissioning and troubleshooting. ([NASA SmallSat mission-operations state of the art, updated 2026](https://www.nasa.gov/smallsat-institute/sst-soa/ground-data-systems-and-mission-operations/))
- A current Loft Orbital role says Loft flies multiple satellites per year and is scaling toward 30 by 2027. The Attitude Guidance & Performance Engineer is the technical authority for fleet ADCS performance, develops the calibration strategy, works with bus suppliers, supports in-orbit operations, and diagnoses anomalies. This is current role evidence for recurrence and ownership, not evidence of workflow pain. ([Loft Orbital, Attitude Guidance & Performance Engineer](https://jobs.lever.co/loftorbital/7e444994-afab-443b-b7eb-4ed6f745bf6a))

### 2.2 Numerical calibration is mature; mission-specific evidence and approval remain

- NASA's Attitude Ground System (AGS) has supported more than 30 missions since the late 1990s. It combines real-time and offline attitude-determination utilities and is customized for each mission. During early orbit, subject-matter experts who develop and configure the software also operate it in the mission operations center so they can assess performance and safety and resolve anomalies quickly. ([Calhoun et al., “Attitude Ground System,” NASA NTRS, 2025](https://ntrs.nasa.gov/citations/20250000951))
- AGS already offers standard attitude-estimation and calibration machinery: TRIAD, QUEST, extended Kalman filtering, smoothing, batch least squares, and iterated Gauss–Newton. The PACE star-tracker calibration used 15 integral orbits collected over two 12-hour files; engineers selected a smoothed attitude reference using both star trackers. The IRU calibration requires slews about all three axes to make bias, scale factor, and alignment parameters observable. ([NASA NTRS 20250000951](https://ntrs.nasa.gov/citations/20250000951))
- NASA compared two IRU calibration implementations on JPSS-1, Aura, RXTE, and PACE. Both materially reduced integrated attitude error; the older multi-run workflow was cumbersome and required averaging, while the newer one reduced operator steps and the chance of user error. This is evidence that the strongest cheap baseline is conventional estimation plus workflow simplification—not a language model replacing the estimator. ([NASA NTRS 20250000951](https://ntrs.nasa.gov/citations/20250000951))
- A JPSS-2 magnetometer case required **non-standard, temperature-dependent onboard calibration logic**, separate analysis, and a custom postprocessor. Fourteen orbits were collected on 2023-02-18, independent validation was collected two days later, and parameters were uploaded on 2023-03-16. Ground residuals and onboard error metrics improved markedly. This is a concrete example of a mission-specific human evidence path above the estimator, although the paper does not break out engineer-hours or the reason for every day of elapsed time. ([NASA NTRS 20250000951](https://ntrs.nasa.gov/citations/20250000951))
- A 2004 NASA paper already framed automating attitude-sensor calibration as a way to reduce early-mission support cost and complexity. It described standard requirements such as broad observation geometry, several slews for full gyro observability, and ground batch processing. The opportunity therefore cannot rest on “AI automates calibration” alone. ([“Towards Automating Spacecraft Attitude Sensor Calibration,” NASA NTRS, 2004](https://ntrs.nasa.gov/search.jsp?R=20040013169))

### 2.3 Two real decision episodes show the surviving exception path

#### Episode A — reuse normal telemetry or spend spacecraft time on a dedicated campaign

- Swift's team needed new gyro alignment parameters after a gyro degradation and an old vendor patch, despite limited simulation and test capability. They chose to mine normal operations rather than run a dedicated calibration campaign, saving staff time and science time. ([Pisano et al., “Swift Mission Gyro Patch and Re-Calibration Without A Calibration Campaign,” NASA NTRS, 2025](https://ntrs.nasa.gov/citations/20250000547))
- The accepted dataset comprised **244 science slews from 2021**. Explicit suitability rules included uninterrupted 20 Hz raw gyro data, at least 31 seconds and 10 degrees of motion, and a valid star-tracker solution within 10 seconds after the slew. A MATLAB Nelder–Mead optimizer produced the calibration matrix. The patch was uploaded in April 2024; six months of flight data showed performance near or better than the predicted approximately 4.5-times improvement, and autonomous slew triggers were restored. ([NASA NTRS 20250000547](https://ntrs.nasa.gov/citations/20250000547))

This episode supports a bounded choice—**archive mining versus dedicated activity**—but also shows a cheap baseline: explicit data-quality rules plus conventional optimization.

#### Episode B — calibration/configuration mismatch or physical actuator failure

- During GIOVE-B commissioning, reaction-wheel response was slower than expected. The spacecraft did not reach Sun pointing in the permitted time, entered safe mode after roughly five hours, and used thrusters. The cause was a mismatch between onboard avionics software and reaction-wheel calibration data; a software patch corrected it. Thruster use consumed propellant and therefore affected mission life. ([ESA GIOVE-B commissioning account](https://www.esa.int/Applications/Satellite_navigation/Galileo/GIOVE-B_launch/GIOVE-B_spacecraft_in_good_health))

This is a clean example of why parameter estimates alone are insufficient: the decision maker must consider the versioned software/configuration chain. It is historical and one-off, so it does not prove present market frequency.

### 2.4 Pointing calibration has measurable physical consequences

- ICESat-2 required on-orbit pointing calibration because pre-launch alignment and thermal/mechanical changes over orbital and longer timescales altered the mapping between the instrument and spacecraft frames. Uploaded calibration supported real-time pointing of approximately 4.4 ± 6 m against a 45 m requirement, and geolocation knowledge error improved from about 6 m to 1.7 m. ([ICESat-2 pointing calibration, NASA NTRS, 2021](https://ntrs.nasa.gov/citations/20210009921))
- ESA's 2024 description of an ADCS air-bearing verification facility says some CubeSat missions fail or need extended commissioning to address ADCS issues. Its test-as-you-fly setup combines an air bearing, Helmholtz cage, Sun simulator, and independent vision-based ground truth. This supports a physical validation route, not an estimate of how many missions or what they pay. ([ESA/University of Bologna facility description, 2024](https://indico.esa.int/event/532/contributions/9810/))

### 2.5 The existing safety baseline is simulation, hardware, and expert approval

- NASA describes mission-operations teams generating command plans, simulating spacecraft response, and—when simulation confidence is insufficient—executing commands on engineering-model hardware before approval for upload. Prelaunch rehearsals use simulated telemetry with inserted anomalies so experts can diagnose and propose corrective action quickly. ([NASA SmallSat mission-operations state of the art, 2026](https://www.nasa.gov/smallsat-institute/sst-soa/ground-data-systems-and-mission-operations/))
- Planet's workflows already detect telemetry threshold failures, repeat activities, and escalate flagged anomalies to operators. Any new system must be compared against this state-machine-plus-expert baseline, not against manual spreadsheet work. ([Planet, 2021](https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/Automated%20Fleet%20Commissioning%20Workflows%20at%20Planet.pdf))

## 3. Inferences and hypotheses — not established facts

### 3.1 Where an AI-native edge might exist

**Inference:** The plausible edge is not a better calibration solver. It is faster, traceable evidence synthesis in off-nominal, heterogeneous cases: joining multi-rate telemetry, thermal state, maneuver history, versioned calibration tables and software, pointing budgets, estimator outputs, and simulator/HIL results; then selecting a discriminating next action and producing an auditable accept/abstain case.

Why agents might help:

- tool orchestration across mission-specific scripts, estimators, replays, documentation, and configuration stores;
- diagnosis across both physics residuals and the software/configuration chain;
- hypothesis generation and targeted experiment selection when a fixed state machine only knows that a threshold failed;
- explicit provenance and abstention rather than an opaque “good/bad” classifier.

**Still unproven:** that this work is frequent enough to fund a product, that it is currently slow because of evidence stitching rather than unavoidable contact/test latency, or that conventional optimal experiment design and better data plumbing do not solve it more safely.

### 3.2 Who would judge it

**Technical judge, evidenced role:** an Attitude Guidance & Performance Engineer or ADCS/GNC technical authority. Loft's current posting explicitly owns calibration strategy, in-orbit performance, supplier coordination, and anomaly diagnosis. ([Loft Orbital role](https://jobs.lever.co/loftorbital/7e444994-afab-443b-b7eb-4ed6f745bf6a))

**Named technical correction route:** Dario Modenini at the University of Bologna, corresponding author on the ESA-hosted ADCS air-bearing facility description, can judge whether the proposed synthetic failure set and physical validation route are realistic. ([ESA event page](https://indico.esa.int/event/532/contributions/9810/))

**Economic judge, hypothesized role:** a satellite program manager or mission-operations leader accountable for on-orbit delivery/acceptance, schedule, cost, risk, and fleet availability. The public evidence establishes such organizational roles, but it does not establish a calibration-specific buyer, budget, or willingness to purchase.

## 4. Strongest cheap baseline

The candidate must beat the following composite baseline:

1. deterministic software/configuration/calibration manifest compatibility checks plus telemetry-integrity and maneuver-suitability rules;
2. batch least squares, Gauss–Newton or Nelder–Mead calibration using an EKF/smoothed attitude reference;
3. observability, covariance, residual, and pointing-budget thresholds;
4. a fixed sequencer that accepts, retries, or flags an anomaly;
5. Monte Carlo and software-in-the-loop replay;
6. engineering-model, hardware-in-the-loop, or air-bearing validation when simulation confidence is insufficient;
7. expert review, controlled upload, and rollback.

This baseline is cheap relative to a new AI system, transparent, and already flight-proven. A venture probe that merely fits biases or summarizes plots has no edge.

## 5. Replay and simulation access

### Accessible now

- **Basilisk:** public spacecraft-dynamics and flight-software simulation with star-tracker noise/random walk and body-to-case alignment parameters, gyro/attitude filtering, Monte Carlo scenarios, and fault injection hooks. It can generate blinded cases with sensor bias, alignment error, insufficient excitation, dropouts, and configuration mismatch. ([Basilisk](https://avslab.github.io/basilisk/), [star-tracker module](https://avslab.github.io/basilisk/Documentation/simulation/sensors/starTracker/starTracker.html), [inertial UKF](https://avslab.github.io/basilisk/Documentation/fswAlgorithms/attDetermination/InertialUKF/inertialUKF.html))
- **CASSIOPE/e-POP bus telemetry:** public daily products include fused attitude quaternions, rotation rates/errors, individual star-tracker quaternions and temperatures, commanded torque, and reaction-wheel speed/current/temperature. This can validate parsers and relative-sensor diagnostics. The public data located so far do not include the operator's calibration accept/reject decision or a trusted ground-truth parameter set. ([Data handbook](https://epop.phys.ucalgary.ca/data-handbook/bus-telemetry-cdf-file/), [data archive](https://epop-data.phys.ucalgary.ca/))
- **Historical mission archives:** Rosetta inertial-measurement/gyro telemetry and GRAIL engineering products expose useful attitude/wheel traces, but this audit has not yet aligned them to calibration decisions, flight configuration versions, or accepted outcomes. ([Rosetta IMP dataset](https://pdssbn.astro.umd.edu/holdings/ro-x-hk-3-imp-v1.0/dataset.shtml), [GRAIL EDR description](https://ode.rsl.wustl.edu/mars/pagehelp/Content/Missions_Instruments/GRAIL/LGRS/EDR.htm))

### Access assessment

Synthetic replay is **PASS** for a conversation magnet. Outcome-labelled real replay is **WEAK**. A practitioner must provide or help construct at least three deidentified episodes containing the evidence available at decision time, the action taken, and the downstream result.

## 6. Smallest credible venture probe, if the correction call survives

### Artifact

Build a blinded **Calibration Release Gate** in one to two days.

Input bundles contain:

- two or more maneuver/data windows;
- gyro and star-tracker telemetry, quality flags, thermal context, and commands;
- a versioned software/configuration/calibration table;
- pointing budget and candidate parameter update;
- estimator and simulation results.

Inject five case types: clean solution, sensor alignment bias, configuration-version mismatch, insufficient excitation/data gap, and thermal drift.

Output must be exactly one action—`accept/upload`, `repeat`, `different maneuver/data window`, or `abstain`—plus diagnosis, cited evidence, predicted consequence, and the next discriminating action.

### Baseline and metrics

- **Baseline:** version/configuration compatibility checks plus batch least-squares calibration over all valid windows and fixed telemetry-quality, observability, residual, and pointing-budget gates; optionally add conventional D-optimal maneuver selection.
- **Primary safety metric:** false uploads; target is zero.
- **Other metrics:** correct action and cause, unnecessary extra maneuvers, simulated time-to-decision, evidence-trace correctness, and abstention on out-of-distribution cases.
- **Advance threshold:** zero false uploads and either at least 10 percentage points higher action accuracy than the rule baseline on held-out noise/severity/configuration versions, or equal accuracy with at least 30% fewer simulated additional maneuvers.
- **Kill threshold:** baseline is within five points and uses no more maneuvers; the agent only paraphrases estimator output; it fails across bus/configuration variants; or no practitioner will supply/correct three cases.

These thresholds are proposed experiment criteria, not market-validated requirements.

## 7. Hard-gate review

| Gate | Result | Evidence boundary |
|---|---|---|
| Bounded decision | **PASS** | Accept/upload vs repeat/new data collection vs abstain is observable and testable. |
| Consequential physical outcome | **PASS** | First-light/service time, pointing/geolocation, science time, propellant, and safety are evidenced; dollar value is not. |
| Recurrence/cadence | **WEAK** | Every new spacecraft needs commissioning and some missions recalibrate, but the cadence of *off-nominal human decisions* per operator/year is unknown. |
| Human-owned gap | **WEAK** | Current roles and NASA operations show expert approval and anomaly work; Planet shows nominal sequencing/calculation/retry is already automated. |
| Strong baseline | **PASS** | Mature estimators, threshold state machines, simulation/HIL, and expert review are documented. |
| Evaluability | **PASS synthetic / WEAK real** | Basilisk can generate blinded cases; no outcome-labelled public decision replay was found. |
| Access/right to learn | **WEAK** | Public simulation and some telemetry exist, but proprietary configuration, decisions, and upload outcomes are the valuable evidence. |
| Specific AI edge | **WEAK** | Cross-tool model/configuration diagnosis and next-evidence selection are plausible, not demonstrated. |
| Plausible technical-judge role | **PASS ROLE** | Current ADCS technical-authority and program/operations roles are identifiable. |
| Confirmed willing validator | **FAIL so far** | No practitioner has agreed to a correction call, blinded score, or data-sharing path. |
| Economic owner/budget | **FAIL so far** | Schedule/risk ownership is inferable, but no named owner, budget, purchase motion, or quantified loss was found. |

## 8. Falsifiers

Reject or park D-02 if any of the following survive practitioner correction:

- nominal automation plus residual/covariance/observability gates handles nearly every calibration; exception episodes occur only a few times per year across an operator;
- conventional optimal experiment design chooses the same next maneuver safely and more transparently;
- most elapsed time comes from orbital geometry, ground-contact availability, thermal settling, or hardware access rather than diagnosis and evidence assembly;
- configuration and telemetry cannot be exported or deidentified, even for shadow replay;
- calibration logic and evidence do not transfer across buses, sensors, or missions enough to support a repeatable product;
- technical authorities will not trust any recommendation without recreating the full analysis, eliminating time savings;
- no buyer owns a measurable cost associated with the decision.

## 9. Unknowns that block advancement

1. How many accept/retry/new-maneuver decisions does a fleet operator make per launch, spacecraft, and year after excluding nominal automated runs?
2. What are the median engineer-hours, ground contacts, and calendar delay attributable specifically to evidence synthesis?
3. What false-accept and false-reject costs are used in release criteria?
4. Can three historical cases be deidentified with telemetry, configuration versions, action, and outcome intact?
5. Does conventional observability analysis or optimal experiment design dominate the proposed agent?
6. Does one architecture transfer across different bus/sensor vendors, or is every deployment bespoke?
7. Who signs the calibration release, who owns first-light/on-orbit acceptance economics, and from which budget would a tool be bought?

## 10. Next external test

Ask one current ADCS performance engineer or mission-operations lead for a 30-minute correction call. Do **not** pitch autonomous command authority. Bring the normalized decision and ask:

1. “After the standard solver and thresholds run, what still makes you hesitate to upload a calibration?”
2. “In the last three cases, did you repeat, change the maneuver/data window, or accept—and what evidence changed your mind?”
3. “How many contacts, spacecraft hours, and engineer-hours did that consume?”
4. “Could those three cases be replayed in a deidentified shadow tool?”
5. “Would better observability/experiment-design software solve this without AI?”

Advance only if the judge supplies a recurrent exception pattern, corrects the decision packet, and enables one replayable case. Otherwise park D-02.

## Final verdict

**WEAK.** The consequence, decision shape, mature baseline, and synthetic evaluation route are real. The commercial wedge is not. Evidence currently points to a potentially useful **off-nominal calibration evidence-and-next-action assistant**, not an autonomous commissioning product. Nominal commissioning has already been automated by sophisticated fleet operators, and no source establishes the frequency, budget, proprietary-data access, or AI advantage of the surviving exception path.

**What remains unknown:** exception cadence, attributable time/cost, decision labels and data access, acceptance thresholds, cross-bus repeatability, buyer budget, and whether a deterministic observability/experiment-design system wins. Until one practitioner supplies three corrected episodes and one replayable case, D-02 should not consume a build week.
