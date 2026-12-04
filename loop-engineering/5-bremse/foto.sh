#!/bin/bash
# Macht ein Bildschirmfoto von schild.html in Handybreite (390 x 844) nach foto.png.
# Chrome rechnet headless mit mindestens 500 px Fensterbreite. Darum steckt das Schild in einem 390 px breiten Rahmen,
# das Foto wird danach mittig auf 390 px zugeschnitten (sips schneidet mittig, darum 55 px Rand links).
cd "$(dirname "$0")" || exit 1
[ -f schild.html ] || { echo "schild.html fehlt"; exit 1; }
printf '%s' '<html><body style="margin:0"><iframe src="schild.html" style="width:390px;height:844px;border:0;display:block;margin-left:55px"></iframe></body></html>' > .rahmen.html
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
  --window-size=500,844 --screenshot="$PWD/foto.png" "file://$PWD/.rahmen.html" >/dev/null 2>&1
rm -f .rahmen.html
[ -f foto.png ] || { echo "Bildschirmfoto fehlgeschlagen"; exit 1; }
sips -c 844 390 foto.png >/dev/null 2>&1
echo "foto.png erstellt (390 x 844)"
