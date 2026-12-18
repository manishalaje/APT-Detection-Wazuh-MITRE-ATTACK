# APT Detection Using Wazuh and MITRE ATT&CK

Research companion repository for a laboratory-based evaluation of endpoint and network telemetry, custom Wazuh detection rules, and MITRE ATT&CK mapping.

## JISA research coordination

The repository remains private and in preparation. The following current working documents record the research gap, evidence limitations and release requirements:

- [Literature review and contribution positioning](docs/LITERATURE_REVIEW_AND_GAP.md)
- [Final experimental evidence closure plan](docs/FINAL_EXPERIMENTAL_EVIDENCE_CLOSURE_PLAN.md)
- [JISA submission readiness review](docs/JISA_SUBMISSION_READINESS_REVIEW.md)
- [JISA author-guide checklist](docs/JISA_AUTHOR_GUIDE_CHECKLIST.md)
- [AI-use disclosure and CRediT contribution record](docs/AI_USE_AND_CREDIT_NOTE.md)
- [Zenodo deposit and DOI workflow](docs/ZENODO_RELEASE_STEPS.md)
- [Registry chronology audit runbook](docs/REGISTRY_CHRONOLOGY_AUDIT_RUNBOOK.md)
- [Research package status and release gate](docs/JISA_RESEARCH_PACKAGE_STATUS.md)
- [Figure generation instructions](figures/FIGURE_GENERATION.md)

Sanitized T1105 rule-provenance and Suricata alert-composition tables have been added under `dataset/`. The reproducible figure source is `scripts/build_jisa_figures.py`. Do not make the repository public until the release gate in the status document has been completed.

> **Repository status: preparation draft (private).** This repository contains a reviewed snapshot of the deployed research-specific Wazuh rules, the two Python analysis scripts transcribed from the lab, sanitized historical aggregates, a controlled registry severity-tuning dataset, and documented resource observations. It is not yet a final reproducibility package. Review all limitations before citing or releasing it.

## Research objectives

- Evaluate selected Wazuh detections using Windows endpoint telemetry and Sysmon.
- Examine selected network alerts collected through Suricata.
- Map relevant detection rules to MITRE ATT&CK techniques.
- Evaluate a controlled registry-persistence severity-tuning experiment.
- Record system-resource observations under normal and detection observation windows.
- Keep response human-in-the-loop; this project does not claim autonomous containment or automatic host remediation.

## Laboratory overview

The research environment used a Windows 11 endpoint with Sysmon and the Wazuh agent, and an Ubuntu Server virtual machine hosting Wazuh components. Suricata network alerts, Wazuh rules, and Python-based correlation/reporting were used during the experiments. The deployed lab used Wazuh 4.14.10; see `docs/EXPERIMENT_LOG.md` for the current environment notes and remaining version fields to verify.

## Repository layout

```text
.
├── README.md
├── CITATION.cff
├── .gitignore
├── docs/
│   ├── DATA_DICTIONARY.md
│   ├── EXPERIMENT_LOG.md
│   └── RULE_REVIEW.md
├── dataset/
│   ├── README.md
│   ├── CORRELATION_AGGREGATES.md
│   ├── REGISTRY_TUNING_EXPERIMENT.md
│   ├── RESOURCE_MEASUREMENTS.md
│   ├── correlation_rule_occurrences.csv
│   ├── correlation_technique_occurrences.csv
│   ├── registry_severity_tuning_results.csv
│   ├── system_resource_observations.csv
│   ├── process_resource_observations.csv
│   ├── sysmon_network_event_ingestion_validation.csv
│   ├── sysmon_network_wazuh_alert_validation.csv
│   ├── sysmon_network_filter_validation.csv
│   └── templates/
│       ├── alert-evidence-template.csv
│       ├── controlled-registry-test-template.csv
│       └── resource-observation-template.csv
├── figures/
│   └── README.md
├── results/
│   └── README.md
├── scripts/
│   ├── README.md
│   ├── correlate.py
│   └── mitre_report.py
├── sysmon/
│   ├── README.md
│   ├── NETWORK_DIAGNOSTIC.md
│   ├── apt-sysmon-config.xml
│   ├── apt-sysmon-config-network-diagnostic.xml
│   └── apt-sysmon-config-network-filter-v3.xml
└── wazuh-rules/
    ├── README.md
    ├── 100211-sysmon-network.xml
    └── apt_detection_rules_as_deployed.xml
```

## Included artifacts

