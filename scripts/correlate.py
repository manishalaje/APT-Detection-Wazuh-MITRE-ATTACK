#!/usr/bin/env python3
import json
import os
import time
from collections import deque
from datetime import datetime, timezone

SOURCE = "/var/ossec/logs/alerts/alerts.json"
OUTPUT = "/var/ossec/logs/apt-correlation/incidents.jsonl"
WINDOW = 600
MIN_LEVEL = 6

events = deque()
reported = set()

def parse_time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp()

def process_alert(alert):
    rule = alert.get("rule", {})
    agent = alert.get("agent", {})
    level = int(rule.get("level", 0))

    if level < MIN_LEVEL:
        return

    timestamp = parse_time(alert["timestamp"])
    mitre = rule.get("mitre", {})
    techniques = mitre.get("id", [])
    if isinstance(techniques, str):
        techniques = [techniques]

    event = {
        "time": timestamp,
        "agent": agent.get("name", "unknown"),
        "agent_id": agent.get("id", "unknown"),
        "rule_id": rule.get("id", ""),
        "level": level,
        "description": rule.get("description", ""),
        "mitre": techniques
    }

    events.append(event)

    while events and timestamp - events[0]["time"] > WINDOW:
        events.popleft()

    distinct_rules = {e["rule_id"] for e in events}
    distinct_agents = {e["agent_id"] for e in events}
    distinct_techniques = {t for e in events for t in e["mitre"]}

    if len(distinct_rules) < 2:
        return

    if len(distinct_agents) < 2 and len(distinct_techniques) < 2:
        return

    signature = tuple(sorted(distinct_rules))
    if signature in reported:
        return
    reported.add(signature)

    incident = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "window_seconds": WINDOW,
        "incident_type": "Correlated APT activity",
        "agents": sorted({e["agent"] for e in events}),
        "rule_ids": sorted(distinct_rules),
        "mitre_techniques": sorted(distinct_techniques),
        "maximum_severity": max(e["level"] for e in events),
        "events": [
            {k: v for k, v in e.items() if k != "time"}
            for e in events
        ]
    }

    with open(OUTPUT, "a") as out:
        out.write(json.dumps(incident) + "\n")

    print("CORRELATED INCIDENT:", json.dumps(incident), flush=True)

def main():
    print("APT correlation engine started", flush=True)

    with open(SOURCE, "r") as source:
        source.seek(0, os.SEEK_END)

        while True:
            line = source.readline()
            if not line:
                time.sleep(2)
                continue

            try:
                alert = json.loads(line)
                if "rule" in alert and "timestamp" in alert:
                    process_alert(alert)
            except (ValueError, KeyError, TypeError):
                continue

if __name__ == "__main__":
    main()
