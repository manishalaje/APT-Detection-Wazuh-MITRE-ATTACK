# JISA submission-readiness review — audited revision (18 December 2026)

## Journal fit
The work is technically relevant but has a narrow evidence base: one monitored Windows endpoint and one Wazuh VM, limited controlled tests, no independent red-team benchmark, no ground-truth corpus, no precision/recall/F1 calculation, and no multi-host evaluation. Do not claim generic Wazuh/MITRE ATT&CK integration as novel. The defensible contribution is a documented laboratory integration and evidence-quality audit, including bounded Sysmon Event ID 3 filter validation and rule-level ATT&CK tag provenance review. Editorial risk remains high.

## Current manuscript and author state
- Single human author: Manish A. M.
- 12 A4 pages, editable single-column Word; abstract 195 words; six keywords; five separate Highlights, each under 85 characters.
- Separate title page, 35-word biography, author-supplied portrait, separate editable figures and graphical abstract are present.
- The manuscript includes funding, competing-interest, AI-use and author-confirmed CRediT statements. The separate Elsevier Declaration of Interests document is included.
- ORCID checksum passes; public record display name and affiliation have not been independently verified by the audit tools.

## Scientific limitations that must remain explicit
1. Registry matrices have reversed timestamps: the tuned-labelled manifest precedes the baseline-labelled manifest by approximately 16 min 52.954 s.
2. The case-level CSV contains expected-rule vs stored observed-rule conflicts for seven baseline-labelled and three tuned-labelled pattern cases. The matrix-specific raw Wazuh alert/archive records are absent from the available evidence. The paper therefore describes stored severity outcomes only; exact rule attribution and configuration chronology are unresolved.
3. Frozen aggregate CSVs cover 261 correlation records; later read-only audit found 271 valid records / 43,383 constituent events but did not regenerate the earlier CSVs.
4. ATT&CK tags, especially T1105, are metadata associations rather than proof of successful technique execution.
5. No independent ground-truth corpus or conventional detection metrics are available.
6. Resource observations have synchronization and CPU-accounting limitations; do not make causal performance-overhead claims.

## Data and repository state
- Published Zenodo v1.0.0: https://doi.org/10.5281/zenodo.25369085.
- The current published ZIP still has stale pre-deposit wording and incomplete registry discrepancy documentation. A corrected v1.0.1 successor ZIP has been prepared, but is unpublished and has no DOI.
- GitHub repository remains private. Root README and CFF link to the current v1.0.0 DOI; supporting documents are being aligned with the present status.

## Remaining before submission
- Recover/reconcile the primary per-case registry alerts if available; otherwise retain the disclosed limitation.
- Confirm live Zenodo metadata/files/licenses from the account.
- Confirm ORCID public profile and Editorial Manager association.
- Check exact figure/graphical abstract/author-photo upload prompts in the live JISA portal; the online Guide for Authors could not be loaded by the audit browser.
- Author approval of all claims, references, figures, photo and declarations.

Official JISA Guide for Authors: https://www.sciencedirect.com/journal/journal-of-information-security-and-applications/publish/guide-for-authors
