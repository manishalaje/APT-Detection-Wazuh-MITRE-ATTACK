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

## Observed diagnostic result and restoration

On 2026-12-17, the candidate was applied successfully by Sysmon 15.22. The active dump showed a single empty NetworkConnect exclude filter and candidate hash `8D4AA642AF0B6E9C6098F2D6AF487EB8201C59A644E5611B3EFD0A0B5AC2EDFA`.

During the candidate interval, the immediate Windows Event Log query displayed two Sysmon Event ID 3 UDP DNS records from `svchost.exe` to destination port 53. That short query did not display a TCP 443 record. A subsequent Wazuh manager archive search for the corresponding UTC minute found one `powershell.exe` TCP port 443 record in the first ten matching entries, the two UDP port 53 records, and seven additional background-application records. Thus, the wider manager archive confirms that both TCP and UDP Event ID 3 events were generated and forwarded under the temporary unfiltered configuration.

The inspected Wazuh archive entries were archived Sysmon events, not evidence of detection-rule alerts. The original configuration's earlier lack of returned Event ID 3 records remains unexplained, and the UDP 5353/5355 exclusion has not been validated.

The original configuration backup was checked against the original SHA-256 and applied. The final runtime dump reported the original configuration hash `AFA60C42B2A9DA05473F9DAA01657991040B0CC97AB0259FEFBF8B5B325E7A91`. The original settings are restored; the current runtime config path points to the backup copy. The backup file remains at the operator's local endpoint path and should not be deleted until the configuration is formally archived elsewhere.

## Validation boundary

XML well-formedness alone does not prove that Sysmon accepts every event filter or that Event ID 3 is emitted. Runtime validation is required. Adding this candidate to the repository did not change the endpoint. A later short diagnostic application is documented above; the original configuration was then restored and its hash re-verified.

## Microsoft references

- [Understanding Sysmon configuration files](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/sysmon-configuration-files) — event filtering, include/exclude semantics, rule logic and examples.
- [Sysmon - Sysinternals](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) — `-c` behavior and Event ID 3 semantics.
- [Enable and configure Sysmon in Windows](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/how-to-enable-sysmon) — minimal configuration examples and verification guidance.

## Follow-up: corrected NetworkConnect filter candidate v3

After the temporary unfiltered diagnostic test, the original configuration was restored and its SHA-256 rechecked. A subsequent candidate consolidated the two former `NetworkConnect onmatch="exclude"` blocks into one event filter with three nested compound rules under OR; each nested rule uses AND.

The accepted candidate v3 configuration has SHA-256 `7A4C528B04EAD1F9257FA938F6C9225A9C08B4D0CD1BC812AF88DB194BECD0C2` on the endpoint. Sysmon 15.22 reported “Configuration file validated” and “Configuration updated.” Its runtime dump displayed one NetworkConnect exclude filter with:
- VirtualBox loopback: image ends with `VirtualBoxVM.exe` AND destination IP is `127.0.0.1`.
- Local discovery UDP 5353: protocol is UDP AND destination port is 5353.
- Local discovery UDP 5355: protocol is UDP AND destination port is 5355.

With v3 active, the endpoint captured a fresh PowerShell TCP/443 Event ID 3. Wazuh archived it using `windows_eventchannel` and generated the separate test rule `100211` at level 3. This proves the specific benign test condition matched; it does not indicate malicious activity.

A controlled UDP send test to loopback ports 5353, 5355, and 5356 showed no PowerShell Event ID 3 for 5353 or 5355, while the PowerShell UDP/5356 positive control was captured locally and archived by Wazuh. The result supports the two local-discovery exclusions in this bounded test.

The VirtualBox loopback compound rule was present in the accepted runtime dump but was not independently tested with a controlled `VirtualBoxVM.exe` connection to `127.0.0.1`. Do not claim that its event-level suppression has been empirically verified.

At the latest check, candidate v3 is active. The earlier original configuration hash `AFA60C42B2A9DA05473F9DAA01657991040B0CC97AB0259FEFBF8B5B325E7A91` identifies the retained pre-v3 backup, not the current active configuration. Do not overwrite or delete that backup until the v3 profile has been formally archived and reviewed.
