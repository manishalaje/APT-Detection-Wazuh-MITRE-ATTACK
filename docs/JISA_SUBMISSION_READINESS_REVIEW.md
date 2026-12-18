# JISA submission-readiness review — 18 December 2026

## Journal fit
The work is technically relevant but has a narrow evidence base: one monitored Windows endpoint and one Wazuh VM, limited controlled tests, no independent red-team benchmark, no ground-truth corpus, no precision/recall/F1 calculation, and no multi-host evaluation. Do not claim generic Wazuh/MITRE ATT&CK integration as novel. The defensible contribution is a documented laboratory integration and evidence-quality audit, including bounded Sysmon Event ID 3 filter validation and rule-level ATT&CK tag provenance review. Editorial risk remains high.

## Current manuscript and author state
- Single human author: Manish A. M.
- Manuscript is 12 A4 pages, editable Word, single-column; current abstract 221 words; six keywords; five separate Highlights.
- Separate title page, biography, author portrait, figures and graphical abstract are included.
- Funding, competing-interest, AI-use and CRediT statements are present.
- ORCID account screenshot confirms the displayed public name and identifier; public affiliation and Editorial Manager association remain to be checked.

## Scientific limitations
1. Registry manifests have reversed timestamps; the tuned-labelled run precedes the baseline-labelled run by about 16m52.954s.
2. The source case-level audit and manuscript report seven baseline-labelled and three tuned-labelled expected/stored-rule mismatches. The tuned P01/P02 ExpectedRule fields conflict with the older narrative. Original source manifests and matrix-specific primary alerts/archives are unavailable; per-case rule IDs and the active XML for each run cannot be confirmed.
3. Frozen aggregate CSVs represent 261 records; a later read-only audit found 271 valid records and 43,383 event objects but did not regenerate the earlier CSVs.
4. ATT&CK tags, especially T1105, are metadata associations, not proof of successful technique execution.
5. Resource measurements retain synchronization and CPU-accounting limitations.

## Zenodo and data citation state
- Published v1.0.0: https://doi.org/10.5281/zenodo.25369085.
- Published v1.0.1: https://doi.org/10.5281/zenodo.25391972.
- The owner confirmed that the minor file correction was published through the unlocked files workflow. It retained version 1.0.1 and the same DOI.
- The corrected archive SHA-256 is `88f7f0cd25319dcbc9bd7540efdf1c0fbacc19225d185e2ceb4bb9b6cd27c6b6`; 37/37 internal manifest checks passed.
- The manuscript Data Availability statement cites v1.0.1. The currently served public Files panel was not independently retrieved after the owner's confirmation.
- The GitHub repository remains private and its documentation review PR remains in draft.

## Remaining before submission
- Open the public v1.0.1 record once and confirm the corrected archive filename appears in the Files panel.
- Confirm ORCID public affiliation/education and Editorial Manager association.
- Check exact figure/graphical abstract/author-photo upload prompts in the live JISA portal.
- Author approval of every scientific claim, reference, figure, portrait and declaration.

Official JISA Guide for Authors: https://www.sciencedirect.com/journal/journal-of-information-security-and-applications/publish/guide-for-authors
