#!/usr/bin/env python3
"""Notification-Hook: zeigt auf dem Mac eine Mitteilung, wenn Claude eine Eingabe braucht.
Auf anderen Systemen passiert nichts."""
import json, platform, subprocess, sys

try:
    daten = json.load(sys.stdin)
except Exception:
    daten = {}
if platform.system() == "Darwin":
    text = (daten.get("message") or "Claude braucht eine Eingabe").replace('"', "'")
    subprocess.run(["osascript", "-e",
                    f'display notification "{text}" with title "Claude · studio-aah.de" sound name "Glass"'])
sys.exit(0)
