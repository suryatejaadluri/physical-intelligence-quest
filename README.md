# Physical Intelligence Quest

This repository is the durable evidence and build system for one quest:

> Build AI systems that understand physical machines well enough to diagnose model–reality mismatch, propose safe interventions, and improve measurable real-world outcomes.

The work proceeds through numbered venture probes. Each probe holds one physical product or machine surface long enough to earn a mechanism foothold, locate a consequential human-owned decision, build a falsifiable artifact, and ask reality whether further investment is justified.

## Current position

- **Active probe:** `PR-01 — Spacecraft Attitude Control`
- **Completed:** `PR-01 / PH-01 — Mechanism Foothold`
- **Active:** `PR-01 / PH-02 — Decision Bottlenecks`
- **Current receipt:** a source-linked packet containing no more than three normalized decision episodes and an explicit advance, extend, or park verdict

## Two tools, two jobs

- **GitHub is the evidence source of truth:** research, sources, code, datasets metadata, baselines, evaluation artifacts, and phase receipts.
- **Notion is the execution surface:** probe gallery, phase/status boards, subtasks, owners, and next actions.

Status in Notion never proves a phase is complete. A phase advances only when its receipt exists here.

[Open the Physical Intelligence Quest dashboard in Notion](https://app.notion.com/p/3cea5e2a0c40819da148c8f98c162f9d?pvs=204).

## Repository map

```text
.
├── QUEST.md                         # Mission, selection principles, and non-goals
├── CODEBOOK.md                      # PR / PH / D naming and phase gates
├── NOTION.md                        # Dashboard boundary and canonical links
├── CONTRIBUTING.md                  # Evidence, privacy, and promotion rules
├── probes/
│   └── pr-01-spacecraft-attitude-control/
│       ├── probe.yaml               # Machine-readable current state
│       ├── ph-01-mechanism-foothold/
│       │   └── receipts/
│       └── ph-02-decision-bottlenecks/
│           ├── candidates/          # D-01 through D-03
│           ├── research/            # Sourced technical and workflow evidence
│           ├── evidence/            # Data provenance and access notes
│           ├── code/                # Code only when the phase earns a build
│           └── receipts/            # The phase-closing decision packet
├── shared/                          # Reusable research and code across probes
└── templates/                       # Decision-card and phase-receipt templates
```

Future probe folders are created only when a new physical surface is deliberately opened. Future phase folders are created only when the preceding receipt exists.

## Evidence language

Every consequential claim is labeled as one of:

- **Observed:** directly measured or present in a cited source.
- **Practitioner supplied:** provided or corrected by a named domain practitioner.
- **Inferred:** a reasoned interpretation of evidence.
- **Hypothesis:** a falsifiable belief being tested.
- **Unknown:** important information that remains unavailable.

## Immediate work

Open [`PR-01 / PH-02`](probes/pr-01-spacecraft-attitude-control/ph-02-decision-bottlenecks/README.md). The phase is discovery, not product selection: prove recurrence and consequence before favoring whichever candidate is easiest to simulate.
