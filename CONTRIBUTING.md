# Working Agreements

## Before adding a claim

1. Label it `Observed`, `Practitioner supplied`, `Inferred`, `Hypothesis`, or `Unknown`.
2. Link the primary source or record where possible.
3. Include the access date for time-sensitive sources.
4. State what the evidence does **not** establish.

## Before adding code

1. Name the decision and outcome the code is meant to test.
2. Declare the cheapest credible baseline.
3. Specify the input, output, metric, success threshold, kill threshold, and error cost.
4. Keep synthetic, simulated, measured, and practitioner-supplied evidence separate.
5. Put exploratory output in ignored `outputs/`; promote only inspectable receipts.

## Privacy and safety

- Never commit credentials, tokens, personal data, export-controlled material, proprietary telemetry, or partner-supplied raw data without explicit permission and a reviewed storage policy.
- Store public dataset metadata and retrieval instructions rather than large raw files.
- All early decision systems operate in replay or shadow mode. No artifact in this repository is authorized to command a physical system.

## Completion rule

A checked task is not a phase receipt. The active phase changes only when the required receipt is committed and the probe manifest is updated.

