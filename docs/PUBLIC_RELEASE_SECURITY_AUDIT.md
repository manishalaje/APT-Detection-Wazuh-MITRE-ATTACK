# Public-release security and privacy audit

Audit date: 19 December 2026 (updated after full-history scan)  
Target: private branch `jisa-zenodo-release-audit-2026-12-18` at the time of review.

## Current tracked tree

- The current Git tree contains 66 entries (directories and files), including 57 tracked file blobs.
- All 57 current tracked file contents were checked after the repeatability and license updates with pattern scans for private-key headers, common GitHub/AWS token formats, credential assignments, email addresses, Windows user-profile paths, Linux home-directory paths, RFC1918 IPv4 addresses, and Windows SIDs.
- No matches were found for those specific patterns in the current tracked files. This is a targeted pattern scan, not proof that every possible secret or sensitive item is absent.
- The repository's `.gitignore` excludes common secret and raw-telemetry patterns, including `.env`, PEM/key files, password/token/secret-named files, EVTX/ETL, PCAP, log, JSONL, Wazuh alerts/archives JSON, VM images, caches, and virtual environments.

## Full Git-history scan

- On 19 December 2026, the repository owner ran Gitleaks **8.30.1** from a fresh Windows clone after fetching remote refs and tags with `git fetch origin --prune --tags`.
- The remote branches visible to the scan were `origin/main` and `origin/jisa-zenodo-release-audit-2026-12-18`. The command used Git log option `--all` so Gitleaks scanned commits reachable from locally fetched refs rather than only the checked-out branch.
- Terminal result: **219 commits scanned; approximately 367,297 bytes scanned; 476 ms; “no leaks found.”**
- The JSON report was written to the owner's local temporary directory with redaction enabled. It was not uploaded to the repository or shared.
- This clears the full-history Gitleaks gate for the fetched refs scanned. It is not a guarantee that all conceivable secrets or sensitive data are absent; Gitleaks detects patterns supported by its current rules. Findings in any future scan must be investigated, and any credential ever committed must be revoked/rotated even if later removed.

Command used (with the installed executable invoked by its full path):

```powershell
$gitleaks = "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Gitleaks.Gitleaks_Microsoft.Winget.Source_8wekyb3d8bbwe\gitleaks.exe"
& $gitleaks git -v --redact --log-opts="--all" --report-format=json --report-path="$env:TEMP\gitleaks-full-history-report.json" .
```

## Owner provenance attestation

On 19 December 2026, the repository owner confirmed that the project materials represented as original—including custom scripts, XML/configuration, rules, research documentation, figures and experiment data—were created by the owner with AI assistance. This is an owner attestation, not an independent forensic or legal determination. The owner remains responsible for checking any remembered/copied snippets, templates, excerpts or third-party material and preserving their original notices and licenses. The MIT and CC BY 4.0 notices apply only to material the owner has the right to license.

## Remaining GitHub-hosted surface checks

- The GitHub connector returned no PR conversation comments for PR #1 and no `pull_request` workflow runs associated with the current PR head commit at the time checked.
- A complete inventory of all Actions run logs/artifacts, release assets, tags, branch refs beyond the fetched refs, and any separately uploaded attachments has not been independently completed through the GitHub connector. These must not be described as clean based only on the Gitleaks result.
- The current branch's experiment log includes a hardware/OS/software fingerprint for the lab endpoint. The owner should decide whether that detail is necessary before public release.

## Privacy and data review

- The current tracked CSVs are sanitized aggregate/validation tables; raw `alerts.json`, `archives.json`, Windows EVTX files, PCAPs, VM images, usernames, agent IDs, and private host paths are not listed in the current tree.
- The current research experiment log includes a hardware/OS/software fingerprint for the lab endpoint. It does not expose the Windows user-profile path in the reviewed current version. The owner should decide whether that hardware fingerprint is acceptable for public release.
- The repeatability archive is kept separately from the published Zenodo v1.0.1 archive. The new GitHub batch/aggregate summary files disclose only synthetic class totals and metrics; the 200-row per-marker evidence CSV remains in the separately checksum-verified local evidence package and is not duplicated here in this update.

## Decision

The current tracked-tree pattern scan and the full-history Gitleaks scan have passed for the reviewed files and fetched refs. The owner has also provided a source-provenance attestation. The remaining release checks are the review of all GitHub-hosted Actions artifacts/logs, releases/assets, tags and uploaded attachments, plus the owner's privacy decision on the lab hardware fingerprint and a final human review of every changed file. Keep the repository private and PR #1 unmerged until these residual checks are closed.
