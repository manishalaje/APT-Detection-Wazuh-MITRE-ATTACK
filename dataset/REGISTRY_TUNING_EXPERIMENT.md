# Controlled registry severity-differentiation experiment

## Source manifests

This dataset consolidates two original 20-case CSV manifests supplied from the Wazuh research host:

- Baseline-labelled configuration: `APTBAS_20261215_221134`, first case created at 2026-12-15 22:11:34.1042330 +05:30.
- Tuned-labelled configuration: `APTEXP_20261215_215441`, first case created at 2026-12-15 21:54:41.1504568 +05:30.

**Chronology caveat:** the tuned-labelled run timestamps precede the baseline-labelled run timestamps by approximately 16 minutes 52.954 seconds. Therefore, “baseline” and “tuned” in this dataset are configuration labels taken from the supplied manifests; they must not be described as chronological before/after phases without an independently documented explanation of the order in which configurations were applied. The evidence supports a comparison of the two labelled configurations, but the chronology should be resolved with the experiment notes before making a causal claim that tuning produced the change.

The source manifests define 10 control-labelled cases (C01-C10) and 10 heuristic pattern-match cases (P01-P10). All 40 registry-value operations (20 per run) were marked `CreatedAndRemoved` with empty error fields.

## Observed detection outcomes

Observed rule and severity fields in the consolidated CSV are kept separate from the manifests' `ExpectedRule` fields. These observed outcomes reflect the earlier review of Wazuh archive evidence:

- Baseline-labelled controls C01-C10: rule 100202, level 12.
- Tuned-labelled controls C01-C10: rule 100202, level 5.
- Baseline-labelled payload cases P01, P02, P05-P08, P10: rule 100202, level 12.
- Baseline-labelled P03, P04, P09: built-in Wazuh rule 92301, level 12.
- Tuned-labelled payload cases P01, P02, P05-P08, P10: custom rule 100210, level 12.
- Tuned-labelled P03, P04, P09: built-in Wazuh rule 92301, level 12.

Across the baseline-labelled configuration, all 10 control-labelled and all 10 payload-labelled cases generated level-12 alerts. Across the tuned-labelled configuration, all 10 control-labelled cases generated level-5 alerts while all 10 payload-labelled cases remained at level 12. Thus, the level-12 classification count differs from 20/20 in the baseline-labelled configuration to 10/20 in the tuned-labelled configuration, a 50% difference in this controlled synthetic test set, while retaining level 12 for all 10 payload-labelled cases. Because of the timestamp ordering caveat above, do not describe this as a chronological before/after effect until the run order and configuration state are independently reconciled.

## Interpretation limits

- The controls and payload-labelled inputs are synthetic registry-value test cases; they are not a sample of real user activity or real malware.
- This experiment evaluates severity differentiation for this 20-case set. It does not establish a general false-positive rate, precision, recall, accuracy, or effectiveness against real-world APTs.
- A Run-key registry value event records a registry value change. It does not prove that the referenced program or script executed.
- The tuned manifest lists 100210 as the expected rule for all payload cases, but P03/P04/P09 were observed under built-in rule 92301. This discrepancy is preserved rather than silently relabelled as a 100210 match.
- Stored values and timestamps are retained from the two manifests. No endpoint hostname, username, SID, private IP, or raw Windows event payload is included.

## Files

- `registry_severity_tuning_results.csv`: one row per unique test case with baseline-labelled and tuned-labelled manifest metadata and observed detection outcomes.
