# Review of deployed Wazuh rules

Review date: 2026-12-17. Source: the deployed `/var/ossec/etc/rules/local_rules.xml` text shared by the repository owner. The live server was not modified.

## Scope

The deployed file contains 14 custom rules. Rule `100001` is the generic SSH authentication example from the Wazuh local-rules template and is excluded from the research-specific extraction. The extracted file therefore contains 13 rules: `100100`-`100102`, `100200`-`100207`, `100209`, and `100210`.

## Parent relationships

| Local rule | Parent | Meaning |
|---|---:|---|
| 100100-100102 | 86601 | Suricata alert severity mapping |
| 100200 | 92057 | Encoded PowerShell child-process condition |
| 100201, 100203, 100204 | 61603 | Sysmon process creation (Event ID 1) |
| 100202 | 92300 | Run-key registry value event |
| 100210 | 100202 | Local Run-key payload refinement |
| 100205-100206 | 61650 | Sysmon DNS query (Event ID 22) |
| 100207 | 86600 | Brave IOC Guard custom telemetry |
| 100209 | 100207 | URLhaus-labelled browser-block subset |

## Evidence and interpretation limits

- **100100-100102:** These rules map Suricata severity 1, 2, and 3 to Wazuh levels 12, 9, and 6. An alert, particularly a stream anomaly, is not automatically a confirmed intrusion.
- **100200:** The rule was observed firing during a safe encoded PowerShell test. Since it inherits parent 92057, it is narrower than a detector for every encoded PowerShell launch. Describe it as a refinement of the built-in parent condition.
- **100201:** Detects PowerShell command-line patterns associated with file transfer. The recorded test was simulation-only and does not demonstrate a successful download.
- **100202/100210:** Detect Run-key registry value changes and raise severity for selected script-interpreter/script-extension patterns. In the synthetic tuning experiment, 10 control-labelled cases changed from level 12 to level 5, while 10 payload-labelled cases remained level 12. This demonstrates severity differentiation on that test set; it does not establish a general false-positive-rate or accuracy improvement.
- **100203:** Detects scheduled-task creation command patterns. Task registration/update/deletion was corroborated by Task Scheduler operational events; task execution was not established by this rule alone.
- **100204:** Detects service-creation command patterns. The test did not independently confirm successful service installation, so describe it as an observed command attempt.
- **100205:** Detects a DNS lookup for the reserved test name `phishing-demo.test`. A DNS lookup alone does not prove phishing-message delivery, user interaction, or a successful connection.
- **100206:** Detects a DNS query matching the configured local IOC list. An IOC match alone does not prove phishing or command-and-control.
- **100207/100209:** Record blocked browser navigation. These events alone do not prove that a user clicked a spearphishing link. The URLhaus-labelled test used a reserved `.invalid` domain; do not claim real malware hosting or a completed malware download.

## Sysmon NetworkConnect alert coverage in the initial rule inventory (pre-100211)

The initial reviewed research-specific custom rule inventory (the 13-rule extraction, before the later test rule 100211 was added) had explicit mappings for Sysmon process-creation (Event ID 1), Run-key registry changes, and DNS queries (Event ID 22), but no dedicated custom rule for Sysmon NetworkConnect (Event ID 3). During the 2026-12-17 temporary unfiltered Sysmon diagnostic, Event ID 3 TCP/UDP records were found in the Windows telemetry and Wazuh manager archive. A separate scan of the available `alerts.json` for the corresponding UTC minute returned zero matching Event ID 3 alert records.

This is an observed absence of matching alert records in that query, not proof that Sysmon or Wazuh ingestion failed. The event records were archived, but no matching detection rule alert was identified. If Event ID 3 network connections are intended to generate detections, develop a dedicated rule only after confirming the decoded field names and values in Wazuh, then test representative benign and controlled test connections. Do not treat a generic network connection as malicious solely because Event ID 3 was generated.

## ATT&CK mapping caveats

The extracted XML preserves the deployed ATT&CK tags rather than silently rewriting the operational configuration. However, the tags `T1566.002` on DNS/browser-block observations and `T1204.001` on a blocked-navigation record should be treated as scenario context, not confirmed technique execution, unless independent evidence establishes message delivery and user action.

Relevant technique definitions should be checked against the official MITRE ATT&CK pages before final publication: `T1059.001`, `T1027`, `T1105`, `T1547.001`, `T1053.005`, `T1543.003`, `T1566.002`, and `T1204.001`.

## Validation record

On 2026-12-17, the operator ran `sudo /var/ossec/bin/wazuh-analysisd -t` and observed exit code `0` with no configuration error. This confirms that the current live analysis configuration passed that syntax/configuration test. It is not a substitute for replaying representative events against this extracted snapshot.

## Use and safety

This is a documentation snapshot. Do not overwrite the live `local_rules.xml` with this extracted file without checking parent rules, list paths, decoder dependencies, and Wazuh version. Review the rules in an isolated test environment before deployment.

### Controlled Event ID 3 rule 100211 test (2026-12-18)

