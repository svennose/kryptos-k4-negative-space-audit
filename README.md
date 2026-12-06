# K4 Negative-Space Audit

Independent audit-oriented notes on Kryptos K4.

This repository does **not** claim a solution to K4.

Its purpose is to collect and publish structured notes on:

- candidate model families and historical audit leads pending scope-by-scope verification,
- model classes that remain open,
- guardrails against false positives,
- source/provenance tracking for community claims,
- reproducibility-oriented helper code.

## Use of AI assistance

I use AI assistance as a drafting, structuring, coding, and audit-support tool.

The research direction, hypothesis selection, sidequest design, source selection, and final editorial decisions are mine. In particular, the sidequests and investigative directions documented here come from my own K4 research process, not from autonomous AI discovery.

AI-generated or AI-assisted material should not be treated as authoritative by itself. Claims, summaries, code, and source notes require human review, explicit provenance, and reproducibility checks before they are treated as audit-relevant.

## Current status

- Target: Kryptos K4
- Status: `ACTIVE_UNSOLVED`
- Claim level: `NO_SOLUTION_CLAIM`
- Pipeline status: `LOCKED`
- Ready-to-run experiments: `[]`
- Next experiment slot: `E856`
- E856 status: `BLOCKED`

## Known crib sanity checks

The following known K4 crib positions are used only as sanity checks unless a specific experiment says otherwise:

- index 21: `EASTNORTHEAST`
- index 63: `BERLINCLOCK`

Indexing convention: zero-based unless otherwise stated.

## Evidence style

This repository distinguishes between:

- `EXCLUDED`
- `NOT_EXCLUDED`
- `OPEN`
- `STATISTICAL`
- `SAMPLED_NULL`
- `DOCUMENTARY_ONLY`
- `CODE_NOT_AUDITED`
- `PREREGISTERED_NOT_RUN`

A negative result is only meaningful within its explicit model scope.

## Public sidequest summaries

The following automatically generated sidequest index and dataset are preliminary. Most entries are generic placeholders, and their status labels have not been checked individually against the underlying experiments. The 105 records include duplicate numeric IDs; they do not represent 105 independently reviewed sidequests:

- [`SIDEQUESTS.md`](SIDEQUESTS.md)
- [`data/sidequest_summaries_v59_20_3_reviewed.json`](data/sidequest_summaries_v59_20_3_reviewed.json)

## Community links

This repository tracks related community repositories and documents in [`COMMUNITY_REPOS.md`](COMMUNITY_REPOS.md).

Mention or inclusion does not imply endorsement, authorship verification, or code audit.

## Important disclaimer

K4 remains unsolved.  
Nothing in this repository should be read as a confirmed plaintext, key, or solution path.


## E863–E868A audit record

This repository still makes no K4 solution claim. The additional artifacts record bounded negatives, weak exploratory enrichments, and a method demonstration.

- E863: W49/Half-Autokey bounded negative within tested scope.
- E864: low-degree fractionated-grid-key result 8/24 versus null maximum 7/24; no promotion.
- E866: tested digraphic reciprocal tableau family bounded negative.
- E867: fixed-pivot zipper variants negative.
- E868A: 81-core/16-indicator suffix-key test 6/24 versus null maximum 5/24; no readable plaintext.

All results are scope-limited. `ACTIVE_UNSOLVED`, `NO_SOLUTION_CLAIM`, and `ready_to_run_experiments: []` remain in force.
