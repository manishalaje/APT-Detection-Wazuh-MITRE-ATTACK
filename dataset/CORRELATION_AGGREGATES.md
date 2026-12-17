# Historical correlation aggregates

- Source: `/var/ossec/logs/apt-correlation/incidents.jsonl` on the research Wazuh server.
- Period covered by the records: 2026-11-16T07:57:40.513713+00:00 to 2026-12-17T16:23:03.985767+00:00.
- Total records: **261** lines, confirmed by `wc -l` on 2026-12-17.
- Malformed JSON lines reported by the operator: 0.
- Aggregation method: count each rule ID once per correlated record's `rule_ids` array and each ATT&CK technique ID once per correlated record's `mitre_techniques` array.
- Interpretation: these are **record-occurrence counts**, not raw alert counts, unique incidents, confirmed intrusions, or independent attack executions. One record can contain multiple rule IDs and multiple ATT&CK techniques, so totals across rows overlap and must not be summed as incident totals.
- Rule IDs beginning with `100` are the project's local custom rules. Other IDs are retained as observed; their source/family has not been independently classified in this aggregate file.
- Agent names, agent IDs, event descriptions, timestamps for individual events, IP addresses, hostnames, and raw log lines are intentionally excluded.
- The 261 records are correlation-engine outputs, not necessarily 261 independent real-world incidents. The correlation script uses a rule-ID signature deduplication set and can suppress repeated signatures for the lifetime of its process.
- This is a historical snapshot, not a live feed. Regenerate it if the evidence log changes.
