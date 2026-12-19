# JISA submission-readiness review — 19 December 2026

## Journal fit

The work is technically relevant but has a narrow evidence base: one monitored Windows endpoint and one Wazuh VM, selected controlled tests, no independent red-team benchmark, no real-world ground-truth corpus, and no multi-host evaluation. The five-batch registry experiment reports precision/recall/F1 only for constructed Control/Pattern labels and a high-level threshold of Wazuh level >=6. These are synthetic threshold-classification metrics, not real-world APT detection accuracy or a field false-positive rate. Do not claim generic Wazuh/MITRE ATT&CK integration as novel. The defensible contribution is a documented laboratory integration and evidence-quality audit, including bounded Sysmon Event ID 3 validation and ATT&CK-tag provenance review. Editorial risk remains high.

## Current manuscript and author state

- Single human author: Manish A. M.
- The current working submission manuscript is editable Word, single-column and 13 pages after the registry repeatability update.
- Separate title page, biography, author portrait, figures, highlights and graphical abstract are maintained in the Editorial Manager upload package.
- Funding, competing-interest, AI-use and author-confirmed CRediT statements are included.
- ORCID iD: 0009-0006-8567-4486. Public name and identifier were checked; public affiliation/education and Editorial Manager association still require the author's own confirmation.

## Five-batch synthetic registry repeatability experiment

- Five batches (PILOT, R01, R02, R03, R04) were completed for each configuration: 100 baseline and 100 tuned executions, 200 total configuration-specific observations on one Windows endpoint.
- Each batch contained ten control-labelled and ten pattern-labelled synthetic cases. Windows reported 20/20 successful registry writes, Sysmon captures and cleanup operations per batch. Wazuh extraction found 20/20 markers in archives and 20/20 markers with alerts per batch, with zero malformed marker-related archive/alert lines.
- Baseline local-rules SHA-256: `aa31f8d085cf0bda982f255b4b3355fd09d2f1d481cc9f71387569d8db6e047e`. Tuned SHA-256: `dffadbe9122e9faaf929dd83774e66bf97170dcd01735df918f2cb0b40f432af`.
- Rule 100202 was level 12 in baseline and level 5 in tuned; rule 100210 was unchanged.
- At the >=6 high-level threshold, baseline metrics were precision 0.5000, recall 1.0000 and F1 0.6667; tuned metrics were precision 1.0000, recall 1.0000 and F1 1.0000.
- Rule 100210-only metrics were identical under both configurations: precision 1.0000, recall 0.7000 and F1 0.8235.
- These calculations use synthetic test labels. The control and pattern classes are not independently adjudicated benign/malicious ground truth, and the metrics do not establish production false-positive rates or general APT detection accuracy.
- Derived batch and aggregate summaries are in `dataset/registry_repeatability_batch_metrics.csv` and `dataset/registry_repeatability_aggregate_metrics.csv`. The separate local evidence archive and source file checksums are documented in `dataset/REGISTRY_REPEATABILITY_EXPERIMENT.md`.

## Other scientific limitations

1. The older 15 December manifest-labelled registry matrices remain a separate historical dataset. Their tuned-labelled timestamps precede baseline-labelled timestamps by about 16m52.954s.
2. The older matrices contain expected/stored-rule inconsistencies; original source manifests and matrix-specific primary Wazuh alerts/archives are unavailable. Their per-case rule IDs and exact loaded XML remain unverified. Do not conflate these historical matrices with the new five-batch follow-up.
3. Frozen correlation aggregates represent 261 records. A later read-only audit found 271 valid records and 43,383 event objects but did not regenerate the earlier CSV aggregates.
4. ATT&CK tags, especially T1105, are metadata associations and do not prove successful technique execution.
5. Suricata stream anomalies are not confirmed intrusions.
6. Resource measurements retain synchronization and CPU-accounting limitations. No controlled resource-overhead or multi-host scalability conclusion is supported.

## Zenodo and data citation state

- Published v1.0.0: https://doi.org/10.5281/zenodo.25369085.
- Published v1.0.1: https://doi.org/10.5281/zenodo.25391972.
- The owner completed the v1.0.1 in-place published-file correction without changing the version or DOI. The owner later confirmed that the corrected filename appeared in the public Files panel; this was not independently re-fetched by the repository connector.
- Corrected archive SHA-256: `88f7f0cd25319dcbc9bd7540efdf1c0fbacc19225d185e2ceb4bb9b6cd27c6b6`; ZIP integrity and 37/37 internal checksums passed during preparation.
- The manuscript Data Availability statement cites v1.0.1. The 19 December registry repeatability archive is separate and has not been added to Zenodo v1.0.1 or assigned a DOI.

## GitHub privacy, licensing and public-release gate

- Repository: private. PR #1: open and draft; not merged.
- Copyright and dual-license scope files are present on the PR branch: MIT for project-authored code/configuration and CC BY 4.0 for project-authored research materials, with third-party exclusions.
- Third-party notices are present for MITRE ATT&CK, Microsoft Sysinternals/Sysmon, Wazuh and Suricata.
- The targeted pattern scan of all 57 current tracked files found no matches for the specified private-key, token, credential-assignment, email, user-path, SID or RFC1918-address patterns.
- On 19 December 2026, Gitleaks 8.30.1 scanned 229 commits (approximately 380,846 bytes) at earlier PR head `9fa7755939c6c7df976aeb52f1fde6f0a69aa099` and reported “no leaks found.” Eight audit-document commits were added afterward, so rerun Gitleaks against the current PR head before merge or public visibility.
- The owner confirmed that the project-original scripts, XML/configuration, rules, research documents, figures and experiment data were created by them with AI assistance. This is an owner attestation; it does not independently establish provenance for any copied snippet or third-party item.
- The repository-wide GitHub inventory returned two branches (`main` and the audit PR branch), no tags, no releases, zero Actions workflow runs, and zero Actions artifacts. The `.github` directory was not present on the audited branch.
- PR #1 has zero conversation comments, zero review submissions and zero review threads; no separate repository issues were listed. No attachment links were identified in the PR record or discussion.
- The experiment log was privacy-minimized: the processor model, exact core counts and precise memory reading were removed; Windows build/architecture, approximate 16 GiB memory and relevant Sysmon/Wazuh versions remain.
- The completed Gitleaks scan reported no leaks across 229 commits at earlier PR branch head `9fa7755939c6c7df976aeb52f1fde6f0a69aa099`; a repeat scan is required because the branch advanced with audit-document updates. See `docs/PUBLIC_RELEASE_SECURITY_AUDIT.md` and `docs/THIRD_PARTY_NOTICES.md`.

## Remaining before journal submission

- Confirm ORCID public affiliation/education and Editorial Manager association.
- Check the live JISA portal's prompts for figures, graphical abstract and author-photo files.
- Review the Editorial Manager merged proof PDF and metadata before clicking Submit.
- Author approval of every scientific claim, reference, figure, portrait and declaration.
- Keep the older 15 December registry caveat distinct from the newer repeated experiment.
- Do not cite the new repeatability files as part of Zenodo v1.0.1.

Official JISA Guide for Authors: https://www.sciencedirect.com/journal/journal-of-information-security-and-applications/publish/guide-for-authors
