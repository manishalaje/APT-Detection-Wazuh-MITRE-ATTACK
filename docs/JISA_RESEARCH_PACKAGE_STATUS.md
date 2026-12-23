# JISA research package status — 19 December 2026

The GitHub repository is **public** as of 19 December 2026. It is a public research companion, not a claim of complete independent reproducibility or external validation. The versioned Zenodo deposit remains a separately archived research-data release.

## Author and manuscript status
- Single author: Manish A. M.
- JISA manuscript: Editorial Manager listing supplied by the author shows ID `JISAS-D-26-10477`, initial submission date 19 December 2026, status date 21 December 2026, and current status **With Editor**. Evidence is author-supplied; the assistant did not independently log in to or retrieve the live Editorial Manager account. This is not an acceptance decision and does not establish that external peer review has begun.
- Affiliation in manuscript: Department of Computer Science and Engineering, Acharya Institute of Technology, Bengaluru, India.
- ORCID: 0009-0006-8567-4486. The author's account screenshot shows public name Manish A M; public education/affiliation and Editorial Manager association remain unchecked.
- Manuscript includes funding, competing-interest, AI-use and author-confirmed CRediT statements.
- The latest dataset release is Zenodo v1.0.2: https://doi.org/10.5281/zenodo.25412481. Ensure the final manuscript Data Availability statement cites this version-specific DOI (or the concept DOI when a latest-version link is preferred).

## Current Zenodo version history
- v1.0.0: https://doi.org/10.5281/zenodo.25369085.
- v1.0.1: https://doi.org/10.5281/zenodo.25391972 (record: https://zenodo.org/records/25391972).
- The v1.0.1 archive was corrected through Zenodo's unlocked published-file workflow. The owner confirmed publishing the file correction; the version label and DOI were retained.
- Corrected archive SHA-256: `88f7f0cd25319dcbc9bd7540efdf1c0fbacc19225d185e2ceb4bb9b6cd27c6b6`. ZIP integrity and 37/37 internal checksums passed during preparation.
- The owner later confirmed that the corrected filename appeared in the public Zenodo Files panel. This confirmation is recorded separately from an independent API retrieval of the public file list, which has not been performed.

## Published Zenodo v1.0.2 release (19 December 2026)
- Record: https://zenodo.org/records/25412481.
- Version DOI: https://doi.org/10.5281/zenodo.25412481.
- Concept DOI: https://doi.org/10.5281/zenodo.25369084.
- The owner supplied the published record page showing version 1.0.2, publication date 19 December 2026, the ORCID-linked creator, the updated description, and both files uploaded successfully.
- The release retains `APT_Wazuh_Zenodo_Companion_v1.0.1_CORRECTED.zip` (MD5 `dc7e0cf96ab6194f6d7b923710628ac3`) and adds `APT_Wazuh_Registry_Repeatability_Summary_Supplement_v1.0.2_TO_ADD.zip` (MD5 `de6c66845b745fdc4838648d6640a946`).
- The supplement contains the five-batch PILOT/R01-R04 batch and aggregate summary metrics, protocol, and limitations. The older exploratory 15 December registry matrices remain excluded because their provenance could not be fully verified; they are not used in the current manuscript, figures, metrics, or v1.0.2 supplement.
- The ORCID shown on the record is `0009-0006-8567-4486`. Public affiliation/education and Editorial Manager association remain separate checks.

## Five-batch registry repeatability follow-up (18 December 2026)
- Completed five batches (PILOT, R01-R04) for each of baseline and tuned configurations: 100 executions/configuration, 200 total configuration-specific observations on one Windows endpoint.
- Each batch contained ten control-labelled and ten pattern-labelled synthetic cases. Windows reported 20/20 successful registry writes, Sysmon captures and cleanup operations per batch. Wazuh extraction found 20/20 markers in archives and 20/20 markers with alerts per batch; malformed marker-related records were 0.
- Baseline rule hash: `aa31f8d085cf0bda982f255b4b3355fd09d2f1d481cc9f71387569d8db6e047e`; tuned rule hash: `dffadbe9122e9faaf929dd83774e66bf97170dcd01735df918f2cb0b40f432af`. Rule 100202 was level 12 in baseline and level 5 in tuned; rule 100210 was unchanged.
- Aggregate high-level threshold metrics (level >=6): baseline precision 0.5000, recall 1.0000, F1 0.6667; tuned precision 1.0000, recall 1.0000, F1 1.0000. Rule 100210-only metrics were identical in both configurations: precision 1.0000, recall 0.7000, F1 0.8235.
- These are metrics for a constructed synthetic registry-string test set, not real-world APT detection accuracy or a generalized field false-positive rate.
- The local evidence archive SHA-256 is `7e558b133a3b2583022ea34102ae482a7d82d379560983c264dc7dd62963c4a8`. Its source CSV digests are recorded in `dataset/REGISTRY_REPEATABILITY_EXPERIMENT.md`. The repository currently contains derived batch and aggregate summary CSVs; the 200-row per-marker CSV remains in the separate checksum-verified local archive and is not duplicated in the repository branch in this update.

