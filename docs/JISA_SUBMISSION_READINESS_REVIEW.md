# JISA submission readiness review (18 December 2026)

## Journal-fit assessment
JISA covers original information-security research and practice-driven applications, including network security and security management. The prototype is relevant at a high level, but its evidence is narrow: one monitored Windows endpoint, one monitoring VM, limited controlled scenarios, no independent red-team benchmark, no ground-truth corpus, no precision/recall/F1 calculation and no multi-host test.

**Editorial risk: high unless the empirical contribution is strengthened.** A published Wazuh + MITRE ATT&CK evaluation already reports a direct evaluation. The current paper must not present generic Wazuh/ATT&CK integration as novel. Its defensible position is a carefully documented multi-source laboratory integration and evidence-quality audit, especially Sysmon Event ID 3 filter validation and rule-level review of ATT&CK tag provenance. That narrower contribution may still be judged incremental without more robust independent testing.

## Current manuscript and author state
The evidence-reconciled working manuscript is 11 pages, editable Word and single-column. Its abstract is 221 words; it has six keywords; the separate five-bullet Highlights file satisfies the 85-character-per-bullet limit. The author has confirmed that the manuscript has **one author only**: Manish A. M. The title-page companion file includes the institutional postal address. A draft author biography has been prepared; a passport-type author photograph remains outstanding.

A single-author CRediT statement has been drafted from the work described in the project. The author must verify each proposed role before submission.

The author has clarified that the work was an academic mini-project, not a grant-funded research project. The manuscript states that it received no specific grant from funding agencies in the public, commercial, or not-for-profit sectors and that it was conducted as an academic mini-project.

The author has also confirmed no competing financial interests or personal relationships that could have appeared to influence the work. That statement is included in the manuscript. The author supplied the generated Elsevier Declaration of Interests Word file; it was visually checked, has the no-competing-interests option selected, and is included in the updated working package. The separate file must still be uploaded to Editorial Manager at submission.

The manuscript reports the two registry matrices as labelled observations and explicitly avoids a causal tuning claim. It distinguishes the 261-record frozen aggregates from the later 271-record audit and treats ATT&CK tags as metadata rather than proof of technique execution.

## Requirements checked against current JISA Guide for Authors
- Editable Word manuscript in a single-column layout.
- Abstract no more than 250 words; 1–7 English keywords.
- Separate editable Highlights file: 3–5 bullets, maximum 85 characters each including spaces.
- Separate figure files cited and numbered in order; graphical abstract is encouraged (minimum 1328 px wide).
- Research data deposit and dataset link required under Option C.
- Single-anonymized peer review.
- Title page includes author names, full institutional postal address and corresponding-author email.
- Generative-AI use must be declared when applicable.
- CRediT roles, competing interests and funding must be completed.
- The guide requests a short author biography (maximum 100 words) and a passport-type author photograph.

Official guide: https://www.sciencedirect.com/journal/journal-of-information-security-and-applications/publish/guide-for-authors

## Scientific blockers
1. Registry attribution was reviewed using manifest timestamps, file modification times, the current XML diff, manager journal events and targeted shell history. The tuned-labelled manifest starts at 16:24:41 UTC; the baseline-labelled manifest starts at 16:41:34 UTC. The manager started at 16:41:22 UTC, 12 seconds before the baseline-labelled run. The targeted history search did not find a copy command applying `local_rules_tuned.xml` to the live rules path. The exact XML loaded during each run remains unproven. Keep the results descriptive; do not claim a tuning effect.
2. Repeat the 20 cases under known configuration states in randomized/repeated test order if a causal comparison is needed.
3. Keep the 261-record frozen aggregates and 271-record read-only audit separate unless a fully traceable rebuild is possible.
4. Revise correlation output to preserve source timestamps and exact matched windows; document deduplication and log rotation.
5. Audit ATT&CK tags against observed event evidence and technique definitions, not only rule XML.
6. Add independent, labelled positive/negative cases; calculate detection metrics only after reliable ground truth exists.
7. Repeat resource measurements with synchronized timestamps and comparable workloads.

## Administrative blockers
- Author list is confirmed as single-author; proposed CRediT roles still need author verification.
- Author biography and passport-type photograph remain outstanding.
- Verify corresponding-author email and ORCID.
- Select a licence for research software/data.
- Create a public Zenodo deposit and insert the actual DOI.
- Complete privacy/secrets and institutional-permission review before any public release.

## Recommended submission posture
Treat the manuscript as a substantive working draft, not a ready-to-submit paper. Funding and competing-interest declarations are now in the manuscript, and the separate Elsevier declaration document has been generated and included in the working package. Remaining requirements include the data deposit/DOI, author bio/photo, final CRediT verification, citation review and scientific-evidence limitations.
