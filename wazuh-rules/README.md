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
