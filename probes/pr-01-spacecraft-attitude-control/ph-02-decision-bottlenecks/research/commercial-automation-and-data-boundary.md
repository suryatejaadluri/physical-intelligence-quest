# Commercial Automation and Data Boundary

**Research pass:** 2026-09-01

**Purpose:** Prevent PR-01 from mistaking routine satellite-operations automation or generic anomaly detection for a new venture wedge.

## What is already productized or operational

### Routine fleet operation

**Observed:** Spire markets a Constellation Management Platform with smart scheduling, configuration distribution, software updates with rollback, health monitoring, anomaly notifications, automated fault recovery, and constellation optimization. It claims one person can manage more than 100 satellites and explicitly promises lights-out operations. [Spire Constellation Management Platform](https://spire.com/space-services/constellation-management-platform/)

**Implication:** `telemetry dashboard + alerts + command automation + scheduler` is an existing product category, not our invention surface.

### Repeated commissioning workflows

**Observed:** Planet describes commissioning 44 SuperDoves from one launch. The sequence included health assessment, detumbling, three-axis control, software updates, and ACS calibration through multiple substeps and imagery iteration. Planet says its automation workflows are monitored and assessed by operations teams and had been reused across 479 launched Dove satellites at the time of publication. [Planet commissioning account](https://www.planet.com/pulse/so-you-launched-a-satellite-now-what/)

**Implication:** Commissioning is recurrent at fleet scale, but a credible wedge must target the engineering judgment inside an automated workflow—not automate the checklist itself.

### Mission-operations AI

**Observed:** ESA's A²I roadmap covers automated health monitoring, diagnosis, decision recommendation and planning, AI-enhanced modelling and simulation, and operational data access. ESA reports:

- OCAI correlates telemetry/telecommand archives, procedures, anomaly reports, manuals, and human logs and is used across multiple missions;
- a short-term telemetry forecasting system is operational on one mission;
- an LLM root-cause anomaly assistant is operationalized on two missions;
- AI-enhanced operational simulators and calibration synchronization are explicit development directions.

[ESA A²I roadmap](https://esoc.esa.int/a2i-roadmap-esas-missions-operations) · [OCAI](https://ocai.space-codev.org/)

**Implication:** Generic retrieval, anomaly detection, forecasting, and root-cause summarization are already active programs. A new probe needs a physics-grounded action, model comparison, discriminating test, or recovery validation that those systems do not establish publicly.

## Evidence that human engineering work remains

### Current commercial responsibilities

**Observed:** A current Loft Orbital role covers multiple missions and platforms and asks one technical authority to define performance requirements, validate attitude-guidance algorithms, develop ADCS calibration strategy, resolve supplier anomalies, support customers, and diagnose in-orbit ADCS anomalies. The posted compensation range is USD 130,000–190,000. [Loft Attitude Guidance & Performance Engineer](https://jobs.lever.co/loftorbital/7e444994-afab-443b-b7eb-4ed6f745bf6a)

**Observed:** A current Spire mission-assurance role asks an engineer to lead anomaly investigations and failure reviews, assess mission impact, choose workarounds and recovery steps, connect common incidents across the fleet, feed lessons back into development, and improve FDIR and automation toward AI/ML-based systems. [Spire Software and Satellite Operations QA Engineer](https://spire.com/careers/job-openings/job/?gh_jid=8114332)

**Observed:** Current operator and engineering roles at Telesat, CesiumAstro, E-Space, Lynk, and Reflect Orbital separately mention telemetry assessment, anomaly response, commissioning, corrective recommendations, calibration updates, configuration and procedure maintenance, and automation for growing fleets. These postings are evidence that the work exists today, not proof of frequency, willingness to buy, or an external software budget.

**Inference:** The relevant role is a specialist, highly compensated engineer who reconciles telemetry, models, configuration, procedures, and mission consequences when routine automation is insufficient. The postings do **not** establish labor scarcity. The buyer or champion may be a Head/Director of Mission Operations, GNC lead, mission-assurance lead, or spacecraft-platform owner—not an ordinary console operator.

## Public-data reality

**Observed:** ESA released 11.6 GB of real telemetry from three missions with expert-curated anomaly annotations. The benchmarked missions contain 176 channels, more than 1.5 billion points, 3.5 million telecommand executions, and 844 annotated events. The associated paper says thousands of spacecraft operations engineers perform telemetry monitoring daily, that simple limit and known-pattern alarms are typical, and that sophisticated anomalies are still often detected manually. [ESA dataset](https://github.com/esa/anomaly-dataset) · [ESA-ADB paper](https://arxiv.org/abs/2406.17826)

**Observed boundary:** Mission identities, channel meanings, timelines, and physical variable types are anonymized. The authors explicitly say this prevents physics-informed or domain-specific approaches. The dataset evaluates detection and affected-channel localization; it does not expose the root-cause reasoning, recovery action, safety review, or physical outcome required for our full decision loop.

**Implication:** It is valuable evidence of recurrence and a possible generic detection baseline. It cannot by itself validate a physics-grounded ADCS diagnosis or recommended intervention.

## Market-boundary conclusion

The surviving opportunity surface is not “AI for satellite operations.” It is:

> When routine automation encounters model–reality mismatch, help a high-cost spacecraft engineer determine which physical hypothesis is still plausible, which safe test or calibration action will distinguish it, and what evidence is sufficient to approve the next configuration.

This keeps the broader quest intact: the output changes what engineers do to a real machine and creates a measurable feedback event. It also makes the strongest incumbents explicit:

1. existing onboard FDIR and safe modes;
2. fleet mission-control automation;
3. search and correlation systems such as OCAI;
4. anomaly detectors and telemetry forecasters;
5. classical estimation, simulation, and optimization;
6. model-based and Bayesian active-diagnosis systems;
7. experienced GNC and mission-operations engineers.

## Consequence for the three candidates

- **D-01 fault diagnosis:** survives only if it owns hypothesis discrimination, safe next-test choice, or recovery validation—not generic anomaly detection or document retrieval.
- **D-02 commissioning/calibration:** appears recurrent and naturally creates test–measure–update loops. It must be narrowed to one model-reality discrepancy and beat parameter estimation plus a scripted calibration campaign.
- **D-03 momentum trade-offs:** is physically consequential, but the core selection problem is already well matched to constrained optimization. Preserve it as a constraint/evaluation layer unless a practitioner exposes a recurring model-mismatch exception.

## Missing proof

- A recent commercial case with the actual observations, hypotheses, attempted action, feedback interval, and outcome.
- Time or calendar cost for one commissioning/calibration loop or anomaly investigation.
- Evidence that the same reasoning pattern recurs across similar buses or fleets.
- A willing engineer who will score a blinded synthetic case or correct the decision sentence.
- A lawful, acceptable route through export-control, spacecraft-safety, and proprietary telemetry/configuration constraints; these may structurally block external learning even when a workflow exists.
