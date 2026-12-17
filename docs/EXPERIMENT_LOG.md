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

The active Sysmon configuration was inspected using `Sysmon64.exe -c`. The output reported:

- Configuration source basename: `apt-sysmon-config.xml` (the user's local directory path is intentionally omitted).
- Active configuration hash: SHA-256 `AFA60C42B2A9DA05473F9DAA01657991040B0CC97AB0259FEFBF8B5B325E7A91`.
- Configuration schema reported by Sysmon: `4.90`.
- Hashing algorithm: SHA-256.
- Network connection telemetry: enabled.
- DNS lookup: enabled.
- Image loading: disabled.
- CRL checking: enabled.
- Archive directory: not configured/reported as `-`.

Active event-filter summary reported by `Sysmon64.exe -c`:

| Event type | Reported configuration |
|---|---|
| ProcessCreate | `onmatch=exclude`, empty filter set; Sysmon's displayed rule relation is AND. |
| NetworkConnect | `onmatch=exclude`; excludes only when Image ends with `VirtualBoxVM.exe` AND DestinationIp is `127.0.0.1`. |
| FileCreate | `onmatch=exclude`, empty filter set. |
| RegistryEvent include | `onmatch=include`; two `TargetObject contains` filters for Run and RunOnce paths; displayed relation is AND. |
| RegistryEvent exclude | `onmatch=exclude`; Image ends with `svchost.exe` AND EventType is `CreateKey` AND TargetObject begins with the CapabilityAccessManager registry path. |
| DnsQuery | `onmatch=exclude`, empty filter set. |
| ProcessTampering | `onmatch=exclude`, empty filter set. |

**Registry-filter validation required:** the Sysmon console output reports an AND relation for the two include conditions on the same `TargetObject` field. The Run and RunOnce path fragments appear mutually exclusive when applied to one target path. Microsoft documents that same-field rules normally behave as OR, while explicit rule groups can override the relation; exclude filters take precedence over include filters. Because the active output explicitly reports AND, inspect the exact XML and verify representative Event ID 12/13/14 records before claiming that both Run and RunOnce changes are currently captured. Do not change the live configuration until this discrepancy has been checked. [Microsoft Sysmon configuration guidance](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon).

The displayed config file path contained the Windows user's local profile directory and is intentionally not reproduced here. The active configuration hash is recorded so the configuration can be matched to a separately archived, sanitized XML copy. The exact XML content and its file hash have not yet been independently checked against the active configuration hash.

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
