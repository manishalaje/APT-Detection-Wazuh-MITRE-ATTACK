# Final experimental evidence closure plan

**Status: evidence review completed for the existing registry manifests; exact historical configuration attribution remains unresolved. Follow-up laboratory runs have not yet been executed.**

This plan closes the material evidence gaps using the existing laboratory. It is a protocol and evidence-status record, not a claim that the proposed follow-up tests have been completed.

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

For a defensible repeat:
1. Preserve the original two manifests and source logs unchanged.
2. Apply one configuration at a time and record the exact live XML SHA-256 hash, a copy of the applied file, and the successful Wazuh analysisd validation immediately before each run.
3. Record manager restart completion and the test's UTC start/end times.
4. Execute C01-C10 and P01-P10 in randomized order with inert registry values that cannot launch executables. Repeat each case five times under each configuration; capture the Wazuh archive record, observed rule ID/level, Windows event ID and result status.
5. Restore the intended reviewed rule file and verify its hash after the test.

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

## Evidence to add after tests
1. Configuration hash and software-version manifest.
2. Redacted event-level evidence CSV with unique test IDs (no usernames, hostnames, private IPs, tokens or personal file paths).
3. Repeated-case summary with trial counts and explicit numerator/denominator.
4. Updated rule review and ATT&CK mapping rationale tied to observed event fields.
5. Regenerated aggregate tables only from a frozen input snapshot with checksum and script version.

## Claims that remain unsupported
- APT detection accuracy, precision, recall, F1-score or generalized false-positive rate.
- Confirmed end-to-end APT campaigns or automated response.
- Confirmed T1105 transfers based solely on inherited tags or file-creation rules.
- Causal claims that registry severity tuning improved outcomes until chronology and applied configuration are reconciled.
- Performance overhead claims from unmatched or unsynchronized resource windows.
