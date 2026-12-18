# Registry expected-rule / stored-rule attribution audit

Audit date: 18 December 2026. This note describes the fields in registry_severity_tuning_results.csv and the evidence that is or is not available.

## Source evidence available

- The consolidated 20-row case-level CSV is included.
- Manifest IDs and local start timestamps are recorded in the associated experiment note.
- The original baseline/tuned source manifest files are not included.
- Matrix-specific primary Wazuh alerts.json and archives.json records are not included.
- Three JSONL smoke-test alerts referred to in the evidence review predate both matrix start times and cannot validate these 40 labelled case executions.

## Chronology

- Tuned-labelled first case: 2026-12-15 21:54:41.1504568 +05:30 (16:24:41.1504568 UTC).
- Baseline-labelled first case: 2026-12-15 22:11:34.1042330 +05:30 (16:41:34.1042330 UTC).
- The tuned-labelled run precedes the baseline-labelled run by approximately 16 minutes 52.954 seconds.
- Available manager-start and rule-file timestamps do not identify the exact XML loaded for each matrix.

## Case-level field comparison as stored in the CSV

| Labelled matrix / cases | CSV manifest expected rule | CSV stored prior-review rule | Stored level | Count |
|---|---:|---:|---:|---:|
| Baseline C01-C10 | 100202 | 100202 | 12 | 10 |
| Tuned C01-C10 | 100202 | 100202 | 5 | 10 |
| Baseline P01, P02, P05-P08, P10 | 100202 | 100210 | 12 | 7 |
| Baseline P03, P04, P09 | 92301 | 92301 | 12 | 3 |
| Tuned P01, P02 | 100202 | 100210 | 12 | 2 |
| Tuned P05-P08, P10 | 100210 | 100210 | 12 | 5 |
| Tuned P03, P04, P09 | 100210 | 92301 | 12 | 3 |

Literal comparison of the CSV fields yields seven baseline-labelled mismatches and five tuned-labelled mismatches.

## Internal inconsistency requiring original manifests

The earlier narrative experiment note stated that the tuned manifest expected rule 100210 for all ten pattern cases. The CSV, however, records expected rule 100202 for tuned P01/P02 and 100210 for P03/P04/P05-P08/P09/P10. The original source manifests are not present, so this difference cannot be adjudicated from the archive. The fields must remain unchanged until the original manifests are recovered and checked.

## What can and cannot be concluded

The CSV stores a severity field for each of 20 cases in each labelled matrix. It stores level 12 for every baseline-labelled case; for tuned-labelled rows it stores level 5 for C01-C10 and level 12 for P01-P10. This is a description of the CSV's stored fields only.

Because primary Wazuh records and source manifests are unavailable, rule IDs cannot be independently verified for each case. The reversed timestamps also prevent the labels from being treated as a verified chronological before/after comparison. Do not infer which rules XML was loaded, claim a causal tuning effect, or describe the level-5 controls as a measured real-world false-positive reduction.

## Evidence required to resolve the issue

Recover the exact original manifests and matrix-specific primary Wazuh alerts/archives. For any repeat, hash and preserve the applied local-rules XML immediately before each matrix, record manager restart completion and UTC run boundaries, and link each case ID to its raw Windows event and Wazuh alert/archive record.
