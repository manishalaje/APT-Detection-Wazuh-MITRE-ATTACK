# JISA research package status — audited revision (18 December 2026)

The GitHub repository remains **private**. The author screenshot-verifies the existence of Zenodo record version 1.0.0 at https://doi.org/10.5281/zenodo.25369085. That DOI identifies the published ZIP shown in the record, not the live GitHub repository or the JISA manuscript.

## Author and manuscript
- Single author: Manish A. M.
- Affiliation in manuscript: Department of Computer Science and Engineering, Acharya Institute of Technology, Bengaluru, India.
- Corresponding email in manuscript: manishalaje@gmail.com.
- ORCID used: 0009-0006-8567-4486. The identifier checksum passes. The author's screenshot shows the signed-in account label and Names section as "Manish A M", with public visibility indicated for the name. The email is hidden/private. The screenshot does not show an education/affiliation section or the full public-record view, so public affiliation and Editorial Manager association remain to be checked.
- Manuscript renders to 12 A4 pages, single-column; abstract 221 words; six keywords; separate five-bullet Highlights file. Recheck word count if the manuscript changes.
- 35-word biography and separate author-supplied portrait included.
- No specific grant received; author confirms no competing financial interests/personal relationships.
- AI-use disclosure included. CRediT roles are author-confirmed: Conceptualization, Methodology, Software, Investigation, Validation, Data curation, Visualization, and Writing – review and editing.

## Evidence boundaries and unresolved issues
- Correlation occurrence CSVs are a frozen 261-record snapshot; a separate later audit found 271 valid records and 43,383 events but did not regenerate those CSVs.
- T1105 tags are largely inherited from file-creation/compression rules and are not proof of file transfer.
- Suricata rule 100102 produced 380 alert records; most were stream anomalies, not confirmed intrusions.
- Sysmon candidate-v3 NetworkConnect tests are bounded; the VirtualBox loopback exclusion was not independently event-tested.
- Resource measurements are short, unsynchronized and retain CPU-accounting limitations.
- Registry matrices have reversed label chronology. A literal comparison of the CSV's own expected-rule and stored prior-review rule fields yields seven baseline-labelled and five tuned-labelled mismatches. The CSV expected-rule fields for tuned P01/P02 conflict with the older narrative note, and the original manifests are unavailable; do not infer which interpretation is correct. Matrix-specific primary Wazuh alerts/archives were not available in the supplied evidence; earlier smoke-test alerts predate both matrices. The manuscript reports this discrepancy and does not claim causal tuning or verified per-case rule attribution.

## Zenodo version notes — corrected after screenshot verification
- The author screenshot confirms record https://zenodo.org/records/25369085, DOI 10.5281/zenodo.25369085, resource type Dataset, and one visible file named APT_Wazuh_Zenodo_PreDeposit_MIT_CC_BY4.zip with displayed size 47.8 kB.
- The visible in-browser ZIP preview includes README_ZENODO_PREDEPOSIT.md; the filename and README indicate historical pre-deposit wording remains in the published v1.0.0 snapshot.
- The exact v1.0.0 archive is **not present** in the latest JISA working package inspected on 18 December 2026. A prior statement claiming a byte-for-byte copy at data_and_code/Zenodo_Archive_v1.0.0_DOI_10.5281_zenodo.25369085.zip was incorrect for this package and must not be repeated.
- The inner JISA_Zenodo_PreDeposit_Package_EvidenceReconciled_DRAFT.zip is a distinct JISA submission-support archive; it is not the published v1.0.0 payload and must not be uploaded as a Zenodo successor.
- A separate `APT_Wazuh_Zenodo_Companion_v1.0.1_DRAFT.zip` candidate has now been built from the recovered and fingerprint-verified v1.0.0 archive. It is unpublished, has no DOI, and must be reviewed before any Zenodo New version upload.
- The manuscript continues to cite published v1.0.0 until a successor is actually published and its version DOI is confirmed.

## Release gate
Do not make the GitHub repository public or create a public GitHub release until privacy, licensing, source provenance, checksums and all supporting documents have been reviewed. Keep the former private gateway address redacted in repository copies.
