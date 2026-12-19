# Experiment log and reproducibility record

This file must be completed from the original experiment notes and logs before public release. Do not fill gaps by guessing.

## Environment

### Windows endpoint

- Endpoint OS: Microsoft Windows 11, version 10.0.26300 (build 26300), 64-bit.
- Endpoint hardware: x86-64 laptop with approximately 16 GiB of visible memory. The processor make/model and exact physical/logical core counts are omitted from this public copy because they are not required to interpret the reported detection experiments.
- Endpoint telemetry: Sysmon64 and Wazuh agent. Both Windows services were observed running and configured for automatic startup in the verification session.
- Wazuh Agent: installed-software display version 4.14.10; service name `WazuhSvc`, executable path `C:\\Program Files (x86)\\ossec-agent\\wazuh-agent.exe`.
- Sysmon: service name `Sysmon64`, running and configured for automatic startup; executable file version/product version `15.22`. SHA-256 of `C:\\Windows\\Sysmon64.exe`: `83D31F2478DC6716CFDBF69E5C384BF043072B5F0D8D7B2EEA365F709FDA4352`. Sysmon did not appear in the queried installed-software registry entries.
- Wazuh Agent executable: file/product version `v4.14.10`. SHA-256 of `C:\\Program Files (x86)\\ossec-agent\\wazuh-agent.exe`: `F9F8A03E96C08EAA9B801B6D1587CAF94E6AEC9C42ECF90134CBF8FB4D158080`.
- The queried Sysmon service Parameters registry key exposed `DriverName=SysmonDrv` but did not provide the active configuration content or its hash. Capture the active Sysmon configuration separately before claiming configuration-level reproducibility.

### Original pre-v3 Sysmon configuration fingerprint (historical state)

Before candidate v3 was developed, the original Sysmon configuration was inspected using `Sysmon64.exe -c`. At that pre-v3 stage, the active configuration hash printed by Sysmon and the SHA-256 returned by `Get-FileHash` for the source XML on the endpoint matched exactly:

`AFA60C42B2A9DA05473F9DAA01657991040B0CC97AB0259FEFBF8B5B325E7A91`.

- Configuration source basename: `apt-sysmon-config.xml`; the endpoint-local profile path is intentionally omitted.
- Sysmon binary version: `15.22`.
- Configuration schema: `4.90`.
- Hashing algorithm: SHA-256.
- Network connection telemetry: enabled.
- DNS lookup: enabled.
- Image loading: disabled.
- CRL checking: enabled.
- Archive directory: reported as `-`.

The sanitized configuration snapshot is stored at `sysmon/apt-sysmon-config.xml`. Its intended filter logic and known runtime discrepancy are described in `sysmon/README.md`.

**Registry include logic:** the XML has two `TargetObject` predicates in the same `RegistryEvent onmatch="include"` filter, with no enclosing explicit AND RuleGroup. Microsoft's Sysmon configuration documentation states that same-field rules are ORed and different-field rules are ANDed. The intended meaning is therefore Run **OR** RunOnce path matching, not a requirement that one registry path contain both strings. The CLI line “combine rules using And” is retained as observed output, but it should not be interpreted as proof of AND between these two same-field predicates. Event-level validation remains desirable.

**Historical pre-v3 network exclusion discrepancy (superseded by candidate v3 below):** the source XML has two separate `NetworkConnect onmatch="exclude"` blocks inside different RuleGroups: (1) VirtualBox loopback noise, and (2) UDP destination ports 5353/5355. The `Sysmon64.exe -c` output displayed the VirtualBox exclusion but did not display the local discovery exclusion. Sysmon configuration guidance describes one include and one exclude filter per event type; the second same-mode NetworkConnect exclusion may not be active in the runtime configuration. At the time of this original-profile inspection, the UDP 5353/5355 exclusion was not confirmed in the runtime dump. This pre-v3 state was superseded by the consolidated candidate-v3 filter and the controlled tests documented below.

### Sysmon event-channel verification (2026-12-17)

The Windows Sysmon Operational channel was checked with PowerShell:

