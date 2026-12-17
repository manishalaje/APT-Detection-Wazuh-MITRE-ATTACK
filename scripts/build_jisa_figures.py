#!/usr/bin/env python3
"""Generate manuscript figures from the sanitized repository CSVs.

Run from any directory:
    python scripts/build_jisa_figures.py

Requires matplotlib. Outputs PNG and PDF files in figures/.
The charts preserve the source dataset's interpretation limits and do not
represent confirmed APT campaigns or accuracy metrics.
"""
from pathlib import Path
import csv
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "dataset"
OUT = ROOT / "figures"
OUT.mkdir(exist_ok=True)
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})

def rows(name):
    with (DATA / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def save(fig, stem):
    fig.tight_layout()
    fig.savefig(OUT / f"{stem}.png", dpi=300, bbox_inches="tight")
    fig.savefig(OUT / f"{stem}.pdf", bbox_inches="tight")
    plt.close(fig)

def box(ax, x, y, w, h, title, body, color):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04",
                       facecolor=color, edgecolor="#40556B", linewidth=1.2)
    ax.add_patch(p)
    ax.text(x+w/2, y+h*0.70, title, ha="center", va="center",
            fontweight="bold", fontsize=10)
    ax.text(x+w/2, y+h*0.36, body, ha="center", va="center", fontsize=7.7)

def arrow(ax, x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                                arrowstyle="-|>", mutation_scale=13,
                                linewidth=1.3, color="#586D7E"))

def figure1():
    fig, ax = plt.subplots(figsize=(14, 6.5))
    ax.set_xlim(0, 14); ax.set_ylim(0, 7); ax.axis("off")
    ax.text(7, 6.65, "Wazuh-centred multi-source monitoring and analyst workflow",
            ha="center", fontsize=15, fontweight="bold")
    top = [(0.3, "Windows endpoint", "Sysmon + Brave IOC Guard", "#EAF3FB"),
           (3.7, "Wazuh agent", "Windows event / JSON collection", "#EEF7F3"),
           (7.1, "Wazuh manager", "Decoding + custom rules", "#FFF3E6"),
           (10.5, "Indexer / dashboard", "Search, alert review", "#F1ECF8")]
    for x, title, body, color in top:
        box(ax, x, 4.25, 3.0, 1.55, title, body, color)
    for x in [3.3, 6.7, 10.1]: arrow(ax, x, 5.0, x+0.4, 5.0)
    bottom = [(0.3, "Network monitor", "Suricata EVE JSON", "#EAF3FB"),
              (3.7, "Wazuh log input", "Suricata decoder / rules", "#EEF7F3"),
              (7.1, "Python correlation", "10-minute rule co-occurrence", "#FFF3E6"),
              (10.5, "Analyst reporting", "ATT&CK-oriented JSON / HTML", "#F1ECF8")]
    for x, title, body, color in bottom:
        box(ax, x, 1.65, 3.0, 1.55, title, body, color)
    for x in [3.3, 6.7, 10.1]: arrow(ax, x, 2.42, x+0.4, 2.42)
    arrow(ax, 8.6, 4.25, 8.6, 3.2)
    arrow(ax, 12.0, 4.25, 12.0, 3.2)
    ax.text(7, 0.7, "Event/rule matches and ATT&CK tags support analyst review; they do not prove an APT campaign.",
            ha="center", fontsize=8.7, color="#8A3C2E")
    save(fig, "Figure_1_Architecture")

def figure2():
    data = rows("registry_severity_tuning_results.csv")
    labels = ["Baseline controls", "Baseline pattern", "Tuned controls", "Tuned pattern"]
    vals = []
    for col, cls in [("baseline_observed_level","Control_NoRule100210Token"),
                     ("baseline_observed_level","Heuristic_PatternMatch"),
                     ("tuned_observed_level","Control_NoRule100210Token"),
                     ("tuned_observed_level","Heuristic_PatternMatch")]:
        selected = [r for r in data if r["class"] == cls]
        level12 = sum(1 for r in selected if r[col] == "12")
        level5 = sum(1 for r in selected if r[col] == "5")
        vals.append((level12, level5))
    fig, ax = plt.subplots(figsize=(9.5, 5.5))
    x = range(4)
    hi = [v[0] for v in vals]; lo = [v[1] for v in vals]
    ax.bar(x, hi, label="Level 12")
    ax.bar(x, lo, bottom=hi, label="Level 5")
    ax.set_xticks(list(x), labels); ax.set_ylabel("Number of labelled cases")
    ax.set_ylim(0, 12); ax.set_title("Observed severity by manifest label")
    ax.legend(frameon=False); ax.grid(axis="y", alpha=.2)
    fig.text(.5, .01, "Tuned-labelled timestamps precede baseline-labelled timestamps; descriptive, not causal.",
             ha="center", fontsize=8, color="#8A3C2E")
    save(fig, "Figure_2_Registry_Severity")

