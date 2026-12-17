# JISA submission readiness review (18 December 2026)

## Journal-fit assessment
JISA covers information-security research and practical applications, including network security and security management. The current prototype is relevant at a high level, but its evidence is too narrow for a confident submission: one monitored Windows endpoint, one monitoring VM, limited controlled scenarios, no independent red-team benchmark, no ground-truth corpus, no precision/recall/F1 calculation, no multi-host test and unresolved registry-run ordering.

**Editorial risk: high unless the empirical contribution is strengthened.** A published Wazuh + MITRE ATT&CK evaluation (Winkler and Sharma, 2025) already reports quantitative evaluation metrics. The current paper must not present generic Wazuh/ATT&CK integration as novel. Its defensible position is a carefully documented multi-source lab integration and evidence-quality audit, especially Sysmon Event ID 3 filter validation and rule-level review of ATT&CK tag provenance. That narrower contribution may still be judged incremental without more robust independent testing.

## Requirements checked against the JISA Guide for Authors
- Abstract: no more than 250 words.
- Keywords: 1–7 English keywords.
- Highlights: separate editable file, 3–5 bullets, maximum 85 characters each including spaces.
- Manuscript: editable Word file, single column.
- Figures: separate files, cited and numbered in order, with captions.
- Graphical abstract: encouraged; at least 1328 px wide, horizontal and readable at 13 cm.
- Research data: repository deposit and dataset link required under the journal's Option C policy.
- Peer review: single-anonymized.
- Generative AI use: declare manuscript-preparation use.
- Competing interests: complete Elsevier declarations tool; provide funding and CRediT statements.

## Scientific blockers
1. Reconcile baseline/tuned registry chronology from endpoint configuration hashes and operator notes; until then, keep the comparison descriptive.
2. Re-run the 20 cases under known configuration states in randomized/repeated test order; include representative benign workloads.
3. Rebuild frozen aggregates from a versioned 271-record snapshot only if raw correlation output and provenance are available; otherwise keep 261 and 271 as separate datasets.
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
Treat the manuscript as a substantive working draft, not a ready-to-submit paper. Finish the chronology and mapping audits, conduct the controlled repeats, freeze the code/data release and revise the manuscript around validated evidence.