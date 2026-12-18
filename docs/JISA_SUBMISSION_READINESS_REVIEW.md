# JISA submission-readiness review — audited revision (18 December 2026)

## Journal fit
The work is technically relevant but has a narrow evidence base: one monitored Windows endpoint and one Wazuh VM, limited controlled tests, no independent red-team benchmark, no ground-truth corpus, no precision/recall/F1 calculation, and no multi-host evaluation. Do not claim generic Wazuh/MITRE ATT&CK integration as novel. The defensible contribution is a documented laboratory integration and evidence-quality audit, including bounded Sysmon Event ID 3 filter validation and rule-level ATT&CK tag provenance review. Editorial risk remains high.

## Current manuscript and author state
- Single human author: Manish A. M.
- 12 A4 pages, editable single-column Word; latest audited abstract 221 words; six keywords; five separate Highlights, each under 85 characters.
- Separate title page, 35-word biography, author-supplied portrait, separate editable figures and graphical abstract are present.
- The manuscript includes funding, competing-interest, AI-use and author-confirmed CRediT statements. The separate Elsevier Declaration of Interests document is included.
- ORCID identifier checksum passes. An author screenshot confirms the signed-in account label and Names section as "Manish A M" for 0009-0006-8567-4486, with the name marked public; the email is hidden/private. The screenshot does not verify the public affiliation/education section or Editorial Manager association.

## Scientific limitations that must remain explicit
1. Registry matrices have reversed timestamps: the tuned-labelled manifest precedes the baseline-labelled manifest by approximately 16 min 52.954 s.
2. A literal comparison of the case-level CSV's own expected-rule and stored prior-review rule fields yields seven baseline-labelled and five tuned-labelled mismatches. The tuned P01/P02 expected-rule fields also conflict with the older narrative note; the original manifests are unavailable, so the conflict remains unresolved. The matrix-specific raw Wazuh alert/archive records are absent from the available evidence. The paper therefore describes stored severity outcomes only; exact rule attribution and configuration chronology are unresolved.
3. Frozen aggregate CSVs cover 261 correlation records; later read-only audit found 271 valid records / 43,383 constituent events but did not regenerate the earlier CSVs.
4. ATT&CK tags, especially T1105, are metadata associations rather than proof of successful technique execution.
5. No independent ground-truth corpus or conventional detection metrics are available.
6. Resource observations have synchronization and CPU-accounting limitations; do not make causal performance-overhead claims.

## Data and repository state
- Author screenshot confirms published Zenodo v1.0.0 record at https://doi.org/10.5281/zenodo.25369085, with one displayed ZIP file named APT_Wazuh_Zenodo_PreDeposit_MIT_CC_BY4.zip (47.8 kB shown) and resource type Dataset.
- The archive preview visibly contains README_ZENODO_PREDEPOSIT.md; this historical version should remain intact. A corrected successor must be a separate version, not an in-place alteration.
- The exact v1.0.0 ZIP was recovered and matched the Zenodo screenshot's displayed MD5. A separate v1.0.1 draft successor ZIP has now been built from that verified source; it is unpublished and has no DOI. The JISA-specific inner draft ZIP remains a different archive and must not be uploaded as the Zenodo successor.
- GitHub repository remains private. The branch jisa-zenodo-release-audit-2026-12-18 contains the documentation corrections for review; do not make the repository public as part of this step.

## Remaining before submission
- Recover the exact published v1.0.0 Zenodo ZIP, compare its SHA-256, then build and inspect a separate successor archive. Do not upload the JISA submission-support ZIP as a dataset version.
- Confirm the full Zenodo metadata, creators, affiliations, access and license details in the record page/owner account; the supplied screenshot only verifies the record DOI, resource type, filename and displayed size.
- Confirm the ORCID public Education/Affiliation section and Editorial Manager association.
- Check exact figure/graphical abstract/author-photo upload prompts in the live JISA portal.
- Author approval of all claims, references, figures, photo and declarations.

Official JISA Guide for Authors: https://www.sciencedirect.com/journal/journal-of-information-security-and-applications/publish/guide-for-authors
