# JISA submission readiness review (18 December 2026)

## Journal-fit assessment
JISA covers original information-security research and practice-driven applications, including network security and security management. The prototype is relevant at a high level, but its evidence is narrow: one monitored Windows endpoint, one monitoring VM, limited controlled scenarios, no independent red-team benchmark, no ground-truth corpus, no precision/recall/F1 calculation and no multi-host test.

**Editorial risk: high unless the empirical contribution is strengthened.** A published Wazuh + MITRE ATT&CK evaluation (Winkler and Sharma, 2025) already reports a direct evaluation. The current paper must not present generic Wazuh/ATT&CK integration as novel. Its defensible position is a carefully documented multi-source laboratory integration and evidence-quality audit, especially Sysmon Event ID 3 filter validation and rule-level review of ATT&CK tag provenance. That narrower contribution may still be judged incremental without more robust independent testing.

## Current manuscript state
The evidence-reconciled working manuscript is 11 pages, editable Word and single-column. Its abstract is 221 words; it has six keywords; the separate five-bullet Highlights file now satisfies the 85-character-per-bullet limit. The title/author block carries forward the single-author details from the existing title-page draft; final authorship and affiliations still require confirmation.

The manuscript now reports the two registry matrices as labelled observations and explicitly avoids a causal tuning claim. It distinguishes the 261-record frozen aggregates from the later 271-record audit and treats ATT&CK tags as metadata rather than proof of technique execution.

## Requirements checked against the current JISA Guide for Authors
- Abstract: no more than 250 words.
- Keywords: 1–7 English keywords.
- Highlights: separate editable file, 3–5 bullets, maximum 85 characters each including spaces.
- Manuscript: editable Word file, single column.
- Figures: separate files, cited and numbered in order, with captions.
- Graphical abstract: encouraged; at least 1328 px wide, horizontal and readable at 13 cm.
- Research data: repository deposit and dataset link required under the journal's Option C policy.
- Peer review: single-anonymized; author details belong in the manuscript title-page information.
- Generative AI use: declare manuscript-preparation use when applicable.
- Competing interests: complete Elsevier declarations tool; provide funding and CRediT statements.

Official guide: https://www.sciencedirect.com/journal/journal-of-information-security-and-applications/publish/guide-for-authors

## Scientific blockers
1. Registry attribution was reviewed using manifest timestamps, file modification times, the current XML diff, manager journal events and targeted shell history. The tuned-labelled manifest starts at 16:24:41 UTC; the baseline-labelled manifest starts at 16:41:34 UTC. The manager started at 16:41:22 UTC, 12 seconds before the baseline-labelled run. The targeted history search did not find a copy command applying `local_rules_tuned.xml` to the live rules path. The exact XML loaded during each run remains unproven. Keep the results descriptive; do not claim a tuning effect.
2. Repeat the 20 cases under known configuration states in randomized/repeated test order; include representative benign workloads if a causal comparison is needed.
3. Rebuild frozen aggregates from a versioned 271-record snapshot only if source correlation output and provenance are available; otherwise keep 261 and 271 as separate datasets.
4. Revise correlation output to preserve source timestamps and exact matched windows; document deduplication and log rotation.
5. Audit every ATT&CK tag against observed event evidence and the technique definition, not just the rule XML.
6. Add an independent test matrix and clearly labelled positive/negative cases; calculate detection metrics only after reliable ground truth exists.
7. Repeat resource measurements with synchronized timestamps and comparable workloads.

## Administrative blockers
- Confirm final authorship and author order.
- Confirm affiliation, email and ORCID.
- Confirm funding, competing-interest declaration, CRediT roles and acknowledgements.
- Select a licence for research software/data; the repository currently has no licence.
- Create a public Zenodo deposit and insert the actual DOI.
- Do not make the GitHub repository public without a separate privacy/secrets review and authorization.

## Recommended submission posture
Treat the manuscript as a substantive working draft, not a ready-to-submit paper. The format checks are now largely aligned with the current guide, but the data-deposit requirement, declarations, final author confirmation, public-release/privacy review and scientific-evidence limitations remain. A DOI must be inserted only after Zenodo actually publishes the record.
