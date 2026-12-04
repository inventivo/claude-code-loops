# Prüft das Aufräumergebnis der Kundenliste gegen REGELN.md.
import csv
import pathlib
import sys

PFLICHT = ["name", "email", "plz"]


def lies(datei):
    with open(datei, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def norm(mail):
    return (mail or "").strip().lower()


fehler = []
for datei in ["kunden_sauber.csv", "nachfragen.csv"]:
    if not pathlib.Path(datei).exists():
        fehler.append(f"{datei} fehlt")
if fehler:
    for f in fehler:
        print("FEHLER:", f)
    print("ERGEBNIS: NICHT OK")
    sys.exit(1)

roh, sauber, nach = lies("kunden.csv"), lies("kunden_sauber.csv"), lies("nachfragen.csv")
kopf = list(roh[0].keys())
for name, daten in [("kunden_sauber.csv", sauber), ("nachfragen.csv", nach)]:
    if daten and list(daten[0].keys()) != kopf:
        fehler.append(f"{name}: Spalten weichen von kunden.csv ab")

gesehen = {}
for z in sauber:
    fehlt = [p for p in PFLICHT if not (z.get(p) or "").strip()]
    if fehlt:
        fehler.append(f"kunden_sauber.csv: {z.get('kundennr')} ohne {', '.join(fehlt)}")
    m = norm(z.get("email"))
    if m and m in gesehen:
        fehler.append(f"Dublette in kunden_sauber.csv: {m} ({gesehen[m]} und {z.get('kundennr')})")
    gesehen[m] = z.get("kundennr")

for z in nach:
    if all((z.get(p) or "").strip() for p in PFLICHT):
        fehler.append(f"nachfragen.csv: {z.get('kundennr')} ist vollständig und gehört in kunden_sauber.csv")


def kennung(z):
    return norm(z.get("email")) or z.get("kundennr")


# Niemand darf verloren gehen: jede E-Mail (ohne E-Mail die Kundennummer) muss wieder auftauchen
da = {kennung(z) for z in sauber + nach} | {z.get("kundennr") for z in sauber + nach}
for z in roh:
    if kennung(z) not in da and z.get("kundennr") not in da:
        fehler.append(f"verloren: {z.get('kundennr')} {z.get('name')}")

for f in fehler:
    print("FEHLER:", f)
print(f"Zeilen: kunden.csv {len(roh)}, kunden_sauber.csv {len(sauber)}, nachfragen.csv {len(nach)}")
print("ERGEBNIS: OK" if not fehler else "ERGEBNIS: NICHT OK")
sys.exit(1 if fehler else 0)
