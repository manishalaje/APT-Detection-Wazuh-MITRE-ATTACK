# Public-release security and privacy audit

Audit date: 19 December 2026  
Target: private branch `jisa-zenodo-release-audit-2026-12-18` at the time of review.

## Current tracked tree

- The current Git tree contains 66 entries (directories and files), including 57 tracked file blobs.
- All 57 current tracked file contents were checked after the repeatability and license updates with pattern scans for private-key headers, common GitHub/AWS token formats, credential assignments, email addresses, Windows user-profile paths, Linux home-directory paths, RFC1918 IPv4 addresses, and Windows SIDs.
- No matches were found for those specific patterns in the current tracked files. This is a targeted pattern scan, not proof that every possible secret or sensitive item is absent.
- The repository's `.gitignore` excludes common secret and raw-telemetry patterns, including `.env`, PEM/key files, password/token/secret-named files, EVTX/ETL, PCAP, log, JSONL, Wazuh alerts/archives JSON, VM images, caches, and virtual environments.

## History review performed

- The current branch history API returned 217 commit entries across three pages at the time of this update.
- The initial file-upload commits, selected early configuration/documentation additions, and the latest PR diff were inspected. No matches for the same obvious secret/path patterns were found in those inspected diffs.
- The history review was not a full 198-commit, every-blob secret scan. GitHub's repository connection used for this review did not expose a complete automated historical secret-scanning report. Therefore, absence of secrets throughout the entire history has not been proven.

## Outstanding public-release gate

Before changing repository visibility to public, run a dedicated full-history scanner against a fresh clone of the complete repository, including all branches and tags. Gitleaks documents a Git-history scan using its `git` command and `--log-opts` flag ([official usage](https://github.com/gitleaks/gitleaks#git)). After installing Gitleaks and authenticating to GitHub for this private repository, run the following in PowerShell:

```powershell
git clone https://github.com/manishalaje/APT-Detection-Wazuh-MITRE-ATTACK.git
Set-Location .\APT-Detection-Wazuh-MITRE-ATTACK
git fetch --all --tags --prune
gitleaks git -v --redact --log-opts="--all" --report-format=json --report-path="gitleaks-full-history-report.json" .
```

The `--all` Git log option is intended to include all locally fetched refs, not just the checked-out branch. Confirm the scan completed across the fetched refs and inspect the redacted report locally. Review every finding manually; rotate any credential that was ever committed, even if it was later removed. If sensitive content is found in history, use a reviewed history rewrite and coordinate the force-push before public release. Do not upload a report containing unredacted secrets.

Also inspect GitHub Actions logs/artifacts, release assets, tags, branches, issue/PR comments and uploaded attachments. The current-tree scan does not cover these locations.

## Privacy and data review

- The current tracked CSVs are sanitized aggregate/validation tables; raw `alerts.json`, `archives.json`, Windows EVTX files, PCAPs, VM images, usernames, agent IDs, and private host paths are not listed in the current tree.
- The current research experiment log includes a hardware/OS/software fingerprint for the lab endpoint. It does not expose the Windows user-profile path in the reviewed current version. The owner should decide whether that hardware fingerprint is acceptable for public release.
- The repeatability archive is kept separately from the published Zenodo v1.0.1 archive. The new GitHub batch/aggregate summary files disclose only synthetic class totals and metrics; the 200-row per-marker evidence CSV remains in the separately checksum-verified local evidence package and is not duplicated here in this update.

## Decision

Current tracked files passed the limited pattern scan, but a full historical scan and author confirmation of file-level provenance remain required. Keep the repository private and do not merge this PR to `main` or change visibility to public until those gates are complete.
