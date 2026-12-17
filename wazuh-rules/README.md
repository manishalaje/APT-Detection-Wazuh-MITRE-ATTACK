# Wazuh rules

Place the reviewed `local_rules.xml` or a minimal, separately documented rule file here only after removing host-specific information and secrets.

For every custom rule, document:
- Rule ID and parent rule (`if_sid`/`if_group`, where applicable).
- Log source and required decoder fields.
- Severity and rationale.
- MITRE ATT&CK technique mapping and rationale.
- Positive test, benign/control test, observed result, and known false-positive modes.
- Wazuh version against which it was validated.

Do not publish the entire manager configuration. Review rules in an isolated test environment before deployment. A rule alert is not an automated blocking action.

## Separately added Event ID 3 test rule

- File: `100211-sysmon-network.xml`.
- Rule ID: `100211`; parent: built-in rule `92101`.
- Source: Sysmon Event ID 3 decoded by Wazuh's `windows_eventchannel` decoder.
- Conditions: PowerShell/TCP parent rule, destination port 443, and `initiated=true`.
- Alert level: 3, matching the manager's configured alert threshold in the tested environment.
- Controlled benign positive test: PowerShell TCP/443 was archived and matched rule 100211 at level 3 while Sysmon candidate v3 was active.
- Interpretation: observability/review only. Legitimate PowerShell HTTPS activity can match. No MITRE mapping is assigned because this behavior alone does not establish malicious intent or an ATT&CK technique.

This file is a separate test rule; it is not part of the earlier 13-rule deployed-rule extraction. Do not treat it as a production malware detector without further tuning and false-positive evaluation.
