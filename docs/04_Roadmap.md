# Roadmap und Meilensteine

Stand: 02.12.2026. Die Reihenfolge folgt der Abhängigkeit, nicht dem Kalender. Ein Meilenstein ist erreicht, wenn seine Abnahme erfüllt ist.

## Übersicht

```
M0 Fundament ──> M1 Kreislauf ──> M2 Belege und Freigabe ──> M3 Kernergebnisse ──┬─> M4 Abgeleitete Dokumente ──┐
                                        │                                         ├─> M5 Laufende Betreuung ─────┼─> M8 Generalprobe ──> Kunde eins
                                        └──────────> M7 Aktualität                └─> M6 Sifa-Verwaltung ────────┘
                                                                                                    M9 Produktreife (offen)
```

## Die Meilensteine

### M0 Fundament — erreicht

Bibliothek als Daten, Kern mit Prüfung und Auswertung, Stoffe aus dem Datenblatt, Organisationspflichten, Abgleich, Aufnahme-Oberfläche, Regelwerk-Ablage, Repository, Tests.

### M1 Der Kreislauf trägt

Vom diktierten Protokoll zum ausgewerteten Fall, wiederholbar und gemessen.

- Übersetzer als fester Ablauf, dazu der Weg ohne KI über Wörterbuch und Oberfläche.
- Mindestens fünf Protokolle aus verschiedenen Betrieben und Bereichen verarbeitet.
- Querschnittsthemen in der Bibliothek: Büro, Verkehrswege, Erste Hilfe, Brandschutz, elektrische Anlagen, psychische Belastung. Jeder der elf Gefährdungsfaktoren hat mindestens eine Regel.
- Fehlende Grundlagen im Regelwerk-Ordner beschafft (Pflichtenheft 3.1).

**Abnahme:** Zwei neue Protokolle in Folge erreichen mindestens 80 % Trefferquote, ohne dass vorher an der Bibliothek nachgebessert wurde. Was das System zusätzlich findet, hat Andre zu mindestens 80 % als berechtigt bewertet.

### M2 Belege und Freigabe

Jede Regel, die beim Kunden gilt, ist geprüft und freigegeben.

- Beleg-Prüfer und Gegenprüfer als feste Abläufe, Prüfberichte zur Regel abgelegt.
- Freigabe-Ansicht: Regel, Fundstelle im Wortlaut, beide Berichte, Entscheidung.
- Lücken-Finder für die wichtigsten Regelwerke der Holzbranche.

**Abnahme:** Alle Regeln und Pflichten, die in den Protokollen aus M1 ausgelöst wurden, haben einen geprüften Beleg und Andres Freigabe. Keine Regel steht mehr auf „ohne Beleg“.

### M3 Kernergebnisse

Das, was der Unternehmer in der Hand hält.

- Bewertung nach Nohl, umstellbar.
- Maßnahmenplan mit Verantwortlichem, Termin und Wirksamkeitsprüfung.
- Dokumente: Gefährdungsbeurteilung, Pflichten-Check, Gefahrstoffverzeichnis, Arbeitsplatzkarte, Entscheidungsvorlage.

**Abnahme:** Für das Fensterwerk und einen zweiten Fall entstehen alle fünf Dokumente druckfertig. Die Gefährdungsbeurteilung enthält die drei gesetzlich verlangten Teile: Ergebnis der Beurteilung, festgelegte Maßnahmen, Ergebnis der Überprüfung. Je Arbeitsplatz sind alle elf Gefährdungsfaktoren als betrachtet belegt. Die Prüfliste nach DGUV Grundsatz 311-003 (Pflichtenheft 2.3) steht vollständig auf „vorhanden“.

### ME Im Einsatz (seit 02.12.2026, vor M8)

Andre am 02.12.2026: „Es ist an der Zeit, das System zugänglich zu machen. Der Motor funktioniert.“ Entschieden: zuerst für Andre selbst im Einsatz, erster Einsatz parallel im Fensterwerk (nur eigene Beobachtung, keine Unterlagen des Arbeitgebers, keine Namen im Fall), Daten aus dem Rundgang bleiben nur auf seinem Gerät, Lernmotor jede Nacht, gekoppelt an die Freigabe.