- Research scope, interpretation limits, and experiment notes.
- A research-specific snapshot of 13 deployed custom Wazuh rules (the unrelated SSH sample rule 100001 is excluded), plus a separately tested Event ID 3 observability rule 100211.
- The deployed `correlate.py` alert co-occurrence script and `mitre_report.py` batch reporting script.
- A sanitized text snapshot of the active Sysmon configuration (schema 4.90), with its source hash and runtime observations documented.
- A temporary, unfiltered Sysmon NetworkConnect diagnostic candidate and a separately documented candidate-v3 Sysmon configuration snapshot with controlled filter validation.
- Historical rule and ATT&CK occurrence aggregates from a frozen 261-record correlation-engine snapshot (2026-11-16 to 2026-12-17 16:23:03 UTC); a later live audit found 271 records, which have not yet been used to regenerate these older aggregate CSVs.
- A 20-case synthetic registry severity-tuning dataset consolidating baseline-labelled and tuned-labelled runs.
- System-wide baseline/connected resource observations and process-level RSS/detection-repeat CPU observations, with measurement anomalies documented.
- Empty CSV schemas for preparing additional sanitized experimental evidence.
- Script and rule review notes, including known limitations and safe-use guidance.

## Not included

- Raw Wazuh alerts, `incidents.jsonl`, generated reports containing identifiable agent names, Windows event logs, Suricata EVE logs, PCAP files, or full VM images.
- Passwords, API keys, private IP details, host identifiers, or personal data.
- Manuscript drafts or unpublished reviewer correspondence.
- A final sanitized experimental dataset or Zenodo DOI.

## Evidence and interpretation notes

The experiments include simulated or controlled test activity. A rule match indicates that configured detection logic generated an alert; it does not by itself prove successful execution, compromise, or malicious intent.

- A PowerShell transfer-pattern alert from a command-pattern test does not establish that a file was downloaded.
- A DNS alert for a reserved test domain or failed resolution records a query, not a successful connection.
- A registry Run-key event records a value change, not proof that the configured program executed.
- A process-start alert for service creation does not prove that the service was successfully installed unless corroborating event records exist.
- Suricata stream-anomaly alerts are not automatically confirmed intrusions.
- Short benign-observation windows are preliminary checks, not a measured false-positive rate.
- The correlation script performs rule/technique co-occurrence correlation within a time window; it does not prove a causal APT attack chain.
- The MITRE report counts alert records, not unique incidents. Technique counts are occurrences across records.

## Reproducibility status

Before public release:
1. Review the sanitized, de-identified datasets and data dictionary.
2. Record exact commands and configuration needed to reproduce each test, excluding secrets and host-specific values.
3. Verify script and software versions.
4. Resolve the outstanding CPU-accounting and baseline process-CPU discrepancies; add repeated resource trials with synchronized timestamps.
5. Replay representative inputs against the exact released rules and scripts.
6. Add checksums or a release tag for the exact artifacts used in the paper.

Do not claim that results are independently reproducible until the necessary scripts, data, and setup information are present and tested by another person.

## Safety and responsible use

This repository is intended for defensive security research in an isolated, authorized lab. Use synthetic or sanitized indicators and test systems that you own or are explicitly authorized to assess. Review rules before deployment: custom detections may generate false positives and should not be treated as blocking or remediation controls.

## License

No open-source license has been selected yet. Until a license is added, the contents remain subject to the applicable copyright owner's rights; do not assume that public visibility grants permission to reuse them. Add a license only after deciding which code, documentation, and datasets you have the right to license.

## Citation

A citation record is provided in `CITATION.cff`. A DOI has not yet been assigned. Do not cite this preparation draft as a released research dataset until a reviewed release is archived and its contents are complete.

## Latest Sysmon NetworkConnect validation (2026-12-18)

Sysmon 15.22 accepted a corrected candidate v3 configuration (schema 4.90; endpoint SHA-256 `7A4C528B04EAD1F9257FA938F6C9225A9C08B4D0CD1BC812AF88DB194BECD0C2`). Its single NetworkConnect exclude filter uses three compound exclusions: VirtualBoxVM.exe AND loopback destination 127.0.0.1; UDP AND destination port 5353; UDP AND destination port 5355.

Controlled validation showed that PowerShell TCP/443 was recorded as Sysmon Event ID 3, archived by Wazuh, and matched test rule 100211 at level 3. A controlled UDP send test showed no PowerShell Event ID 3 for ports 5353/5355 while UDP/5356 was captured locally and in the Wazuh archive. The VirtualBox loopback condition was present in the runtime configuration but was not independently behaviour-tested. See `sysmon/README.md`, `docs/EXPERIMENT_LOG.md`, and `dataset/sysmon_network_filter_validation.csv` for details and limitations.
