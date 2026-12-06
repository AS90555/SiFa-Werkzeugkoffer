# Auftrag Schiedsrichter 1, Runde R037

Lies zuerst deine Arbeitsanweisung vollständig: `/home/claude/sifa-werkzeugkoffer/agenten/schiedsrichter.md`

Beurteile diese Arbeitsplätze, jeden für sich:

- `R037-01`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-01.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-01.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-01.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-01.json`
- `R037-02`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-02.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-02.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-02.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-02.json`
- `R037-03`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-03.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-03.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-03.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-03.json`
- `R037-04`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-04.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-04.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-04.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-04.json`
- `R037-05`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-05.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-05.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-05.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-05.json`
- `R037-06`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-06.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-06.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-06.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-06.json`
- `R037-07`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-07.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-07.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-07.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-07.json`
- `R037-08`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/protokolle/R037-08.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/wahrheit/R037-08.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/system/R037-08.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R037/urteil/R037-08.json`

Der Sprecher kannte die Liste des Systems nicht und hat die Gefährdungen in eigenen Worten beschrieben. Vergleiche nach Bedeutung.
Jede Gefährdung der Wahrheit bekommt ein Urteil (`nr` zählt ab 1 in der Reihenfolge der Wahrheit). Jeder Eintrag unter `gefaehrdungen` der Systemliste, den du keiner Wahrheit als Treffer zugeordnet hast, kommt unter `zusaetzlich`, mit dem Namen genau wie in der Systemliste.
Prüfe zum Schluss mit: `cd /home/claude/sifa-werkzeugkoffer && node lernen/runde.js pruefen R037 R037-01 R037-02 R037-03 R037-04 R037-05 R037-06 R037-07 R037-08` und bessere nach, bis im Abschnitt Urteil nichts mehr gemeldet wird.

Ändere nichts außer den Urteilsdateien. Benutze nur: Dateien lesen, Dateien schreiben und die hier genannten Befehle. Kein Internet, keine Erinnerungen oder geplanten Aufgaben, keine weiteren Agenten. Antworte am Ende nur mit einer Zeile je Kennung: getroffen, Rückfrage, verfehlt, unbegründet.
