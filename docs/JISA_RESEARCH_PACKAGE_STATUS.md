# JISA research package status (18 December 2026)

This repository remains **private and in preparation**. It contains a reviewed implementation snapshot and sanitized laboratory aggregates. It is not a completed public reproducibility release.

## Main research artifacts
- `docs/EXPERIMENT_LOG.md` — environment, version, and test observations.
- `docs/RULE_REVIEW.md` — deployed local-rule inventory, rule evidence, and ATT&CK caveats.
- `dataset/` — sanitized aggregates, registry test outcomes, network-filter tests, and resource samples.
- `scripts/` — deployed correlation and report script snapshots.
- `sysmon/` — original and candidate-v3 configurations plus diagnostic notes.
- `wazuh-rules/` — research-specific rules and separate Event ID 3 observability rule.

## Author and submission status
- The author has confirmed a single-author manuscript: Manish A. M.
- The title-page affiliation has been expanded to the institution's published full postal address.
- A draft author biography is prepared; a passport-type author photograph remains outstanding for JISA submission.
- A proposed sole-author CRediT statement is included in the manuscript and must be verified by the author.
- Funding status: the author confirms this was an academic mini-project with no specific external research grant; the manuscript states this explicitly.
- Competing-interest status: the author confirms no competing financial interests or personal relationships that could have influenced the work. The manuscript contains this statement.
- The generated Elsevier Declaration of Interests Word document has been received, visually checked, and included in the local JISA submission working package. It is not part of the public Zenodo research-data archive.
- No Zenodo record or DOI exists yet. The account holder must review rights/privacy, select licences, upload and publish.

## Current research limitations
- Frozen aggregate tables describe 261 correlation records; a later audit found 271 records and 43,383 event objects but did not regenerate those tables.
- Registry manifest timestamps reverse the assumed baseline/tuned chronology; exact historical loaded XML is not established.
- The T1105 tag is largely inherited from file-creation/compression rules and is not evidence of confirmed transfer.
- No independent ground-truth corpus or conventional detection metrics are available.
- Resource measurements have synchronization and CPU-accounting limitations.

## Release gate
Do not make this repository public or mint a release until raw logs, credentials, personal paths, host identifiers and private addresses have been excluded; an appropriate licence has been selected by the rights holder; files have been checksummed; and a versioned deposit has been reviewed. A Zenodo DOI must only be stated after Zenodo actually assigns one.
