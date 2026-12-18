# Figure generation and source mapping

The editable figure-generation source is `scripts/build_jisa_figures.py`. It reads only the sanitized CSV files in `dataset/` and writes numbered PNG and PDF outputs to `figures/`.

Run from the extracted archive root:

```bash
python -m pip install matplotlib
python scripts/build_jisa_figures.py
```

The script generates:
1. `Figure_1_Architecture` — explanatory architecture/workflow.
2. `Figure_2_Registry_Severity` — descriptive severity distribution for the two labelled registry matrices; manifest chronology and rule-attribution limitations apply.
3. `Figure_3_Suricata_Composition` — descriptions of 380 rule-100102 Suricata records.
4. `Figure_4_ATTCK_Tag_Occurrences` — top technique-tag occurrences from the frozen 261-record CSV snapshot.
5. `Figure_5_T1105_Rule_Provenance` — rule-level T1105-tagged event occurrences from the later 271-record audit.
6. `Figure_6_System_Resources` — short baseline/connected VM resource observations.
7. `Figure_7_Process_CPU` — detection-repeat process CPU observations; baseline process CPU is withheld.

All results figures include interpretation notes. ATT&CK tags are not confirmed technique executions; Suricata stream anomalies are not confirmed intrusions; the registry comparison is not causal; resource charts are not an overhead benchmark. The charts are derived summaries, not raw event evidence.
