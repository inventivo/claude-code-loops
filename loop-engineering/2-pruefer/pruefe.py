# Zählt die Zeichen von produkttext.md und sucht die drei Pflichtangaben.
import pathlib
import sys

p = pathlib.Path("produkttext.md")
if not p.exists():
    print("FEHLER: produkttext.md fehlt")
    print("ERGEBNIS: NICHT OK")
    sys.exit(1)
t = p.read_text(encoding="utf-8").strip()
fehler = 0
n = len(t)
if n > 300:
    print(f"FEHLER: {n} Zeichen, erlaubt sind höchstens 300")
    fehler = 1
else:
    print(f"ok: {n} Zeichen")
for pflicht in ["500 g", "Brasilien", "ganze Bohne"]:
    if pflicht.lower() in t.lower():
        print(f"ok: {pflicht}")
    else:
        print(f"FEHLER: Pflichtangabe fehlt: {pflicht}")
        fehler = 1
print("ERGEBNIS: OK" if fehler == 0 else "ERGEBNIS: NICHT OK")
sys.exit(fehler)
