# JISA submission readiness review (updated 18 December 2026)

## Journal-fit assessment
The prototype is relevant to information-security research, but its evidence is narrow: one monitored Windows endpoint, one monitoring VM, limited controlled scenarios, no independent red-team benchmark, no ground-truth corpus, no precision/recall/F1 calculation and no multi-host test. The paper must not present generic Wazuh/ATT&CK integration as novel. Its defensible contribution is a documented multi-source laboratory integration and evidence-quality audit, particularly Sysmon Event ID 3 filter validation and ATT&CK tag provenance review. Editorial risk remains high without stronger independent testing.

## Current manuscript and author state
The current working manuscript is 11 pages, editable Word and single-column. It has a 221-word abstract, six keywords and a separate five-bullet Highlights file within the character limit. The author has confirmed one author only: Manish A. M.

The author confirms this was an academic mini-project, not grant-funded research. The manuscript states that it received no specific grant. The author also confirms no competing financial interests or relationships that could influence the work. The generated Elsevier Declaration of Interests Word file was visually checked and is included unchanged in the working package.

The manuscript includes a generative-AI disclosure. It records ChatGPT assistance with code development/troubleshooting, selected evidence organization, and manuscript organization, initial drafting and language revision. The author performed the laboratory experiments and supplied the underlying records; ChatGPT did not perform the experiments or independently generate experimental measurements.

The CRediT statement lists Conceptualization, Methodology, Software, Investigation, Validation, Data curation, Visualization, and Writing – review and editing. **The author has confirmed personally performing all listed roles.** Writing – original draft is not listed because the initial full manuscript draft was prepared with substantial ChatGPT assistance.

A 35-word author biography has been checked; a passport-type author photograph as a separate figure remains outstanding.

## Scientific limitations
1. Registry attribution remains unresolved: the tuned-labelled run predates the baseline-labelled run, and the exact historical XML loaded for each run is not established. Do not claim a causal tuning effect.
2. Keep the 261-record frozen aggregates separate from the later 271-record audit unless a fully traceable rebuild is available.
3. ATT&CK tags, including T1105, are metadata associations and do not establish confirmed technique execution.
4. No independent ground-truth corpus or conventional detection metrics are available.
5. Resource measurements have synchronization and CPU-accounting limitations.

## Remaining submission requirements
- Verify corresponding-author email and ORCID.
- Supply a passport-type author photograph as a separate figure.
- Upload the separate Elsevier Declaration of Interests Word file.
- Verify all references, figures and scientific claims.
- Complete privacy, rights and licence review before public release.
- Deposit the reviewed research data and insert the actual persistent DOI/URL. No Zenodo record or DOI currently exists.

Official JISA Guide for Authors: https://www.sciencedirect.com/journal/journal-of-information-security-and-applications/publish/guide-for-authors
