# Temporary Sysmon NetworkConnect diagnostic configuration

This is a **temporary troubleshooting candidate**, not the production configuration.

## Purpose

The endpoint's active Sysmon dump reported NetworkConnect telemetry as enabled, but no Event ID 3 records were returned for:
- a benign localhost TCP connection,
- benign localhost UDP sends to ports 5353 and 5355, or
- a successful outbound TCP connection test to `www.microsoft.com:443`.

The original source XML contained two separate `NetworkConnect onmatch="exclude"` elements inside separate RuleGroups. The active runtime dump displayed only the VirtualBox loopback exclusion, not the UDP discovery exclusion.

## What this candidate changes

It replaces both NetworkConnect RuleGroups with one empty event filter:

```xml
<NetworkConnect onmatch="exclude" />
```

Microsoft's Sysmon configuration documentation uses this form as an example of an enabled NetworkConnect event type. Since the exclude filter has no predicates, it should exclude no NetworkConnect records and will temporarily collect all network connection events.

It preserves the rest of the currently inspected configuration:
- SHA256 hashing;
- ProcessCreate, FileCreate, DnsQuery and ProcessTampering with empty exclude filters;
- Run and RunOnce RegistryEvent include predicates;
- the CapabilityAccessManager CreateKey exclusion.

## Important operational warning

This candidate intentionally has **no NetworkConnect exclusions**. It can increase event volume and should be used only for a short, controlled test on this lab endpoint. It is not a hardened production configuration and should not be left active unnecessarily.

Do not apply it until the current configuration has been backed up. Applying with `Sysmon64.exe -c <file>` changes the active configuration dynamically. Applying the candidate does not reinstall Sysmon, but it does alter telemetry collection and remains in effect until another configuration is applied.

## Safe test procedure

1. Back up the current source XML to a separate file and confirm its SHA-256 equals the active config hash documented in `docs/EXPERIMENT_LOG.md`.
2. Save this candidate under a new filename; do not overwrite the original.
3. Parse the XML locally (for example, with PowerShell's XML parser) before applying it.
4. Apply only during a brief lab test window, after understanding that all Event ID 3 network connections may be logged.
5. Immediately dump the active configuration with `Sysmon64.exe -c` and verify that NetworkConnect is shown as enabled with an empty exclude filter.
6. Generate one ordinary TCP connection, then query Event ID 3 records in the corresponding time window. Confirm destination, port, process image and PID.
7. If Event ID 3 appears, the previous filtering structure or rule interpretation is implicated. If it still does not appear, investigate Sysmon driver/service health, event channel/provider state, and filtering/runtime behavior; do not assume the second UDP rule was the only cause.
8. Restore a reviewed configuration after the test. Do not leave the empty exclude filter in place as an undocumented production setting.

## Validation boundary

XML well-formedness alone does not prove that Sysmon accepts every event filter or that Event ID 3 is emitted. Runtime validation is required. No active endpoint configuration was changed when this candidate was added to the repository.

## Microsoft references

- [Understanding Sysmon configuration files](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/sysmon-configuration-files) — event filtering, include/exclude semantics, rule logic and examples.
- [Sysmon - Sysinternals](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) — `-c` behavior and Event ID 3 semantics.
- [Enable and configure Sysmon in Windows](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/how-to-enable-sysmon) — minimal configuration examples and verification guidance.