A separate local test rule was added at `/var/ossec/etc/rules/100211-sysmon-network.xml`. It uses `<if_sid>92101</if_sid>`, requires `win.eventdata.destinationPort=443` and `win.eventdata.initiated=true`, and emits a level-3 review alert. The rule was syntax-validated with `wazuh-analysisd -t` (exit code 0), loaded after a manager restart, and matched a controlled benign PowerShell TCP/443 connection while Sysmon candidate v3 was active. Wazuh archived the event through `windows_eventchannel` and generated rule 100211 at level 3.

This rule is a narrow observability/test rule, not a malicious-traffic verdict. Legitimate PowerShell HTTPS activity can match. No MITRE ATT&CK technique is assigned because the tested behaviour alone does not establish an ATT&CK technique or malicious intent. The previously reviewed 13-rule extraction remains a snapshot of the earlier deployed custom rules; rule 100211 is documented separately as a later lab test addition.

### ATT&CK T1105 mapping audit (2026-12-18)

The 271-record correlation-output audit found T1105 in all 271 records. A rule-to-technique/event inspection attributed the T1105-tagged constituent events to the following rules:

| Rule | Description category | T1105 event occurrences | Correlation-record occurrences |
|---|---|---:|---:|
| 92200 | Scripting files created under Windows Temp/User paths | 8,122 | 260 |
| 92213 | Executables/scripts created under user Temp paths | 5,060 | 246 |
| 92205 | PowerShell-created executable under Windows system/temp paths | 211 | 43 |
| 92201 | Script interpreter creates a scripting file under Temp/User paths | 38 | 25 |
| 100201 | PowerShell command-line strings associated with download/transfer operations | 10 | 10 |
| 92212 | PowerShell-created archive/compression file | 2 | 2 |

These are occurrences in the stored correlated records, not independent transfer operations. Rules 92200, 92213, 92205, 92201, and 92212 rely on file-creation or compression context; those events do not independently establish that a file was transferred from an external system. Rule 100201 detects command-line patterns associated with transfer APIs/cmdlets; the recorded project test was simulation-only and does not establish a successful download. Therefore, 271/271 is the prevalence of the T1105 tag in this correlation output, not a count of confirmed T1105 executions. Treat the built-in tags as rule metadata pending rule-by-rule semantic validation against the ATT&CK technique definition.

The 271-record audit also found 43,383 constituent event objects, 41 distinct rule IDs, 16 distinct technique IDs, zero malformed JSON records, no mismatch between each record's stored rule/technique sets and the sets recomputed from its constituent events, and no record failing the script's stored correlation criteria. The script emits `generated_at`, not a top-level `timestamp`; constituent event timestamps are omitted from the output. Consequently, the exact original 600-second event windows cannot be independently reconstructed from `incidents.jsonl` alone. These structural checks do not validate the semantic correctness of each ATT&CK tag or demonstrate causal attack chains.


### Registry matrix rule-attribution audit (2026-12-18)

The consolidated registry CSV preserves expected-rule fields and prior-review stored rule/level fields separately. A literal comparison of the CSV's own fields shows seven baseline-labelled expected/stored-rule mismatches and five tuned-labelled mismatches. The CSV lists tuned P01/P02 expected rule 100202, whereas the earlier narrative experiment note described 100210 as the expected rule for all tuned-labelled pattern cases. The original source manifests and matrix-specific primary Wazuh alerts.json/archives.json records are unavailable, so this conflict cannot be resolved and the stored case-level rule fields cannot be independently verified.

The tuned-labelled manifest timestamp precedes the baseline-labelled manifest timestamp by approximately 16 minutes 52.954 seconds. Retain all fields as stored; do not infer which XML was loaded or claim a causal before/after tuning effect. The CSV's severity fields are descriptive only. See dataset/REGISTRY_TUNING_EXPERIMENT.md and dataset/REGISTRY_RULE_ATTRIBUTION_AUDIT.md.


### Five-batch registry severity repeatability test (2026-12-18)

A separately controlled follow-up used five batches (PILOT, R01-R04) under each verified rules configuration. Rule 100202 was level 12 in baseline (SHA-256 `aa31f8d085cf0bda982f255b4b3355fd09d2f1d481cc9f71387569d8db6e047e`) and level 5 in tuned (SHA-256 `dffadbe9122e9faaf929dd83774e66bf97170dcd01735df918f2cb0b40f432af`). Rule 100210 was unchanged.

Across 100 executions/configuration, all 50 Pattern-labelled executions produced high-level alerts (>=6) in both configurations. The 50 Control-labelled executions produced high-level alerts in baseline and none in tuned. This yields synthetic threshold-classification precision/recall/F1 of 0.5000/1.0000/0.6667 for baseline and 1.0000/1.0000/1.0000 for tuned. Rule 100210 matched 35/50 pattern executions in both configurations (70% recall); the other 15 pattern executions were observed under built-in rule 92301. These metrics apply only to the constructed synthetic registry-string test and are not real-world APT detection accuracy or a field false-positive rate. See `dataset/REGISTRY_REPEATABILITY_EXPERIMENT.md`.