## Research limitations
- Frozen correlation aggregates describe 261 records; a later audit found 271 records and 43,383 event objects but did not regenerate those tables.
- The older 15 December registry chronology is reversed: the tuned-labelled manifest precedes the baseline-labelled manifest by approximately 16m52.954s. A literal comparison of the stored CSV fields shows seven baseline-labelled and five tuned-labelled expected/stored-rule mismatches; an earlier narrative reported three tuned mismatches, and the P01/P02 ExpectedRule fields conflict with that narrative. Original source manifests and matrix-specific primary Wazuh alerts/archives are unavailable, so case-level rule attribution and causal tuning effects for those older matrices remain unverified.
- T1105 is largely inherited metadata, not proof of successful transfer.
- Suricata stream anomalies are not confirmed intrusions.
- Resource measurements retain synchronization and CPU-accounting limitations.
- No real-world ground-truth corpus, public malware benchmark, multi-host evaluation, or field false-positive-rate measurement is available. Precision/recall/F1 are reported only for the constructed synthetic registry-string test set.

## Release and post-submission status
The repository is public and GitHub Release `v1.0.2` is published. The author-supplied Editorial Manager listing shows submission `JISAS-D-26-10477` as **With Editor** (status date 21 December 2026; initial submission 19 December 2026). This status is based on supplied portal evidence, not an independent account login. Continue maintaining privacy, provenance, licence-scope and checksum controls as the repository evolves. The JISA-specific support ZIP is not the Zenodo research-data archive and must not be uploaded as a Zenodo version.


## GitHub public-release review (19 December 2026; post-publication status)

- Copyright and dual-license notices are included on public `main`: MIT for project-authored code/configuration and CC BY 4.0 for project-authored research data/documentation. Third-party material remains under its own terms.
- The branch includes the five-batch registry repeatability methodology and derived batch/aggregate summaries. The 200-row per-marker CSV remains in the separately checksum-verified local evidence archive.
- The targeted current-tree pattern scan found no matches in all 57 tracked file blobs reviewed.
- The latest verified full-history Gitleaks 8.30.1 workflow ran on public `main` on 19 December 2026, scanning 258 commits (approximately 483.41 KB) and completed successfully with no leaks found. Run: https://github.com/manishalaje/APT-Detection-Wazuh-MITRE-ATTACK/actions/runs/50518570984. This result covers the history scanned by that run; later commits require a fresh scan.
- The owner attested that all project-original scripts, XML/configuration, rules, research documentation, figures and experiment data were created by them with AI assistance. This remains an owner attestation; third-party notices and license boundaries still apply.
- The earlier pre-publication inventory is historical and is superseded by the current public `main` branch, which includes `.github/workflows/gitleaks-history.yml`, a successful full-history scan, and the published GitHub Release `v1.0.2`. The release notes state that the associated JISA manuscript was submitted. The author-reported submission ID is `JISAS-D-26-10477`; the Editorial Manager record and submitted files were not independently checked in this update.
- PR #1 has zero conversation comments, review submissions and review threads; no separate repository issues or attachment links in the PR discussion were identified.
- The experiment log now omits exact CPU model, core counts and precise memory reading while retaining OS build/architecture, approximate 16 GiB RAM and relevant Sysmon/Wazuh versions.
- PR #1 is the associated change-review and scan record; its live merge state is maintained by GitHub. The repository was subsequently made public; the historical PR/branch observations above describe the review stage and should not be interpreted as the current visibility state.
