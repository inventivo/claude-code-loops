# Prüft jede Behauptung in recherche.md: Hat sie einen Link, und lässt sich der Link öffnen (HTTP 200)?
import re
import sys
import urllib.error
import urllib.request

fehler = 0
zeilen = [z for z in open("recherche.md", encoding="utf-8") if z.startswith("- ")]
for nr, zeile in enumerate(zeilen, 1):
    m = re.search(r"https?://[^\s)>]+", zeile)
    if not m:
        print(f"FEHLT: Behauptung {nr} hat keinen Link")
        fehler = 1
        continue
    url = m.group(0)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Linkpruefung Bohnenglueck/1.0"})
        code = urllib.request.urlopen(req, timeout=20).status
    except urllib.error.HTTPError as e:
        code = e.code
    except Exception as e:
        code = type(e).__name__
    if code == 200:
        print(f"ok: Behauptung {nr} ({code}) {url}")
    else:
        print(f"TOT: Behauptung {nr} liefert {code}: {url}")
        fehler = 1
print("ERGEBNIS: OK" if fehler == 0 else "ERGEBNIS: NICHT OK")
sys.exit(fehler)
