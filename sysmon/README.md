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

## Runtime discrepancy requiring verification

The source XML contains **two separate `NetworkConnect onmatch="exclude"` blocks** in different RuleGroups: VirtualBox loopback noise and local discovery traffic. However, the captured output of `Sysmon64.exe -c` displayed only the VirtualBox loopback block and did not display the local discovery block.

Sysmon configuration guidance describes one include and one exclude filter per event type. The second same-mode NetworkConnect exclusion may therefore not be represented in the active runtime configuration. Do not claim the UDP 5353/5355 exclusion is active until verified with the runtime dump and representative Sysmon Event ID 3 observations. Do not change the live configuration based only on this note.

## Coverage limitations

- Image loading was reported disabled.
- Network connection telemetry and DNS lookup were reported enabled.
- This configuration records telemetry; it does not itself classify events as malicious or generate Wazuh alerts.
- Review the exact deployed configuration and test event coverage after any future change.


## References

- [Microsoft Learn: Understanding Sysmon configuration files](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/sysmon-configuration-files) — documents same-field OR logic, different-field AND logic, include/exclude precedence, and explicit RuleGroup relations.
- [Microsoft Learn: Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) — documents the `-c` command for displaying the active configuration and event filtering.
- [Sysmon Community Guide: Configuration](https://github.com/trustedsec/SysmonCommunityGuide/blob/master/chapters/configuration.md) — supplementary community reference describing filter cardinality and RuleGroup behavior; treat Microsoft documentation and the endpoint runtime dump as primary evidence.
