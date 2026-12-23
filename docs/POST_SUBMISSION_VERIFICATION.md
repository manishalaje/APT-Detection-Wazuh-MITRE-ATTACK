# JISA post-submission verification and revision handover

**Audit date:** 20 December 2026  
**Repository:** [manishalaje/APT-Detection-Wazuh-MITRE-ATTACK](https://github.com/manishalaje/APT-Detection-Wazuh-MITRE-ATTACK)  
**Latest research release recorded in the repository:** v1.0.2 (19 December 2026)  
**Current JISA status:** the author-supplied Editorial Manager listing shows manuscript `JISAS-D-26-10477` as **With Editor**, with status date 21 December 2026 and initial submission date 19 December 2026. This update records the supplied listing; no direct Editorial Manager account retrieval was performed.

## 1. Purpose and evidence boundary

This note reconciles the public research package with the JISA submission-preparation records. It does not replace the submitted manuscript, the Editorial Manager record, or an author review.

The author supplied the Editorial Manager “Submissions Being Processed for Author” listing. It displays manuscript `JISAS-D-26-10477`, title “A Wazuh-Based Multi-Source Monitoring Prototype with MITRE ATT&CK Correlation: Laboratory Implementation and Evaluation”, initial submission date 19 December 2026, status date 21 December 2026, and current status **With Editor**. This is a record of author-supplied portal evidence; the assistant did not independently log in to Editorial Manager. The confirmation email, submitted manuscript file, journal-built PDF, and complete file inventory have not been independently inspected.

Do not start a second submission merely because a local copy or confirmation is not immediately available. First locate the existing item in the same Editorial Manager account that was used for submission.

## 2. Current package state

| Item | State at this audit | Basis / limitation |
|---|---|---|
| GitHub repository | Public | Direct repository metadata and public README reviewed. |
| GitHub release | v1.0.2 published 19 Dec 2026 | Release and notes checked directly. |
| Zenodo dataset | v1.0.2 recorded as latest; DOI 10.5281/zenodo.25412481 | Repository README and release metadata point to this version. Exact Zenodo file-list API was not independently re-fetched in this audit. |
| Concept DOI | 10.5281/zenodo.25369084 | Repository metadata. |
| JISA submission | **With Editor** (status date 21 Dec 2026; initial submission 19 Dec 2026) | Author-supplied Editorial Manager listing for `JISAS-D-26-10477`; not independently retrieved by the assistant. |
| ORCID | 0009-0006-8567-4486 recorded in CITATION.cff | The identifier is in repository metadata. Public affiliation/education and the Editorial Manager association remain author-side checks. |
| Manuscript file | Not available in the accessible files | The actual submitted DOCX and journal-built PDF could not be checked line by line. |
| Figure files | Figure-generation source exists; rendered Figure 1-7 files are not tracked in the current GitHub figures folder | The earlier author checklist says separate figure files were prepared, but this audit cannot confirm which files were attached in Editorial Manager. |
| Secret scanning | Full-history Gitleaks run reported no leaks for the scanned history | Historical run at commit bae8e974351d2fe69e825d7c8a3184bbfb9b0051; not a guarantee for later commits or all forms of sensitive information. |

## 3. Scientific claims that must remain bounded

### Five-batch registry repeatability experiment

The five-batch experiment comprised PILOT and R01-R04 under each of two rule configurations: 100 executions per configuration, 200 total configuration-specific executions, on one Windows endpoint. Each batch contained ten Control-labelled and ten Pattern-labelled synthetic registry-string cases. The published summaries report successful registry writes, Sysmon captures, cleanup, archive markers, and alert markers for all cases.

At a Wazuh alert-level threshold of at least 6, the synthetic threshold-classification metrics were:

| Metric | Baseline | Tuned |
|---|---:|---:|
| Precision | 0.5000 | 1.0000 |
| Recall | 1.0000 | 1.0000 |
| F1 | 0.6667 | 1.0000 |

Rule 100202 was level 12 in baseline and level 5 in tuned; rule 100210 was unchanged. Rule 100210-only recall was 0.7000 in both configurations.

**Required interpretation:** these are metrics on a constructed test set with synthetic class labels. The labels are not independently adjudicated real-world benign/malicious ground truth. Do not call the values production precision, a field false-positive rate, generalized detection accuracy, or APT detection accuracy.

### Historical registry matrices

The older 15 December manifest-labelled matrices must remain separate from the five-batch follow-up. The tuned-labelled run predates the baseline-labelled run by approximately 16 minutes 52.954 seconds. Exact loaded rule XML for each matrix and the matrix-specific primary Wazuh alerts/archives are unavailable; expected/stored-rule fields also contain unresolved inconsistencies. Do not describe those matrices as a verified chronological before/after experiment or claim a causal tuning effect from them.

### Other evidence boundaries

- Historical correlation CSVs are a frozen 261-record snapshot. A later read-only audit found 271 valid records and 43,383 event objects, but the frozen aggregate CSVs were not regenerated from that later audit.
- T1105 is ATT&CK metadata associated with alerts. Its presence does not prove successful ingress-tool-transfer activity; rule-level review shows much of the tag is inherited from file-creation/compression rules.
- Suricata rule-100102 records are predominantly stream anomalies. They are not 380 confirmed intrusions.
- Sysmon Event ID 3 validation is bounded to the specified controlled tests. PowerShell TCP/443 matched the test rule at level 3; the UDP 5353/5355 exclusions were observed in a bounded test; the VirtualBox loopback exclusion was not independently behavior-tested.
- Resource measurements are short observations from one VM. CPU accounting and timestamp limitations remain; baseline process CPU was withheld due internal inconsistencies. Do not report a performance-overhead or scalability benchmark.
- No multi-host evaluation, independent red-team benchmark, public malware benchmark, enterprise benign-workload ground truth, or field false-positive-rate measurement is available.

## 4. Editorial Manager verification

Use the same account and journal submission site used for the original submission. Elsevier's current support guidance says that the corresponding author can see submissions in the Author Main Menu and inspect the current status. Editorial Manager status wording can be customized by a journal.

Interpret the status carefully:

- **Submitted to Journal:** the submission and author-approval steps have been completed. This is the clearest confirmation that the article entered the journal workflow.
- **With Editor:** an editor has been assigned. It is not an acceptance decision.
- **Under Review:** reviewers have been invited and peer review is underway; it does not imply a positive decision.
- **Incomplete / Needs Approval / Sent Back to Author:** an author action may still be required before normal editorial processing.

Official support pages:
- [Track a submitted article](https://www.elsevier.support/publishing/answer/how-can-i-track-the-status-of-my-submitted-article)
- [Meaning of Editorial Manager statuses](https://www.elsevier.support/publishing/answer/what-does-the-status-of-my-submission-mean-in-editorial-manager)
- [Find a submitted manuscript](https://www.elsevier.support/publishing/answer/how-can-i-find-the-manuscript-i-submitted-for-an-elsevier-journal)

The supplied listing records the manuscript number, title, initial submission date, current status and status date. Preserve the original portal screenshot and system confirmation email privately. Still download the journal-built PDF and file inventory for the submitted version; these items are needed for a precise post-submission audit.

If an urgent correction is needed while the submission is being processed, follow the journal's available Editorial Manager action or contact the editorial office; do not create a duplicate submission. Elsevier's guidance states that changes after submission are normally made when the manuscript is sent back or a revision is requested, with urgent matters directed to the journal.

## 5. Reference positioning for any revision

The existing literature review correctly narrows the contribution. Do not claim that this work is the first to combine Wazuh and MITRE ATT&CK, or that it introduces a new general APT detection algorithm.

Two direct JISA comparators should be discussed explicitly:

1. Qi Liu, Kaibin Bao, and Veit Hagenmeyer, “Commander: A robust cross-machine multi-phase Advanced Persistent Threat detector via provenance analytics,” *Journal of Information Security and Applications*, 91 (2025), 104057. DOI: [10.1016/j.jisa.2025.104057](https://doi.org/10.1016/j.jisa.2025.104057). This paper uses provenance analytics for cross-machine, multi-phase APT detection; the present Wazuh rule-and-alert workflow does not implement causal provenance graphs.
2. “An APT detection method based on provenance graph learning,” *Journal of Information Security and Applications*, 101 (2026), 104516. DOI: [10.1016/j.jisa.2026.104516](https://doi.org/10.1016/j.jisa.2026.104516). This is a provenance-graph learning approach evaluated on multiple APT datasets; it is materially different from the present single-endpoint, deterministic-rule laboratory evaluation.

Also verify the bibliographic metadata for the following established comparisons before any revision:
- Akbar et al., “Advanced Persistent Threat Detection using Data Provenance and Metric Learning,” *IEEE Transactions on Dependable and Secure Computing*, 20(5), 3957-3969 (2023), DOI 10.1109/TDSC.2022.3221789.
- Winkler and Sharma, “Proactive threat detection in enterprise systems using Wazuh: A MITRE ATT&CK Evaluation,” *Computers & Security*, 159 (2025), 104702, DOI 10.1016/j.cose.2025.104702.
- Karim et al., Linux-APT-Dataset-2024, *Data in Brief* (2024), article 110290, DOI 10.1016/j.dib.2024.110290.

The contribution should be framed as a bounded, reproducible laboratory integration and an evidence-quality audit: multi-source telemetry handling, configuration-aware validation, transparent rule-level evidence, and careful treatment of ATT&CK-tag provenance. Novelty should not be overstated.

## 6. Revision priorities

1. Obtain the exact submitted manuscript and Editorial Manager-built PDF. This is the only reliable basis for a line-level manuscript review.
2. Compare the submitted manuscript's abstract, conclusions, figures, tables, references, and Data Availability statement against the public v1.0.2 record.
3. Confirm the Data Availability statement uses the version DOI [10.5281/zenodo.25412481](https://doi.org/10.5281/zenodo.25412481), or uses the concept DOI only when intentionally citing all versions.
4. Confirm the manuscript consistently distinguishes the five-batch synthetic repeatability experiment from the older chronology-ambiguous 15 December matrices.
5. Confirm the paper labels T1105 counts as tag occurrences, Suricata counts as alert records, and resource observations as descriptive rather than performance benchmarks.
6. Verify that all figures referenced in the manuscript are present in the journal's file inventory, numbered consistently, readable, and the same versions that were approved.
7. Preserve the AI-use disclosure and author-confirmed CRediT statement already recorded in the repository; review the exact final wording against the journal's live form.
8. Keep raw Wazuh alerts/archives, event logs, packet captures, VM images, credentials, hostnames, agent IDs, private IPs and personal paths out of public deposits unless independently reviewed and sanitized.

## 7. Audit conclusion

The public research package is substantially organized: it has a versioned GitHub release, a versioned Zenodo dataset record, data dictionaries, experiment notes, custom rules, reproducible figure-generation source, license boundaries, and documented limitations. The central remaining uncertainty is not whether a research package exists; it is whether the exact current manuscript and its journal-generated files match that package and what Editorial Manager currently reports.

The supplied listing supports reporting the manuscript number and **With Editor** status as author-provided portal evidence. It does not establish acceptance, peer-review completion, or reviewer invitations. The confirmation email, submitted files and journal-built PDF remain to be checked.
