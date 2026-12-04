# 5 Claude-Code-Loops zum Nachbauen

> **Neu (Dezember 2026): Loop Engineering.** Die 5 Bausteine eines guten Loops an Alltagsbeispielen (Angebot, Shop-Text, Recherche, Kundenliste, Website-Schild) liegen im Ordner [`loop-engineering/`](loop-engineering/), mit den exakt getesteten Aufträgen.

Begleitmaterial zum YouTube-Video „5 Claude-Code-Loops, die du sofort nachbauen kannst“ von Nils Harder.
Alle Befehle unten sind genau so getestet (Claude Code 2.1.336, Modell Haiku, macOS, Dezember 2026).

Das Beispiel ist erfunden: die Kaffeerösterei Bohnenglück mit einem kleinen Shop (`preis.js` rechnet den Bruttopreis
für Zubehör, `preis.test.js` prüft das) und einem Angebot an ein Büro (`angebot.md`, `CHECKLISTE.md`, `FAKTEN.md`).
Namen und Firma sind ausgedacht, Ähnlichkeiten wären Zufall. Die Telefonnummer stammt aus dem Block, den die
Bundesnetzagentur für Filme und Beispiele reserviert („Drama Numbers“), sie ist an niemanden vergeben.

## Vorbereitung

1. Node.js installieren (für `npm test`) und Claude Code aktuell halten (`/goal` gibt es laut Doku ab Version 2.1.139).
2. Dieses Repo herunterladen (grüner Knopf „Code“, dann „Download ZIP“) und den Ordner entpacken.
3. Im Terminal in den Ordner wechseln und `claude --model haiku` starten (so getestet; mit einem anderen Modell
   können Rückfragen und Ablauf abweichen). Beim ersten Start in einem neuen Ordner fragt Claude Code,
   ob du dem Ordner vertraust. Vorausgewählt ist „No, exit“: mit der Pfeiltaste „Yes, I trust this folder“ wählen.
   Erst danach gelten die Einstellungen des Ordners (wichtig für Loop 5).
4. Bevor du einen Loop auf dein eigenes Projekt loslässt: Projektordner einmal kopieren, dann kannst du zurück.

`npm test` ist hier der Testbefehl. In deinem Projekt nimmst du deinen eigenen.

### Reihenfolge und Zurücksetzen

`preis.js` enthält absichtlich Fehler: `npm test` meldet am Anfang `# pass 1` und `# fail 12`.

- Zuerst **Loop 1**: Er repariert `preis.js`, danach sind alle Tests grün.
- **Loop 3** und **Loop 5** brauchen grüne Tests als Ausgangspunkt (der Wächter meldet die Änderung auf Rot, der
  Stop-Hook schickt bei Rot zurück).
- Vor **Loop 5** den Zeitplan aus Loop 4 abschalten (Loop 4, Schritt 6), falls du ihn eingerichtet hast.
- Zurück auf Anfang: ZIP neu entpacken.

## Loop 1: Fehler beheben, bis die Tests grün sind

```
/goal npm test läuft ohne Fehler durch, oder stopp nach 10 Runden
```

- Im normalen Modus fragt Claude vorher, ob es `npm test` starten darf. Ob „nicht mehr fragen“ angeboten wird,
  hängt von der Form des Befehls ab.
- Laut Doku ist die Rundengrenze nur Text im Ziel, eine Bitte an die Prüfung, kein eingebauter Zähler.
- Laut Doku prüft nach jeder Runde ein kleines Modell, ob das Ziel erreicht ist. Das kostet zusätzlich.
- Abbrechen: `/goal clear`.

## Loop 2: Text gegen Checkliste

```
/goal angebot.md erfüllt jeden Punkt aus CHECKLISTE.md (Fakten stehen in FAKTEN.md), oder stopp nach 5 Runden
```

- Ohne `FAKTEN.md` erfindet Claude keine Angaben, sondern fragt nach.
- Die Prüfung sieht nur das Gespräch, sie öffnet keine Dateien. Claude muss im Gespräch zeigen, dass jeder Punkt
  erfüllt ist.

## Loop 3: Wächter

```
/loop 10m prüf, ob npm test grün ist, und sag mir nur Bescheid, wenn sich etwas ändert
```

- Läuft nur, solange Claude Code offen ist, und endet nach 30 Tagen von selbst.
- Schreibt bei jedem Durchgang eine kurze Zeile, auch ohne Änderung.
- Fragt Claude unterwegs um Erlaubnis (z. B. für `npm test`), wartet der Wächter auf deine Antwort. Den ersten
  Durchgang deshalb ansehen.
- Escape stoppt ihn nicht. Stoppen: Claude bitten, `stopp den Loop`.

## Loop 4: Ohne offene Sitzung, mit Grenzen

```
claude -p "Lies preis.js und schreib in NOTIZEN.md drei Verbesserungsvorschläge. Führe keine Befehle aus." --model haiku --max-turns 8 --max-budget-usd 0.50 --permission-mode acceptEdits
```

- `--max-turns` begrenzt die Runden, `--max-budget-usd` die geschätzten Kosten (laut Doku kann der Betrag leicht
  überschritten werden, also etwas niedriger ansetzen).
