# APT Detection Using Wazuh and MITRE ATT&CK

Research companion repository for a laboratory-based evaluation of endpoint and network telemetry, custom Wazuh detection rules, and MITRE ATT&CK mapping.

## Archived research data

A curated research-data and experimental-artifacts deposit is available on Zenodo:

**Latest published version DOI (v1.0.2):** [10.5281/zenodo.25412481](https://doi.org/10.5281/zenodo.25412481)  
**Concept DOI (all versions):** [10.5281/zenodo.25369084](https://doi.org/10.5281/zenodo.25369084)

The v1.0.2 release was published on 19 December 2026 and contains two files:
- `APT_Wazuh_Zenodo_Companion_v1.0.1_CORRECTED.zip` — the retained research companion archive (MD5: `dc7e0cf96ab6194f6d7b923710628ac3`).
- `APT_Wazuh_Registry_Repeatability_Summary_Supplement_v1.0.2_TO_ADD.zip` — the five-batch registry repeatability supplement (MD5: `de6c66845b745fdc4838648d6640a946`).

Earlier version v1.0.1 remains available at [10.5281/zenodo.25391972](https://doi.org/10.5281/zenodo.25391972), and v1.0.0 remains available at [10.5281/zenodo.25369085](https://doi.org/10.5281/zenodo.25369085). Version-specific DOIs identify individual releases; the concept DOI resolves to the record across versions.

The Zenodo deposit contains a curated subset of sanitized datasets, analysis scripts, Sysmon configurations, Wazuh rules, documentation, citation metadata, and license information. Refer to the versioned Zenodo record for the exact archived file contents.

> **Repository status: public research repository.** The repository is publicly accessible on GitHub. It provides research documentation, sanitized experimental summaries, analysis scripts, Sysmon configurations, and custom Wazuh rules. The archived Zenodo deposit is a separately versioned research-data release; the GitHub repository may evolve independently. Do not interpret the DOI as evidence of independent replication or validation.

## JISA research coordination

The following working documents record the research gap, evidence limitations and release requirements:

- [Literature review and contribution positioning](docs/LITERATURE_REVIEW_AND_GAP.md)
- [Final experimental evidence closure plan](docs/FINAL_EXPERIMENTAL_EVIDENCE_CLOSURE_PLAN.md)
- [Five-batch registry repeatability protocol and results](dataset/REGISTRY_REPEATABILITY_EXPERIMENT.md)
- [Public-release security audit](docs/PUBLIC_RELEASE_SECURITY_AUDIT.md)
- [Third-party notices and provenance boundaries](docs/THIRD_PARTY_NOTICES.md)
- [JISA submission readiness and post-submission review](docs/JISA_SUBMISSION_READINESS_REVIEW.md)
- [Post-submission verification and revision handover](docs/POST_SUBMISSION_VERIFICATION.md)
- [JISA author-guide checklist](docs/JISA_AUTHOR_GUIDE_CHECKLIST.md)
- [AI-use disclosure and CRediT contribution record](docs/AI_USE_AND_CREDIT_NOTE.md)
- [Zenodo deposit and DOI workflow](docs/ZENODO_RELEASE_STEPS.md)
- [Screenshot-verified ORCID and Zenodo record audit](docs/LIVE_IDENTITY_AND_ZENODO_VERIFICATION.md)
- [Registry chronology audit runbook](docs/REGISTRY_CHRONOLOGY_AUDIT_RUNBOOK.md)
- [Research package status and release gate](docs/JISA_RESEARCH_PACKAGE_STATUS.md)
- [Figure generation instructions](figures/FIGURE_GENERATION.md)

Sanitized T1105 rule-provenance and Suricata alert-composition tables are maintained under `dataset/`. The reproducible figure source is `scripts/build_jisa_figures.py`.

## Research objectives

- Evaluate selected Wazuh detections using Windows endpoint telemetry and Sysmon.
- Examine selected network alerts collected through Suricata.
- Map relevant detection rules to MITRE ATT&CK techniques.
- Evaluate severity calibration across five repeated batches of a synthetic registry-persistence test set; interpret results only within that constructed test.
- Record system-resource observations under normal and detection observation windows.
- Keep response human-in-the-loop; this project does not claim autonomous containment or automatic host remediation.

## Registry repeatability result

A five-batch synthetic registry severity experiment (PILOT and R01-R04) completed on one Windows endpoint. It contains 100 executions under each of the baseline and tuned configurations. At a Wazuh level >=6 threshold, synthetic threshold-classification precision/recall/F1 were 0.5000/1.0000/0.6667 for baseline and 1.0000/1.0000/1.0000 for tuned. Rule 100210-only recall was 0.7000 in both configurations. These metrics apply only to constructed registry-string cases and are not real-world APT detection accuracy or a field false-positive rate. See [the protocol and results note](dataset/REGISTRY_REPEATABILITY_EXPERIMENT.md) and the derived CSV summaries in `dataset/`.

## Laboratory overview

The research environment used a Windows 11 endpoint with Sysmon and the Wazuh agent, and an Ubuntu Server virtual machine hosting Wazuh components. Suricata network alerts, Wazuh rules, and Python-based correlation/reporting were used during the experiments. The deployed lab used Wazuh 4.14.10; see `docs/EXPERIMENT_LOG.md` for environment notes and remaining version fields to verify.

## Repository layout

```text
.
├── README.md
├── CITATION.cff
├── .gitignore
├── docs/
├── dataset/
├── figures/
├── results/
├── scripts/
├── sysmon/
└── wazuh-rules/
```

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

The Zenodo record preserves a curated, versioned snapshot, while this public GitHub repository may evolve independently. The following reproducibility limitations remain:
1. Review sanitized, de-identified datasets and the data dictionary.
2. Record exact commands and configuration needed to reproduce each test, excluding secrets and host-specific values.
3. Verify script and software versions.
4. Resolve outstanding CPU-accounting and baseline process-CPU discrepancies; add repeated resource trials with synchronized timestamps.
5. Replay representative inputs against the exact released rules and scripts.
6. Ensure the paper cites the precise Zenodo version used.

Do not claim that results are independently reproducible until the necessary scripts, data, and setup information are present and tested by another person.

## Safety and responsible use

This repository is intended for defensive security research in an isolated, authorized lab. Use synthetic or sanitized indicators and test systems that you own or are explicitly authorized to assess. Review rules before deployment: custom detections may generate false positives and should not be treated as blocking or remediation controls.

## Licensing and copyright

Copyright (c) 2026 Manish A. M. for project-authored materials, except where a file or section identifies a different rights holder or license.

This repository uses a documented dual-license approach: MIT for project-authored code and configuration, and CC BY 4.0 for project-authored research data and documentation. The file-by-file scope, third-party exclusions, and reuse conditions are described in [LICENSES.md](LICENSES.md). See [LICENSE-MIT.txt](LICENSE-MIT.txt) and [LICENSE-CC-BY-4.0.txt](LICENSE-CC-BY-4.0.txt) for the respective terms. These notices do not relicense Wazuh, Sysmon, MITRE ATT&CK, Microsoft documentation, Suricata, or other third-party material.

The repository is publicly accessible on GitHub. A full-history Gitleaks workflow completed successfully on 19 December 2026, scanning 254 commits (approximately 478.13 KB) and reporting no leaks. See the [workflow run](https://github.com/manishalaje/APT-Detection-Wazuh-MITRE-ATTACK/actions/runs/50517829462). This is a secret-scanning result, not a guarantee that every possible secret, personal detail, or sensitive item is absent; continue to review repository content and future changes. The security audit documentation records the release review and its scope. The presence of license files does not mean that raw telemetry, credentials, personal data, or third-party content may be published.

## Citation

Please cite the latest published research-data release using its version-specific DOI:

Manish, A. M. (2026). *APT Detection Using Wazuh and MITRE ATT&CK: Research Data and Experimental Artifacts* (Version 1.0.2). Zenodo. https://doi.org/10.5281/zenodo.25412481

For a citation intended to resolve to the latest version across the record's version history, use the concept DOI: https://doi.org/10.5281/zenodo.25369084. The GitHub repository may continue to evolve separately.

## Latest Sysmon NetworkConnect validation (2026-12-18)

Sysmon 15.22 accepted a corrected candidate v3 configuration (schema 4.90; endpoint SHA-256 `7A4C528B04EAD1F9257FA938F6C9225A9C08B4D0CD1BC812AF88DB194BECD0C2`). Its single NetworkConnect exclude filter uses three compound exclusions: VirtualBoxVM.exe AND loopback destination 127.0.0.1; UDP AND destination port 5353; UDP AND destination port 5355.

Controlled validation showed that PowerShell TCP/443 was recorded as Sysmon Event ID 3, archived by Wazuh, and matched test rule 100211 at level 3. A controlled UDP send test showed no PowerShell Event ID 3 for ports 5353/5355 while UDP/5356 was captured locally and in the Wazuh archive. The VirtualBox loopback condition was present in the runtime configuration but was not independently behaviour-tested. See `sysmon/README.md`, `docs/EXPERIMENT_LOG.md`, and `dataset/sysmon_network_filter_validation.csv` for details and limitations.
