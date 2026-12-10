# Erzähl mir deine Geschichte. – Die Erinnerungsbuch-Kollektion von Lumière & Co. Paris

Vierzehn Erinnerungsbücher zum Ausfüllen, alle im DIN-A5-Hochformat und mit demselben Cover-Design:
tiefschwarz, weiße Schrift, das originale Lumière-&-Co.-Logo und ein feiner Sternenhimmel.
Auf jeder Vorderseite steht unter dem Titel die Widmung der Ausgabe, z. B. „Für meine Oma“.
Jede Ausgabe hat eigene Kapitel, eigene Fragen und eigene kreative Erinnerungsseiten.

| Ordner | Ausgabe | Kapitel |
|---|---|---|
| `Oma/` | Für meine Oma | Wo alles begann · Jung und voller Träume · Die große Liebe · Mutter werden · Oma sein · Was bleibt |
| `Opa/` | Für meinen Opa | Meine Kinderjahre · Jung und voller Pläne · Die Liebe meines Lebens · Vater werden · Arbeit & Leidenschaft · Opa sein |
| `Mama/` | Für meine Mama | Das Mädchen, das ich war · Aufbruch · Zwei Herzen · Mama werden · Mama sein · Was ich dir mitgeben möchte |
| `Papa/` | Für meinen Papa | Der Junge von damals · Jung und frei · Wie alles mit Mama begann · Vater werden · Worauf ich stolz bin · Was ich dir mitgeben möchte |
| `Onkel/` | Für meinen Onkel | Woher ich komme · Wilde Jahre · Mein Weg · Liebe & Freundschaft · Onkel sein · Was ich dir mitgeben möchte |
| `Tante/` | Für meine Tante | Wo ich herkomme · Mein eigener Weg · Liebe & Freundinnen · Was mich ausmacht · Tante sein · Was ich dir mitgeben möchte |
| `Bruder/` | Für meinen Bruder | Unsere Anfänge · Groß werden · Mein Weg · Herzenssachen · Wir zwei · Blick nach vorn |
| `Schwester/` | Für meine Schwester | Wo wir herkommen · Flügge werden · Meine Welt · Herzensmenschen · Wir zwei · Was noch kommt |
| `Haustier/` | Für dich und deinen Liebling (Hund, Katze und andere Tiere) | Wie alles begann · Der erste gemeinsame Tag · Ganz schön eigen · Unser Alltag · Abenteuer & Erinnerungen · Was uns verbindet |
| `Paar/` | Für uns zwei – zum gemeinsamen Ausfüllen (Titel „Unsere Geschichte.“) | Zwei Wege · Wie alles begann · Unsere ersten Male · Unser Alltag · Stürme & Sterne · Unsere Zukunft |
| `Partnerin/` | Für meine Liebste (feste Freundin) | Wo du herkommst · Wer du bist · Wie wir uns fanden · Wir zwei · Was uns stark macht · Unsere Zukunft |
| `Partner/` | Für meinen Liebsten (fester Freund) | Wo du herkommst · Wer du bist · Wie wir uns fanden · Wir zwei · Was uns stark macht · Unsere Zukunft |
| `Beste-Freundin/` | Für meine beste Freundin | Wo du herkommst · Jung und frei · Wie wir uns fanden · Wir zwei · Herzenssachen · Blick nach vorn |
| `Bester-Freund/` | Für meinen besten Freund | Wo du herkommst · Jung und frei · Wie wir uns fanden · Wir zwei · Herzenssachen · Blick nach vorn |

## Dateien je Ausgabe

| Datei | Wofür |
|---|---|
| `…_PEECHO_Buchdatei_A5_46-Seiten.pdf` | **Für Peecho**: eine Datei mit Vorderdeckel, 44 Innenseiten und Rückdeckel (46 Seiten), A5 ohne Beschnitt, RGB, PDF/X-4 |
| `…_Innenteil_Druck.pdf` | **Druckdatei** Innenteil: 44 Seiten, PDF/X-4, FOGRA39, 3 mm Beschnitt |
| `…_Cover_Druck.pdf` | **Coverdatei**: Vorderseite (U1) und Rückseite (U4), PDF/X-4, 3 mm Beschnitt |
| `…_Komplett_Ansicht.pdf` | Das ganze Buch zum Ansehen (Cover + 44 Seiten + Rückseite) in Bildschirmfarben, mit klickbarem Inhaltsverzeichnis und Lesezeichen |

## Weitere Dateien

- `Kollektionsuebersicht.pdf` – alle Ausgaben auf einen Blick (Kapitel, Beispielfragen, Seitenvorschauen, technische Daten)
- `Lumiere-Co-Paris_Erzaehl-mir-deine-Geschichte_Kollektion.zip` – die vollständige Kollektion inklusive aller Produktionsdateien
- `Produktionsdateien/`
  - `umschlag/` – Softcover-Umschläge mit Rücken je Ausgabe
  - `vorschau/` – Cover-Vorderseite und Rückseiten in 300 dpi, Seitenübersichten jeder Ausgabe
  - `illustrationen/` – alle Sternbild-Illustrationen als SVG (für helle und dunkle Untergründe)
  - `assets/` – Originallogo (unverändert) und Druckfassung, Schriften, Farbprofil
  - `quellcode/` – Inhalte und Gestaltung als Code; damit lässt sich jede Datei neu erzeugen
  - `Druckspezifikation.md` – alle Angaben für die Druckerei
  - `QA-Bericht.md` – Ergebnis der automatischen Qualitätskontrolle aller PDFs

## Aufbau jedes Buches (44 Innenseiten)

1. Titelseite · 2. Widmung · 3. Einleitung „Bevor du beginnst“ · 4. Inhaltsverzeichnis mit Seitenzahlen ·
5. Steckbrief mit zwei Fotofeldern · 6–35. sechs Themenkapitel mit je einer schwarzen Auftaktseite und vier Seiten
(Fragen und kreative Erinnerungsseiten) · 36–38. Fotoalbum „Bilder, die bleiben“ · 39–40. zwei Briefseiten ·
41–42. Fragen zum Nachdenken und ein Gedankenspiel · 43. Abschlussseite „Diese Geschichte soll weitererzählt werden“ ·
44. Notizen und Impressum. Dazu kommen Vorder- und Rückseite.

## Neu erzeugen

```bash
pip install weasyprint==70.0 pypdf pillow numpy fonttools   # außerdem poppler-utils (pdftoppm, pdffonts, pdfimages)
cd Produktionsdateien/quellcode
python3 build.py              # alle Ausgaben, Übersicht, Prüfbericht und ZIP
python3 build.py oma papa     # nur einzelne Ausgaben
```

Texte und Fragen stehen in `quellcode/inhalte/<ausgabe>.py`. Maße, Farben und Rückenbreite stehen in
`quellcode/lumiere_buch/config.py`.
