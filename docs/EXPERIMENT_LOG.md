# Experiment log and reproducibility record

This file must be completed from the original experiment notes and logs before public release. Do not fill gaps by guessing.

## Environment

### Windows endpoint

- Endpoint OS: Microsoft Windows 11 Home Single Language, version 10.0.26300, build 26300, 64-bit.
- Endpoint hardware: AMD Ryzen 7 7735HS; 8 physical cores and 16 logical processors; 15,985,756 KiB total visible memory reported by Windows (approximately 15.24 GiB).
- Endpoint telemetry: Sysmon64 and Wazuh agent. Both Windows services were observed running and configured for automatic startup in the verification session.
- Wazuh Agent: installed-software display version 4.14.10; service name `WazuhSvc`, executable path `C:\\Program Files (x86)\\ossec-agent\\wazuh-agent.exe`.
- Sysmon: service name `Sysmon64`, running and configured for automatic startup; executable file version/product version `15.22`. SHA-256 of `C:\\Windows\\Sysmon64.exe`: `83D31F2478DC6716CFDBF69E5C384BF043072B5F0D8D7B2EEA365F709FDA4352`. Sysmon did not appear in the queried installed-software registry entries.
- Wazuh Agent executable: file/product version `v4.14.10`. SHA-256 of `C:\\Program Files (x86)\\ossec-agent\\wazuh-agent.exe`: `F9F8A03E96C08EAA9B801B6D1587CAF94E6AEC9C42ECF90134CBF8FB4D158080`.
- The queried Sysmon service Parameters registry key exposed `DriverName=SysmonDrv` but did not provide the active configuration content or its hash. Capture the active Sysmon configuration separately before claiming configuration-level reproducibility.

### Active Sysmon configuration fingerprint

The active Sysmon configuration was inspected using `Sysmon64.exe -c`. The active configuration hash printed by Sysmon and the SHA-256 returned by `Get-FileHash` for the source XML on the endpoint matched exactly:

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

**Network exclusion discrepancy:** the source XML has two separate `NetworkConnect onmatch="exclude"` blocks inside different RuleGroups: (1) VirtualBox loopback noise, and (2) UDP destination ports 5353/5355. The `Sysmon64.exe -c` output displayed the VirtualBox exclusion but did not display the local discovery exclusion. Sysmon configuration guidance describes one include and one exclude filter per event type; the second same-mode NetworkConnect exclusion may not be active in the runtime configuration. Treat the UDP 5353/5355 exclusion as **unverified**, and do not claim that it is active until representative Sysmon Event ID 3 observations confirm it. Do not modify the live configuration until its event behaviour has been checked.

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

### Temporary NetworkConnect diagnostic configuration applied (2026-12-17)

The operator applied `sysmon/apt-sysmon-config-network-diagnostic.xml` using `Sysmon64.exe -c <configuration-file>`. Sysmon 15.22 reported:
- Configuration file schema 4.90 loaded and validated against Sysmon's schema 4.91.
- “Configuration updated.”
- Active configuration hash: SHA-256 `8D4AA642AF0B6E9C6098F2D6AF487EB8201C59A644E5611B3EFD0A0B5AC2EDFA`.
- The subsequent `Sysmon64.exe -c` runtime dump showed one `NetworkConnect onmatch="exclude"` filter with no child predicates.

This is a temporary diagnostic state, not the original production configuration. With the empty exclude filter, no network connection predicates are excluded by this filter. Keep the diagnostic interval short and restore the backed-up original configuration after the controlled probe. The original source configuration backup is at the endpoint-local path recorded by the operator; its original SHA-256 is `AFA60C42B2A9DA05473F9DAA01657991040B0CC97AB0259FEFBF8B5B325E7A91`. The candidate SHA-256 is `8D4AA642AF0B6E9C6098F2D6AF487EB8201C59A644E5611B3EFD0A0B5AC2EDFA`.

### Non-loopback TCP control probe (2026-12-17)

A second non-loopback test ran `Test-NetConnection -ComputerName www.microsoft.com -Port 443`. It returned `TcpTestSucceeded=True`. A subsequent query of all Event ID 3 records created since the test start, without a process-ID restriction, returned zero records.

This confirms that a TCP connection succeeded at the application test level but does not provide a corresponding Sysmon NetworkConnect event in the queried interval. Therefore Event ID 3 capture is **not yet empirically verified**, despite the active Sysmon dump reporting network connection telemetry as enabled. The missing event cannot be attributed solely to the second UDP exclusion block. Do not claim working Event ID 3 collection or a validated UDP exclusion until a controlled connection produces an Event ID 3 record and its fields have been checked.

Microsoft describes Event ID 3 as the TCP/UDP network-connection event and notes it is disabled by default unless enabled in the Sysmon configuration:
- [Microsoft Sysmon reference](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon)
- [Microsoft Sysmon configuration files](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/sysmon-configuration-files)

### Non-loopback Sysmon NetworkConnect control probe (2026-12-17)

A further PowerShell test used `Test-NetConnection` to `www.microsoft.com` on TCP port 443. The TCP test reported `TcpTestSucceeded=True`. A subsequent query of all Sysmon Event ID 3 records created since the test start returned zero records (the query was not filtered by process ID).

Together with the earlier localhost TCP/UDP probe and the seven-day Event ID 3 query, this means NetworkConnect event generation has **not been demonstrated** in the current endpoint evidence, even though the Sysmon runtime dump reports network-connection telemetry as enabled. The missing event cannot yet be attributed specifically to the UDP 5353/5355 exclusion. Possible explanations include event-filter behavior, a Sysmon/network instrumentation issue, or a query/timing issue. Do not report Event ID 3 coverage as validated until a controlled test produces and verifies a corresponding event.

Microsoft documents Event ID 3 as the process-attributed TCP/UDP network-connection event and notes that it is disabled by default unless enabled in the configuration:
- [Microsoft Sysmon reference](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon)
- [Microsoft Sysmon configuration files](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/sysmon-configuration-files)

### Controlled Sysmon NetworkConnect probe (2026-12-17)

A benign PowerShell probe created a TCP connection to a listener bound to localhost and sent UDP datagrams to localhost destination ports 5353 and 5355. A subsequent Event ID 3 query for the PowerShell process ID returned no matching records.

This result is inconclusive. It does not establish that the NetworkConnect event type is disabled or that the configured exclusions worked: loopback traffic may not have produced an event in this test, the events query may have missed records, or no matching records may have been written. A follow-up check must inspect all Event ID 3 records after the probe without filtering by process ID, and, if needed, perform a benign TCP connection to a non-loopback destination. Do not claim the UDP destination-port exclusion is validated from this test.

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
