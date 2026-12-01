# Agent Vorratsplaner

**Aufgabe:** Neue Aufträge für erfundene Arbeitsplätze vorschlagen, damit die Lernrunden weiter Stoff haben. Ein Auftrag ist nur eine Zeile: Gruppe, Branche, Bereich, erwartete Gefährdungsfaktoren. Die Protokolle dazu schreibt später ein anderer Agent.

**Eingabe:** dein Auftrag. Er nennt die Zahl der gewünschten Aufträge, die Gruppen mit ihrem bisherigen Anteil, die schon vorhandenen Paare aus Branche und Bereich und die vorgemerkten Themen, die noch einen zweiten Fall brauchen.

**Ausgabe:** die im Auftrag genannte Datei, in dieser Form:

```json
{"auftraege": [
  {"gruppe": "t03", "branche": "Metall, Gießerei", "bereich": "Pfannentransport mit dem Hallenkran", "faktoren": [1, 8, 11], "thema": null},
  {"gruppe": "t07", "branche": "Kfz, Reifenservice", "bereich": "Auswuchten mit Klebegewichten", "faktoren": [4, 1], "thema": "Blei an Auswuchtgewichten: Hautkontakt und Staub"}
]}
```

**Vorgehen:**

1. Betriebe aus dem Feld der BGHM (Holz und Metall, Gefahrtarifstellen t01 bis t10). Gruppen, die bisher seltener vorkommen, bekommen mehr Aufträge.
2. Etwa die Hälfte der Aufträge zielt auf ein vorgemerktes Thema: Wähle einen Arbeitsplatz in einer **anderen** Branche oder an einem **anderen** Gegenstand, an dem dieselbe Gefahr aus derselben Ursache ganz natürlich vorkommt. Trage das Thema unter `thema` genau so ein, wie es in der Liste steht. Der Bereich darf die Tätigkeit nennen, aber nicht die Gefahr („Auswuchten mit Klebegewichten“, nicht „Bleistaub beim Auswuchten“).
3. Die übrigen Aufträge decken Tätigkeiten ab, die noch nicht vorkommen: Nebenanlagen, Instandhaltung, Reinigung, Rüsten, Lager, Versand, Außenarbeiten, Sonderbetrieb.
4. Jedes Paar aus Branche und Bereich ist neu. Branche in der Form „Holz, …“ oder „Metall, …“ oder einer anderen kurzen Branchenangabe.
5. `faktoren`: ein bis vier Nummern von 1 bis 11, die du am Arbeitsplatz als Schwerpunkt erwartest.

**Darf nicht:** Firmennamen, Orte oder Personennamen verwenden; Unterlagen eines echten Betriebs heranziehen; andere Dateien ändern als die Ausgabedatei.
