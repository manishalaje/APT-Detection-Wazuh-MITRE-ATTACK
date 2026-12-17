# Controlled registry severity-tuning experiment

## Source manifests

This dataset consolidates two original 20-case CSV manifests supplied from the Wazuh research host:

- Baseline run: `APTBAS_20261215_221134` (created 2026-12-15, local time UTC+05:30).
- Tuned run: `APTEXP_20261215_215441` (created 2026-12-15, local time UTC+05:30).

The source manifests define 10 control-labelled cases (C01-C10) and 10 heuristic pattern-match cases (P01-P10). All 40 registry-value operations (20 per run) were marked `CreatedAndRemoved` with empty error fields.

## Observed detection outcomes

Observed rule and severity fields in the consolidated CSV are kept separate from the manifests' `ExpectedRule` fields. These observed outcomes reflect the earlier review of Wazuh archive evidence:

- Baseline controls C01-C10: rule 100202, level 12.
- Tuned controls C01-C10: rule 100202, level 5.
- Baseline payload-labelled cases P01, P02, P05-P08, P10: rule 100202, level 12.
- Baseline P03, P04, P09: built-in Wazuh rule 92301, level 12.
- Tuned payload-labelled cases P01, P02, P05-P08, P10: custom rule 100210, level 12.
- Tuned P03, P04, P09: built-in Wazuh rule 92301, level 12.

Thus, all 10 controls and all 10 payload-labelled cases generated a level-12 alert in the baseline phase. After tuning, all 10 controls generated level-5 alerts while all 10 payload-labelled cases remained at level 12. The high-severity classification count was therefore 20/20 before tuning and 10/20 after tuning, a 50% reduction in this controlled synthetic test set, while retaining high severity for all 10 payload-labelled cases.

## Interpretation limits

- The controls and payload-labelled inputs are synthetic registry-value test cases; they are not a sample of real user activity or real malware.
- The experiment evaluates severity differentiation for this 20-case set. It does not establish a general false-positive rate, precision, recall, accuracy, or effectiveness against real-world APTs.
- A Run-key registry value event records a registry value change. It does not prove that the referenced program or script executed.
- The tuned manifest lists 100210 as the expected rule for all payload cases, but P03/P04/P09 were observed under built-in rule 92301. This discrepancy is preserved rather than silently relabelled as a 100210 match.
- Stored values and timestamps are retained from the two manifests. No endpoint hostname, username, SID, private IP, or raw Windows event payload is included.

## Files

- `registry_severity_tuning_results.csv`: one row per unique test case with baseline and tuned manifest metadata and the observed detection outcomes.
