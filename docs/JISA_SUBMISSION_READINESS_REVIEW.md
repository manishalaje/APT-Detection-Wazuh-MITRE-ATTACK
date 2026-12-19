# JISA submission-readiness review — 19 December 2026

## Journal fit
The work is technically relevant but has a narrow evidence base: one monitored Windows endpoint and one Wazuh VM, limited controlled tests, no independent red-team benchmark, no real-world ground-truth corpus, and no multi-host evaluation. A five-batch synthetic registry repeatability experiment now reports precision/recall/F1 only for constructed Control/Pattern labels; these metrics are not real-world detection accuracy or a field false-positive rate. Do not claim generic Wazuh/MITRE ATT&CK integration as novel. The defensible contribution is a documented laboratory integration and evidence-quality audit, including bounded Sysmon Event ID 3 filter validation and rule-level ATT&CK tag provenance review. Editorial risk remains high.

## Current manuscript and author state
- Single human author: Manish A. M.
- Manuscript is 12 A4 pages, editable Word, single-column; current abstract 221 words; six keywords; five separate Highlights.
- Separate title page, biography, author portrait, figures and graphical abstract are included.
- Funding, competing-interest, AI-use and CRediT statements are present.
- ORCID account screenshot confirms the displayed public name and identifier; public affiliation and Editorial Manager association remain to be checked.

## Scientific limitations
1. The follow-up registry experiment comprises 100 baseline and 100 tuned observations across five batches on one endpoint. Its confusion-matrix metrics use synthetic labels and a level >=6 threshold. Do not present them as a field false-positive rate, production precision, or real-world APT detection accuracy.
2. The older 15 December registry manifests have reversed timestamps; the tuned-labelled run precedes the baseline-labelled run by about 16m52.954s.
3. The older source case-level audit and manuscript report expected/stored-rule inconsistencies. The original source manifests and matrix-specific primary alerts/archives are unavailable; those older per-case rule IDs and exact active XML remain unverified.
4. Frozen correlation aggregates represent 261 records; a later read-only audit found 271 valid records and 43,383 event objects but did not regenerate the earlier CSVs.
5. ATT&CK tags, especially T1105, are metadata associations, not proof of successful technique execution.
6. Resource measurements retain synchronization and CPU-accounting limitations.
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
- Confirm ORCID public affiliation/education and Editorial Manager association.
- Check exact figure/graphical abstract/author-photo upload prompts in the live JISA portal.
- Author approval of every scientific claim, reference, figure, portrait and declaration.
- Keep the historical 15 December matrix caveat distinct from the later repeated registry experiment.
- Do not cite the new repeatability files as part of Zenodo v1.0.1; the new local evidence archive is separate and has not been published as a new Zenodo version.
- Open the public v1.0.1 record once and confirm the corrected archive filename appears in the Files panel.
- Confirm ORCID public affiliation/education and Editorial Manager association.
- Check exact figure/graphical abstract/author-photo upload prompts in the live JISA portal.
- Author approval of every scientific claim, reference, figure, portrait and declaration.

Official JISA Guide for Authors: https://www.sciencedirect.com/journal/journal-of-information-security-and-applications/publish/guide-for-authors
