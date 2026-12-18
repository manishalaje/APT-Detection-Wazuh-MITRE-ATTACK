# Data dictionary

This document describes the populated evidence files under `dataset/` and the header-only templates under `dataset/templates/`. Interpret every measure within the limitations recorded in its corresponding methodology note.

## Historical correlation aggregates

### `correlation_rule_occurrences.csv`

| Field | Meaning |
|---|---|
| `rule_id` | Wazuh rule ID found in a correlated record. |
| `correlated_record_occurrences` | Number of correlated records containing that rule ID. One record contributes at most once per ID in the aggregation. |
| `rule_id_class` | `local_custom` for the project's IDs beginning with 100; otherwise `other_rule_id_source_not_independently_classified`. |
| `period_start_utc`, `period_end_utc` | Earliest and latest event timestamps represented in the historical source records. |

### `correlation_technique_occurrences.csv`

| Field | Meaning |
|---|---|
| `mitre_technique_id` | ATT&CK technique identifier present in a correlated record. |
| `correlated_record_occurrences` | Number of correlated records containing that technique ID. A record may contribute to more than one technique. |
| `period_start_utc`, `period_end_utc` | Earliest and latest event timestamps represented in the historical source records. |

These counts describe 261 correlation-engine records, not raw alerts, independent incidents, confirmed intrusions, or unique attack executions. Rows overlap and must not be summed as an incident total. See `CORRELATION_AGGREGATES.md`.

## Controlled registry severity-differentiation dataset

### `registry_severity_tuning_results.csv`

| Field | Meaning |
|---|---|
| `case_id` | Synthetic test case identifier (C01-C10 or P01-P10). |
| `class` | Test-manifest classification label. |
| `stored_registry_value_test_input` | Registry value data supplied in the controlled test. |
| `baseline_created_at_local`, `tuned_created_at_local` | Local timestamps from the corresponding source manifests. |
| `baseline_manifest_expected_rule`, `tuned_manifest_expected_rule` | Rule IDs specified as expected in each manifest; not observed results. |
| `baseline_observed_rule`, `tuned_observed_rule` | Rule IDs recorded in the prior archive-evidence review. |
| `baseline_observed_level`, `tuned_observed_level` | Observed Wazuh alert levels recorded in that review. |
| `baseline_status`, `tuned_status` | Registry test operation status from each manifest. |
| `outcome_evidence_note` | Evidence provenance/limitation note for the observed outcome. |

**Important:** timestamps show that the tuned-labelled manifest run preceded the baseline-labelled run by about 16 minutes 52.954 seconds. Labels are configuration labels, not a verified chronological before/after sequence. A literal comparison of the CSV fields yields seven baseline-labelled and five tuned-labelled expected/stored-rule mismatches. The CSV expected-rule values for tuned P01/P02 also conflict with the older narrative note, and the original manifests plus matrix-specific primary Wazuh alert/archive records are unavailable. Do not treat stored observed-rule fields as independently verified or infer a causal tuning effect. See `REGISTRY_TUNING_EXPERIMENT.md` and `REGISTRY_RULE_ATTRIBUTION_AUDIT.md`.

## Resource observations

### `system_resource_observations.csv`

| Field | Meaning |
|---|---|
| `observation_mode` | Source label: `baseline` or `connected`. |
| `scope`, `component` | Aggregation scope; this file reports the Ubuntu VM as a whole. |
| `process_count` | Not applicable to system-wide rows; blank. |
| `cpu_user_percent`, `cpu_system_percent` | Mean `vmstat` user and system CPU percentages. |
| `cpu_busy_user_plus_system_percent` | Sum of user and system CPU averages. |
| `cpu_idle_percent`, `cpu_iowait_percent`, `cpu_steal_percent`, `cpu_guest_percent` | Mean values from the corresponding `vmstat` CPU columns. |
| `cpu_component_sum_percent` | Sum of the reported user, system, idle, I/O-wait, steal, and guest averages; retained as observed, not normalized. |
| `avg_free_memory_mib` | Mean free memory converted from KiB to MiB. |
| `avg_rss_mib`, `avg_process_cpu_percent` | Not applicable to system-wide rows; blank. |
| `cpu_sample_count`, `rss_sample_count` | Number of valid `vmstat` rows; RSS sample count is not applicable. |
| `notes` | Source and calculation caveats. |

Each source file contributed 62 numeric records. The CPU component sums are below 100% and remain unnormalized; individual source-row timestamps were not available.

### `process_resource_observations.csv`

| Field | Meaning |
|---|---|
| `observation_mode` | Source label: `baseline` or `detection-repeat`. |
| `component` | Captured process command name or an explicitly grouped process category. |
| `process_count` | Number of process instances represented. |
| `avg_cpu_percent` | Mean CPU percentage from 60 per-second CPU records; blank for baseline because source samples conflict with the monitor summary. |
| `avg_rss_mib` | Mean resident set size, converted from KiB to MiB, from the separate memory section. |
| `avg_memory_percent` | Mean process memory percentage from the memory section. |
| `cpu_samples`, `rss_samples` | Number of records used for CPU and RSS, respectively. |
| `notes` | Outlier, source mismatch, grouping, or calculation notes. |