- Channel: `Microsoft-Windows-Sysmon/Operational`.
- Channel enabled: `True`.
- Log mode: `Circular`.
- Records currently retained: 67,694 at the time of inspection.
- Channel `LastWriteTime` reported: 2026-12-17 22:32:05 (Windows local time).
- The latest-events query returned new Event ID 11, Event ID 22, and Event ID 5 records, with the newest shown at 2026-12-17 22:33:19 local time.

For the previous seven days, the PowerShell query used `-MaxEvents 2000` per event ID and returned:

| Sysmon event ID | Returned records | Interpretation |
|---:|---:|---|
| 1 | 2,000 | At least 2,000 ProcessCreate records; query was capped at 2,000. |
| 3 | 0 | No NetworkConnect records returned in the queried interval. |
| 12 | 10 | Ten registry object create/delete records returned. |
| 13 | 9 | Nine registry value-set records returned. |
| 22 | 2,000 | At least 2,000 DNS query records; query was capped at 2,000. |

These observations show that the Sysmon channel was enabled and recording process, registry, DNS, and file-create telemetry at inspection time. Because the Event ID 1 and 22 queries were capped at 2,000, their returned counts are lower bounds, not exact seven-day totals. The zero Event ID 3 result does not prove that a NetworkConnect exclusion worked; it may indicate that no matching events were generated/retained, or that the active filter configuration did not result in Event ID 3 records. The UDP 5353/5355 exclusion therefore remains unverified. The existence of Event ID 12/13 records does not by itself prove that both Run and RunOnce path variants were captured; inspect their target-object categories separately before asserting that coverage.

### Temporary NetworkConnect diagnostic test and restoration (2026-12-17)

A temporary configuration was applied using `Sysmon64.exe -c` after the original file was backed up and its hash verified. Sysmon 15.22 reported that the candidate XML (schema 4.90) was validated and the configuration updated. The active runtime dump confirmed one empty `NetworkConnect onmatch="exclude"` filter.

- Candidate configuration SHA-256: `8D4AA642AF0B6E9C6098F2D6AF487EB8201C59A644E5611B3EFD0A0B5AC2EDFA`.
- Original configuration SHA-256: `AFA60C42B2A9DA05473F9DAA01657991040B0CC97AB0259FEFBF8B5B325E7A91`.

Under the temporary diagnostic configuration, a query of new Event ID 3 records returned **two UDP records** at 2026-12-17 22:50:07 local time:
- Image: `svchost.exe`
- Destination: `[private gateway address withheld in repository release copy]`
- Destination port: `53`
- Protocol: UDP

The immediate Windows Event Log query displayed two UDP DNS records and did not display a TCP port 443 record. A subsequent query of the Wazuh manager archive for the corresponding UTC minute found additional Sysmon Event ID 3 records. In the first ten matching archive entries inspected, the sanitized categories included two `svchost.exe` UDP port 53 records, one `powershell.exe` TCP port 443 record, and seven background-application records (three UDP port 53, one TCP port 443, one TCP port 5222, and two UDP port 443). The TCP/443 record attributed to `powershell.exe` corresponds to the successful outbound connection test; the wider manager archive query therefore confirms the TCP event even though the short immediate Windows query did not display it.

The Wazuh archive entries inspected were archived Sysmon events and did not show a Wazuh `rule` object for these Event ID 3 records. This verifies event forwarding/archival, not a Wazuh detection-rule alert. Together, the Windows event and manager archive evidence confirms that Sysmon Event ID 3 emitted TCP and UDP telemetry under the temporary unfiltered diagnostic configuration and that the Wazuh manager archived those events. It does **not** establish why the earlier original configuration produced no records, nor does it validate the UDP 5353/5355 exclusion.

**Wazuh alert-layer check:** after the archive search found Sysmon Event ID 3 records, the operator scanned the available `/var/ossec/logs/alerts/alerts.json` records whose outer timestamp began with `2026-12-17T17:20`, parsed each nested Sysmon event payload, and counted Event ID 3 matches. The query returned **0 matching alert records** and reported **1 malformed line encountered** while scanning the file. The malformed line's timestamp and relation to the test window were not established. This result is consistent with the reviewed custom-rule inventory, which includes Sysmon Event ID 1 process-creation rules and Event ID 22 DNS rules but no dedicated custom Event ID 3 NetworkConnect rule. The archive contains telemetry; the alert file contains rule-generated alerts. Do not conflate these layers or claim a network-detection alert for this test. A dedicated Event ID 3 rule would require decoder/field validation and controlled positive/negative tests before any effectiveness claim.

