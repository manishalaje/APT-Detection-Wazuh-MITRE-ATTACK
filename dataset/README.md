# Dataset and sanitized evidence

This directory contains source-derived aggregate results and controlled synthetic experiment records, along with CSV templates.

## Included evidence files

- correlation_rule_occurrences.csv: number of historical correlated records containing each rule ID.
- correlation_technique_occurrences.csv: number of historical correlated records containing each ATT&CK technique ID.
- CORRELATION_AGGREGATES.md: provenance, time range, aggregation method and interpretation limits for the historical correlation aggregates.
- registry_severity_tuning_results.csv: one row for each of 20 controlled registry test cases, preserving manifest fields and rule/level values stored in a prior archive review.
- REGISTRY_TUNING_EXPERIMENT.md: source-run labels, timestamp chronology, stored outcomes and limitations for the controlled severity-differentiation experiment.
- REGISTRY_RULE_ATTRIBUTION_AUDIT.md: literal expected/stored-rule field comparison and unresolved P01/P02 documentation conflict.
- registry_repeatability_batch_metrics.csv: derived batch-level summary for five repeated synthetic registry-test batches under baseline and tuned configurations.
- registry_repeatability_aggregate_metrics.csv: aggregate synthetic threshold-classification and rule-100210 metrics across five batches.
- REGISTRY_REPEATABILITY_EXPERIMENT.md: protocol, live configuration hashes, batch verification, aggregate results, source-evidence checksums and interpretation limits.
- system_resource_observations.csv: system-wide free-memory and CPU-component averages from baseline and connected vmstat observations.
- process_resource_observations.csv: process-level RSS observations for both windows and detection-repeat CPU averages; baseline process CPU is withheld because raw samples conflict with the monitor summary.
- RESOURCE_MEASUREMENTS.md: measurement provenance, calculations, anomaly handling and interpretation limits for resource observations.
- sysmon_network_event_ingestion_validation.csv: sanitized Windows/Wazuh archive evidence that TCP and UDP Sysmon Event ID 3 events were ingested under a temporary unfiltered diagnostic configuration.
- sysmon_network_wazuh_alert_validation.csv: separate alert-layer search result, which found no Wazuh alert records matching Sysmon Event ID 3 in the earlier diagnostic window.
- sysmon_network_filter_validation.csv: bounded candidate-v3 NetworkConnect filter validation, including a PowerShell TCP/443 positive test and UDP destination-port exclusion checks.
- suricata_rule_100102_alerts.csv: sanitized alert-category counts for Suricata rule 100102.
- t1105_rule_provenance_audit.csv: rule-level T1105 tag occurrence audit.
- templates/: blank schemas only; no fabricated measurements.

## Interpretation limits

Correlation CSVs count correlated-record occurrences, not raw alert totals, unique incidents, confirmed intrusions or attack executions. Rows overlap because one correlated record can contain multiple rules and techniques. The CSVs are a frozen 261-record snapshot; a later read-only audit found 271 valid records and 43,383 event objects but did not regenerate these older aggregate CSVs.

The older registry_severity_tuning_results.csv is a separate historical 20-case-per-label manifest summary. Its labels are not a verified chronological before/after sequence: the tuned-labelled timestamp is earlier by approximately 16 minutes 52.954 seconds. The CSV's rule columns are values stored in a prior review, not independently verified case-level results because the matrix-specific primary manager alert/archive records are absent. There are seven baseline-labelled expected/stored-rule mismatches and five tuned-labelled mismatches on a literal comparison of the CSV. The tuned expected-rule fields for P01/P02 also conflict with the older narrative note, and the source manifests are not included to resolve the conflict. Do not infer exact rule loading or a causal tuning effect. See REGISTRY_TUNING_EXPERIMENT.md and REGISTRY_RULE_ATTRIBUTION_AUDIT.md.

The separate five-batch repeatability experiment completed on 18 December 2026 contains 100 executions per configuration (five executions per synthetic case per configuration). All batches had 20/20 markers archived, 20/20 markers matched to alerts, and zero malformed marker-related archive/alert lines. The new batch and aggregate CSVs report synthetic threshold-classification metrics only; the Control/Pattern labels are not real-world benign/malicious ground truth. See REGISTRY_REPEATABILITY_EXPERIMENT.md.

The resource files intentionally preserve unresolved limitations: vmstat CPU component sums are below 100%, and baseline process CPU averages are not published because raw samples do not reconcile with monitor summary rows. Process RSS values include shared pages and must not be summed as unique VM memory. See RESOURCE_MEASUREMENTS.md.

Sysmon NetworkConnect validation is bounded to the described test windows. UDP 5353/5355 absence is interpreted only for the controlled sends; UDP 5356 is the positive control. The VirtualBox loopback condition is present in the accepted runtime configuration but was not separately behavior-tested. Event ID 3 archive records are telemetry, not necessarily Wazuh alert records. Rule 100211 is a narrow observability/review rule; benign PowerShell TCP/443 can match.

## Privacy and sanitization

The published aggregates exclude agent names and IDs, hostnames, internal IP addresses, event descriptions, raw log lines and unnecessary per-event timestamps. The registry CSV contains test registry values and local timestamps from supplied manifests, but excludes endpoint hostname, username, SID, private IP and raw Windows event payloads.

Raw alerts.json, incidents.jsonl, Windows event logs, PCAPs and generated reports containing identifying agent names are intentionally not included. Before publishing additional evidence, review usernames, machine names, IP addresses, email addresses, URLs containing personal/authentication data, personal file paths, tokens and secrets.
