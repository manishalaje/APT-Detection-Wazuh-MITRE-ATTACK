# Literature review and contribution positioning

Date checked: 18 December 2026.

## Evidence-based comparison

| Study | Main method/evidence | Relevance | Difference from this project |
|---|---|---|---|
| Zou et al. (2020) | APT campaign-oriented detection and technique reasoning. | Motivates multi-stage contextual interpretation. | This project does not reconstruct a complete APT campaign. |
| Akbar et al. (2023) | Provenance graphs and online metric learning for host execution traces. | Shows host provenance and adaptive learning for APT detection. | Current work uses deterministic Wazuh rules and co-occurrence; no ML model. |
| Aly et al. (2024) | MEGR-APT; memory-efficient suspicious-subgraph extraction and GNN attack representation. | Establishes graph-based scenario matching. | Current work has no provenance graph or graph matcher. |
| Karim et al. (2024) | Linux-APT Dataset 2024 with emulated Linux APT and intrusion records mapped to ATT&CK. | Demonstrates the value of public labelled datasets. | Current experiments use a Windows endpoint and internal controlled scenarios; the dataset was not reused. |
| Smiliotopoulos et al. (2022) | Sysmon initialization/configuration for Windows lateral-movement detection. | Supports configuration-aware telemetry reasoning. | Current focus is Wazuh integration and Event ID 3 filtering, not comprehensive lateral-movement detection. |
| Smiliotopoulos et al. (2023) | Sysmon-log dataset creation and supervised ML for lateral-movement detection. | Illustrates labelled log datasets and formal detection metrics. | Current study lacks a labelled corpus and does not claim comparable ML results. |
| Winkler and Sharma (2025) | Wazuh evaluation with ATT&CK-aligned adversary emulation and quantitative metrics. | Closest direct comparison. | Current study is narrower and emphasizes evidence provenance, integration and interpretation limits. |
| Pomsathit (2025) | Wazuh telemetry with GNNs and rehearsal-based continual learning. | Shows advanced APT modelling on Wazuh telemetry. | Current work is rule-based and human-in-the-loop. |

## Literature-derived positioning

The paper must not claim that no prior study has evaluated Wazuh with MITRE ATT&CK. Winkler and Sharma (2025) already do this. Nor should the manuscript imply that combining Sysmon and Wazuh is a new algorithmic contribution.

The defensible narrower contribution is: (a) multi-source Wazuh lab integration across Sysmon, Suricata EVE and Brave IOC-guard signals; (b) configuration-aware validation of the candidate-v3 Sysmon NetworkConnect filter and narrow rule 100211; (c) transparent reporting of rule-level evidence and failed/unconfirmed outcomes; and (d) an audit showing how inherited ATT&CK metadata, particularly T1105, can exaggerate apparent technique prevalence.

## JISA suitability risk

The present one-endpoint evaluation has limited test depth and no independent ground-truth metrics. It is technically relevant, but likely at risk of being considered incremental or insufficiently evaluated unless the registry chronology is reconciled, tests are repeated, mappings are audited and reproducibility is materially improved.

## References to verify in the final manuscript
- Zou et al. (2020), DOI: 10.1109/MC.2020.3021548.
- Akbar et al. (2023), DOI: 10.1109/TDSC.2022.3221789.
- Aly et al. (2024), DOI: 10.1109/TIFS.2024.3396390.
- Karim et al. (2024), DOI: 10.1016/j.dib.2024.110290.
- Smiliotopoulos et al. (2022), DOI: 10.3390/app12157746.
- Smiliotopoulos et al. (2023), DOI: 10.1007/s10207-023-00725-8.
- Winkler and Sharma (2025), DOI: 10.1016/j.cose.2025.104702.
- Pomsathit (2025), DOI: 10.1109/ACCESS.2025.3639270.

## Additional direct JISA comparisons checked on 18 December 2026

- Liu, Bao and Hagenmeyer (2025), “Commander: A robust cross-machine multi-phase Advanced Persistent Threat detector via provenance analytics,” *Journal of Information Security and Applications*, article 104057, DOI: 10.1016/j.jisa.2025.104057. This uses provenance analytics and cross-machine/multi-phase detection; the present project does not implement provenance graphs. (Publisher record: https://www.sciencedirect.com/science/article/pii/S2214212625000948)
- Wang et al. (2026), “An APT detection method based on provenance graph learning,” *Journal of Information Security and Applications*, vol. 101, article 104516, DOI: 10.1016/j.jisa.2026.104516. TKnet uses temporal graph learning and reports evaluation on five public APT datasets; the present project is a rule-and-alert laboratory integration, not a graph-learning detector. (Publisher record: https://www.sciencedirect.com/science/article/pii/S2214212626001468)

These papers make the contribution boundary especially important: do not claim novelty for APT detection generally, generic Wazuh/ATT&CK integration, or provenance-based APT detection.
