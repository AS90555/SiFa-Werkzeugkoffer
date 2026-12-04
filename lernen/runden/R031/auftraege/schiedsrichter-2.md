# Auftrag Schiedsrichter 2, Runde R031

Lies zuerst deine Arbeitsanweisung vollständig: `/home/claude/sifa-werkzeugkoffer/agenten/schiedsrichter.md`

Beurteile diese Arbeitsplätze, jeden für sich:

- `R031-09`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/protokolle/R031-09.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/wahrheit/R031-09.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/system/R031-09.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/urteil/R031-09.json`
- `R031-10`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/protokolle/R031-10.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/wahrheit/R031-10.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/system/R031-10.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/urteil/R031-10.json`
- `R031-11`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/protokolle/R031-11.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/wahrheit/R031-11.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/system/R031-11.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/urteil/R031-11.json`
- `R031-12`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/protokolle/R031-12.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/wahrheit/R031-12.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/system/R031-12.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/urteil/R031-12.json`
- `R031-13`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/protokolle/R031-13.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/wahrheit/R031-13.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/system/R031-13.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/urteil/R031-13.json`
- `R031-14`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/protokolle/R031-14.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/wahrheit/R031-14.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/system/R031-14.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/urteil/R031-14.json`
- `R031-15`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/protokolle/R031-15.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/wahrheit/R031-15.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/system/R031-15.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/urteil/R031-15.json`
- `R031-16`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/protokolle/R031-16.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/wahrheit/R031-16.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/system/R031-16.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R031/urteil/R031-16.json`

Der Sprecher kannte die Liste des Systems nicht und hat die Gefährdungen in eigenen Worten beschrieben. Vergleiche nach Bedeutung.
Jede Gefährdung der Wahrheit bekommt ein Urteil (`nr` zählt ab 1 in der Reihenfolge der Wahrheit). Jeder Eintrag unter `gefaehrdungen` der Systemliste, den du keiner Wahrheit als Treffer zugeordnet hast, kommt unter `zusaetzlich`, mit dem Namen genau wie in der Systemliste.
Prüfe zum Schluss mit: `cd /home/claude/sifa-werkzeugkoffer && node lernen/runde.js pruefen R031 R031-09 R031-10 R031-11 R031-12 R031-13 R031-14 R031-15 R031-16` und bessere nach, bis im Abschnitt Urteil nichts mehr gemeldet wird.

Ändere nichts außer den Urteilsdateien. Benutze nur: Dateien lesen, Dateien schreiben und die hier genannten Befehle. Kein Internet, keine Erinnerungen oder geplanten Aufgaben, keine weiteren Agenten. Antworte am Ende nur mit einer Zeile je Kennung: getroffen, Rückfrage, verfehlt, unbegründet.