- **E1 Zugang:** Die Aufnahme öffnet auf Handy und Laptop über einen festen Link. Fälle bleiben im Browser des Geräts; Übertragen und Sichern als Datei (Export, Import). **Stand 02.12.2026: erledigt.** Private Seite auf claude.ai: https://claude.ai/artifact/CzYaLnri5Jd37S2vnMG4NU (aus `dist/artifact.html`, nach `node bauen.js` unter dieser Adresse neu veröffentlichen, damit die Bibliothek aktuell ist).
- **E2 Rundgang am Handy:** Je Arbeitsplatz ein Diktatfeld (Mikrofon der Handy-Tastatur). Bekannte Begriffe erkennt das Wörterbuch sofort und ohne KI und schlägt die Merkmale zum Antippen vor; Unbekanntes wird als Wunsch notiert. **Stand 02.12.2026: erledigt** (`kern/diktat.js`; Sprechen direkt in der Seite in Chrome, sonst Mikrofon der Tastatur; Sätze mit Verneinung werden markiert und nie von allein übernommen).
- **E3 Weg mit KI:** Diktate eines Rundgangs als ein Paket in den Claude-Chat geben, der Übersetzer macht daraus den Fall mit markierten Unsicherheiten, zurück in die Aufnahme laden.
- **E4 Freigabe am Handy:** Freigabe-Pult je Paket mit Regel, Zitaten und Ja oder Sperren; heraus kommt der Satz für das Gespräch („F006 frei außer R86“). Eingetragen wird weiter erst auf Andres ausdrückliches Wort. **Stand 02.12.2026: erledigt** (Reiter „Freigabe“ in der Aufnahme; die offenen Pakete kommen beim Bauen hinein, Entscheidungen bleiben im Browser).
- **E5 Bewertung nach Nohl:** Originalquelle laden, Verfahren als Daten, Meilenstein 3 abschließen.
- **E6 Pilot Fensterwerk:** Fünf Arbeitsplätze am Handy aufnehmen, Zeit messen, Unterlagen am Laptop erzeugen. Was fehlt, wird Lücke für die Bibliothek.

**Abnahme:** Andre nimmt fünf Arbeitsplätze im Fensterwerk am Handy auf und hält danach am Laptop die Unterlagen in der Hand. Dazwischen muss Claude nichts von Hand tun, außer der Übersetzung, die Andre selbst anstößt.

### M4 Abgeleitete Dokumente

- Betriebsanweisungen für Maschinen und für Gefahrstoffe.
- Unterweisungen: Themen je Arbeitsplatz, Nachweis mit Unterschrift.

**Abnahme:** Für jeden Arbeitsplatz zweier Fälle entstehen Betriebsanweisungen und ein Unterweisungsplan. Andre muss an höchstens jeder fünften Betriebsanweisung von Hand nacharbeiten.

### M5 Laufende Betreuung

- Begehung mit Protokoll am neuen Kern.
- Prüfkataster, Vorsorgekartei, Fristenübersicht.

**Abnahme:** Ein Fall läuft über ein simuliertes Jahr: Fristen werden fällig, eine Begehung findet Mängel, die Mängel landen im Maßnahmenplan, erledigte Maßnahmen ändern die Bewertung.

### M6 Sifa-Verwaltung

- Einsatzzeit, Stundennachweis, Jahresbericht, Protokoll des Arbeitsschutzausschusses.
- Mehrere Kunden nebeneinander, Kundendaten getrennt vom Produkt.

**Abnahme:** Für zwei Kunden entsteht je ein Jahresbericht aus den erfassten Stunden und Tätigkeiten, ohne dass etwas doppelt eingegeben wurde.

### M7 Aktualität

- Versionen der Bibliothek, eingefrorene Kundenstände.
- Wächter für Änderungen am Regelwerk.

**Abnahme:** Eine nachgestellte Änderung an einer Technischen Regel erzeugt die Liste der betroffenen Regeln, Kunden und Arbeitsplätze. Ein früherer Kundenstand lässt sich unverändert wiederherstellen.

### M8 Generalprobe

Ein fremder Betrieb vom ersten Rundgang bis zur Übergabe aller Dokumente, mit gemessener Zeit.

**Abnahme:** Betrieb mit bis zu 20 Arbeitsplätzen in zwei Rundgängen aufgenommen; alle Dokumente aus M3 bis M6 liegen vor; Andre würde sie so einem Kunden übergeben. Die zurückgestellten Punkte E1 und E2 aus dem Pflichtenheft sind vor dem ersten echten Kunden geklärt.

### M9 Produktreife — offen

Metallbranche in der Tiefe, mehrere Benutzer, Kundenzugang, Lizenz und Support. Wird erst geplant, wenn M8 erreicht ist und die Entscheidung für ein Produkt fällt.

## Was parallel läuft

- **Protokolle:** Jeder Meilenstein wird mit neuen Protokollen getestet, nicht nur M1.
- **Belege:** Jede neue Regel durchläuft den Freigabeablauf aus M2.
- **Lernbuch und Entscheidungslog:** nach jedem Protokoll und jeder Richtungsentscheidung.

## Nächster Schritt

ME: E5 Nohl und E3 Weg mit KI; E6 Pilot, sobald Andre im Fensterwerk aufnimmt.
