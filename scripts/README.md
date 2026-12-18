# Python analysis scripts

These files are source snapshots transcribed from the deployed lab scripts shared by the author on 2026-12-17. Their logic has not been refactored in this snapshot.

## Files

- `correlate.py`: tails the Wazuh `alerts.json` file from its current end and evaluates newly appended alert records. It considers alerts with rule level 6 or higher in a 600-second rolling window. It emits a correlated record when at least two distinct rule IDs are present and either at least two agent IDs or at least two MITRE technique IDs are present.
- `mitre_report.py`: scans the current `alerts.json` file, counts alert records with level 6 or higher, and writes JSON and HTML summaries.

## Runtime paths

Both scripts use the lab's Wazuh paths:

- Input: `/var/ossec/logs/alerts/alerts.json`
- Correlation output: `/var/ossec/logs/apt-correlation/incidents.jsonl`
- Report output directory: `/var/ossec/logs/apt-correlation`

The correlation process needs read permission on the alert log and append permission on its output file. The report process needs read permission on the alert log and write permission on the output directory. Use an appropriately restricted account; do not make logs world-readable.

## Dependencies and execution

Python 3 and the standard library only; no third-party packages are imported.

On the configured Wazuh manager, after reviewing paths and permissions:

```bash
sudo python3 /opt/apt-correlation/correlate.py
sudo python3 /opt/apt-correlation/mitre_report.py
```

The correlation script is continuous and waits for newly appended lines. The report script is a batch operation over the alert file as it exists when run.

## Limitations to preserve in research claims

### correlate.py

- Seeks to the end of `alerts.json` at startup, so it processes new alerts only; it does not replay historical records.
- Its deduplication key is only the sorted tuple of rule IDs. Once a combination is reported, that same combination is suppressed for the remainder of the process lifetime, even if it recurs in a later window.
- The rolling event queue and deduplication set are in memory; restarting the process loses both states.
- It does not explicitly handle log rotation or file truncation.
- Correlation is based on co-occurrence of rule IDs and either multiple agents or multiple MITRE technique IDs in a time window. Describe it as rule/technique co-occurrence correlation, not proof of an APT campaign or causal attack chain.
- Malformed or incomplete lines that raise the handled exceptions are skipped silently.

### mitre_report.py

- Counts alert records with level 6 or higher; it does not count unique incidents.
- Technique counts are occurrences across alert records. An alert containing multiple techniques contributes to multiple technique counts.
- Reads the current `alerts.json` only; rotated archives are not included.
- Generated JSON and HTML include agent names. Pseudonymize or remove agent identifiers before sharing generated reports publicly.
- It skips malformed records that raise `ValueError` or `TypeError`; unexpected schema errors may still stop execution.

## Data protection

Do not commit raw `alerts.json`, `incidents.jsonl`, generated reports containing identifiable agents, raw Windows event logs, packet captures, VM images, credentials, or secrets. Publish only reviewed, sanitized extracts needed to support the paper.

## Reproducibility

This folder preserves the deployed script logic as transcribed from the provided source. Any future portable/refactored version should be stored separately and clearly labelled as a revised implementation, not silently substituted for this snapshot.

### Additional correlation-output audit (2026-12-18)

A read-only audit of the live `incidents.jsonl` reported 271 valid records, zero malformed records, and 43,383 constituent event objects. The stored top-level timestamp field is `generated_at`; individual event timestamps are removed when the script constructs the output record. Thus, the generation-time range is available, but the exact original 600-second event windows cannot be reconstructed from this output alone. The audit found no mismatch between each record's stored rule-ID/technique sets and the corresponding sets recomputed from its constituent events, and no record failed the script's stored minimum correlation criteria.

T1105 appeared in all 271 records, but rule-level inspection showed that most contributing records/events inherited that tag from built-in file-creation or compression rules. This is ATT&CK metadata prevalence, not proof of 271 ingress-tool-transfer executions. The original 261-record occurrence CSVs remain a frozen earlier snapshot and have not been regenerated from the 271-record live audit.


## Figure generation

- `build_jisa_figures.py` generates Figures 1–7 from the sanitized aggregate CSVs in `dataset/`.
- Install Matplotlib and run `python scripts/build_jisa_figures.py` from the archive root.
- Figure source-to-output mapping and interpretation boundaries are documented in `figures/FIGURE_GENERATION.md`.
