# JISA submission-readiness and post-submission review — 20 December 2026

## Current status

The public GitHub v1.0.2 release, published on 19 December 2026, states that the associated manuscript has been submitted to the *Journal of Information Security and Applications (JISA)*. The author-reported submission ID is `JISAS-D-26-10477`. This project record has therefore moved beyond the earlier pre-submission checklist.

**Portal status evidence (author-supplied):** the Editorial Manager “Submissions Being Processed for Author” listing supplied by the author shows manuscript `JISAS-D-26-10477`, the exact title below, initial submission date **19 December 2026**, status date **21 December 2026**, and current status **With Editor**. This verifies the displayed listing details from the supplied evidence; the assistant did not log in to Editorial Manager or independently retrieve the account record, confirmation email, submitted Word file, or journal-built PDF. “With Editor” is not acceptance and does not establish that external peer review has begun.

See [POST_SUBMISSION_VERIFICATION.md](POST_SUBMISSION_VERIFICATION.md) for the complete audit and next-step handover.

## Journal fit and defensible contribution

The work is relevant as a bounded laboratory integration and evidence-quality audit. It must not be presented as the first Wazuh/MITRE ATT&CK integration, a novel general APT detection algorithm, or a production-validated detector.

The evidence base remains narrow: one Windows endpoint and one Wazuh VM; selected controlled tests; no independent red-team benchmark; no public malware/ground-truth corpus; no multi-host evaluation; and no field false-positive-rate measurement. JISA's recent literature includes cross-machine provenance analytics and provenance-graph learning, so the contribution boundary must be explicit.

## Five-batch registry repeatability experiment

- Five batches (PILOT, R01-R04) were completed for each configuration: 100 baseline and 100 tuned executions, 200 total configuration-specific observations on one Windows endpoint.
- Each batch contained ten Control-labelled and ten Pattern-labelled synthetic cases. Windows reported successful registry writes, Sysmon captures and cleanup for all cases. Wazuh extraction found all 20 markers in archives and all 20 markers with alerts per batch, with zero malformed marker-related lines.
- Baseline local-rules SHA-256: `aa31f8d085cf0bda982f255b4b3355fd09d2f1d481cc9f71387569d8db6e047e`. Tuned SHA-256: `dffadbe9122e9faaf929dd83774e66bf97170dcd01735df918f2cb0b40f432af`.
- Rule 100202 was level 12 in baseline and level 5 in tuned; rule 100210 was unchanged.
- At Wazuh level >=6, synthetic threshold-classification precision/recall/F1 were 0.5000/1.0000/0.6667 for baseline and 1.0000/1.0000/1.0000 for tuned.
- Rule 100210-only precision/recall/F1 were 1.0000/0.7000/0.8235 in both configurations.

These results apply only to constructed registry-string cases and synthetic labels. They are not real-world APT detection accuracy, production precision/recall, or a field false-positive rate.

## Other scientific limitations

1. The older 15 December manifest-labelled registry matrices remain a separate historical dataset. The tuned-labelled run precedes the baseline-labelled run by approximately 16m52.954s.
2. The old matrices contain expected/stored-rule inconsistencies; source manifests and matrix-specific primary Wazuh alerts/archives are unavailable. Exact loaded XML and per-case attribution remain unverified. Do not claim a causal before/after tuning effect from those matrices.
3. Frozen correlation CSVs represent 261 records. A later read-only audit found 271 valid records and 43,383 event objects but did not regenerate the frozen CSV aggregates.
4. T1105 tags are metadata associations, not proof of successful ingress-tool-transfer activity.
5. Suricata stream anomalies are not confirmed intrusions.
6. Resource observations retain CPU-accounting and synchronization limitations. No controlled overhead or scalability conclusion is supported.

## Dataset and release metadata

- Latest repository release: GitHub v1.0.2, published 19 December 2026.
- Latest Zenodo version recorded in the repository: [10.5281/zenodo.25412481](https://doi.org/10.5281/zenodo.25412481).
- Concept DOI: [10.5281/zenodo.25369084](https://doi.org/10.5281/zenodo.25369084).
- The v1.0.2 record is documented as containing the corrected research companion archive and the five-batch registry repeatability supplement.
- ORCID: 0009-0006-8567-4486 is recorded in `CITATION.cff`. Public affiliation/education and Editorial Manager association remain author-side checks.

## Public repository security and licensing

The latest verified full-history Gitleaks 8.30.1 workflow on public `main` completed successfully on 19 December 2026, scanning 258 commits (approximately 483.41 KB) and reporting no leaks: https://github.com/manishalaje/APT-Detection-Wazuh-MITRE-ATTACK/actions/runs/50518570984. This applies to the history scanned by that run; it is not a guarantee that all sensitive information is absent or that future commits are clean.

The repository documents MIT for project-authored code/configuration and CC BY 4.0 for project-authored research data/documentation, with explicit third-party exclusions. The author's originality statement is an owner attestation, not independent provenance verification.

## Portal status recorded from author-supplied evidence

- Manuscript number: `JISAS-D-26-10477`.
- Title: *A Wazuh-Based Multi-Source Monitoring Prototype with MITRE ATT&CK Correlation: Laboratory Implementation and Evaluation*.
- Initial date submitted: 19 December 2026.
- Status date: 21 December 2026.
- Current status displayed: **With Editor**.
- Evidence boundary: author-supplied Editorial Manager submission-listing text; no direct account access or independent portal retrieval was performed for this update.

## Remaining post-submission actions

- Locate the existing article in the same Editorial Manager account used for submission and record its manuscript number, current status, and status date.
- Download and preserve the exact submitted manuscript, journal-generated PDF, and file inventory.
- Verify that the current manuscript cites Zenodo v1.0.2 and uses the same metrics and limitations recorded in the repository.
- Confirm ORCID affiliation/education and Editorial Manager association from the author's account.
- If the editor sends a technical return or revision decision, prepare changes against the exact portal files and journal instructions. Do not create a duplicate submission.

Official JISA Guide for Authors: https://www.sciencedirect.com/journal/journal-of-information-security-and-applications/publish/guide-for-authors
