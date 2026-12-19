# Public-release security and privacy audit

Audit date: 20 December 2026 (status reconciled)  
Target: public repository `manishalaje/APT-Detection-Wazuh-MITRE-ATTACK`, `main` branch. The earlier private-branch review below is retained as historical evidence where explicitly stated.

## Current tracked tree

- The current Git tree contains 66 entries (directories and files), including 57 tracked file blobs.
- All 57 current tracked file contents were checked after the repeatability and license updates with pattern scans for private-key headers, common GitHub/AWS token formats, credential assignments, email addresses, Windows user-profile paths, Linux home-directory paths, RFC1918 IPv4 addresses, and Windows SIDs.
- No matches were found for those specific patterns in the current tracked files. This is a targeted pattern scan, not proof that every possible secret or sensitive item is absent.
- The repository's `.gitignore` excludes common secret and raw-telemetry patterns, including `.env`, PEM/key files, password/token/secret-named files, EVTX/ETL, PCAP, log, JSONL, Wazuh alerts/archives JSON, VM images, caches, and virtual environments.

## Full Git-history scan

- On 19 December 2026, a GitHub Actions full-history Gitleaks workflow ran against the public `main` branch at commit `bae8e974351d2fe69e825d7c8a3184bbfb9b0051`.
- The run completed successfully and scanned 254 commits (approximately 478.13 KB), reporting **no leaks found**.
- Workflow run: https://github.com/manishalaje/APT-Detection-Wazuh-MITRE-ATTACK/actions/runs/50517829462.
- The result applies to the history included in that run. Any later commits or history changes require another full-history scan. This is a secret scan, not a comprehensive privacy or legal review.
- A clean Gitleaks result is not a guarantee that every possible secret or sensitive item is absent. Investigate any findings and rotate any credential ever committed, even if later removed.

The earlier local command used during the pre-publication review was:

```powershell
$gitleaks = "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Gitleaks.Gitleaks_Microsoft.Winget.Source_8wekyb3d8bbwe\gitleaks.exe"
& $gitleaks git -v --redact --log-opts="--all" --report-format=json --report-path="$env:TEMP\gitleaks-release-final.json" .
```

## Owner provenance attestation

On 19 December 2026, the repository owner confirmed that the project materials represented as original—including custom scripts, XML/configuration, rules, research documentation, figures and experiment data—were created by the owner with AI assistance. This is an owner attestation, not an independent forensic or legal determination. The owner remains responsible for checking any remembered/copied snippets, templates, excerpts or third-party material and preserving their original notices and licenses. The MIT and CC BY 4.0 notices apply only to material the owner has the right to license.

## GitHub-hosted surface inventory

Checked on 19 December 2026 through the connected GitHub repository interface:

- The earlier pre-publication inventory reported two branches, no tags or releases, zero Actions runs/artifacts, and no `.github` directory on the audited branch. These are historical findings, not current repository status.
- Current verified items: `.github/workflows/gitleaks-history.yml` exists on public `main`; the full-history scan completed successfully. GitHub Release `v1.0.2` is published and marked latest, and tag `v1.0.2` targets the release commit on `main`: https://github.com/manishalaje/APT-Detection-Wazuh-MITRE-ATTACK/releases/tag/v1.0.2.
- Repository issues: the only issue entry was PR #1; no separate issue records were listed.
- PR #1 conversation comments: 0; review submissions: 0; review threads: 0.
- No attachment links were identified in the PR body or discussion. No attachment links were surfaced in the reviewed PR body or discussion. This observation is limited to those PR surfaces and does not make a claim about release assets or files in external services. This is not a claim about files stored outside the repository or in unrelated external services.

## Endpoint privacy decision

The exact processor model, physical/logical core counts, and precise Windows-reported memory count have been removed from the public experiment log. The release copy retains Windows 11 build/architecture, approximate 16 GiB memory, and the Sysmon/Wazuh versions and binary/configuration hashes that support technical interpretation. This reduces unnecessary device fingerprinting while preserving the lab context relevant to reproducing the experiment.

## Privacy and data review

- The current tracked CSVs are sanitized aggregate/validation tables; raw `alerts.json`, `archives.json`, Windows EVTX files, PCAPs, VM images, usernames, agent IDs, and private host paths are not listed in the current tree.
- The experiment log now omits the processor make/model and exact core counts; it retains only the general x86-64 laptop class and approximate memory capacity, plus relevant OS and software versions.
- The repeatability archive is kept separately from the published Zenodo v1.0.1 archive. The new GitHub batch/aggregate summary files disclose only synthetic class totals and metrics; the 200-row per-marker evidence CSV remains in the separately checksum-verified local evidence package and is not duplicated here in this update.

## Decision

The targeted current-tree pattern scan passed for the 57 tracked files at the time of the pre-publication review. The latest verified full-history Gitleaks workflow on public `main` scanned 258 commits (approximately 483.41 KB) and reported no leaks; run: https://github.com/manishalaje/APT-Detection-Wazuh-MITRE-ATTACK/actions/runs/50518570984. The owner has provided a source-provenance attestation, which is not independent forensic or legal verification. The endpoint processor model and exact core counts have been removed from the experiment log. The repository is now public; continue periodic content and history reviews, and rerun secret scanning after subsequent changes. Neither scan result guarantees the absence of all sensitive material.
