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
    # Enlarged labels remain readable after insertion at journal text width.
    fig, ax = plt.subplots(figsize=(14, 6.7))
    ax.set_xlim(0, 14); ax.set_ylim(0, 7); ax.axis("off")
    ax.text(7, 6.63, "Wazuh-centred multi-source monitoring and analyst workflow",
            ha="center", va="center", fontsize=18, fontweight="bold")
    boxes = [
        (0.35, 4.55, 2.75, 1.55, "Windows endpoint",
         "Sysmon 15.22\nProcess / registry / DNS\nNetworkConnect + Brave JSON", "#EAF3FB"),
        (3.55, 4.55, 2.45, 1.55, "Wazuh agent",
         "Windows Event Channel\nLocal JSON telemetry", "#EEF7F3"),
        (6.55, 4.55, 2.75, 1.55, "Wazuh manager",
         "Wazuh 4.14.10\nDecoding + custom rules\nATT&CK tags = metadata", "#FFF3E6"),
        (9.85, 4.55, 3.75, 1.55, "Indexer and dashboard",
         "Indexed events and alerts\nDashboard search / review", "#F1ECF8"),
        (0.35, 1.55, 2.75, 1.55, "Network monitoring",
         "Suricata 7.0.3\nEVE JSON alerts and anomalies", "#EAF3FB"),
        (3.55, 1.55, 2.45, 1.55, "Wazuh log input",
         "File integration\nEVE decoding /\nrule evaluation", "#EEF7F3"),
        (6.55, 1.55, 2.75, 1.55, "Python analysis",
         "600-second co-occurrence\nRule-signature deduplication\nJSON / HTML summaries", "#FFF3E6"),
        (9.85, 1.55, 3.75, 1.55, "Analyst review and reports",
         "Human-led triage\nCorroborate event context\nNo auto-containment", "#F1ECF8"),
    ]
    for x, y, w, h, title, body, color in boxes:
        p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.07,rounding_size=0.12",
                           facecolor=color, edgecolor="#40556B", linewidth=1.4)
        ax.add_patch(p)
        ax.text(x+w/2, y+h*0.73, title, ha="center", va="center",
                fontsize=16, fontweight="bold")
        ax.text(x+w/2, y+h*0.36, body, ha="center", va="center",
                fontsize=12.3, linespacing=1.2)

    def link(start, end, label=None, label_xy=None, rad=0.0):
        ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=18,
                                     linewidth=1.5, color="#526779",
                                     connectionstyle=f"arc3,rad={rad}"))
        if label and label_xy:
            ax.text(label_xy[0], label_xy[1], label, ha="center", va="center",
                    fontsize=11.5, bbox=dict(facecolor="white", edgecolor="none", pad=1.2))

    link((3.10, 5.32), (3.55, 5.32))
    link((6.00, 5.32), (6.55, 5.32))
    link((9.30, 5.32), (9.85, 5.32))
    link((3.10, 2.32), (3.55, 2.32))
    link((6.00, 2.40), (7.08, 4.55), rad=-0.08)
    link((7.93, 4.55), (7.93, 3.10), "alerts.json", (8.52, 3.82))
    link((9.30, 2.32), (9.85, 2.32))
    ax.text(7, 0.62,
            "Interpretation boundary: alert matches and ATT&CK tags support review; they do not prove a successful APT campaign.",
            ha="center", va="center", fontsize=12.2, fontweight="bold", color="#8A3C2E")
    fig.subplots_adjust(left=.02, right=.98, top=.96, bottom=.06)
    save(fig, "Figure_1_Architecture")

def figure2():
    data = rows("registry_repeatability_aggregate_metrics.csv")
    by_config = {r["config_label"]: r for r in data}
    if set(by_config) != {"baseline", "tuned"}:
        raise ValueError("Figure 2 requires baseline and tuned aggregate rows.")

    baseline = by_config["baseline"]
    tuned = by_config["tuned"]
    labels = ["Control-labelled\nexecutions", "Pattern-labelled\nexecutions"]
    baseline_counts = [int(baseline["fp_highlevel"]), int(baseline["tp_highlevel"])]
    tuned_counts = [int(tuned["fp_highlevel"]), int(tuned["tp_highlevel"])]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 5.2))
    x = range(len(labels))
    width = 0.34
    bars_base = ax1.bar([i - width/2 for i in x], baseline_counts, width,
                        label="Baseline", color="#555555", edgecolor="black")
    bars_tuned = ax1.bar([i + width/2 for i in x], tuned_counts, width,
                         label="Tuned", color="#DADADA", edgecolor="black", hatch="///")
    ax1.set_xticks(list(x), labels)
    ax1.set_ylabel("Executions with alert level >= 6 (of 50)")
    ax1.set_ylim(0, 58)
    ax1.set_title("(a) High-level alerts by synthetic class")
    ax1.legend(frameon=False)
    ax1.grid(axis="y", alpha=.2)
    for bars in (bars_base, bars_tuned):
        for bar in bars:
            ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height()+1,
                     f"{int(bar.get_height())}", ha="center", va="bottom", fontsize=9)

    metric_names = ["Precision", "Recall", "F1"]
    base_values = [float(baseline["precision_highlevel"]),
                   float(baseline["recall_highlevel"]),
                   float(baseline["f1_highlevel"])]
    tuned_values = [float(tuned["precision_highlevel"]),
                    float(tuned["recall_highlevel"]),
                    float(tuned["f1_highlevel"])]
    mx = range(len(metric_names))
    mbase = ax2.bar([i - width/2 for i in mx], base_values, width,
                    label="Baseline", color="#555555", edgecolor="black")
    mtuned = ax2.bar([i + width/2 for i in mx], tuned_values, width,
                     label="Tuned", color="#DADADA", edgecolor="black", hatch="///")
    ax2.set_xticks(list(mx), metric_names)
    ax2.set_ylabel("Score")
    ax2.set_ylim(0, 1.12)
    ax2.set_title("(b) High-level classification metrics")
    ax2.legend(frameon=False)
    ax2.grid(axis="y", alpha=.2)
    for bars in (mbase, mtuned):
        for bar in bars:
            ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height()+.015,
                     f"{bar.get_height():.2f}", ha="center", va="bottom", fontsize=9)

    fig.text(.5, .01,
             "Five batches; 100 executions per configuration. Synthetic labels and threshold >=6 only; not field FPR or APT accuracy.",
             ha="center", fontsize=8, color="#8A3C2E")
    fig.subplots_adjust(bottom=.18, wspace=.22)
    save(fig, "Figure_2_Registry_Severity")


def figure3():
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
    save(fig, "Figure_3_Suricata_Composition")

def figure4():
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
    save(fig, "Figure_4_ATTCK_Tag_Occurrences")

def figure5():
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
    save(fig, "Figure_5_T1105_Rule_Provenance")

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
