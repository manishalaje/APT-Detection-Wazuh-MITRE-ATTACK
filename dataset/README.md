# Dataset and sanitized evidence

This directory contains source-derived aggregate results and controlled synthetic experiment records, along with CSV templates.

## Published evidence files

- `correlation_rule_occurrences.csv`: number of historical correlated records containing each rule ID.
- `correlation_technique_occurrences.csv`: number of historical correlated records containing each ATT&CK technique ID.
- `CORRELATION_AGGREGATES.md`: provenance, time range, aggregation method, and interpretation limits for the historical correlation aggregates.
- `registry_severity_tuning_results.csv`: one row for each of the 20 controlled registry test cases, consolidating baseline and tuned manifest fields with observed Wazuh rule/level outcomes.
- `REGISTRY_TUNING_EXPERIMENT.md`: source-run details, observed outcomes, and limitations for the controlled severity-tuning experiment.
- `system_resource_observations.csv`: system-wide free-memory and CPU-component averages from the baseline and connected `vmstat` observations.
- `process_resource_observations.csv`: process-level RSS observations for both windows and detection-repeat CPU averages; baseline process CPU is withheld because the raw samples conflict with the monitor summary.
- `RESOURCE_MEASUREMENTS.md`: measurement provenance, calculations, anomaly handling, and interpretation limits for the resource observations.
- `sysmon_network_event_ingestion_validation.csv`: sanitized Windows/Wazuh archive evidence that TCP and UDP Sysmon Event ID 3 events were ingested under the temporary unfiltered diagnostic configuration.
- `sysmon_network_wazuh_alert_validation.csv`: result of a separate alert-layer search, which found no Wazuh alert records matching Sysmon Event ID 3 in the earlier diagnostic test window.
- `sysmon_network_filter_validation.csv`: sanitized controlled validation of the candidate v3 NetworkConnect filter, including a PowerShell TCP/443 positive test and UDP destination-port exclusion checks.

The correlation CSVs count record occurrences, not raw alert totals or unique incidents. Rows overlap because one correlated record can contain multiple rules and techniques.

The registry experiment includes synthetic control-labelled and payload-labelled test inputs. It demonstrates severity differentiation on this 20-case test set; it does not establish a general false-positive rate, accuracy, or effectiveness against real-world APTs. Manifest expected rules are distinguished from observed rules. In particular, P03/P04/P09 were observed via built-in rule 92301 rather than custom rule 100210.

The resource files intentionally preserve unresolved measurement limitations: the `vmstat` CPU component sums are below 100%, and baseline process CPU averages are not published because the raw samples do not reconcile with the monitor's summary rows. See `RESOURCE_MEASUREMENTS.md` before interpreting them.


The v3 filter validation records are bounded endpoint tests. UDP 5353/5355 absence is interpreted only for the controlled sends and observation window; UDP 5356 is the positive control. The VirtualBox loopback condition is present in the accepted runtime configuration but was not separately behavior-tested.

## Templates

- `templates/alert-evidence-template.csv`
- `templates/controlled-registry-test-template.csv`
- `templates/resource-observation-template.csv`

They are schemas only and contain no fabricated measurements.

## Privacy and sanitization

The published aggregates exclude agent names and IDs, hostnames, IP addresses, event descriptions, raw log lines, and per-event timestamps. The registry CSV includes the test registry values and local timestamps from the supplied manifests, but excludes endpoint hostname, username, SID, private IP, and raw Windows event payloads.

Raw `alerts.json`, `incidents.jsonl`, Windows event logs, PCAPs, and generated reports containing identifying agent names are intentionally not included. Before publishing any additional data, remove or consistently pseudonymize usernames, machine names, internal IP addresses, email addresses, URLs containing personal or authentication data, file paths containing personal directories, tokens, and secrets.


## Registry case-level attribution limitation

The case-level registry CSV preserves manifest expected-rule values and stored prior-review observed-rule values as distinct fields. They disagree for seven baseline-labelled pattern cases and three tuned-labelled pattern cases. Matrix-specific primary Wazuh alerts/archives were not available for independent verification; three available smoke-test JSONL alerts predate both matrices. Treat the observed-rule columns as stored fields, not independently re-verified case-level detections. See `REGISTRY_TUNING_EXPERIMENT.md` and `REGISTRY_RULE_ATTRIBUTION_AUDIT.md`.
