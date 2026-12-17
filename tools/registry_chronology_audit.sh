#!/usr/bin/env bash
# Read-only evidence collection for the December 15, 2026 registry experiment.
# Run on the Ubuntu Wazuh manager: sudo bash registry_chronology_audit.sh
set -u
OUT="${HOME}/jisa_registry_chronology_audit_$(date -u +%Y%m%dT%H%M%SZ).txt"
START="2026-12-15 16:20:00 UTC"
END="2026-12-15 17:05:00 UTC"

{
  echo "JISA registry experiment chronology audit"
  echo "Generated UTC: $(date -u --iso-8601=seconds)"
  echo "Window: ${START} to ${END}"
  echo
  echo "[1] Current Wazuh rule file metadata (current state only; not historical proof)"
  RULE="/var/ossec/etc/rules/local_rules.xml"
  if sudo test -f "$RULE"; then
    sudo stat -c 'path=%n size=%s mtime=%y' "$RULE"
    sudo sha256sum "$RULE"
  else
    echo "Not found: $RULE"
  fi
  echo
  echo "[2] Candidate backup/config filenames and hashes (file contents are not copied)"
  for DIR in /root /home /opt /tmp /var/ossec/etc/rules /var/ossec/etc; do
    [ -d "$DIR" ] || continue
    sudo find "$DIR" -maxdepth 5 -type f \
      \( -iname '*APTBAS*' -o -iname '*APTEXP*' -o -iname '*local_rules*.xml*' -o -iname '*registry*rule*' \) \
      -print 2>/dev/null
  done | sort -u | while IFS= read -r FILE; do
    [ -n "$FILE" ] || continue
    sudo stat -c 'path=%n size=%s mtime=%y' "$FILE" 2>/dev/null || true
    sudo sha256sum "$FILE" 2>/dev/null || true
  done
  echo
  echo "[3] Wazuh manager journal messages in the manifest time window"
  if command -v journalctl >/dev/null 2>&1; then
    sudo journalctl -u wazuh-manager --since "$START" --until "$END" --no-pager 2>/dev/null \
      | grep -Ei 'rules|local_rules|analysisd|reload|restart|configuration|started|stopped' \
      | sed -E 's/(password|token|api[_-]?key)([=: ]+)[^ ]+/\1\2[REDACTED]/Ig' \
      || echo "No matching journal messages, or journal unavailable."
  else
    echo "journalctl unavailable"
  fi
  echo
  echo "[4] Wazuh ossec.log messages in the manifest time window"
  LOG="/var/ossec/logs/ossec.log"
  if sudo test -f "$LOG"; then
    sudo grep -E '2026/12/15 (16:2[0-9]|16:3[0-9]|16:4[0-9]|16:5[0-9]|17:0[0-5])' "$LOG" \
      | grep -Ei 'rules|local_rules|analysisd|reload|restart|configuration|started|stopped' \
      | sed -E 's/(password|token|api[_-]?key)([=: ]+)[^ ]+/\1\2[REDACTED]/Ig' \
      || echo "No matching ossec.log messages in this UTC window."
  else
    echo "Not found: $LOG"
  fi
  echo
  echo "[5] Shell-history match counts only (commands are not printed)"
  for HIST in /root/.bash_history /root/.zsh_history /home/*/.bash_history /home/*/.zsh_history; do
    [ -f "$HIST" ] || continue
    COUNT=$(sudo grep -Eic 'APTBAS|APTEXP|local_rules\.xml|wazuh-analysisd|restart wazuh-manager|reload.*rules' "$HIST" 2>/dev/null || true)
    printf '%s: %s matching lines\n' "$HIST" "${COUNT:-0}"
  done
  echo
  echo "[6] Known manifest creation times"
  echo "Baseline-labelled first case: 2026-12-15 22:11:34.1042330 +05:30 (16:41:34.1042330 UTC)"
  echo "Tuned-labelled first case:    2026-12-15 21:54:41.1504568 +05:30 (16:24:41.1504568 UTC)"
  echo "Tuned-labelled timestamps precede baseline-labelled timestamps by 16m52.9537762s."
  echo "A manifest timestamp alone does not prove when a rule configuration was active."
  echo
  echo "[7] Interpretation"
  echo "This report is read-only evidence collection. Current file hashes cannot prove historical file state."
  echo "A chronology conclusion requires timestamped historical rule copies, shell/automation logs,"
  echo "or service logs that tie a specific SHA-256 to each manifest run."
  echo "Inspect and redact this report before sharing it; paths and service messages may reveal local details."
} 2>&1 | tee "$OUT"

echo
echo "Saved: $OUT"