**Restoration verified:** the operator checked the backup file's SHA-256 against the original hash, applied that backup using `Sysmon64.exe -c`, and inspected the active runtime configuration. Sysmon reported “Configuration updated” and the active configuration hash returned to the original SHA-256 `AFA60C42B2A9DA05473F9DAA01657991040B0CC97AB0259FEFBF8B5B325E7A91`. The active configuration is restored to the original settings. The runtime dump now identifies the backup copy as the configuration file path, but its content hash matches the original active configuration exactly.

The diagnostic candidate is not intended as the normal endpoint configuration. It enables all NetworkConnect events by using an empty exclude filter and should only be applied for brief controlled troubleshooting.

### Run and RunOnce registry-path observations (2026-12-17)

A PowerShell query inspected up to 100 Sysmon Event ID 12, 13, and 14 records from the previous seven days and categorized their target paths without publishing the full registry paths. The returned records included:

| Event ID | Path category | Returned records |
|---:|---|---:|
| 12 | Run | 9 |
| 13 | Run | 9 |
| 12 | RunOnce | 1 |
| 14 | Run / RunOnce | 0 in the returned sample |

The returned records therefore include both Run and RunOnce path categories. This supports the conclusion that the active Sysmon configuration captured at least one RunOnce registry event and multiple Run-key events during the queried period. The query was limited to the most recent 100 matching records; these are observed sample counts, not complete seven-day totals or a detection-rate estimate. The result validates that both path categories can be recorded in the current environment, but does not prove exhaustive coverage of all registry operations or all Windows registry views.

The RegistryEvent exclude is inside an explicit AND RuleGroup: image ends with `svchost.exe`, event type is `CreateKey`, and target path begins with the CapabilityAccessManager key. Exclude filters take precedence over include filters for an event type.

The endpoint-local XML path is omitted to avoid publishing the Windows user's local profile directory. The source-file hash match establishes that the file inspected on the endpoint was the file identified by the active Sysmon configuration hash at the time of inspection. The repository copy is a normalized text snapshot; line-ending or encoding normalization may change its raw-byte hash.

### Ubuntu Wazuh server VM

- Server OS: Ubuntu 24.04.5 LTS (`VERSION_ID=24.04`).
- Kernel: `6.8.0-151-generic`.
- Virtualization: VirtualBox.
- VM resources observed during the version-check session: 4 vCPUs, 7.8 GiB detected RAM, 4.0 GiB swap. The `free -h` output at that time reported 3.3 GiB used and 4.4 GiB available; this is a point-in-time status, not a measurement-window average.
- Wazuh manager: package version `4.14.10-1` (Wazuh 4.14.10).
- Wazuh indexer: package version `4.14.10-1`.
- Wazuh dashboard: package version `4.14.10-1`.
- Suricata: package version `1:7.0.3-1build3` (Suricata 7.0.3).
- Python: package version `3.12.3-0ubuntu2.1` (Python 3.12.3).
- Network telemetry: Suricata EVE JSON.
- Exact Suricata ruleset/provider and revision: to verify; do not infer from the package version.
- Python third-party package dependencies: the two published analysis scripts import only the Python standard library.

Version evidence was read from `/etc/os-release`, `uname -r`, `nproc`, `free -h`, and `dpkg-query` on the Ubuntu VM.

## Controlled detection scenarios

Record one row per test with: test ID, objective, safe test stimulus, event source, expected rule/ATT&CK mapping, observed alert ID, alert level, evidence file, and interpretation/limitations.

Known interpretation constraints from the test notes:

- PowerShell transfer-pattern scenario: the test command was a simulation-only pattern; do not describe it as a completed download.
- Scheduled-task scenario: task registration/update/deletion were corroborated by Windows Task Scheduler operational events; do not claim task execution unless separately verified.
- Service-creation scenario: process invocation was observed, but successful service installation was not corroborated by System 7045 or Security 4697 in the checked window.
- DNS scenarios: observed DNS queries to test indicators, with failed/reserved-domain resolutions in the tested cases; do not claim successful network connections.
- Browser IOC scenarios: browser block telemetry was observed; do not treat every test indicator as independently confirmed malicious infrastructure.
- Registry Run-key scenarios: registry value changes were observed; they do not prove the configured payload executed.
- Encoded PowerShell scenario: the final safe `Write-Output` test generated a live custom Wazuh rule 100200 alert (level 10), mapped to T1059.001 and T1027.

## Registry severity-differentiation experiment

The controlled synthetic test compares two configuration-labelled 20-case manifests: 10 control-labelled cases (C01-C10) and 10 payload/heuristic-pattern-labelled cases (P01-P10). The dataset and detailed methodology are in `dataset/registry_severity_tuning_results.csv` and `dataset/REGISTRY_TUNING_EXPERIMENT.md`.

**Chronology caveat:** the first case in the tuned-labelled manifest is timestamped 2026-12-15 21:54:41.1504568 +05:30, while the first case in the baseline-labelled manifest is timestamped 2026-12-15 22:11:34.1042330 +05:30. The tuned-labelled run therefore precedes the baseline-labelled run by approximately 16 minutes 52.954 seconds. The terms “baseline-labelled” and “tuned-labelled” refer to manifest/configuration labels only. Do not describe these as chronological before/after phases or claim a causal tuning effect until the run order and configuration change history are independently resolved.

Observed outcomes from the prior archive-evidence review, distinguished from the manifests' expected-rule fields:
- Baseline-labelled controls C01-C10: rule 100202, level 12.
- Tuned-labelled controls C01-C10: rule 100202, level 5.
- Baseline-labelled P01, P02, P05-P08, P10: rule 100202, level 12; P03, P04, P09: built-in rule 92301, level 12.
- Tuned-labelled P01, P02, P05-P08, P10: custom rule 100210, level 12; P03, P04, P09: built-in rule 92301, level 12.

In this 20-case synthetic test set, the baseline-labelled configuration has 10/10 control-labelled cases at level 12, while the tuned-labelled configuration has 0/10 control-labelled cases at level 12; all 10 payload-labelled cases are level 12 in each labelled configuration. This is a descriptive comparison between the two labels only, not a validated false-positive-rate reduction, accuracy improvement, causal effect, or evidence of real-world malware detection. All registry operations in the source manifests were marked `CreatedAndRemoved` with empty error fields.

## Benign observation window

A preliminary 21 minute 54 second observation window showed no increase in custom 100xxx alert records in the captured snapshot. This is a short preliminary observation only; it must not be reported as a definitive false-positive rate or proof of zero false positives.

## Resource observations

Sanitized resource aggregates are published in `dataset/system_resource_observations.csv` and `dataset/process_resource_observations.csv`; calculation and limitation details are in `dataset/RESOURCE_MEASUREMENTS.md`.

System-wide observations:
- Each `vmstat` source file contributed 62 numeric records.
- Average free memory was 2,063.43 MiB in the baseline-labelled observation and 1,577.69 MiB in the connected-labelled observation.
- User + system CPU averaged 1.69% and 9.05%, respectively; idle CPU averaged 94.85% and 87.73%; I/O wait averaged 0.08% in both.
- The reported CPU component averages sum to 96.63% and 96.85%. These values are retained as reported and have not been normalized. The `vmstat` text files do not preserve per-sample timestamps.

Process observations:
- The process monitoring files are dated 2026-12-15 and contain 60 CPU records and a separate 60-record memory section for each listed process.
- Process RSS and memory percentages are published for both observations. Detection-repeat CPU values are calculated from the 60 raw per-second CPU records.
- Baseline process CPU averages are withheld because raw sample means conflict with the monitor's `Average:` rows. One baseline `python3` sample reports an impossible 82,991% CPU reading on a four-vCPU VM; the process has exited and could not be identified further.
- Two detection-repeat raw CPU means differ slightly from the monitor summary: Java 3.693% versus 3.80%, and `wazuh-modulesd` 13.316% versus 13.28%. The CSV publishes raw-sample means and documents these differences.
- Five `python3` processes are grouped in the published process table because the captured command name does not identify their workload.