- `--permission-mode acceptEdits` erlaubt, Dateien anzulegen und zu ändern. Programme wie die Tests startet Claude damit
  nicht ohne Freigabe. Deshalb steht im Auftrag „Führe keine Befehle aus.“, sonst kann Claude in die Rundengrenze laufen (im Test passiert).
- Zu knapp gesetzt endet der Lauf mit `Error: Reached max turns (…)` bzw. `Error: Exceeded USD budget (…)`.

### Zeitplan auf dem Mac: launchd, nicht cron

Mit cron kam im Test nur `Not logged in · Please run /login`. Vermutlich kommt cron auf dem Mac nicht an die
Anmeldung von Claude Code. Mit launchd lief es:

1. Befehl oben zuerst einmal von Hand im Projektordner starten.
2. Im Terminal `which claude` eingeben und den Pfad notieren. Zeigt es einen Alias (`claude: aliased to …`) statt
   eines Pfads, nimm aus `type -a claude` die Zeile mit dem Pfad (z. B. `~/.local/bin/claude`, ausgeschrieben).
3. `vorlagen/claude-notizen.plist` öffnen, `PFAD-ZU-CLAUDE` durch den Pfad und `PROJEKTORDNER` (drei Stellen) durch
   den vollen Pfad deines Projektordners ersetzen. Läuft jeden Morgen um 7:00 (`Hour`, `Minute`).
4. Datei nach `~/Library/LaunchAgents/claude-notizen.plist` kopieren und laden:
   `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/claude-notizen.plist`
5. Nach dem ersten Lauf `claude-zeitplan.log` im Projektordner lesen.
6. Abschalten: `launchctl bootout gui/$(id -u)/claude-notizen` und die Datei in `~/Library/LaunchAgents` löschen.

Hinweise:
- Der Lauf findet nur statt, wenn der Mac um 7:00 an und angemeldet ist. Was im Ruhezustand passiert, habe ich nicht
  getestet.
- Hooks deines Projekts laufen auch in diesem Modus mit, und unter launchd fehlen viele Programme im Suchpfad
  (z. B. `npm`). Richte deshalb im selben Ordner **keinen Stop-Hook aus Loop 5** ein, sonst meldet er rot und
  verbraucht Runden.
- Linux-Server: cron, Windows: Aufgabenplanung (beides nicht getestet).

## Loop 5: Stop-Hook vor dem Fertig

Ein Stop-Hook ist ein Skript, das jedes Mal läuft, wenn Claude eine Antwort beendet. `vorlagen/test-gate.sh` führt
`npm test` aus. Sind die Tests rot, darf Claude nicht aufhören und bekommt die roten Tests zu lesen.

Am einfachsten lässt du Claude den Hook einrichten. `vorlagen/test-gate.sh` und `vorlagen/settings-stop-hook.json`
im Editor öffnen, den Inhalt beider Dateien kopieren, in Claude Code einfügen und als letzte Zeile dazuschreiben:

```
Richte das als Stop-Hook in diesem Projekt ein.
```

Claude legt `.claude/hooks/test-gate.sh` an, macht sie ausführbar und trägt den Hook in `.claude/settings.json` ein
(in einem früheren Test blieben vorhandene Einträge erhalten). Im Test hat Claude dabei viermal um Erlaubnis gefragt (zwei Dateien anlegen, zwei
Probeläufe des Skripts). Lies jede Rückfrage, bevor du zustimmst. Nach einem Neustart von Claude Code ist der Hook
sicher aktiv (so getestet).

Voraussetzung: `jq`. Prüfen mit `jq --version`. Fehlt es, greift die Bremse unten nicht.

Ausprobieren (Tests vorher grün, siehe Loop 1):

```
Ändere in preis.js die Rundung so, dass der Bruttopreis immer auf ganze Euro aufgerundet wird (Math.ceil). Führe selbst keine Tests aus und melde dich danach sofort fertig.
```

Der Stop-Hook schickt Claude mit der Liste der roten Tests zurück.

Bremse und Grenzen:
- Das Skript prüft `stop_hook_active` und schickt Claude deshalb genau einmal zurück. Beim zweiten Versuch lässt es
  durch, auch wenn die Tests noch rot sind.
- Der Hook läuft bei jedem Antwortende, auch nach einfachen Fragen (jedes Mal ein Testlauf).

## Hinweise und Haftung

- Loops kosten mehr als eine einzelne Frage und ändern Dateien. Erst in einer Kopie testen, klein anfangen, die
  ersten Läufe ansehen.
- Ohne Gewähr. Die Beispielrechnung ist keine Steuer- oder Rechtsberatung.
- Inoffiziell, keine Verbindung zu Anthropic. Claude und Claude Code sind Marken von Anthropic.
- Lizenz: MIT, siehe `LICENSE`.
- Doku: https://code.claude.com/docs/en/goal, https://code.claude.com/docs/en/scheduled-tasks,
  https://code.claude.com/docs/en/headless, https://code.claude.com/docs/en/hooks-guide
