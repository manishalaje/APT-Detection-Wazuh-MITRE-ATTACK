# Sysmon configuration snapshot

`apt-sysmon-config.xml` is the configuration text captured from the Windows endpoint using `Get-Content`.

## Source identity

- Sysmon binary version: 15.22.
- Configuration schema: 4.90.
- Active config hash reported by `Sysmon64.exe -c`: `AFA60C42B2A9DA05473F9DAA01657991040B0CC97AB0259FEFBF8B5B325E7A91`.
- The same SHA-256 was returned by `Get-FileHash` against the source XML on the endpoint.
- The endpoint-local directory path has been omitted from this repository.

The hash above identifies the original endpoint file. The repository copy is a text snapshot; line-ending or encoding normalization in source control can change a file's byte-level hash. Do not assume this GitHub copy has the same raw-file SHA-256 unless independently hashed after retrieval.

## Intended filter interpretation

- ProcessCreate, FileCreate, DnsQuery, and ProcessTampering are configured with `onmatch="exclude"` and no child predicates. Microsoft's documented example explains that an empty exclude filter retains these event types rather than excluding them.
- The RegistryEvent include contains two predicates on the same field, `TargetObject`: paths containing the Run key **OR** the RunOnce key. Microsoft's Sysmon configuration documentation says same-field rules are ORed, while different-field rules are ANDed.
- The CapabilityAccessManager exclusion is inside an explicit AND RuleGroup: image ends with `svchost.exe`, event type is `CreateKey`, and target path begins with the CapabilityAccessManager key.
- The VirtualBox network exclusion is inside an explicit AND RuleGroup: image ends with `VirtualBoxVM.exe` and destination IP is `127.0.0.1`.
- The local discovery block intends to exclude UDP traffic whose destination port is 5353 **or** 5355.

## Historical runtime discrepancy (pre-v3; superseded on 2026-12-18)

The source XML contains **two separate `NetworkConnect onmatch="exclude"` blocks** in different RuleGroups: VirtualBox loopback noise and local discovery traffic. However, the captured output of `Sysmon64.exe -c` displayed only the VirtualBox loopback block and did not display the local discovery block.

Sysmon configuration guidance describes one include and one exclude filter per event type. The second same-mode NetworkConnect exclusion may therefore not be represented in the active runtime configuration. Do not claim the UDP 5353/5355 exclusion is active until verified with the runtime dump and representative Sysmon Event ID 3 observations. This note records the pre-v3 state only. The corrected candidate-v3 configuration and its bounded validation are documented below.

## Coverage limitations

- Image loading was reported disabled.
- Network connection telemetry and DNS lookup were reported enabled.
- This configuration records telemetry; it does not itself classify events as malicious or generate Wazuh alerts.
- Review the exact deployed configuration and test event coverage after any future change.


## References

