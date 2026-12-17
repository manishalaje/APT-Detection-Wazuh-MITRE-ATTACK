# Final experimental evidence closure plan

**Status: protocol prepared; follow-up laboratory runs have not yet been executed.**

This plan closes the material evidence gaps using the existing laboratory. It is a protocol, not a record of completed tests.

## Priority 1 — reconcile the registry experiment
1. Preserve the original two manifests and source logs unchanged.
2. Recover the exact applied Wazuh rule XML versions and SHA-256 hashes for APTBAS and APTEXP from shell history, backups or dated configuration captures. Do not infer application order from filenames.
3. If the order cannot be established, retire the before/after claim and present the existing results only as two labelled observations.
4. For a repeat, apply one configuration at a time and record its hash before the run. Execute C01-C10 and P01-P10 in randomized order with inert registry values that cannot launch executables. Repeat each case five times under each configuration; capture the Wazuh archive record, observed rule ID/level, Windows event ID and result status.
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