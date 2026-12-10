#!/usr/bin/env python3
"""Stop-Hook: Bevor Claude fertig meldet, läuft werkzeuge/pruefen.sh.
Gibt es Meldungen, bekommt Claude sie zurück und arbeitet weiter (Exit-Code 2).
Läuft nur, wenn in website/ oder werkzeuge/ etwas geändert ist, und höchstens
einmal hintereinander (stop_hook_active), damit keine Endlosschleife entsteht."""
import json, os, subprocess, sys

try:
    daten = json.load(sys.stdin)
except Exception:
    daten = {}
if daten.get("stop_hook_active"):
    sys.exit(0)

ordner = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
geaendert = subprocess.run(
    ["git", "status", "--porcelain", "--", "website", "werkzeuge"],
    cwd=ordner, capture_output=True, text=True).stdout.strip()
if not geaendert:
    sys.exit(0)

ergebnis = subprocess.run(["bash", "werkzeuge/pruefen.sh"], cwd=ordner,
                          capture_output=True, text=True)
if ergebnis.returncode != 0:
    meldungen = [z for z in ergebnis.stdout.splitlines() if "entwurf-" not in z]
    if any(z.strip().startswith(("ABWEICHUNG", "FEHLT", "VERALTET", "FEHLER")) for z in meldungen):
        print("pruefen.sh meldet Fehler. Bitte beheben, dann erneut prüfen:\n"
              + "\n".join(meldungen), file=sys.stderr)
        sys.exit(2)
sys.exit(0)