These are short, single-VM observations, not a controlled performance benchmark. The files do not establish causation between the observation label and any particular component's resource use. More repeated trials, synchronized timestamps, and a documented workload would be needed for stronger performance claims.

## Data provenance

Maintain original evidence file names, collection timestamps where available, transformations, excluded/malformed-line counts, and checksums before release. Raw endpoint and SIEM logs remain private; publish only reviewed, sanitized extracts needed to support reproducibility. Resource CSVs are derived aggregates rather than raw per-second traces.

## Corrected Sysmon NetworkConnect filter validation (2026-12-18)

### Candidate v3 configuration

The original NetworkConnect configuration contained two separate `NetworkConnect onmatch="exclude"` blocks. The active Sysmon dump had displayed only the VirtualBox block. A new configuration consolidated these into one NetworkConnect exclude filter containing three nested compound rules under OR; each compound rule uses AND.

- Sysmon version: 15.22.
- Configuration schema: 4.90.
- Active candidate v3 endpoint SHA-256: `7A4C528B04EAD1F9257FA938F6C9225A9C08B4D0CD1BC812AF88DB194BECD0C2`.
- Runtime dump confirmed one NetworkConnect exclude filter with three compound rules: VirtualBoxVM.exe AND 127.0.0.1; UDP AND 5353; UDP AND 5355.
- Sysmon reported the configuration file validated and updated. The v3 configuration was active at the latest operator report.

### Controlled TCP and Wazuh alert validation

On 2026-12-18, a TCP socket connection to `www.microsoft.com:443` was initiated from PowerShell. The test began at 00:05:31 local time; Sysmon recorded Event ID 3 at 00:05:33 with process `powershell.exe`, protocol TCP, destination port 443, and initiated=true. The Wazuh manager archived the event at `2026-12-17T18:35:34.390+0000` using decoder `windows_eventchannel`. The manager generated a level-3 alert from custom test rule `100211`, described as “PowerShell initiated TCP connection to port 443 - review required.”

Rule `100211` is a test/observability rule whose parent is the installed Sysmon Event ID 3 PowerShell/TCP rule `92101`; it requires destination port 443 and initiated=true. It intentionally has no MITRE ATT&CK mapping. A normal PowerShell HTTPS connection can match it, so the alert must not be described as a malware or APT detection. The test proves that the configured condition matched and the Wazuh alert pipeline worked for this benign event.

### Controlled UDP exclusion validation

A PowerShell UDP send test began at 00:07:35 local time and sent datagrams to loopback destination ports 5353, 5355, and 5356. Sysmon returned five Event ID 3 records in the bounded query. The PowerShell UDP/5356 event was present; no PowerShell UDP/5353 or UDP/5355 event was present. Two unrelated Brave DNS records and background events on UDP ports 64000 and 63999 also appeared in the same bounded result.

The Wazuh archive contained one matching PowerShell UDP/5356 record at `2026-12-17T18:37:36.876+0000`; no PowerShell UDP/5353 or UDP/5355 record was found in that selected window. This supports the intended local-discovery exclusions for the controlled send test while showing that UDP/5356 remained observable. The result is bounded to the tested endpoint and interval and is not an exhaustive coverage or false-positive-rate estimate.

### VirtualBox exclusion limitation and configuration state

The active runtime dump displayed the VirtualBox compound condition (image ends with `VirtualBoxVM.exe` AND destination IP `127.0.0.1`). No controlled event was generated from that exact process/destination pair. This condition is configured but not independently behavior-tested.

The earlier original configuration was restored and hash-verified before candidate v3 was created. Candidate v3 was then applied and accepted by Sysmon. At the latest operator report, v3 is the active configuration; the retained original backup has SHA-256 `AFA60C42B2A9DA05473F9DAA01657991040B0CC97AB0259FEFBF8B5B325E7A91`. The original backup was not overwritten. The v3 profile should be treated as the current tested lab configuration, subject to the VirtualBox test limitation above.
