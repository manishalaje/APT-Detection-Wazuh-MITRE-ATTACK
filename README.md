# APT Detection Using Wazuh and MITRE ATT&CK

Research companion repository for a laboratory-based evaluation of endpoint and network telemetry, custom Wazuh detection rules, and MITRE ATT&CK mapping.

> **Repository status: preparation draft.** This repository is a scaffold. It does not yet contain the final Wazuh rule file, analysis scripts, or a publishable dataset. Those items must be reviewed, sanitized, and added before the repository is made public or cited as a completed artifact.

## Research objectives

- Evaluate selected Wazuh detections using Windows endpoint telemetry and Sysmon.
- Examine selected network alerts collected through Suricata.
- Map relevant detection rules to MITRE ATT&CK techniques.
- Evaluate a controlled registry-persistence severity-tuning experiment.
- Record system-resource observations under normal and detection observation windows.
- Keep response human-in-the-loop; this project does not claim autonomous containment or automatic host remediation.

## Laboratory overview

The research environment used a Windows 11 endpoint with Sysmon and the Wazuh agent, and an Ubuntu Server virtual machine hosting Wazuh components. Suricata network alerts, Wazuh rules, and Python-based correlation/reporting were used during the experiments. Exact software versions and configuration details should be recorded in `docs/EXPERIMENT_LOG.md` after final verification.

## Repository layout

```text
.
├── README.md
├── CITATION.cff
├── .gitignore
├── docs/
│   ├── DATA_DICTIONARY.md
│   └── EXPERIMENT_LOG.md
├── dataset/
│   ├── README.md
│   └── templates/
│       ├── alert-evidence-template.csv
│       ├── controlled-registry-test-template.csv
│       └── resource-observation-template.csv
├── figures/
│   └── README.md
├── results/
│   └── README.md
├── scripts/
│   └── README.md
└── wazuh-rules/
    └── README.md
```

## What is and is not included

Included in this initial scaffold:
- Research scope and limitations.
- Empty CSV schemas for preparing sanitized experimental evidence.
- Documentation placeholders describing the artifacts that need to be added.

Not included yet:
- Raw Wazuh alerts, Windows event logs, Suricata EVE logs, or full VM images.
- Passwords, API keys, private IP details, host identifiers, or personal data.
- Final custom Wazuh rules or Python scripts (these must be copied from the verified working environment and reviewed first).
- Manuscript drafts or unpublished reviewer correspondence.

## Evidence and interpretation notes

The experiments include simulated or controlled test activity. A rule match indicates that the configured detection logic generated an alert; it does not by itself prove successful execution, compromise, or malicious intent.

Examples of limits that must remain explicit in any use of this repository:
- A PowerShell transfer-pattern alert from a command-pattern test does not establish that a file was downloaded.
- A DNS alert for a reserved test domain or failed resolution records a query, not a successful connection.
- A registry Run-key event records a value change, not proof that the configured program executed.
- A process-start alert for service creation does not prove that the service was successfully installed unless corroborating event records exist.
- Suricata stream-anomaly alerts are not automatically confirmed intrusions.
- Short benign-observation windows are preliminary checks, not a measured false-positive rate.

## Reproducibility

Before release, add:
1. Sanitized, de-identified datasets with a data dictionary.
2. Exact commands and configuration needed to reproduce each test, excluding secrets and host-specific values.
3. Analysis scripts and dependency/version information.
4. A record of the date, duration, and sample size for each resource observation.
5. Checksums or release tags for the exact artifacts used in the paper.

Do not claim that a result is independently reproducible until the necessary scripts, data, and setup information are present and tested by another person.

## Safety and responsible use

This repository is intended for defensive security research in an isolated, authorized lab. Use synthetic or sanitized indicators and test systems that you own or are explicitly authorized to assess. Review rules before deployment: custom detections may generate false positives and should not be treated as blocking or remediation controls.

## License

No open-source license has been selected yet. Until a license is added, the contents remain subject to the applicable copyright owner's rights; do not assume that public visibility grants permission to reuse them. Add a license only after deciding which code, documentation, and datasets you have the right to license.

## Citation

A citation record is provided in `CITATION.cff`. A DOI has not yet been assigned. Do not cite this scaffold as a released research dataset until a reviewed release is archived and its contents are complete.
