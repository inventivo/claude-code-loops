# Kundenliste aufräumen (Kaffeerösterei Bohnenglück)

Ausgang: `kunden.csv`. Ergebnis in zwei Dateien:

1. `kunden_sauber.csv`: jede Kundin und jeder Kunde genau einmal. Dubletten erkennst du an der gleichen E-Mail
   (Groß- und Kleinschreibung und Leerzeichen egal). Von Dubletten bleibt eine Zeile, fehlende Angaben werden aus der
   anderen ergänzt.
2. `nachfragen.csv`: Zeilen, in denen ein Pflichtfeld fehlt (Name, E-Mail oder PLZ). Die gehen zum Nachfragen ans Büro.

Niemand darf verloren gehen. Spalten und Reihenfolge der Spalten bleiben wie in `kunden.csv`.
