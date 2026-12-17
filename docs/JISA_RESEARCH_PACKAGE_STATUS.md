# JISA research package status (18 December 2026)

This repository remains **private and in preparation**. It contains the reviewed implementation snapshot and sanitized laboratory aggregates. It is not a completed public reproducibility release.

## Main research artifacts
- `docs/EXPERIMENT_LOG.md` — environment, version, and test observations.
- `docs/RULE_REVIEW.md` — deployed local-rule inventory, rule evidence, and ATT&CK caveats.
- `dataset/` — sanitized aggregates, registry test outcomes, network-filter tests, and resource samples.
- `scripts/` — deployed correlation and report script snapshots.
- `sysmon/` — original and candidate-v3 configurations plus diagnostic notes.
- `wazuh-rules/` — research-specific rules and separate Event ID 3 observability rule.

## Current research limitations
- Frozen aggregate tables describe 261 correlation records; a later audit found 271 records and 43,383 event objects but did not regenerate those tables.
- Registry manifest timestamps reverse the assumed baseline/tuned chronology.
- The T1105 tag is largely inherited from file-creation/compression rules and is not evidence of confirmed transfer.
- No independent ground-truth corpus or conventional detection metrics are available.
- Resource measurements have synchronization and CPU-accounting limitations.

## Release gate
Do not make this repository public or mint a release until raw logs, credentials, personal paths, host identifiers and private addresses have been excluded; an appropriate licence has been selected by the rights holder; files have been checksummed; and a versioned deposit has been reviewed. A Zenodo DOI must only be stated after Zenodo actually assigns one.