- [Microsoft Learn: Understanding Sysmon configuration files](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/sysmon-configuration-files) — documents same-field OR logic, different-field AND logic, include/exclude precedence, and explicit RuleGroup relations.
- [Microsoft Learn: Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) — documents the `-c` command for displaying the active configuration and event filtering.
- [Sysmon Community Guide: Configuration](https://github.com/trustedsec/SysmonCommunityGuide/blob/master/chapters/configuration.md) — supplementary community reference describing filter cardinality and RuleGroup behavior; treat Microsoft documentation and the endpoint runtime dump as primary evidence.


## Endpoint event observations

On 2026-12-17, the enabled Sysmon Operational channel was queried for up to 100 Event ID 12/13/14 records from the preceding seven days. The returned sample contained:

| Event ID | Registry path category | Records |
|---:|---|---:|
| 12 | Run | 9 |
| 13 | Run | 9 |
| 12 | RunOnce | 1 |
| 14 | Run / RunOnce | 0 in the returned sample |

This demonstrates that both Run and RunOnce path categories were represented in the collected registry telemetry at the time of inspection. It does not establish exhaustive coverage or a detection rate. The sample was bounded to 100 events and only one RunOnce record was present.

The separate event-channel check found the channel enabled with 67,694 retained records, 2,000 or more Event ID 1 process records, 2,000 or more Event ID 22 DNS records, 10 Event ID 12 records, 9 Event ID 13 records, and zero Event ID 3 NetworkConnect records in the seven-day query. The Event ID 1 and 22 queries were capped at 2,000.

A temporary diagnostic configuration with one empty NetworkConnect exclude filter was then applied. The immediate Windows Event Log query displayed two Event ID 3 UDP DNS records from `svchost.exe` to destination port 53. A subsequent Wazuh manager archive search for the corresponding UTC minute found, in the first ten matching archive entries inspected, two `svchost.exe` UDP port 53 records, one `powershell.exe` TCP port 443 record, and seven background-application records across UDP ports 53/443 and TCP ports 443/5222. The wider archive query therefore confirmed the TCP/443 event even though the short immediate Windows query did not display it.

This confirms that Event ID 3 emitted TCP and UDP telemetry under the temporary unfiltered configuration and that the Wazuh agent forwarded those events to the manager archive. The inspected archive entries were archived Sysmon events, not evidence of Wazuh detection-rule alerts. The reason Event ID 3 was not returned under the original configuration remains unresolved, and the UDP 5353/5355 exclusion is not validated.

At the end of the 2026-12-17 diagnostic, the original configuration was restored from a backup after checking its SHA-256. The active Sysmon dump then reported the original hash `AFA60C42B2A9DA05473F9DAA01657991040B0CC97AB0259FEFBF8B5B325E7A91`, matching the original configuration fingerprint. The active configuration is therefore restored; its current source path is the backup copy.

## Candidate v3 NetworkConnect filter validation (2026-12-18)

The original source snapshot and its hash above describe the configuration before the filter correction. On 2026-12-18, a revised candidate was generated and accepted by Sysmon 15.22. The active runtime dump reported:

- Candidate v3 SHA-256: `7A4C528B04EAD1F9257FA938F6C9225A9C08B4D0CD1BC812AF88DB194BECD0C2`.
- Schema: 4.90.
- Exactly one `NetworkConnect onmatch="exclude"` filter.
- Three nested compound rules, combined with OR. Each compound rule uses AND:
  1. `VirtualBoxVM.exe` AND destination IP `127.0.0.1`.
  2. UDP AND destination port 5353.
  3. UDP AND destination port 5355.

The sanitized candidate snapshot is `apt-sysmon-config-network-filter-v3.xml`. The endpoint SHA-256 identifies the operator-created endpoint file; a repository text copy can differ at the byte level due to serialization or line-ending normalization.

### Controlled validation

With candidate v3 active:

- A fresh PowerShell TCP connection to `www.microsoft.com:443` generated Sysmon Event ID 3 (`powershell.exe`, TCP, destination port 443, initiated=true). Wazuh archived the event with decoder `windows_eventchannel` and generated rule `100211`, level 3.
- A controlled PowerShell UDP send test targeted loopback ports 5353, 5355, and 5356. Sysmon returned five Event ID 3 records in the bounded query; the PowerShell UDP/5356 positive-control event was present, while no PowerShell UDP/5353 or UDP/5355 event was shown.
- The Wazuh archive contained one matching PowerShell UDP/5356 record and no matching PowerShell UDP/5353 or UDP/5355 record in the selected test window.

These observations support the intended UDP exclusions and show that ordinary TCP/443 and a non-excluded UDP control event remained observable. They are controlled, bounded tests, not exhaustive coverage or a false-positive-rate measurement.

### Validation boundary and current state

The VirtualBox loopback compound rule was accepted and displayed in the active runtime configuration, but no controlled `VirtualBoxVM.exe` to `127.0.0.1` event was generated. Its runtime suppression is therefore configured but not independently behavior-tested.

At the latest operator report, candidate v3 remains the active Sysmon configuration. The original pre-v3 backup was retained and not overwritten. The older “Runtime discrepancy requiring verification” and restoration notes above are historical records, superseded for current-state purposes by this section.
