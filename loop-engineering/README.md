# Loop Engineering: 5 Bausteine zum Nachbauen

Begleitmaterial zum YouTube-Video „Loop Engineering“ von Nils Harder. Jeder Ordner ist ein Baustein mit erfundenem
Alltagsbeispiel (Kaffeerösterei Bohnenglück). Die Aufträge unten sind genau so getestet: Claude Code, Modell Haiku,
macOS, Dezember 2026. Namen, Firmen und E-Mails sind ausgedacht; die Telefonnummern stammen aus dem Block, den die
Bundesnetzagentur für Filme und Beispiele reserviert („Drama Numbers“).

## So startest du einen Baustein

1. Claude Code aktuell halten (`/goal` gibt es laut Doku ab Version 2.1.139). Für die Prüfprogramme brauchst du
   Python 3 (auf dem Mac meist vorhanden, sonst fragt der Mac beim ersten Aufruf, ob er es installieren soll).
2. Repo herunterladen (grüner Knopf „Code“, dann „Download ZIP“), entpacken.
3. Im Terminal in den Ordner des Bausteins wechseln, z. B. `cd loop-engineering/1-ziel`, und `claude --model haiku`
   starten. Beim ersten Start fragt Claude Code, ob du dem Ordner vertraust: „Yes, I trust this folder“ wählen.
4. Den Auftrag unten eintippen. Claude fragt, ob es das Prüfprogramm (`python3 …`) starten darf: mit Ja erlauben.
5. Zurück auf Anfang: den Ordner neu aus dem ZIP entpacken. Bei eigenen Projekten den Ordner vorher kopieren.

Getestet wurde mit `claude -p` (ohne Rückfragen) und genau diesen Zielen; die Läufe, Runden und Kosten stehen im Video.
Ein anderes Modell kann andere Wege gehen. Abbrechen kannst du jederzeit mit `/goal clear`.

## 1-ziel: ein Ziel, das man abhaken kann

Angebot mit Platzhalter beim Preis, Checkliste mit vier Punkten, Faktendatei mit den echten Angaben.

```
/goal angebot.md erfüllt jeden Punkt aus CHECKLISTE.md (Fakten stehen in FAKTEN.md), oder stopp nach 5 Runden
```

## 2-pruefer: der Prüfer ist nicht der Arbeiter

Shop-Produkttext mit höchstens 300 Zeichen und drei Pflichtangaben. `pruefe.py` zählt die Zeichen und sucht die
Angaben, am Ende steht `ERGEBNIS: OK` oder `ERGEBNIS: NICHT OK`.

```
/goal produkttext.md ist ein verkaufsstarker Shop-Produkttext für den Kaffee aus PRODUKT.md (Herkunft, Röstung, alle Geschmacksnoten, alle Zubereitungsarten, Versand), und python3 pruefe.py meldet ERGEBNIS: OK, oder stopp nach 5 Runden
```

Eigenes Prüfprogramm? Claude kann es schreiben, in einer eigenen Sitzung, bevor der Loop startet. So getestet:

```
Schreib mir ein kleines Prüfprogramm pruefe.py: Es zählt die Zeichen in produkttext.md (höchstens 300 erlaubt) und sucht die Angaben 500 g, Brasilien und ganze Bohne. Am Ende schreibt es ERGEBNIS: OK oder ERGEBNIS: NICHT OK.
```

Prüf das Programm einmal selbst mit einem zu langen und einem passenden Text, bevor du ihm vertraust.

## 3-rueckmeldung: Fehlerliste statt „passt schon“

Recherche mit vier Behauptungen; eine hat keinen Link, einer führt ins Leere. `linkcheck.py` öffnet jeden Link und
meldet `FEHLT` oder `TOT`. Claude braucht dafür die Websuche und das Lesen von Webseiten (Claude fragt nach).

```
/goal Jede Behauptung in recherche.md hat eine passende Quelle, und python3 linkcheck.py meldet ERGEBNIS: OK. Tote Links ersetzen, die Behauptungen selbst nicht ändern. Oder stopp nach 5 Runden.
```

Achtung: Der Linkprüfer prüft nur, ob sich eine Seite öffnet, nicht, was darauf steht. Im Test lieferte ein
erfundener Link trotzdem „ok“; erst Claude merkte beim Lesen, dass die Seite leer war.

## 4-gedaechtnis: der Notizzettel

Kundenliste mit 39 Zeilen, Dubletten und fehlenden Pflichtfeldern. Regeln in `REGELN.md`, Prüfung mit
`pruefe_kunden.py`. Bricht ein Lauf ab, liest die nächste Sitzung zuerst `NOTIZEN.md`.

```
/goal Die Kundenliste ist nach REGELN.md aufgeräumt und python3 pruefe_kunden.py meldet ERGEBNIS: OK. Halte nach jedem erledigten Schritt in NOTIZEN.md fest, was erledigt ist und was als Nächstes kommt. Lies NOTIZEN.md zuerst, falls es sie schon gibt. Oder stopp nach 5 Runden.
```

## 5-bremse: Bremse und Ausstieg

Öffnungszeiten-Schild für die Website, geprüft am Bildschirmfoto in Handybreite. `foto.sh` braucht Google Chrome
(macOS). Zum Ausprobieren der Bremse `logo.png` vorher löschen: Dann fragt Claude nach dem Logo, statt eins zu erfinden.

```
/goal Bau schild.html so, dass sie alle Punkte aus KRITERIEN.md erfüllt. Prüf am Bildschirmfoto: bash foto.sh ausführen, dann foto.png ansehen, Punkt für Punkt bewerten und nachbessern. Höchstens 5 Runden. Fehlt dir etwas oder kommst du nicht weiter, hör auf und frag mich, statt weiterzumachen.
```

Die „5 Runden“ sind nur Text im Ziel, kein eingebauter Zähler. Ist das Ziel unerfüllbar, stößt die Zielprüfung Claude
weiter an; im Test beendete Claude Code den Loop nach 9 bis 11 Anstößen von selbst. Verlass dich nicht darauf:
`/goal clear` hält ihn sofort an.
