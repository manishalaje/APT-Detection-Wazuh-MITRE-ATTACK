# Controlled registry severity-differentiation experiment

## Source manifests

This dataset consolidates two 20-case CSV manifests supplied from the Wazuh research host:

- Baseline-labelled configuration: `APTBAS_20261215_221134`, first case created at 2026-12-15 22:11:34.1042330 +05:30.
- Tuned-labelled configuration: `APTEXP_20261215_215441`, first case created at 2026-12-15 21:54:41.1504568 +05:30.

**Chronology caveat:** the tuned-labelled run timestamps precede the baseline-labelled run timestamps by approximately 16 minutes 52.954 seconds. The words “baseline” and “tuned” are labels from the supplied manifests; they are not a verified chronological before/after sequence.

The manifests contain ten control-labelled cases (C01–C10) and ten heuristic pattern-match cases (P01–P10). All 40 registry-value operations were marked `CreatedAndRemoved` with empty error fields.

## Stored outcomes and expected/observed-rule mismatch

The case-level CSV stores the manifest's `ExpectedRule` separately from the prior-review `observed_rule` and severity fields. The recorded values are:

- Baseline-labelled controls C01–C10: stored observed rule 100202, level 12.
- Tuned-labelled controls C01–C10: stored observed rule 100202, level 5.
- Baseline-labelled pattern cases P01, P02, P05–P08 and P10: stored observed rule 100210, level 12, although the baseline manifest expected rule 100202 for these seven cases.
- Baseline-labelled pattern cases P03, P04 and P09: stored observed rule 92301, level 12; the baseline manifest also expected 92301.
- Tuned-labelled pattern cases P01, P02, P05–P08 and P10: stored observed rule 100210, level 12, matching the tuned manifest expectation.
- Tuned-labelled pattern cases P03, P04 and P09: stored observed rule 92301, level 12, although the tuned manifest expected 100210.

The CSV therefore shows level-12 outcomes for all ten pattern-match cases in each labelled matrix, but contains expected/observed-rule mismatches for seven baseline-labelled and three tuned-labelled cases. The values are preserved as recorded and are not normalized to make them agree.

## Primary evidence gap

The matrix-specific Wazuh `alerts.json`/`archives.json` records needed to independently verify the observed rule for each case were not available in the supplied evidence. The three JSONL smoke-test alerts inspected during the evidence review occurred around 16:06 UTC, before either matrix began (tuned-labelled at 16:24:41 UTC; baseline-labelled at 16:41:34 UTC). Those smoke tests do not verify the 40 matrix cases.

The available manager-start chronology, historical rule-file timestamps and shell-history search do not identify the exact XML loaded for each matrix. Do not infer actual configuration loading from manifest labels, expected rules or stored observed rules.

## Interpretation

The stored severity counts are descriptive for these synthetic test cases: all 20 cases in each labelled matrix have a stored alert outcome; all ten tuned-labelled control cases are level 5 and all ten pattern-match cases are level 12. This does not establish a chronological tuning effect, causal improvement, general false-positive rate, precision, recall, accuracy or effectiveness against real-world APT activity. A Run-key value change does not prove that the referenced program or script executed.

See `REGISTRY_RULE_ATTRIBUTION_AUDIT.md` for the case-level discrepancy summary.
