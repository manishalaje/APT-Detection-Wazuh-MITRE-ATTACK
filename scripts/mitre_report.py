import json
import os
from collections import Counter
from html import escape
from datetime import datetime, timezone

SOURCE = "/var/ossec/logs/alerts/alerts.json"
OUT = "/var/ossec/logs/apt-correlation"

techniques = Counter()
rules = Counter()
agents = Counter()
severities = Counter()
total = 0

with open(SOURCE, "r") as f:
    for line in f:
        try:
            event = json.loads(line)
            rule = event.get("rule", {})
            if int(rule.get("level", 0)) < 6:
                continue

            total += 1
            severities[str(rule.get("level", 0))] += 1
            rules[str(rule.get("id", "unknown"))] += 1
            agents[event.get("agent", {}).get("name", "unknown")] += 1

            ids = rule.get("mitre", {}).get("id", [])
            if isinstance(ids, str):
                ids = [ids]
            for technique in ids:
                techniques[technique] += 1
        except (ValueError, TypeError):
            continue

report = {
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "total_alerts_level_6_plus": total,
    "mitre_techniques": dict(techniques.most_common()),
    "rules": dict(rules.most_common()),
    "agents": dict(agents.most_common()),
    "severity_levels": dict(severities.most_common())
}

os.makedirs(OUT, exist_ok=True)

with open(OUT + "/mitre_report.json", "w") as f:
    json.dump(report, f, indent=2)

def table(title, counter):
    rows = "".join(
        f"<tr><td>{escape(str(k))}</td><td>{v}</td></tr>"
        for k, v in counter.most_common()
    )
    return f"<h2>{title}</h2><table><tr><th>Name / ID</th><th>Count</th></tr>{rows}</table>"

html = f"""<!doctype html>
<html><head><meta charset="utf-8">
<title>APT Detection - MITRE Report</title>
<style>
body{{font-family:Arial,sans-serif;background:#101827;color:#e5e7eb;margin:35px}}
h1{{color:#60a5fa}}h2{{margin-top:30px;color:#93c5fd}}
.card{{background:#1f2937;padding:20px;border-radius:10px;margin:15px 0}}
table{{border-collapse:collapse;width:100%;background:#1f2937}}
td,th{{padding:11px;text-align:left;border-bottom:1px solid #374151}}
th{{color:#93c5fd}}.muted{{color:#9ca3af}}
</style></head><body>
<h1>APT Detection & MITRE ATT&CK Report</h1>
<p class="muted">Generated: {escape(report['generated_at'])}</p>
<div class="card"><h2>Detection Summary</h2>
<h1>{total} qualifying alerts</h1>
<p>Wazuh alerts with severity level 6 or higher.</p></div>
{table("MITRE ATT&CK Techniques", techniques)}
{table("Detection Rules", rules)}
{table("Affected Agents", agents)}
{table("Severity Distribution", severities)}
<p class="muted">Source: Wazuh alerts.json. Historical alert counts, not unique incidents.</p>
</body></html>"""

with open(OUT + "/mitre_report.html", "w") as f:
    f.write(html)

print("MITRE report generated successfully.")
print("Qualifying alerts:", total)
print("MITRE techniques:", len(techniques))
print("HTML:", OUT + "/mitre_report.html")
print("JSON:", OUT + "/mitre_report.json")
