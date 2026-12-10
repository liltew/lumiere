# Projektwissen: Erinnerungsbücher „Erzähl mir deine Geschichte.“ – Lumière & Co. Paris

Stand: 10.12.2026. Diese Datei fasst zusammen, was bisher entschieden und erledigt ist, damit im Projekt
„Dienstleister für Lumiere“ nahtlos weitergearbeitet werden kann.

## Shop und Produkt

- Onlineshop: **Lumière & Co. Paris**, www.lumiereundco.com (eigene Website, kein Shopify)
- Produkt: Erinnerungsbücher zum Ausfüllen, Kollektion „Erzähl mir deine Geschichte.“
- Format: DIN A5 hochkant (148 × 210 mm), **44 Innenseiten** plus Vorder- und Rückdeckel, keine Leerseiten
- Innenteil farbig (Gold- und Grautöne); die Seiten werden von Hand beschrieben, daher **ungestrichenes Papier**
- Cover: tiefschwarz, weiße Schrift, originales Lumière-&-Co.-Logo (auf der Vorderseite 44,8 mm breit), feiner Sternenhimmel.
  Unter dem Titel steht die Widmung der Ausgabe, z. B. „Für meine Oma“.

## Die 14 Ausgaben

| Nr. | Ausgabe | Vorderseite | Hinweis |
|---|---|---|---|
| 1 | Oma | Für meine Oma | |
| 2 | Opa | Für meinen Opa | |
| 3 | Mama | Für meine Mama | |
| 4 | Papa | Für meinen Papa | |
| 5 | Onkel | Für meinen Onkel | |
| 6 | Tante | Für meine Tante | |
| 7 | Bruder | Für meinen Bruder | |
| 8 | Schwester | Für meine Schwester | |
| 9 | Haustier | Für dich und deinen Liebling | |
| 10 | Paar | Für uns zwei | Titel „Unsere Geschichte.“, wird gemeinsam ausgefüllt (Ansprache „ihr“) |
| 11 | Partnerin | Für meine Liebste | Geschenk für die feste Freundin |
| 12 | Partner | Für meinen Liebsten | Geschenk für den festen Freund |
| 13 | Beste Freundin | Für meine beste Freundin | Freundschaft |
| 14 | Bester Freund | Für meinen besten Freund | Freundschaft |

Aufbau jedes Buches: Titel · Widmung · Einleitung · Inhaltsverzeichnis · Steckbrief · 6 Kapitel (je 1 schwarze
Auftaktseite + 4 Seiten) · 3 Albumseiten · 2 Briefe · 2 Seiten zum Nachdenken · Abschlussseite · Notizen = 44 Seiten.

## Druckdienstleister

**Empfehlung: Peecho** (Vergleich mit Lulu, Gelato und Prodigi). Gründe: A5 mit genau 44 Seiten möglich, ungestrichenes
Papier „Mohawk Superfine Eggshell“, Druck in Europa, kostenlose API, keine Gebühr pro Bestellung, Abrechnung in Euro.
Bevorzugt: **A5 Hardcover**, Alternative: **A5 Softcover (PUR-Bindung)**. Ersatz: **Lulu**.

Laut Peechos Produktseiten (abgerufen am 10.12.2026):

| | Hardcover | Softcover |
|---|---|---|
| Seiten | 24–504 | 20–300 |
| Ungestrichenes Papier in der EU | **120 g/m²** Mohawk Superfine Eggshell Ultrawhite (24–300 S.) | **120 g/m²** Mohawk Superfine Eggshell Ultrawhite (20–300 S.) |
| Weitere Papiere | 200 g/m² glänzend, 150 g/m² glänzend | 150 g/m² glänzend |
| Deckel | 2,5 mm Pappe, matt laminiert | matt laminierter Karton |
| Bindung | PUR | PUR |
| Produktion | 4–6 Werktage | 4–6 Werktage |
| Versand Westeuropa | 2–7 Werktage | 2–7 Werktage |

Achtung: 160 g/m² ungestrichen steht nur in einer FAQ der Softcover-Seite; die Datenblätter nennen für die EU 120 g/m²
(148 g/m² nur USA/Kanada). Das beim Bestellen prüfen.

## Peecho-Dateivorgaben und Umsetzung

Je Ausgabe gibt es **eine** Datei `…_PEECHO_Buchdatei_A5_46-Seiten.pdf`:

- eine PDF mit Einzelseiten: Vorderdeckel, 44 Innenseiten, Rückdeckel = **46 Seiten (gerade Zahl)**
- genau 148 × 210 mm, **kein Beschnitt, keine Schnittmarken**
- mindestens 10 mm Rand (Kopfzeile und Seitenzahl 10,6 mm vom Rand, zur Bindung 19 mm)
- **RGB**, PDF/X-4 (sRGB-OutputIntent), Schriften eingebettet, Logo über 300 dpi, keine Links
- Innenseiten der Deckel und Vorsatz bleiben weiß und sind nicht in der PDF
- kein Text über die Buchmitte, keine doppelseitigen Bilder

**Buchrücken:** Einen bedruckten Rücken mit Titel gibt es bei Peecho nur mit einem **Händlerkonto (Merchant)**.
Mit „Upload & Order“ bleibt der Rücken leer. Die Rückenbreite rechnet Peecho selbst aus.

## Kalkulation (Annahmen)

- 19 % Mehrwertsteuer (ob 7 % für Bücher gilt, mit dem Steuerberater klären)
- ca. 3 % Zahlungsgebühren, Versand im Verkaufspreis enthalten
- Zielpreise zum Prüfen: Softcover 34,90 €, Hardcover 39,90–44,90 €
- Formel Gewinn pro Buch: Verkaufspreis ÷ 1,19 − 3 % vom Verkaufspreis − Druckpreis − Versand
- **Offen:** Druckpreis und Versandkosten aus dem Peecho-Preisrechner (A5, 44 Seiten, Farbe, Deutschland, Menge 1)
  wurden noch nicht abgelesen.

## Offene Punkte

1. Preise im Peecho-Rechner ablesen (Hardcover und Softcover) und die Gewinnrechnung fertigstellen
2. Entscheiden: Händlerkonto für bedruckten Buchrücken?
3. Für Hardcover bei Peecho prüfen, ob die Datei so passt (Peecho erzeugt den Bezug selbst)
4. Texte der 5 neuen Ausgaben (Paar, Partnerin, Partner, Beste Freundin, Bester Freund) gegenlesen
5. Probeexemplar bestellen (Farben, Papier, Schwarz auf dem Cover prüfen)
6. Mehrwertsteuer 7 % oder 19 % mit dem Steuerberater klären

## Quelle aller Dateien

GitHub-Repository `liltew/lumiere`, Branch `claude/sleepy-euler-v04nwc`, Ordner `lumiere-erinnerungsbuecher/`.
Dort liegen zusätzlich die Druckdateien für klassische Druckereien (CMYK/FOGRA39 mit 3 mm Beschnitt, Softcover-Umschläge
mit 3,5 mm Rücken), die Ansichts-PDFs und der Quellcode, mit dem sich alle Dateien neu erzeugen lassen
(`Produktionsdateien/quellcode/build.py`).
