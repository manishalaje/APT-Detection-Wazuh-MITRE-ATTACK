# Dataset and sanitized evidence

This directory contains source-derived aggregate results and controlled synthetic experiment records, along with CSV templates.

## Published evidence files

- `correlation_rule_occurrences.csv`: number of historical correlated records containing each rule ID.
- `correlation_technique_occurrences.csv`: number of historical correlated records containing each ATT&CK technique ID.
- `CORRELATION_AGGREGATES.md`: provenance, time range, aggregation method, and interpretation limits for the historical correlation aggregates.
- `registry_severity_tuning_results.csv`: one row for each of the 20 controlled registry test cases, consolidating baseline and tuned manifest fields with observed Wazuh rule/level outcomes.
- `REGISTRY_TUNING_EXPERIMENT.md`: source-run details, observed outcomes, and limitations for the controlled severity-tuning experiment.

The correlation CSVs count record occurrences, not raw alert totals or unique incidents. Rows overlap because one correlated record can contain multiple rules and techniques.

The registry experiment includes synthetic control-labelled and payload-labelled test inputs. It demonstrates severity differentiation on this 20-case test set; it does not establish a general false-positive rate, accuracy, or effectiveness against real-world APTs. Manifest expected rules are distinguished from observed rules. In particular, P03/P04/P09 were observed via built-in rule 92301 rather than custom rule 100210.

## Templates

- `templates/alert-evidence-template.csv`
- `templates/controlled-registry-test-template.csv`
- `templates/resource-observation-template.csv`

They are schemas only and contain no fabricated measurements.

## Privacy and sanitization

The published aggregates exclude agent names and IDs, hostnames, IP addresses, event descriptions, raw log lines, and per-event timestamps. The registry CSV includes the test registry values and local timestamps from the supplied manifests, but excludes endpoint hostname, username, SID, private IP, and raw Windows event payloads.

Raw `alerts.json`, `incidents.jsonl`, Windows event logs, PCAPs, and generated reports containing identifying agent names are intentionally not included. Before publishing any additional data, remove or consistently pseudonymize usernames, machine names, internal IP addresses, email addresses, URLs containing personal or authentication data, file paths containing personal directories, tokens, and secrets.
