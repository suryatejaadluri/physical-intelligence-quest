# Codebook

## Durable identifiers

- `PR-01`, `PR-02`, … identify a provisional physical product or machine surface.
- `PH-01` through `PH-07` identify the venture-probe phase.
- `D-01`, `D-02`, and `D-03` identify candidate decision episodes inside one probe during `PH-02`.

Use the descriptive name beside a code on first mention: `PR-01 — Spacecraft Attitude Control`.

Do not reuse a parked probe code for another machine. Do not advance a phase because a task was completed; advance only when the phase receipt exists.

## Phases

| Code | Phase | Required receipt |
|---|---|---|
| `PH-01` | Mechanism Foothold | Mechanism map plus one falsifiable behavior prediction |
| `PH-02` | Decision Bottlenecks | Source-linked packet with no more than three decision candidates |
| `PH-03` | Probe Design | Predeclared input, output, baseline, metric, success and kill criteria |
| `PH-04` | Build | Working, tested, inspectable artifact |
| `PH-05` | Technical Derisk | Result against the baseline, including boundary and negative tests |
| `PH-06` | Market and Access Derisk | Practitioner correction, sent access request, or explicit access verdict |
| `PH-07` | Advance, Iterate, or Kill | Investment decision with evidence and preserved technical capital |

## Phase 2 decision format

> When **[state or event]** occurs in **[machine or process]**, **[engineer/operator]** interprets **[observations]** and chooses **[action]**, affecting **[physical/economic outcome]** after **[feedback interval]**. The current baseline is **[rule/model/tool/workaround]**, and it fails or becomes expensive when **[condition]**.

## End-of-phase verdicts

- **Advance:** every hard gate survives and the next phase can be specified.
- **Extend:** exactly one recoverable gate is missing and a named 48-hour action can resolve it.
- **Park:** no candidate survives, the gap is already adequately automated, or access/evaluation is structurally unavailable.

