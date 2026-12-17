# Figure generation

The editable chart source is `scripts/build_jisa_figures.py`. It reads only sanitized CSVs in `dataset/` and writes numbered PNG and PDF figures to this directory.

Run:

```bash
python -m pip install matplotlib
python scripts/build_jisa_figures.py
```

Figures 2–7 are derived directly from the frozen 261-record occurrence CSV, the registry matrix, the T1105 rule-provenance audit, the Suricata rule-100102 summary and the resource samples. Figure 1 is an explanatory architecture schematic.

The charts preserve interpretation limits. In particular, the registry chart is descriptive because the manifest timestamps are reversed; ATT&CK tag counts are not confirmed technique executions; and resource charts are not controlled overhead benchmarks.