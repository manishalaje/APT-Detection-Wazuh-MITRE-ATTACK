# Experiment log and reproducibility record

This file must be completed from the original experiment notes and logs before public release. Do not fill gaps by guessing.

## Environment

- Endpoint OS: Windows 11 (record exact build used for each experiment).
- Endpoint telemetry: Sysmon and Wazuh agent.
- Server OS: Ubuntu Server 24.04.
- SIEM/XDR platform: Wazuh 4.14.10 was used in the lab.
- Network telemetry: Suricata EVE JSON.
- Virtualization: VirtualBox.
- Exact endpoint agent version: to verify and record.
- Exact Suricata version and ruleset: to verify and record.
- Exact Python version and package versions: to verify and record.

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

## Registry severity-tuning experiment

The controlled synthetic test compared 10 control-labelled registry-value cases and 10 payload-labelled cases before and after severity tuning.

- Before tuning: all 10 controls and all 10 payload-labelled cases produced level-12 detection (some payload-labelled cases were detected by built-in rule 92301 rather than the custom rule).
- After tuning: all 10 control-labelled cases produced level-5 alerts; all 10 payload-labelled cases remained level 12 (7 by custom rule 100210 and 3 by built-in rule 92301).
- Observed level-12 control classifications: 10 to 0.
- This supports a severity-differentiation result in this synthetic test set. It does not establish a general 50% reduction in false-positive rate, improved accuracy, or detection of real-world malware.

## Benign observation window

A preliminary 21 minute 54 second observation window showed no increase in custom 100xxx alert records in the captured snapshot. This is a short preliminary observation only; it must not be reported as a definitive false-positive rate or proof of zero false positives.

## Resource observations

Resource measurements were collected during normal and detection observation windows. The existing notes identify these as indicative samples rather than a fully controlled performance benchmark. Before publication, add the original raw measurement rows, sampling interval, number of trials, machine allocation, and exact averaging procedure. Do not attribute all measured CPU changes to a particular detection event.

## Data provenance

Add original evidence file names, collection timestamps, transformations, excluded/malformed-line counts, and checksums here before release. Retain raw logs privately; publish only sanitized extracts that are necessary to reproduce the reported analyses.
