# Registry experiment chronology audit runbook

The registry manifests label one matrix `baseline` and one `tuned`, but their timestamps run in the reverse order. This read-only script gathers supporting manager-side metadata without changing the Wazuh installation.

## Run the audit

Copy `tools/registry_chronology_audit.sh` to the Ubuntu Wazuh VM and run:

```bash
sudo bash registry_chronology_audit.sh
```

The script writes a timestamped report in the invoking user's home directory. It records the current local-rules file hash, searches common lab directories for historical manifests/rule backups and hashes them, and scans manager journal/log messages in the UTC window corresponding to the two manifest creation times. It prints shell-history match counts rather than full commands.

## Manifest chronology

- Tuned-labelled first case: `2026-12-15 21:54:41.1504568 +05:30` = `16:24:41.1504568 UTC`.
- Baseline-labelled first case: `2026-12-15 22:11:34.1042330 +05:30` = `16:41:34.1042330 UTC`.
- The tuned-labelled run precedes the baseline-labelled run by `16m52.9537762s`.

## What would resolve it

The audit must connect an exact SHA-256 of the applied rule file to each matrix run. Useful evidence includes timestamped rule backups, a configuration-management log, operator automation logs, or manager journal entries explicitly showing the rule reload/restart and the file version applied. Current file hash and modification time alone cannot establish a historical state.

## If chronology remains unresolved

Retain both matrices as descriptive, separately labelled observations. Do not claim a chronological before/after improvement or causal tuning effect. The current results show alerts for all 20 labelled cases in both matrices, but the class labels are synthetic test categories, not real-world false-positive/true-positive ground truth.

## Safety

The script is read-only; it does not restart Wazuh, change rules, or execute registry test cases. Inspect and redact the generated report before sharing it because local paths and service messages may reveal environment information.