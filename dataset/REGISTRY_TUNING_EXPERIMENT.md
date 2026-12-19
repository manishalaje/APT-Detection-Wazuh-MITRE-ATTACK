# Controlled registry severity-differentiation experiment

## Source manifests and chronology

The consolidated CSV contains 20 case rows and records the following manifest labels and first-case timestamps:

- Baseline-labelled configuration: APTBAS_20261215_221134, first case recorded at 2026-12-15 22:11:34.1042330 +05:30 (16:41:34.1042330 UTC).
- Tuned-labelled configuration: APTEXP_20261215_215441, first case recorded at 2026-12-15 21:54:41.1504568 +05:30 (16:24:41.1504568 UTC).

The tuned-labelled run precedes the baseline-labelled run by approximately 16 minutes 52.954 seconds. The labels do not establish a verified chronological before/after sequence or identify the exact rule XML loaded for either run.

The CSV contains ten control-labelled cases (C01-C10) and ten heuristic pattern-match cases (P01-P10). The stored status fields mark all 40 registry-value operations as CreatedAndRemoved with empty error fields. The original source manifests are not included, so these status values are preserved as recorded rather than independently revalidated here.

## Fields and stored outcomes

The CSV retains manifest expected-rule fields separately from rule and severity fields stored in an earlier archive-evidence review. The latter are stored prior-review fields, not independently re-verified case-level detections, because matrix-specific primary Wazuh alerts.json and archives.json records are unavailable.

The values in the CSV are:

- Baseline-labelled controls C01-C10: expected 100202; stored rule 100202, level 12.
- Tuned-labelled controls C01-C10: expected 100202; stored rule 100202, level 5.
- Baseline-labelled P01, P02, P05-P08 and P10: expected 100202; stored rule 100210, level 12.
- Baseline-labelled P03, P04 and P09: expected 92301; stored rule 92301, level 12.
- Tuned-labelled P01 and P02: expected 100202 in the CSV; stored rule 100210, level 12.
- Tuned-labelled P05-P08 and P10: expected 100210; stored rule 100210, level 12.
- Tuned-labelled P03, P04 and P09: expected 100210; stored rule 92301, level 12.

A literal comparison of the CSV's expected-rule and stored-rule fields yields seven baseline-labelled mismatches and five tuned-labelled mismatches. The tuned P01/P02 expected-rule values are internally inconsistent across this evidence package: the CSV lists 100202, while the earlier narrative note described all ten tuned-labelled pattern cases as expected rule 100210. The original manifests needed to resolve this conflict are absent. Do not silently change either source field or report the mismatch count as definitively resolved. See REGISTRY_RULE_ATTRIBUTION_AUDIT.md.

## Primary evidence gap

The matrix-specific Wazuh alerts.json/archives.json records needed to verify the rule ID and alert level for each case were not available. Three JSONL smoke-test alerts inspected during the evidence review occurred around 16:06 UTC, before either matrix began. Those smoke tests do not verify the 40 matrix cases.

Available manager-start chronology, historical rule-file timestamps and shell-history search do not identify the exact XML loaded for each matrix. Do not infer actual configuration loading from manifest labels, expected rules, stored observed rules or severity fields.

## Descriptive severity fields and interpretation limits

The CSV stores level 12 for all 20 baseline-labelled cases. For the tuned-labelled rows, it stores level 5 for C01-C10 and level 12 for P01-P10. These are descriptive fields in the consolidated CSV, not independently re-verified results from primary manager logs.

The data does not establish a chronological tuning effect, causal improvement, a general false-positive rate, precision, recall, accuracy or effectiveness against real-world APT activity. The control/pattern labels are synthetic test categories, not ground-truth labels for real user activity or malware. A Run-key value change does not prove that the referenced program or script executed.

A defensible repeat would preserve the original manifests; record the exact live rules XML SHA-256 and a copy immediately before each run; record successful Wazuh validation and manager restart completion; synchronize test timestamps; and retain a primary Wazuh alert/archive record and Windows event for every case.
