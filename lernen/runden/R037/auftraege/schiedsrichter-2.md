# Auftrag Schiedsrichter 2, Runde R037

Lies zuerst deine Arbeitsanweisung vollständig: `/home/claude/sifa-werkzeugkoffer/agenten/schiedsrichter.md`

Beurteile diese Arbeitsplätze, jeden für sich:

- `R037-09`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-09.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-09.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-09.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-09.json`
- `R037-10`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-10.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-10.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-10.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-10.json`
- `R037-11`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-11.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-11.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-11.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-11.json`
- `R037-12`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-12.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-12.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-12.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-12.json`
- `R037-13`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-13.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-13.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-13.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-13.json`
- `R037-14`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-14.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-14.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-14.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-14.json`
- `R037-15`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-15.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-15.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-15.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-15.json`
- `R037-16`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-16.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-16.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-16.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-16.json`

Der Sprecher kannte die Liste des Systems nicht und hat die Gefährdungen in eigenen Worten beschrieben. Vergleiche nach Bedeutung.
Jede Gefährdung der Wahrheit bekommt ein Urteil (`nr` zählt ab 1 in der Reihenfolge der Wahrheit). Jeder Eintrag unter `gefaehrdungen` der Systemliste, den du keiner Wahrheit als Treffer zugeordnet hast, kommt unter `zusaetzlich`, mit dem Namen genau wie in der Systemliste.
Prüfe zum Schluss mit: `cd /home/claude/sifa-werkzeugkoffer && node lernen/runde.js pruefen R037 R037-09 R037-10 R037-11 R037-12 R037-13 R037-14 R037-15 R037-16` und bessere nach, bis im Abschnitt Urteil nichts mehr gemeldet wird.

Ändere nichts außer den Urteilsdateien. Benutze nur: Dateien lesen, Dateien schreiben und die hier genannten Befehle. Kein Internet, keine Erinnerungen oder geplanten Aufgaben, keine weiteren Agenten. Antworte am Ende nur mit einer Zeile je Kennung: getroffen, Rückfrage, verfehlt, unbegründet.
