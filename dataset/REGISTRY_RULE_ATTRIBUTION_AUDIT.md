# Registry expected/observed-rule attribution audit (18 December 2026)

## Source data examined

- Baseline-labelled manifest: APTBAS_20261215_221134
- Tuned-labelled manifest: APTEXP_20261215_215441
- Consolidated public case-level file: dataset/registry_severity_tuning_results.csv
- Manager chronology and rule-file metadata recovered from the author's supplied audit transcript.

The primary matrix-specific Wazuh alerts.json/archives.json records were not included in the evidence available for this audit. Three JSONL smoke-test records were available at approximately 16:06 UTC, before either matrix started, and cannot validate the 40 cases.

## Manifest chronology

- Tuned-labelled run begins: 2026-12-15 21:54:41.1504568 +05:30 (16:24:41.1504568 UTC).
- Baseline-labelled run begins: 2026-12-15 22:11:34.1042330 +05:30 (16:41:34.1042330 UTC).
- Tuned-labelled run begins approximately 16 min 52.954 s before baseline-labelled run.
- Wazuh manager start completed at 16:41:22 UTC, 12 seconds before baseline-labelled manifest start.
- Available rule-file timestamps and shell-history output do not establish the exact XML loaded for each run.

## Expected versus stored observed rule fields

| Labelled matrix / case group | Manifest ExpectedRule | CSV stored observed_rule | Severity |
|---|---:|---:|---:|
| Baseline-labelled controls C01–C10 | 100202 | 100202 | 12 |
| Tuned-labelled controls C01–C10 | 100202 | 100202 | 5 |
| Baseline-labelled P01, P02, P05–P08, P10 | 100202 | 100210 | 12 |
| Baseline-labelled P03, P04, P09 | 92301 | 92301 | 12 |
| Tuned-labelled P01, P02, P05–P08, P10 | 100210 | 100210 | 12 |
| Tuned-labelled P03, P04, P09 | 100210 | 92301 | 12 |

The table reports the fields as stored in the consolidated CSV; it does not independently validate the recorded observed rule for any case.

## Interpretation

The CSV records alert outcomes for 20/20 cases in each labelled matrix. All baseline-labelled outcomes are level 12; tuned-labelled controls are level 5 and tuned-labelled pattern-match cases remain level 12. However, expected/observed-rule mismatches occur for seven baseline-labelled and three tuned-labelled pattern cases, matrix-specific raw alerts/archives are unavailable, and the run chronology is reversed.

Therefore:
- Retain the manifest labels and stored fields as descriptive records.
- Do not infer which rule XML was actually loaded for each matrix.
- Do not claim a causal before/after tuning effect.
- Do not describe the severity difference as a measured reduction in real-world false positives or detection accuracy.

The manuscript reports these limitations. A defensible re-run must hash and preserve the exact live rules XML immediately before each matrix, log manager restart completion and synchronize test timestamps, then link each case to its primary Wazuh alert and Windows event.
