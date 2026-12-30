# Baut website/blog/was-kostet-eine-website/index.html (Reihe „Website-Fragen“, Teil 1) mit dem gemeinsamen Baustein werkzeuge/blog/beitrag.py.
# Texte nur in was-kostet-eine-website-inhalt.html und in der FAQ unten ändern. Schema: werkzeuge/blog/schema-blogbeitrag.md
# Aufruf im Repository-Ordner: python3 werkzeuge/blog/was-kostet-eine-website.py
import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from beitrag import bauen

faq=[
("Was kostet ein Onepager?",
 "Ein Onepager kostet bei STUDIO AAH! ab 2.450 € netto, mit Texten, Bildern und Launch. Marktüblich sind bei Agenturen 1.500 bis 4.000 € netto laut SELLWERK (August 2026) und 1.800 bis 3.000 € laut Evolix Media (September 2026). Freelancer:innen verlangen laut Evolix Media 1.000 bis 2.150 €."),
("Was kostet eine Website bei einer Agentur?",
 "SELLWERK und EXPERTE.de nennen für Agenturen Richtwerte zwischen 1.500 und 25.000 €. Für 5 bis 10 Unterseiten gibt SELLWERK im August 2026 3.500 bis 8.000 € netto an. Bei STUDIO AAH! beginnt eine Website mit 10 Unterseiten bei 4.350 € netto."),
("Was kostet eine Website im Monat?",
 "Hosting und .de-Domain kosten für eine kleine WordPress-Website rund 3 bis 26 € netto im Monat (Preise von sieben Anbietern, Stand 30.12.2026). Mit Wartung durch STUDIO AAH! sind es rund 48 bis 71 €. Kostenpflichtige Lizenzen und inhaltliche Änderungen kommen dazu, Änderungen kosten 50–85 € netto pro Stunde, je nach Unternehmensgröße."),
("Was kostet das Hosting einer Website?",
 "Das Hosting einer kleinen WordPress-Firmenwebsite kostet bei sieben verglichenen Anbietern regulär etwa 4 bis 29 € im Monat, inklusive Mehrwertsteuer (Stand 30.12.2026). Eine .de-Domain ist bei einigen Paketen enthalten, sonst kostet sie etwa 5 bis 22 € im Jahr. Einstiegsangebote sind günstiger, gelten aber nur befristet."),
("Wie lange dauert es, eine Website erstellen zu lassen?",
 "Ein Onepager dauert bei STUDIO AAH! etwa 4 bis 6 Wochen. Eine Website mit mehreren Unterseiten dauert etwa 3 bis 4 Monate, je nach Umfang bis zu 6 Monate. Wie schnell es geht, hängt auch davon ab, wie zügig Texte, Bilder und Feedback vorliegen."),
("Was kostet eine zusätzliche Unterseite?",
 "Bei STUDIO AAH! kostet jede Unterseite 190 € mit Texten und Bildern, dazu kommt der Basispreis ab 2.450 €. Eine Website mit 10 Unterseiten kostet damit ab 4.350 € netto, Launch eingerechnet."),
("Was kostet eine mehrsprachige Website?",
 "Jede weitere Sprache kostet 30 % des Website-Preises. Die Übersetzung lieferst du. Eine zweisprachige Website mit 6 Unterseiten kostet damit ab 4.667 € netto, Launch eingerechnet."),
("Erfahre ich den Preis für eine Website schon vor dem ersten Gespräch?",
 "Ja. STUDIO AAH! in Leipzig veröffentlicht die Einstiegspreise für Websites: ab 2.450 € netto, dazu 190 € je Unterseite. Im Kostenrechner auf der Website stellst du dir einen unverbindlichen Kostenvoranschlag zusammen. Den Festpreis erhältst du nach einem kostenlosen Erstgespräch."),
("Muss ich alles auf einmal bezahlen?",
 "Nein. Größere Projekte zahlst du bei STUDIO AAH! in drei Raten: bei Start, nach Freigabe des Konzepts und beim Go-live."),
("Lohnt sich ein Relaunch oder reicht eine Überarbeitung?",
 "Eine Überarbeitung reicht, wenn Marke, Angebot, Technik und Seitenstruktur noch passen und es um einzelne Seiten, Texte oder die Sichtbarkeit geht. Ein Relaunch lohnt sich, wenn sich Angebot oder Marke verändert haben, die Seite auf dem Handy schlecht funktioniert oder die Technik veraltet ist. Beim Relaunch müssen alte Adressen auf die neuen Seiten weiterleiten."),
]

bauen('was-kostet-eine-website',
      titel='Was kostet eine Website 2027? Preise einmalig und im Monat',
      h1='Was kostet eine Website – und wie lange dauert sie?',
      beschr='Onepager ab 2.450 € netto, Website mit 10 Unterseiten ab 4.350 €. Mit marktüblichen Preisen von Agentur und Freelancer, Hosting und Kosten pro Monat.',
      datum='2026-10-13', geaendert='2026-12-30',
      bild='blog-geld-und-zeit.webp', og_bild='blog-geld-und-zeit-og.jpg',
      og_alt='Titel „Was kostet eine Website – und wie lange dauert sie?“ neben einer Figur aus Bauhaus-Grundformen mit blauem Modul und einer Uhr.',
      keywords=["Website Kosten", "Was kostet eine Website", "Website erstellen lassen Dauer", "laufende Kosten Website", "Website Kosten Agentur", "Website Hosting Kosten", "Homepage Kosten", "Onepager Kosten", "Relaunch", "Webdesign Leipzig"],
      faq=faq, reihe='website-fragen', teil=1,
      about=["Website-Kosten", "Webdesign", "Hosting"])