def figure3():
    data = rows("correlation_technique_occurrences.csv")
    data.sort(key=lambda r: int(r["correlated_record_occurrences"]), reverse=True)
    top = data[:10][::-1]
    labels = [f'{r["mitre_technique_id"]}' for r in top]
    vals = [int(r["correlated_record_occurrences"]) for r in top]
    fig, ax = plt.subplots(figsize=(9.5, 5.7))
    ax.barh(labels, vals)
    ax.set_xlabel("Correlated-record occurrences")
    ax.set_title("Top ATT&CK tags in the frozen 261-record snapshot")
    ax.grid(axis="x", alpha=.2)
    fig.text(.5, .01, "Tag occurrences are not unique incidents or confirmed technique executions.",
             ha="center", fontsize=8, color="#8A3C2E")
    save(fig, "Figure_3_ATTCK_Tag_Occurrences")

def figure4():
    data = rows("t1105_rule_provenance_audit.csv")
    data.sort(key=lambda r: int(r["t1105_event_occurrences"]))
    labels = [r["rule_id"] for r in data]
    vals = [int(r["t1105_event_occurrences"]) for r in data]
    fig, ax = plt.subplots(figsize=(9.5, 5.7))
    ax.barh(labels, vals)
    ax.set_xlabel("T1105-tagged event occurrences")
    ax.set_title("Rule sources contributing T1105 metadata (271-record audit)")
    ax.grid(axis="x", alpha=.2)
    fig.text(.5, .01, "File-creation/compression tags dominate; not confirmed external transfers.",
             ha="center", fontsize=8, color="#8A3C2E")
    save(fig, "Figure_4_T1105_Rule_Provenance")

def figure5():
    data = rows("suricata_rule_100102_alerts.csv")
    data.sort(key=lambda r: int(r["records"]))
    labels = [r["alert_description"] for r in data]
    vals = [int(r["records"]) for r in data]
    fig, ax = plt.subplots(figsize=(9.5, 5.7))
    ax.barh(labels, vals)
    ax.set_xlabel("Alert records")
    ax.set_title("Composition of 380 rule-100102 Suricata alert records")
    ax.grid(axis="x", alpha=.2)
    fig.text(.5, .01, "Stream anomalies are not equivalent to confirmed intrusions.",
             ha="center", fontsize=8, color="#8A3C2E")
    save(fig, "Figure_5_Suricata_Composition")

def figure6():
    data = rows("system_resource_observations.csv")
    baseline = next(r for r in data if r["observation_mode"] == "baseline" and r["scope"] == "system")
    connected = next(r for r in data if r["observation_mode"] == "connected" and r["scope"] == "system")
    cpu = [float(baseline["cpu_busy_user_plus_system_percent"]),
           float(connected["cpu_busy_user_plus_system_percent"])]
    free = [float(baseline["avg_free_memory_mib"]),
            float(connected["avg_free_memory_mib"])]
    fig, (a,b) = plt.subplots(1,2,figsize=(10,4.8))
    a.bar(["Baseline","Connected"], cpu)
    a.set_ylabel("Mean user + system CPU (%)"); a.set_title("System CPU")
    b.bar(["Baseline","Connected"], free)
    b.set_ylabel("Mean free memory (MiB)"); b.set_title("Free memory")
    fig.suptitle("Short VM observations (62 vmstat records per condition)")
    fig.text(.5, .01, "Unmatched windows without per-sample timestamps; CPU field averages do not sum to 100%. Descriptive only.",
             ha="center", fontsize=8, color="#8A3C2E")
    save(fig, "Figure_6_System_Resources")

def figure7():
    data = rows("process_resource_observations.csv")
    data = [r for r in data if r["observation_mode"] == "detection-repeat" and r["avg_cpu_percent"]]
    data.sort(key=lambda r: float(r["avg_cpu_percent"]))
    labels = [r["component"] for r in data]
    vals = [float(r["avg_cpu_percent"]) for r in data]
    fig, ax = plt.subplots(figsize=(9.5, 5.7))
    ax.barh(labels, vals)
    ax.set_xlabel("Mean CPU (%) from 60 raw per-second samples")
    ax.set_title("Detection-repeat process CPU observations")
    ax.grid(axis="x", alpha=.2)
    fig.text(.5, .01, "Baseline CPU omitted due inconsistencies; not an overhead benchmark.",
             ha="center", fontsize=8, color="#8A3C2E")
    save(fig, "Figure_7_Process_CPU")

if __name__ == "__main__":
    figure1(); figure2(); figure3(); figure4(); figure5(); figure6(); figure7()
    print("Created figures in", OUT)
