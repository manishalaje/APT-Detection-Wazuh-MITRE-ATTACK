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
2. Literal CSV comparison yields seven baseline-labelled and five tuned-labelled expected/stored-rule mismatches. The tuned P01/P02 expected-rule fields conflict with the older narrative; source manifests and matrix-specific primary alerts/archives are unavailable.
3. Frozen aggregate CSVs represent 261 records; a later read-only audit found 271 valid records and 43,383 event objects but did not regenerate the earlier CSVs.
4. ATT&CK tags, especially T1105, are metadata associations, not proof of successful technique execution.
5. Resource measurements retain synchronization and CPU-accounting limitations.

## Zenodo and data citation state
- Published v1.0.0: https://doi.org/10.5281/zenodo.25369085.
- Published v1.0.1: https://doi.org/10.5281/zenodo.25391972. The exact uploaded ZIP contains outdated draft/unpublished wording in README/CFF/release notes. Do not alter its published files in place.
- Corrected v1.0.2 candidate: prepared locally, SHA-256 baf114ed22a547b6438384418357f3cd2dae2ba1f923905c1b2285349fe4b13c; not yet published and has no DOI.
- Keep the manuscript citation at v1.0.0 until v1.0.2 is published and its version DOI is checked. Then update the manuscript citation to that exact version.
- Keep GitHub private; a documentation-only review PR remains open.

## Remaining before submission
- Publish and verify the corrected v1.0.2 archive, or explicitly decide to cite the preserved v1.0.0 record instead.
- Check full Zenodo metadata, file list and public landing page after v1.0.2 publication.
- Confirm ORCID public affiliation/education and Editorial Manager association.
- Check exact figure/graphical abstract/author-photo upload prompts in the live JISA portal.
- Author approval of every scientific claim, reference, figure, portrait and declaration.

Official JISA Guide for Authors: https://www.sciencedirect.com/journal/journal-of-information-security-and-applications/publish/guide-for-authors
