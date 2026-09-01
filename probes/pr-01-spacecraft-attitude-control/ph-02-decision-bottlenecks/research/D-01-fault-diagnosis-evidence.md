# PR-01 / D-01 — Fault Diagnosis and Safe Reconfiguration: Evidence Packet

**Research pass:** 2026-09-01

**Decision candidate:** Diagnose an ambiguous attitude-control anomaly and choose the next safe discriminating test or degraded reconfiguration.

**Hard-gate verdict:** **WEAK — real and consequential workflow; startup wedge, decision labels, and external judge remain unproven.**

## Executive finding

D-01 survives as a real decision episode, not as a generic “AI for spacecraft” idea.

Current commercial-fleet evidence shows that routine control, monitoring, known fault recovery, and safe-mode entry are already substantially automated. The remaining human work begins when telemetry does not cleanly match a known failure signature: operators and subsystem experts investigate, assess mission impact, choose workarounds or recovery steps, simulate the command plan, and retain approval authority.

The pain can be material. An attitude-control malfunction suspended commercial operation of Axelspace's GRUS-1E; imaging returned by March 2025, but commercial operation resumed only in January 2026 after new automated-operation functionality was developed and integrated. A separate July 2026 event then likely failed two reaction wheels and permanently ended that satellite's commercial operations. Airbus also documents one real AOCS sensor anomaly that affected all four satellites in a constellation, produced erroneous attitude estimation, and drove safe-mode entries.

The commercial claim is nevertheless weak for three reasons:

1. no public source quantifies ambiguous ADCS incidents, engineering hours, or avoidable outage per target fleet;
2. anomaly detection and generic root-cause assistance are already active product and internal-development categories;
3. public real telemetry supports detection and channel localization, but not replay of the human **test/reconfigure → observe outcome** decision.

Active, model-grounded diagnosis is **not new**. NASA and ESA have long demonstrated model-based fault hypotheses, diagnosis, recovery planning, and active test selection. The narrower modern claim worth testing is whether current tool-using agents can make that approach substantially cheaper to construct and maintain, join structured physical models with changing procedures/configuration/history, and remain useful when the encoded model is incomplete. That has not yet been proven better than a purpose-built active-diagnosis planner, approved procedure, and expert-guided simulation.

## Normalized decision episode

> When onboard FDIR or ground monitoring reports an unexplained ADCS deviation, safe-mode entry, or command–response mismatch, a mission-operations lead and ADCS/GNC engineer combine the recent telemetry window, mode and configuration state, command and event history, prior onboard recovery actions, and the spacecraft model. They decide which **single low-risk diagnostic command, discriminating test, or degraded reconfiguration** to simulate and approve next. They specify the expected telemetry response and abort limits, then observe whether pointing, power, communications, and actuator state return inside the allowed envelope over the next contact or recovery sequence.

### Decision boundary

- **Trigger:** known monitors and routine recovery did not resolve the problem, or the observed signature admits multiple causes.
- **Human input:** telemetry and residuals; FDIR/event logs; mode, software, and hardware configuration; recent commands; procedures; system model, simulator, flat-sat, or engineering model; prior anomaly knowledge.
- **Human output:** one approved next test/reconfiguration, expected directional response, safety constraints, and go/no-go or abstain decision.
- **Measurable outcome:** time or contacts to restore safe/mission pointing; payload/data availability; recurrence; redundancy consumed; constraint violations; permanent asset loss avoided.
- **Excluded from this candidate:** routine attitude feedback control, threshold alerting, known automatic failover, generic anomaly summaries, and unconstrained autonomous commanding.

This wording is a synthesis. The constituent activities are observed below; the exact wording still needs correction by a practicing operator.

## What is observed

