# Dataset and sanitized evidence

This directory contains CSV templates and a sanitized historical aggregate snapshot derived from the Wazuh correlation output.

## Published aggregate files

- `correlation_rule_occurrences.csv`: number of correlated records containing each rule ID.
- `correlation_technique_occurrences.csv`: number of correlated records containing each ATT&CK technique ID.
- `CORRELATION_AGGREGATES.md`: provenance, time range, aggregation method, and interpretation limits.

These are record-occurrence counts, not raw alert totals or unique incidents. Rows overlap because one correlated record can contain multiple rules and techniques. See the metadata file before interpreting or citing the CSVs.

## Templates

- `templates/alert-evidence-template.csv`
- `templates/controlled-registry-test-template.csv`
- `templates/resource-observation-template.csv`

They are schemas only and contain no fabricated measurements.

## Privacy and sanitization

The published aggregates exclude agent names and IDs, hostnames, IP addresses, event descriptions, raw log lines, and per-event timestamps. Raw `alerts.json`, `incidents.jsonl`, Windows event logs, PCAPs, and generated reports containing identifying agent names are intentionally not included.

Before publishing any additional data, remove or consistently pseudonymize usernames, machine names, internal IP addresses, email addresses, URLs containing personal or authentication data, file paths containing personal directories, tokens, and secrets. Keep any mapping from pseudonyms to real systems offline and private.
