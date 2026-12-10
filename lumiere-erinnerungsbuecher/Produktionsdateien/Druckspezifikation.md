# Druckspezifikation – „Erzähl mir deine Geschichte.“

Für alle Ausgaben gleich. Alle Druckdateien werden aus `quellcode/build.py` erzeugt und automatisch geprüft
(siehe `QA-Bericht.md`).

## Druck bei Peecho (empfohlen)

Für Peecho gibt es je Ausgabe **eine** Datei: `<Ausgabe>/…_PEECHO_Buchdatei_A5_46-Seiten.pdf`.

| Vorgabe von Peecho | Umsetzung |
|---|---|
| Eine PDF mit Einzelseiten: Vorderdeckel, Innenseiten, Rückdeckel | Seite 1 = Vorderdeckel, Seiten 2–45 = 44 Innenseiten, Seite 46 = Rückdeckel |
| Gerade Seitenzahl (24–298) | **46 Seiten**, wird bei jedem Build geprüft |
| Genau 148 × 210 mm, kein Beschnitt, keine Schnittmarken | MediaBox = TrimBox = 148 × 210 mm |
| Mind. 10 mm Rand, zur Bindung mehr | Text mind. 10 mm vom Rand, Bundsteg 19 mm, Kopfzeile und Seitenzahl 10,6 mm vom Rand |
| RGB, 300 dpi, Schriften eingebettet, PDF/X-4 | PDF/X-4 mit sRGB-OutputIntent, Logo 510–880 ppi, alle Schriften eingebettet, keine Links |
| Innenseiten der Deckel und Vorsatz bleiben weiß | sind nicht in der PDF enthalten |
| Kein Text über die Buchmitte, Bilder über zwei Seiten mit Überlappung | jede Seite steht für sich, es gibt keine doppelseitigen Motive |

**Buchrücken:** Einen bedruckten Rücken mit Titel bietet Peecho nur mit einem **Händlerkonto (Merchant)**.
Mit „Upload & Order“ bleibt der Rücken leer. Die Rückenbreite rechnet Peecho selbst aus. Die Umschläge mit
3,5-mm-Rücken in `umschlag/` sind deshalb nur für klassische Druckereien gedacht.

## Format und Umfang (klassische Druckerei)

| | |
|---|---|
| Endformat | DIN A5 Hochformat, 148 × 210 mm |
| Beschnitt | 3 mm umlaufend (Datenformat 154 × 216 mm), TrimBox und BleedBox sind gesetzt |
| Innenteil | 44 Seiten (11 Bogen à 4 Seiten), Seite 1 = rechte Seite |
| Umschlag | U1 (Vorderseite) und U4 (Rückseite); U2/U3 bleiben unbedruckt (weiß) |
| Satzspiegel | Bundsteg 19 mm, außen 15 mm, oben 17 mm, unten 19 mm |
| Sicherheitsabstand | Auf Cover- und Auftaktseiten mind. 10 mm zwischen Text/Logo und Schnittkante |

## Farbe

| | |
|---|---|
| Dateiformat | PDF/X-4, Ausgabebedingung **FOGRA39** (ISO Coated v2, Profil eingebettet als OutputIntent) |
| Innenteil | 4/4-farbig (Euroskala). Texte und Schreiblinien nur im Schwarzkanal (K), Gold-Akzente C28 M36 Y72 K8 |
| Umschlag | 4/0-farbig. Tiefschwarz C40 M30 Y30 K100 (200 % Farbauftrag), Schrift und Logo weiß ausgespart |
| Schwarze Auftaktseiten | gleiches Tiefschwarz, vollflächig bis in den Beschnitt |
| Rasterbilder | nur das Logo, als Graustufenbild mit 510–880 ppi (Druckfassung des Originals, pixelgleich) |
| Schriften | Cormorant Garamond und Inter, vollständig eingebettet (SIL Open Font License) |
| Illustrationen | Vektorgrafiken, keine Haarlinien unter 0,25 pt |

## Empfehlung Material und Verarbeitung

| | |
|---|---|
| Papier Innenteil | 120 g/m² Naturpapier (ungestrichen, gut beschreibbar mit Kugelschreiber, Fineliner und Füller) |
| Umschlag | 300 g/m² Bilderdruck matt, Mattfolien- oder Soft-Touch-Kaschierung (schützt das Schwarz vor Fingerabdrücken) |
| Bindung Softcover | PUR-Klebebindung; Umschlagdatei mit Rücken liegt in `umschlag/` |
| Bindung Hardcover | Fadenheftung; die Druckerei liefert die Bezugsvorlage (Einschlag, Pappenstärke), U1/U4 aus der Coverdatei |

## Rückenbreite (Softcover)

Die Softcover-Umschläge in `umschlag/` sind mit **3,5 mm Rücken** angelegt: 44 Seiten auf 120 g/m² Naturpapier
plus Umschlagkarton. Die genaue Rückenbreite hängt vom Papiervolumen ab und muss **vor dem Druck mit der Druckerei
abgestimmt** werden. Wenn sie abweicht: in `quellcode/lumiere_buch/config.py` den Wert `RUECKEN_MM` ändern und
`python3 build.py` ausführen. Der Sternenhimmel läuft dann wieder nahtlos über U4, Rücken und U1. Bei 3,5 mm steht
bewusst keine Schrift auf dem Rücken.

## Dateien je Ausgabe

| Datei | Inhalt | Format |
|---|---|---|
| `<Ausgabe>/…_Innenteil_Druck.pdf` | 44 Innenseiten | PDF/X-4, 154 × 216 mm inkl. Beschnitt |
| `<Ausgabe>/…_Cover_Druck.pdf` | Seite 1 = U1, Seite 2 = U4 | PDF/X-4, 154 × 216 mm inkl. Beschnitt |
| `umschlag/…_<Ausgabe>_Softcover-Umschlag_Ruecken-3-5mm_Druck.pdf` | U4, Rücken und U1 als ein Bogen | PDF/X-4, 305,5 × 216 mm inkl. Beschnitt |
| `<Ausgabe>/…_Komplett_Ansicht.pdf` | Ganzes Buch zur Ansicht (sRGB), **nicht für den Druck** | PDF 1.6 |
