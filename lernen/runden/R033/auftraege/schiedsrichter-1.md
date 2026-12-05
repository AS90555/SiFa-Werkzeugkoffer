# Auftrag Schiedsrichter 1, Runde R033

Lies zuerst deine Arbeitsanweisung vollständig: `/home/claude/sifa-werkzeugkoffer/agenten/schiedsrichter.md`

Beurteile diese Arbeitsplätze, jeden für sich:

- `R033-01`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/protokolle/R033-01.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/wahrheit/R033-01.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/system/R033-01.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/urteil/R033-01.json`
- `R033-02`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/protokolle/R033-02.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/wahrheit/R033-02.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/system/R033-02.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/urteil/R033-02.json`
- `R033-03`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/protokolle/R033-03.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/wahrheit/R033-03.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/system/R033-03.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/urteil/R033-03.json`
- `R033-04`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/protokolle/R033-04.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/wahrheit/R033-04.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/system/R033-04.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/urteil/R033-04.json`
- `R033-05`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/protokolle/R033-05.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/wahrheit/R033-05.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/system/R033-05.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/urteil/R033-05.json`
- `R033-06`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/protokolle/R033-06.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/wahrheit/R033-06.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/system/R033-06.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/urteil/R033-06.json`
- `R033-07`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/protokolle/R033-07.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/wahrheit/R033-07.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/system/R033-07.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/urteil/R033-07.json`
- `R033-08`: Protokoll `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/protokolle/R033-08.md`, Wahrheit `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/wahrheit/R033-08.json`, Systemliste `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/system/R033-08.json` → Urteil `/home/claude/sifa-werkzeugkoffer/lernen/runden/R033/urteil/R033-08.json`

Der Sprecher kannte die Liste des Systems nicht und hat die Gefährdungen in eigenen Worten beschrieben. Vergleiche nach Bedeutung.
Jede Gefährdung der Wahrheit bekommt ein Urteil (`nr` zählt ab 1 in der Reihenfolge der Wahrheit). Jeder Eintrag unter `gefaehrdungen` der Systemliste, den du keiner Wahrheit als Treffer zugeordnet hast, kommt unter `zusaetzlich`, mit dem Namen genau wie in der Systemliste.
Prüfe zum Schluss mit: `cd /home/claude/sifa-werkzeugkoffer && node lernen/runde.js pruefen R033 R033-01 R033-02 R033-03 R033-04 R033-05 R033-06 R033-07 R033-08` und bessere nach, bis im Abschnitt Urteil nichts mehr gemeldet wird.

Ändere nichts außer den Urteilsdateien. Benutze nur: Dateien lesen, Dateien schreiben und die hier genannten Befehle. Kein Internet, keine Erinnerungen oder geplanten Aufgaben, keine weiteren Agenten. Antworte am Ende nur mit einer Zeile je Kennung: getroffen, Rückfrage, verfehlt, unbegründet.
