# Final experimental evidence closure plan

**Status (19 December 2026): the five-batch synthetic registry repeatability follow-up is complete. Attribution of the older 15 December manifest-labelled matrices remains unresolved; other telemetry, benign-use, resource, and multi-host follow-up tasks remain open.**

This plan records completed and outstanding evidence tasks. The later five-batch registry repeatability experiment is documented separately from the older 15 December manifest-labelled matrices.

## Priority 1 — registry experiment: chronology reviewed, attribution unresolved

### Evidence recovered (15 December 2026)
- The tuned-labelled manifest starts at local IST 21:54:41.150 (+05:30), equivalent to 16:24:41 UTC.
- The baseline-labelled manifest starts at local IST 22:11:34.104 (+05:30), equivalent to 16:41:34 UTC.
- The Wazuh manager journal records a manager start at 16:41:22 UTC, 12 seconds before the baseline-labelled manifest begins. A later stop/start sequence begins at 16:48:24 UTC and completes at 16:49:10 UTC.
- The evidence copy named `local_rules_tuned.xml` was created at 16:08:37 UTC. The evidence copy named `local_rules.xml` was created at 15:18:13 UTC. The live `/var/ossec/etc/rules/local_rules.xml` was last modified at 20:21:57 UTC.
- A comparison of the tuned evidence copy with the current live rules file showed one visible difference in rule 100200: the live file has an additional `<if_sid>92057</if_sid>`. The relevant 100202/100210 tuning structures match.
- The targeted shell-history search found no recorded `cp` command copying `local_rules_tuned.xml` into the live rules path. It did show manager restart commands, but those do not identify which XML contents were loaded.
- Three JSONL smoke-test alerts at 16:06 UTC show rule 100202 level 5 and rule 100210 level 12. They predate both manifests and are not evidence from either 20-case run.

### Interpretation and reporting rule
The chronology and present-day file comparison do **not** establish the exact rule XML loaded for each manifest run. Do not describe the manifests as a verified baseline-versus-tuned causal comparison, and do not claim that tuning caused a measured alert reduction. Preserve the two manifests and their observed outcomes as separately labelled runs. Report the configuration-attribution limitation explicitly.

### Completed follow-up repeatability experiment (18 December 2026)
The lab completed five batches (PILOT, R01-R04) for both configurations, with one execution of each of 20 synthetic cases per batch. This yielded 100 executions per configuration on one Windows endpoint. The exact live local-rules SHA-256 was checked against the expected baseline or tuned hash for each extraction; Wazuh analysis validation and manager restarts succeeded, and the manager was active.

Windows reported successful registry writes, Sysmon capture and cleanup for all 200 case executions. Wazuh extraction verified 20/20 archive markers and 20/20 alert markers per batch, with zero malformed marker-related lines. Aggregated synthetic threshold metrics are documented in `dataset/registry_repeatability_aggregate_metrics.csv` and `dataset/REGISTRY_REPEATABILITY_EXPERIMENT.md`.

The test is a synthetic severity-calibration repeat, not a real-world APT benchmark. The older 15 December manifest chronology/rule-attribution caveat remains unresolved and must not be merged with or overwritten by the new repeatability result.

## Priority 2 — validate detection/telemetry claims
- For each custom rule discussed in the paper, keep one evidence row with rule ID, parent ID, source event, harmless positive test, benign/control case, observed alert and interpretation boundary.
- For Event ID 3 candidate v3, repeat TCP/443 and UDP 5353/5355/5356 tests at least three times. Capture the runtime Sysmon configuration and hash, Windows event, Wazuh archive record and alert search result. The VirtualBoxVM.exe loopback rule remains unvalidated until a suitable controlled event is captured.
- For Brave IOC Guard, distinguish a locally blocked navigation event from proof of delivery, user click, payload download or execution. Use reserved test domains; do not claim a real phishing campaign.
- For Suricata rule 100102, preserve alert descriptions and sample window. Do not report stream anomalies as confirmed intrusions.
- Extend benign-use observation to several separated windows (for example, three 60-minute windows) and report only observed alert counts. Do not call this a general false-positive rate.

## Priority 3 — improve correlation reproducibility
The existing deployed script is a historical artifact. Do not silently overwrite it. A future version should record source-event timestamps, the exact matched 600-second window, contributing alert IDs/rule IDs, deduplication decisions, source file offsets and log-rotation handling. Run the revised script side-by-side with the existing script on a copied, sanitized test log and compare outputs before deployment.

## Priority 4 — repeat resource measurements
- Use synchronized UTC timestamps and record VM allocation, workload, sample interval and software versions.
- Capture at least three paired baseline/connected windows using the same workload and duration.
- Record whole-VM CPU and memory separately from process RSS; do not add RSS as though it were unique physical memory.
- Reconcile CPU percentages against raw samples and total CPU accounting; exclude impossible samples with a documented rule rather than silently averaging them.

## Remaining evidence tasks

The five-batch registry repeatability summary, rule hashes, methodology and local archive checksums have been recorded. The following separate tasks remain open and must not be described as completed:

1. Validate the VirtualBoxVM.exe loopback NetworkConnect exclusion with a controlled event.
2. Complete three separated 60-minute benign-use observation windows; report only observed counts, not a generalized false-positive rate.
3. Complete three paired, synchronized baseline/connected resource windows using the same workload and duration, with CPU accounting reconciled.
4. Add a second independently enrolled Wazuh endpoint before making any multi-host claim.
5. Preserve and resolve the older 15 December registry manifest/source-record attribution gap if that historical comparison is still used in the manuscript.
6. Run a complete secret scan across every historical commit, branch and tag and confirm file-by-file licensing provenance before public release.

## Claims that remain unsupported
- APT detection accuracy, precision, recall, F1-score or generalized false-positive rate.
- Confirmed end-to-end APT campaigns or automated response.
- Confirmed T1105 transfers based solely on inherited tags or file-creation rules.
- Do not attribute a causal effect to the older 15 December manifest-labelled matrices because their chronology and applied configurations remain unresolved. The later five-batch experiment supports only a bounded configuration effect on the constructed synthetic registry-string test set; no generalization to real-world APT detection or benign production workloads is supported.
- Performance overhead claims from unmatched or unsynchronized resource windows.


## Public-release gates added 19 December 2026
- Current tracked-file pattern scan found no obvious credential/private-key, user-home path, SID, email, or RFC1918-address matches in all 57 files in the updated branch tree.
- The 217-entry branch history was enumerated; selected early upload/configuration commit diffs were checked, but the entire history has not been exhaustively scanned. Run a full-history Gitleaks or TruffleHog scan against every branch/tag before public visibility.
- Third-party notices were added for MITRE ATT&CK, Microsoft Sysinternals/Sysmon, Wazuh, and Suricata. Author confirmation of provenance for every project-authored script, XML file, and rule remains required.
