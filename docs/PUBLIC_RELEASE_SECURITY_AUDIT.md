# Public-release security and privacy audit

Audit date: 19 December 2026 (updated after full-history scan)  
Target: private branch `jisa-zenodo-release-audit-2026-12-18` at the time of review.

## Current tracked tree

- The current Git tree contains 66 entries (directories and files), including 57 tracked file blobs.
- All 57 current tracked file contents were checked after the repeatability and license updates with pattern scans for private-key headers, common GitHub/AWS token formats, credential assignments, email addresses, Windows user-profile paths, Linux home-directory paths, RFC1918 IPv4 addresses, and Windows SIDs.
- No matches were found for those specific patterns in the current tracked files. This is a targeted pattern scan, not proof that every possible secret or sensitive item is absent.
- The repository's `.gitignore` excludes common secret and raw-telemetry patterns, including `.env`, PEM/key files, password/token/secret-named files, EVTX/ETL, PCAP, log, JSONL, Wazuh alerts/archives JSON, VM images, caches, and virtual environments.

## Full Git-history scan

- On 19 December 2026, the repository owner ran Gitleaks **8.30.1** from the Windows clone after fetching updated remote refs and tags with `git fetch origin --prune --tags`.
- The fetched PR branch resolved to `9fa7755939c6c7df976aeb52f1fde6f0a69aa099` at the time of the completed scan. The clone also had `origin/main`; Gitleaks used `--log-opts="--all"` to scan commits reachable from all locally fetched refs.
- Result at that scanned head: **229 commits scanned; approximately 380,846 bytes scanned; 515 ms; “no leaks found.”** The redacted JSON report was saved locally as `gitleaks-final-history-report.json` and was not uploaded.
- After that scan, eight audit-document commits were added to record the hosted-surface inventory, hardware-fingerprint minimization, and the scan result in the README/JISA status documents. The PR branch therefore advanced beyond `9fa7755939c6c7df976aeb52f1fde6f0a69aa099`. The 229-commit result is valid for the earlier fetched refs, but **a final scan is required against the newer PR head after these documentation updates**.
- A clean Gitleaks result is not a guarantee that every possible secret or sensitive item is absent. Investigate any findings and rotate any credential ever committed, even if later removed.

Command used for the completed 229-commit scan:

```powershell
$gitleaks = "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Gitleaks.Gitleaks_Microsoft.Winget.Source_8wekyb3d8bbwe\gitleaks.exe"
& $gitleaks git -v --redact --log-opts="--all" --report-format=json --report-path="$env:TEMP\gitleaks-final-history-report.json" .
```

## Owner provenance attestation

On 19 December 2026, the repository owner confirmed that the project materials represented as original—including custom scripts, XML/configuration, rules, research documentation, figures and experiment data—were created by the owner with AI assistance. This is an owner attestation, not an independent forensic or legal determination. The owner remains responsible for checking any remembered/copied snippets, templates, excerpts or third-party material and preserving their original notices and licenses. The MIT and CC BY 4.0 notices apply only to material the owner has the right to license.

## GitHub-hosted surface inventory

Checked on 19 December 2026 through the connected GitHub repository interface:

- Branches: exactly two — `main` and `jisa-zenodo-release-audit-2026-12-18`.
- Tags: none returned by the Git refs endpoint.
- GitHub Releases: none.
- GitHub Actions workflow runs: 0 repository-wide.
- GitHub Actions artifacts: 0 repository-wide.
- The `.github` directory was not present on the audited branch, and no workflow runs or artifacts were returned.
- Repository issues: the only issue entry was PR #1; no separate issue records were listed.
- PR #1 conversation comments: 0; review submissions: 0; review threads: 0.
- No attachment links were identified in the PR body or discussion. Because the discussion is empty and no releases/artifacts exist, no GitHub-hosted attachment was surfaced in the reviewed repository areas. This is not a claim about files stored outside the repository or in unrelated external services.

## Endpoint privacy decision

The exact processor model, physical/logical core counts, and precise Windows-reported memory count have been removed from the public experiment log. The release copy retains Windows 11 build/architecture, approximate 16 GiB memory, and the Sysmon/Wazuh versions and binary/configuration hashes that support technical interpretation. This reduces unnecessary device fingerprinting while preserving the lab context relevant to reproducing the experiment.

## Privacy and data review

- The current tracked CSVs are sanitized aggregate/validation tables; raw `alerts.json`, `archives.json`, Windows EVTX files, PCAPs, VM images, usernames, agent IDs, and private host paths are not listed in the current tree.
- The experiment log now omits the processor make/model and exact core counts; it retains only the general x86-64 laptop class and approximate memory capacity, plus relevant OS and software versions.
- The repeatability archive is kept separately from the published Zenodo v1.0.1 archive. The new GitHub batch/aggregate summary files disclose only synthetic class totals and metrics; the 200-row per-marker evidence CSV remains in the separately checksum-verified local evidence package and is not duplicated here in this update.

## Decision

The targeted current-tree pattern scan passed, and the completed full-history Gitleaks scan found no leaks across 229 commits at the earlier PR head `9fa7755939c6c7df976aeb52f1fde6f0a69aa099`. The owner has provided a source-provenance attestation. The repository-wide Actions/releases/tags/branches and PR discussion inventory returned no artifacts, runs, releases, tags, comments, or review threads, with two branches present. The exact endpoint processor model and core counts have been removed from the public experiment log. **Because the audit documentation was updated after the 229-commit scan, repeat Gitleaks against the current PR head before merge or public visibility.** Keep the repository private and PR #1 unmerged until that check and final human review are complete.