The five `python3` instances are grouped because the captured command name does not establish their specific workload. RSS values are per-process resident memory and include shared pages; do not sum them as a unique VM memory total. One baseline `python3` CPU sample reported an impossible 82,991% on a four-vCPU VM and baseline CPU averages are therefore withheld. Detection-repeat raw means are used, with small differences from two monitor summary values disclosed in the CSV and methodology.

See `RESOURCE_MEASUREMENTS.md` for calculations and full limitations.

## Sysmon NetworkConnect ingestion validation

### `sysmon_network_event_ingestion_validation.csv`

| Field | Meaning |
|---|---|
| `configuration` | Sysmon configuration state during the observation. |
| `evidence_source` | Windows Sysmon Operational query or Wazuh manager archive. |
| `evidence_window_utc` | UTC minute used to group inspected records. |
| `sysmon_event_id` | Sysmon event identifier; 3 represents NetworkConnect. |
| `process_image_category` | Executable basename or sanitized background-application category. |
| `protocol` | TCP or UDP. |
| `destination_port` | Destination port. |
| `records_in_inspected_sample` | Count visible in the bounded query output, not an exhaustive total. |
| `observation` | Sanitized record-category description. |
| `interpretation_limit` | Evidence scope and limitations. |

The Wazuh archive excerpt confirms that TCP/443 and UDP/53 Sysmon Event ID 3 records were forwarded under the temporary unfiltered diagnostic configuration. These are archived events, not Wazuh alerts. The archive query inspected only the first ten matching records; counts are sample counts, not complete totals. Agent IDs, hostnames, usernames, process IDs, local/public IP addresses and destination hostnames are excluded.

## Wazuh NetworkConnect alert validation

### `sysmon_network_wazuh_alert_validation.csv`

| Field | Meaning |
|---|---|
| `observation_window_utc` | UTC minute used to select records from the outer alert JSON timestamp. |
| `source_file` | Wazuh alert file scanned. |
| `sysmon_event_id` | Nested Sysmon event ID inspected. |
| `matching_alert_records` | Number of alert-file records that contained this Sysmon event ID in the selected time prefix. |
| `malformed_lines_encountered_in_scanned_file` | Number of JSON lines that failed parsing during the full scan; not necessarily from the target minute. |
| `query_scope` | Summary of the search/filter procedure. |
| `interpretation` | What the result supports and what it does not establish. |

A zero match means no Wazuh rule-generated alert record was found by this query. It does not mean the Sysmon event was not received: corresponding event records were found in `archives.json`. One malformed line was encountered in the scanned alert file, but its timestamp is unknown.

## Header-only templates

The files under `dataset/templates/` are schemas, not measured evidence:

- `alert-evidence-template.csv`
- `controlled-registry-test-template.csv`
- `resource-observation-template.csv`

Do not treat empty templates as experimental results.

## Privacy and sanitization

Published aggregates omit agent names and IDs, hostnames, IP addresses, raw event descriptions, raw log lines, and per-event timestamps unless a timestamp field is essential and reviewed. Continue to exclude usernames, machine names, internal IP addresses, email addresses, URLs containing personal or authentication data, file paths containing personal directories, tokens, and secrets. Raw `alerts.json`, `incidents.jsonl`, Windows event logs, PCAPs, and generated reports containing identifying agent names are intentionally not included.

## Sysmon NetworkConnect filter validation

### `sysmon_network_filter_validation.csv`

| Field | Meaning |
|---|---|
| `configuration`, `configuration_sha256` | Candidate identifier and endpoint-reported SHA-256 of the active Sysmon XML. |
| `sysmon_version`, `configuration_schema` | Sysmon binary version and configuration schema. |
| `observation_window_local`, `observation_window_utc` | Bounded local/UTC interval for the controlled test. |
| `sysmon_event_id` | Sysmon event ID inspected; 3 is NetworkConnect. |
| `process_image_category`, `protocol`, `destination_port`, `initiated` | Sanitized process and connection properties. |
| `endpoint_event_result` | Whether a corresponding endpoint Sysmon event was observed. |
| `wazuh_archive_records` | Matching Wazuh archive record count in the checked window. |
| `wazuh_alert_rule_id`, `wazuh_alert_level` | Rule alert metadata, when one was observed. |
| `interpretation_limit` | Evidence boundary and limitations for the row. |

The CSV records a benign PowerShell TCP/443 test that matched rule 100211 at level 3; controlled UDP sends showing the intended 5353/5355 exclusions and a captured UDP/5356 positive control; and the fact that the VirtualBox loopback rule was configured but not separately event-tested. It does not establish detection accuracy or malicious activity.
