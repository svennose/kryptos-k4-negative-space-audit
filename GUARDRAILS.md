# Guardrails

## No solution claim

This repository does not claim a solution to K4.

## Required distinctions

Use precise evidence labels:

- `EXCLUDED`: falsified within an explicit model scope.
- `NOT_EXCLUDED`: not falsified, but not evidence of solution.
- `OPEN`: insufficient evidence either way.
- `STATISTICAL`: statistical anomaly without direct plaintext proof.
- `SAMPLED_NULL`: sampled negative result, not exhaustive exclusion.
- `DOCUMENTARY_ONLY`: source reviewed, no computational audit.
- `CODE_NOT_AUDITED`: code not technically audited.
- `PREREGISTERED_NOT_RUN`: planned and documented, not executed.

## Positive-result requirements

Any positive-looking result should include:

- exact K4 indexing convention,
- crib-position handling,
- model degrees of freedom,
- negative controls,
- randomized or shifted controls where appropriate,
- full reproducibility metadata,
- source/provenance notes,
- clear statement of whether the claim is exhaustive, sampled, statistical, or documentary.
