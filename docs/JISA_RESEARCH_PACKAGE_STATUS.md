# JISA research package status — audited revision (18 December 2026)

The GitHub repository remains **private**. Zenodo version 1.0.0 is published at https://doi.org/10.5281/zenodo.25369085. That DOI identifies the uploaded research-data and experimental-artifacts ZIP, not the live GitHub repository or JISA manuscript.

## Author and manuscript
- Single author: Manish A. M.
- Affiliation: Department of Computer Science and Engineering, Acharya Institute of Technology, Bengaluru, India.
- Corresponding email in manuscript: manishalaje@gmail.com.
- ORCID used: 0009-0006-8567-4486. Its checksum passes; public profile contents still require author confirmation because the record could not be retrieved by the audit tools.
- Manuscript renders to 12 A4 pages, single-column; abstract 195 words; six keywords; separate five-bullet Highlights file.
- 35-word biography and separate author-supplied portrait included.
- No specific grant received; author confirms no competing financial interests/personal relationships.
- AI-use disclosure included. CRediT roles are author-confirmed: Conceptualization, Methodology, Software, Investigation, Validation, Data curation, Visualization, and Writing – review and editing.

## Evidence boundaries and unresolved issues
- Correlation occurrence CSVs are a frozen 261-record snapshot; a separate later audit found 271 valid records and 43,383 events but did not regenerate those CSVs.
- T1105 tags are largely inherited from file-creation/compression rules and are not proof of file transfer.
- Suricata rule 100102 produced 380 alert records; most were stream anomalies, not confirmed intrusions.
- Sysmon candidate-v3 NetworkConnect tests are bounded; the VirtualBox loopback exclusion was not independently event-tested.
- Resource measurements are short, unsynchronized and retain CPU-accounting limitations.
- Registry matrices have reversed label chronology. The CSV additionally stores observed-rule values that conflict with manifest expected-rule values for seven baseline-labelled and three tuned-labelled pattern cases. Matrix-specific primary Wazuh alerts/archives were not available in the supplied evidence; earlier smoke-test alerts predate both matrices. The manuscript reports this discrepancy and does not claim causal tuning or verified per-case rule attribution.

## Zenodo version notes
- Published v1.0.0 DOI: https://doi.org/10.5281/zenodo.25369085.
- Post-publication audit found pre-deposit/no-DOI statements in the v1.0.0 ZIP's README, CFF and license notes. A corrected v1.0.1 successor draft is prepared separately; it is unpublished and has no DOI.
- The version-specific citation in the manuscript remains v1.0.0 until a successor version is actually published and its DOI confirmed.

## Release gate
Do not make the GitHub repository public or create a public GitHub release until privacy, licensing, source provenance, checksums and all supporting documents have been reviewed. In particular, the former private gateway address has been replaced in this repository copy with a redaction marker.