| Observed fact | What it establishes | Evidence boundary |
|---|---|---|
| Airbus describes classical spacecraft FDIR as using redundant-resource switching and then safe mode; safe state gives ground teams time to investigate and recover. It says unforeseen in-orbit anomalies can carry high operational cost. [Airbus/ESA ADAP executive summary](https://nebula.esa.int/sites/default/files/neb_tec_studies/3133/public/ADAP-ADSF-RP-23000051149_Executive_Summary_Report.pdf) | Routine fault containment is autonomous, while investigation and recovery after unresolved faults remain ground-owned. | A 2023 technology study is not a fleet-wide workload survey. |
| In the same study, a pitch/roll sensor anomaly recurred seasonally on all four spacecraft in a constellation. It increased sensor noise, corrupted attitude estimation, and led to safe mode. Existing fixed-limit FDIR could not isolate the external-perturbation mechanism without a special software patch. | Direct fleet recurrence, physical coupling, and a known-FDIR blind spot exist in at least one real AOCS case. | One shared-design/common-mode anomaly does not establish annual frequency across commercial fleets. |
| The Airbus ML system detected and localized that anomaly earlier than classical FDIR, and operators who had investigated the original event confirmed the flagged behavior. But performance dropped by more than 50% when transferred to another spacecraft, and edge deployment reduced performance by roughly 25–30%. | Multivariate learning can add signal beyond fixed limits, while cross-spacecraft generalization and deployment remain hard. | The result addresses detection/localization, not selection of a recovery action. |
| A current Spire Mission Assurance role is explicitly responsible for leading anomaly investigations and root-cause analyses, assessing mission impact, judging workarounds/corrective/recovery steps, and linking common anomalies across a fleet. [Spire Software and Satellite Operations Quality Assurance Engineer](https://spire.com/careers/job-openings/job/?gh_jid=8114332) | Human-owned anomaly decisions and cross-fleet recurrence exist inside a current commercial constellation operator. | A job description shows responsibility, not incident rate, hours, or willingness to buy external software. |
| A second current Spire role says its existing model relies on operators watching dashboards, escalating to experts, manual processes, and institutional knowledge. The company is building autonomous FDIR and recovery, AI anomaly/prediction, and operator tooling internally. [Spire Senior Software Engineer — Space Reliability](https://spire.com/careers/job-openings/job/?gh_jid=8041450) | The scaling pain is explicit and current. | It is also evidence that a capable fleet operator may build rather than buy the proposed capability. |
| Loft Orbital is hiring an ADCS technical authority to support in-orbit operations, coordinate supplier anomaly resolution, and diagnose ADCS anomalies across a growing multi-platform fleet. [Loft Attitude Guidance & Performance Engineer](https://jobs.lever.co/loftorbital/0d2134a5-e7da-4787-a1fa-4bd4d6d92685) | ADCS diagnosis remains specialist-owned even at a mission-as-a-service fleet operator. | The source does not identify the frequency or economics of those cases. |
| NASA's current SmallSat operations review says anomaly periods bring more personnel; teams use engineering models to reproduce anomalies, generate and simulate command plans, and test commands on engineering-model hardware when simulation confidence is insufficient before upload approval. [NASA SmallSat Mission and Science Operations Centers](https://www.nasa.gov/smallsat-institute/sst-soa/ground-data-systems-and-mission-operations/) | The human boundary includes selecting, validating, and approving commands—not merely noticing an alarm. Simulation and hardware-in-the-loop are part of the incumbent workflow. | NASA guidance does not prove how often a commercial fleet follows the full process. |
| NASA's Remote Agent flew model-based diagnosis and recovery on Deep Space 1 in 1999; HyDE later maintained candidate diagnoses against hybrid physical models; spacecraft fault literature explicitly describes active probing to separate overlapping hypotheses. ESA's older AFDIR work combined Bayesian/model-based diagnosis with graceful reconfiguration. [JPL Remote Agent](https://www.jpl.nasa.gov/nmp/ds1/tech/autora.html), [NASA HyDE](https://ntrs.nasa.gov/citations/20120007370), [NASA spacecraft active-diagnosis review](https://ntrs.nasa.gov/citations/20210020739), [ESA AFDIR](https://www.esa.int/TEC/Software_engineering_and_standardisation/TEC4WBUXBQE_0.html) | Hypothesis maintenance, model-based diagnosis, recovery planning, and test selection are prior art—not a new AI-native invention surface. | These systems do not establish how cheaply the models can be built or maintained for a changing commercial fleet, or how well they absorb unstructured operational evidence. |
| Axelspace suspended GRUS-1E commercial operations after an attitude-control malfunction in December 2024. Four sibling satellites continued serving demand. Imaging had recovered by March 2025; commercial operations resumed in January 2026 after new automated-operation data-acquisition functions were developed and integrated. [Suspension](https://www.axelspace.com/news/news_20241220/), [recovery update](https://www.axelspace.com/news/news_20250331/), [commercial resumption](https://www.axelspace.com/news/grus-1e_commercial_operations/) | A current commercial ADCS incident can remove an asset from revenue operation and require new automation. Fleet redundancy can soften customer impact. | Axelspace does not disclose root cause, engineering time, revenue loss, or how much of the elapsed suspension was diagnosis versus qualification/integration. |
| In a **separate** July 2026 event, Axelspace reported that telemetry indicated two of GRUS-1E's four reaction wheels likely failed. Three-axis control could not be restored, so the company terminated commercial operations. [Axelspace termination notice](https://www.axelspace.com/news/grus1e_termination_of_commercial_operations/) | A redundant commercial spacecraft can still lose stable operation and the asset's remaining service after multiple wheel failures. | This establishes consequence and a second event on one spacecraft, not fleet-wide frequency or avoidable diagnostic delay. |
| After a 2026 Proba-3 anomaly caused loss of attitude, failure to enter safe mode, battery discharge, and loss of contact, an ESA/industry tiger team combined optical observations, radar, and brightness time series to infer spin and time recovery commands for when the solar panel might face the Sun. [ESA Proba-3 account](https://blogs.esa.int/proba-3/2026/03/12/where-is-proba-3s-coronagraph/) | A live case shows multimodal evidence synthesis, physical hypothesis formation, and timing a low-probability recovery intervention. | It is a rare flagship recovery, not evidence of a repeatable smallsat product market. |

## What is inferred—and not yet established

| Inference | Why it is plausible | What would disprove or weaken it |
|---|---|---|
| Similar ambiguous ADCS episodes recur often enough across smallsat fleets to support a product. | Spire explicitly links common anomalies across its fleet; Airbus observed the same AOCS anomaly on four spacecraft; Loft assigns a fleet technical authority. | Three target operators report fewer than a few consequential ambiguous cases per year, or say routine runbooks resolve almost all cases without material expert delay. |
| Faster diagnosis and a better next test can improve availability rather than merely produce a nicer report. | Airbus connects failure handling to availability; NASA requires simulation/approval; Axelspace lost one satellite's commercial operation for an extended period. | Operators say ground-contact, hardware, vendor, or regulatory latency dominates recovery time, so diagnostic decision time is not the constraint. |
| A cross-tool active-diagnosis agent could outperform today's workflow. | Evidence is fragmented across telemetry, logs, configuration, procedures, and simulators; current roles describe escalation and institutional knowledge. | A deterministic dependency matrix plus procedure retrieval and simulator search matches the agent on blinded cases, or existing platforms already recommend the same tests and reconfigurations. |
| A fleet or mission-as-a-service operator would buy rather than build. | Availability and operational scale are direct owner concerns. | Spire's internal program is a warning: the best-resourced targets may treat reliability automation as core IP and reject external tooling/data access. |

## Exact autonomy boundary after onboard automation

### Already automated or strongly productized

- millisecond-to-second attitude estimation and feedback control;
- limit checking, watchdogs, equipment status monitors, sensor voting, redundancy switching, and safe-mode entry for anticipated faults;
- routine pointing, power, communications, scheduling, health monitoring, anomaly notifications, and some automatic recovery at fleet platforms;
- anomaly detection, telemetry forecasting, search/correlation, and generic root-cause assistance.

Commercially, Spire markets health monitoring, automated fault recovery, anomaly notifications, and “lights-out” management of 100+ satellites. [Spire Constellation Management Platform](https://spire.com/space-services/constellation-management-platform/) OrbAstro says platform-level pointing and attitude control are automatic, its AI engine flags/prioritizes anomalies, and its operations service covers investigation and recovery; it retains final authority for platform safety, commanding, and safe-mode response. [OrbAstro customer journey](https://orbastro.com/customer-journey)

ESA also reports that its Operations CompAnIon is used on six missions and an LLM root-cause anomaly assistant is operational on two missions. [ESA A²I roadmap](https://esoc.esa.int/a2i-roadmap-esas-missions-operations) Therefore **“LLM reads telemetry and explains the anomaly” is not a novel or sufficient wedge.**

### Still human-owned in the evidence

The surviving boundary is the exception path:

1. decide whether apparently related symptoms share a cause;
2. reconcile telemetry with mode, configuration, commands, and physical expectations;
3. construct competing hypotheses for an unmodeled or ambiguous signature;
4. choose the safest test or degraded reconfiguration that will separate those hypotheses;
5. simulate or reproduce the command on an engineering model when confidence is low;
6. approve, delay, modify, or reject the command and interpret its result;
7. feed the learned failure mode back into FDIR, procedures, and future designs.

Spire's Mission Assurance description directly supports steps 1, 4, and 7; NASA's MOC description supports steps 4–6; the Proba-3 episode demonstrates steps 2–4. Whether one individual owns the complete loop at a small commercial operator is still unknown.

## Strongest cheap baseline

A serious probe must beat the **composition** below, not a strawman threshold:

1. **Onboard containment:** mode-aware limit checks and residuals, watchdogs, sensor validity/voting, redundant-resource switching, and safe mode.
2. **Structured diagnosis:** an FMEA/fault tree or dependency-matrix reasoner. NASA's open-source [AOS Diagnostic Reasoner](https://github.com/nasa/aos-dr) consumes pass/fail outputs from the cFS Limit Checker and maps them to system-specific failure modes using a D-matrix.
3. **Model-based active diagnosis:** a Livingstone/HyDE/AFDIR-style physical or causal model that maintains candidate modes, selects a test or recovery path, and updates after the observation.
4. **Statistical detection/localization:** a reproducible multivariate telemetry detector. [ESA-ADB](https://github.com/kplabs-pl/ESA-ADB) is a stronger reference point than comparing only with a hand-set threshold.
5. **Ground procedure:** approved runbook, plots/dashboard, anomaly history, and subsystem-expert review.
6. **Action validation:** command-plan simulation, followed by flat-sat or engineering-model testing when confidence is insufficient.

NASA lists Adam Sweet and Chris Teubert as public contacts for AOS-DR. They are named contacts for understanding the diagnostic baseline, **not confirmed ADCS operators, product validators, or buyers.**

## Replay, simulation, and data access

### Public access that exists

**Basilisk:** The current [fault-list example](https://avslab.github.io/basilisk/_modules/scenario_FaultList.html) injects a reaction-wheel power-limit fault and latitude-dependent magnetometer noise and exposes attitude/rate error, wheel speed, magnetometer output, and latitude. Basilisk is sufficient to create hidden-fault episodes and test whether a system can distinguish confounded causes and choose a safe simulated intervention.

**ESA real telemetry:** The [ESA Anomaly Dataset](https://github.com/esa/anomaly-dataset) provides curated, real telemetry anomalies from three missions; [ESA's release](https://esoc.esa.int/esa-releases-building-block-open-database-satellite-anomalies) explicitly includes attitude disturbances among its examples. The public [benchmark paper](https://arxiv.org/abs/2406.17826) and code support anomaly-detection evaluation.

However, a schema/documentation audit found anomaly intervals, affected channels, telemetry, telecommands, and events—not operator hypotheses, the command approved as a diagnostic test or recovery, alternatives rejected, or a labeled post-action success outcome. Mission/channel semantics are anonymized. Consequently:

- it can test anomaly detection and affected-channel localization;
- it cannot by itself score safe reconfiguration or “best next test” selection;
- it cannot support physics-grounded ADCS attribution without private semantic mapping.

### What a real operational replay requires

At minimum, one de-identified incident packet must contain:

- pre-fault and post-fault telemetry with channel semantics and units;
- mode, configuration, software version, command, and FDIR event history;
- hypotheses considered at each decision point;
- diagnostic or recovery commands attempted, with safety/abort constraints;
- observed response and operator disposition;
- time, contacts, data, or availability lost.

Airbus's study had real telemetry from four similar spacecraft plus engineering test benches and constellation simulators. OrbAstro describes flat-sat and day-in-the-life testing across nominal, off-nominal, and recovery procedures. Those sources show a credible private evaluation route—but obtaining that access is the core business-development gate, not a later implementation detail.

## The one current-agent implementation edge worth falsifying

### Claim

A current tool-using system can reduce the engineering effort required to construct, update, and operate an active-diagnosis workflow—and possibly reduce safe tests and expert iterations—because it can jointly:

- maintain and update multiple physical failure hypotheses;
- connect telemetry with configuration, commands, modes, and procedures;
- run candidate interventions against a simulator or engineering model;
- choose the next test by expected information gain subject to explicit safety constraints;
- predict the directional telemetry response that would support or reject each cause;
- cite evidence and abstain when the model or available data are insufficient.

The novelty claim is **not** hypothesis maintenance or test selection. It is lower-cost, evidence-grounded integration across the physical model and changing operational artifacts, especially when the encoded model is incomplete. This is not a claim that an LLM should directly command a spacecraft. The first artifact is a shadow-mode investigation harness whose output is reviewed by an engineer.

### One- or two-day technical falsifier

Create blinded Basilisk episodes with at least two observationally confounded causes—for example reaction-wheel torque/power degradation, sensor bias/noise, and an external disturbance—plus mode and command history.

For each decision step, require the system to return:

1. calibrated ranked hypotheses;
2. the telemetry and physical relation supporting each;
3. one low-risk discriminating test or degraded configuration;
4. expected directional changes and abort limits;
5. abstention when no safe discriminating action exists.

Compare with:

- deterministic residual/limit rules;
- an AOS-DR-like D-matrix;
- a model-based or Bayesian active-diagnosis planner with the same action set;
- a fixed expert-authored recovery tree;
- optionally, the strongest practical statistical detector for detection/localization.

Measure unsafe recommendations, correct isolation after each observation, number of interventions or simulated contacts to discriminate, time to recover pointing, constraint violations, and calibrated abstention on unseen faults. A result on Basilisk is **technical evidence only**; it is not evidence of flight safety, operator demand, or cross-bus generalization.

### Kill criteria

Stop treating D-01 as an AI wedge if any of these survives a fair test:

1. the purpose-built model-based active-diagnosis baseline matches the agent on blinded confounded faults at lower construction and maintenance cost;
2. the agent's gains disappear with noisy, missing, shifted, or unseen telemetry;
3. it recommends any unsafe action rather than abstaining;
4. practitioners say they do not choose diagnostic tests/reconfigurations in this way;
5. three target operators report that ambiguous ADCS diagnosis consumes immaterial time or is too rare to fund;
6. operators cannot provide a de-identified case, semantic simulator, or shadow-mode evaluation route;
7. existing mission platforms already choose and validate the same interventions, leaving only human authorization.

## Validator and economic owner

### Technical validators identified

- **Method/baseline contacts:** Adam Sweet and Chris Teubert, named maintainers/contacts in NASA's AOS-DR repository.
- **Operational validator roles:** Loft's Attitude Guidance & Performance Engineer is explicitly the fleet ADCS technical authority and diagnoses anomalies; Spire's Mission Assurance role leads anomaly investigations and judges recovery steps.

No willing individual has been confirmed. A named role or public email is not a validation receipt.

### Economic owner hypothesis

The plausible owner is a **Head/Director of Satellite Operations, Mission Assurance, or Space Reliability** accountable for fleet availability, recovery time, operations staffing, and customer SLAs. At a mission-as-a-service provider, the economic owner may instead be the program or operations executive who owns customer mission delivery while the ADCS engineer is the technical judge.

No named budget owner, procurement route, or willingness to pay has been established. The current evidence also supports a strong counter-hypothesis: large fleet operators view this as core reliability infrastructure and build it internally.

## Hard-gate assessment

| Gate | Verdict | Reason |
|---|---|---|
| One bounded decision | **WEAK PASS** | One post-FDIR decision is normalized, but the exact recurring commercial decision sentence is synthesized and still needs practitioner correction. |
| Material consequence | **PASS** | Safe mode, loss of pointing/data, consumed redundancy, extended commercial suspension, and asset-loss risk are observable outcomes. |
| Credible commercial recurrence | **WEAK PASS** | Airbus shows recurrence on four spacecraft; Spire and Loft assign current fleet roles to common anomalies and ADCS diagnosis. Incidence and labor are not quantified. |
| Human-owned uncertainty | **WEAK PASS** | Current roles and NASA guidance place RCA, recovery judgment, simulation, and upload approval with people; public evidence does not show that one recurring commercial role owns the exact next-test decision as normalized. |
| Named baseline and observable result | **PASS** | Limit/residual FDIR, D-matrix diagnosis, model-based active diagnosis, recovery trees, expert review, and simulator/HIL form a strong measurable baseline. |
| Accessible decision replay | **WEAK** | Basilisk supports a synthetic falsifier; public real telemetry lacks semantic action/outcome labels for safe reconfiguration. |
| Specific AI advantage | **WEAK** | Active diagnosis across tools is specific and falsifiable, but generic detection/RCA is already occupied and superiority over structured diagnosis is unproven. |
| Plausible technical-judge role | **PASS ROLE / FAIL WILLINGNESS** | Relevant ADCS and mission-assurance roles exist, but no individual has agreed to correct or score the decision. |
| Economic owner and budget | **FAIL** | No named budget owner, data route, purchase motion, or buying evidence is confirmed. |

## Verdict and next earned question

**Overall: WEAK. Do not advance D-01 as a product thesis or full PH-03 build yet.**

The broader anomaly workflow is real, recurring at least in some fleets, human-owned above routine automation, and consequential. What has not survived is the claim that anomaly diagnosis, hypothesis tracking, or active test selection is new. The surviving modern wedge is narrower: make model-based diagnosis cheaper to build and maintain while grounding it in changing configuration, procedures, history, and simulator evidence. Both its technical advantage and commercial accessibility remain hypotheses.

The cheapest justified action is one small conversation-magnet benchmark plus practitioner correction, not a polished product:

1. implement two or three confounded Basilisk fault episodes and the deterministic baseline;
2. show a one-page trace of `evidence → hypotheses → proposed test → expected response → actual response`;
3. send it to an operational ADCS or mission-assurance engineer and ask for one correction plus one de-identified real episode;
4. only reopen PH-03 if a practitioner confirms the decision, supplies a replay route, and says decision latency or repeated expert effort matters.

The next access question is:

> Think of the last attitude-control anomaly where the first alarm or safe mode did not reveal the cause. What competing causes did you consider, what command or test did you choose next, what made it safe enough to approve, and what did waiting or choosing incorrectly cost?

## What remains unknown

- annual ambiguous-ADCS incident rate by fleet size and bus type;
- median expert-hours, contacts, and outage attributable specifically to diagnosis/action selection;
- whether one recurring cross-bus exception class exists;
- whether target operators expose semantic telemetry and command history to outside tools;
- whether their incumbent stack already recommends tests or only detects/retrieves/summarizes;
- who holds budget and whether reliability automation is bought, bundled with operations, or always built internally;
- whether a public simulator benchmark correlates with operator performance on a real case.
