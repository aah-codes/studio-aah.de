---
paths:
  - "website/**"
  - "werkzeuge/**"
---
# Apple Human Interface Guidelines (HIG) – beim Bauen anwenden
Gilt beim Entwerfen und Bauen jeder Seite (auch Claude Code, Kadence, Figma), nicht erst beim Prüfen. Apples Regeln sind für Apps geschrieben; hier sinngemäß aufs Web übertragen. Kunden-CD geht vor.
- **Hierarchie und Layout (H1):** Inhalt nach Wichtigkeit ordnen, das Wichtigste oben und am größten; an klaren Kanten ausrichten, Einrückung nur für Unterordnung; Zusammengehöriges gruppieren; Details schrittweise zeigen (Akkordeon, „Mehr“) statt alles auf einmal; Bedienelemente sichtbar anders als Inhalt
- **Anpassen (H1):** Layout bleibt bei jeder Breite und bei vergrößerter Schrift ruhig und wiedererkennbar; auf allen Breiten dieselben Funktionen, nichts nur am Desktop
- **Schrift (H2, H3):** Apple-Standard 17 pt, Minimum 11 pt → Fließtext bei uns 16–18 px, nichts unter 12 px; keine dünnen Schnitte (Thin/Light) für Text; Hierarchie über Schnitt, Größe und Farbe; höchstens zwei Schriftfamilien; Text wird beim Vergrößern nicht abgeschnitten
- **Farbe (H4, H3):** eine Farbe = eine Bedeutung auf der ganzen Website; nie Farbe allein als Signal; Farbe sparsam; Knopfbeschriftung nie in ähnlicher Farbe wie der Hintergrund; Kontrast nach Apple wie WCAG: Text bis 17 pt 4,5:1, ab 18 pt oder fett 3:1
- **Knöpfe (H5, H3):** Trefferfläche mind. 44×44 pt (Apple-Minimum 28 pt) → bei uns mind. 44×44 px, mit Luft zu Nachbarelementen; jeder Knopf hat sichtbare Zustände (Hover, gedrückt, Fokus); je Ansicht genau ein hervorgehobener Knopf für die wahrscheinlichste Aktion; Vorrang über Stil, nicht über Größe; Löschen/Abbrechen nie als Hauptknopf; Beschriftung sagt, was passiert; dauert eine Aktion, zeigt der Knopf, dass sie läuft
- **Formulare (H6, H7):** nur fragen, was nötig ist; Auswahl statt Freitext, wo möglich; Feldbreite passt zur erwarteten Eingabe; gleiche Abstände zwischen Feldern; Tab-Reihenfolge wie die Leserichtung; Eingaben direkt prüfen; Pflichtfelder vorher klar
- **Bewegung (H8, H3):** nur mit Zweck, kurz und präzise; abschaltbar (`prefers-reduced-motion` beachten); keine Animation bei häufigen Klicks; Video und Ton nie automatisch mit Ton, immer mit Bedienung
- **Haltung (H9):** klar und direkt, Bekanntes nutzen statt Neues erfinden, jedes Detail sorgfältig
- Eigene Tabelle mit Mindestwerten nicht erfinden: Apple nennt kein Abstands-Raster – Abstände kommen aus Teil A (Kadence-/Theme-Werte).

## Herkunft
- Kopie von Teil H des Skills `qualitaetsstandard` (Original in Betrieb: `management/skills/qualitaetsstandard/SKILL.md`), Stand 04.12.2026. Ändert sich der Skill, diese Datei mitziehen.
- Quellen: Apple Human Interface Guidelines https://developer.apple.com/design/human-interface-guidelines/ (Seiten Layout, Typography, Accessibility, Color, Buttons, Entering data, Text fields, Motion, Design principles); gelesen über die Abschrift in github.com/dickwu/apple-design-skill (references/hig).
- Vorrang: `gestaltung.md` (Marke) vor dieser Datei; Barrierefreiheit (WCAG 2.2 AA) gilt immer.
