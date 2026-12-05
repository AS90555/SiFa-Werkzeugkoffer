# Auftrag Sprecher 2, Runde R032

Lies zuerst deine Arbeitsanweisung vollständig: `/home/claude/sifa-werkzeugkoffer/agenten/sprecher.md`

Deine Aufträge:

- Kennung `R032-05`: Branche „Metall, Werkzeugmaschinenbau“, Bereich „Inbetriebnahme von Schutzeinrichtungen und Sicherheitsprüfung“
- Kennung `R032-06`: Branche „Holz, Sägewerk“, Bereich „Wartung des Förderers für Sägespäne im Außenbereich“
- Kennung `R032-07`: Branche „Metall, Heizkörperfertigung“, Bereich „Lackieren und Einbrennen im Durchlaufofen“
- Kennung `R032-08`: Branche „Metall, Waggon-Instandsetzung“, Bereich „Richten von Rahmenteilen am Richtplatz“

Die elf Gefährdungsfaktoren:

1. Mechanische Gefährdungen
2. Elektrische Gefährdungen
3. Gefahrstoffe
4. Biologische Arbeitsstoffe
5. Brand- und Explosionsgefährdungen
6. Thermische Gefährdungen
7. Gefährdung durch spezielle physikalische Einwirkungen
8. Gefährdungen durch Arbeitsumgebungsbedingungen
9. Physische Belastung/Arbeitsschwere
10. Psychische Belastung
11. Sonstige Gefährdungen

Schreibe je Auftrag: `/home/claude/sifa-werkzeugkoffer/lernen/runden/R032/protokolle/<Kennung>.md` und `/home/claude/sifa-werkzeugkoffer/lernen/runden/R032/wahrheit/<Kennung>.json`.
Prüfe zum Schluss mit: `cd /home/claude/sifa-werkzeugkoffer && node lernen/runde.js pruefen R032 R032-05 R032-06 R032-07 R032-08` und bessere nach, bis für deine Kennungen in den Abschnitten Protokoll und Wahrheit nichts mehr gemeldet wird. Meldungen zu späteren Stufen (Fall, Urteil) betreffen dich nicht.

Lies nichts unter `/home/claude/sifa-werkzeugkoffer/bibliothek`, keine anderen Runden und keine Dateien anderer Kennungen. Benutze nur: Dateien lesen, Dateien schreiben und die hier genannten Befehle. Kein Internet, keine Erinnerungen oder geplanten Aufgaben, keine weiteren Agenten. Antworte am Ende nur mit einer Zeile je Kennung: Arbeitsplatz und Zahl der Gefährdungen.
