---
paths:
  - "website/**"
  - "werkzeuge/**"
---
# Apple Human Interface Guidelines (HIG) – beim Bauen anwenden
Gilt beim Entwerfen und Bauen jeder Seite (auch Claude Code, Kadence, Figma), nicht erst beim Prüfen. Apples Regeln sind für Apps geschrieben; hier sinngemäß aufs Web übertragen. Kunden-CD bzw. Marke (bei studio-aah.de: `.claude/rules/gestaltung.md`) geht vor. Was Apple nicht wörtlich sagt, ist mit „(bei uns)“ gekennzeichnet.
- **Hierarchie und Layout (H1):** Inhalt nach Wichtigkeit ordnen, das Wichtigste oben und am größten; an klaren Kanten ausrichten, Einrückung nur für Unterordnung; Zusammengehöriges gruppieren; Details schrittweise zeigen (Akkordeon, „Mehr“) statt alles auf einmal; Bedienelemente sichtbar anders als Inhalt (bei uns, bei Apple für Glas-Flächen)
- **Anpassen (H1):** Layout bleibt bei jeder Breite und bei vergrößerter Schrift ruhig und wiedererkennbar; auf allen Breiten dieselben Funktionen, nichts nur am Desktop
- **Schrift (H2, H3):** Apple-Standard 17 pt, Minimum 11 pt → Fließtext bei uns 16–18 px, kleinste Schrift nach Apple 11 pt (Ausnahmen laut `gestaltung.md`); keine dünnen Schnitte (Thin/Light) für Text; Hierarchie über Schnitt, Größe und Farbe; wenige Schriftfamilien (Zahl gibt die Marke vor); auf Textvergrößerung vorbereitet, nichts wird abgeschnitten (bei uns)
- **Farbe (H4, H3):** eine Farbe = eine Bedeutung auf der ganzen Website; nie Farbe allein als Signal; Farbe sparsam und Button-Beschriftung nicht in ähnlicher Farbe wie der Hintergrund (bei uns, bei Apple für Glas-Flächen); Kontrast immer nach WCAG 2.2 AA (4,5:1, großer Text 3:1) – Apple nennt ähnliche Werte
- **Buttons (H5, H3):** Trefferfläche mind. 44×44 pt (Apple-Minimum 28 pt) → bei uns mind. 44×44 px, mit Luft zu Nachbarelementen; sichtbarer gedrückt-Zustand (Apple), dazu Hover und Fokus (bei uns, WCAG 2.4.7); die wahrscheinlichste Aktion als hervorgehobener Button – bei uns genau einer je Ansicht; Vorrang über Stil, nicht über Größe; Löschen nie als Haupt-Button; Beschriftung sagt, was passiert; dauert eine Aktion, zeigt der Button, dass sie läuft
- **Formulare (H6, H7):** nur fragen, was nötig ist; Auswahl statt Freitext, wo möglich; Feldbreite passt zur erwarteten Eingabe; gleiche Abstände zwischen Feldern; Tab-Reihenfolge wie die Leserichtung; Eingaben direkt prüfen; Pflichtfelder vorher klar (Sternchen ist ein Zeichen, nicht nur Farbe)
- **Bewegung (H8, H3):** nur mit Zweck, kurz und präzise; abschaltbar (`prefers-reduced-motion` beachten); keine Animation bei häufigen Klicks; Video und Ton nie automatisch ohne Bedienelemente starten, bei uns nie automatisch mit Ton
- **Haltung (H9):** klar und direkt, Bekanntes nutzen statt Neues erfinden, jedes Detail sorgfältig
- Eigene Tabelle mit Mindestwerten nicht erfinden: Apple nennt kein Abstands-Raster – Abstände kommen aus den festen Werten der Website.

## Herkunft
- Kopie von Teil H des Skills `qualitaetsstandard` (Original in Betrieb: `management/skills/qualitaetsstandard/SKILL.md`), Stand 04.12.2026. Ändert sich der Skill, diese Datei mitziehen.
- Quellen: Apple Human Interface Guidelines https://developer.apple.com/design/human-interface-guidelines/ (Seiten Layout, Typography, Accessibility, Color, Buttons, Entering data, Text fields, Motion, Design principles); gelesen über die Abschrift in github.com/dickwu/apple-design-skill (references/hig).
- Vorrang: `gestaltung.md` (Marke) vor dieser Datei; Barrierefreiheit (WCAG 2.2 AA) gilt immer.
