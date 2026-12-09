# Was CEMENT MIXER leistet

```{note}
CEMENT MIXER ist im Aufbau. Diese Einführung beschreibt, wofür das System entworfen ist. Was bereits funktioniert und was wann folgt, steht auf der Seite [Stand und Zeitplan](status.md).
```

## Das Problem

Ein Forschungsfeld bringt weit mehr Aufsätze hervor, als irgendjemand lesen kann. Schon ein einzelnes Teilgebiet kommt leicht auf mehrere Zehntausend. Fragen an das Feld als Ganzes sind deshalb schwer zu beantworten:

- Wie viele Aufsätze haben eine bestimmte Methode verwendet, und wie hat sich das in zwanzig Jahren verändert?
- Welche Aufsätze haben mit einer bestimmten Art von Daten gearbeitet, und was haben sie gefunden?
- Wo genau, in welchem Aufsatz und auf welcher Seite, wurde eine bestimmte Behauptung aufgestellt?

Bisher beantwortet man solche Fragen, indem man eine kleine Stichprobe liest, im Bibliothekskatalog nach Stichwörtern sucht, oder gar nicht. Die Stichwortsuche findet Wörter, nicht Inhalte: Ein Aufsatz, der eine Methode kritisiert, sieht für sie genauso aus wie einer, der sie verwendet.

## Was Sie bekommen

Sie geben CEMENT MIXER eine Sammlung von Forschungsaufsätzen als PDF-Dateien. Das System ist für Sammlungen von etwa 50.000 Aufsätzen gebaut. Sie erhalten zweierlei.

**Eine Tabelle mit Fakten zu jedem Aufsatz.** Sie legen vorab fest, was Sie über jeden Aufsatz wissen möchten, zum Beispiel welche statistischen Methoden er verwendet, welche Software, welche Sprachen er untersucht und ob er empirisch oder theoretisch ist. Das System liest jeden Aufsatz und trägt diese Fakten ein. Verschiedene Bezeichnungen für dieselbe Sache werden unter einem Namen zusammengeführt, damit „gemischtes Modell“, „Mixed-Effects-Regression“ und „GLMM“ nicht als drei Methoden gezählt werden. Das Ergebnis ist eine gewöhnliche Tabelle, die Sie auszählen, filtern und grafisch darstellen können. Eine Frage wie „Welcher Anteil der Aufsätze pro Jahr hat gemischte Modelle verwendet?“ ist dann in Sekunden beantwortet.

**Eine Suche, die mit Seitenangaben antwortet.** Sie stellen eine Frage in gewöhnlicher Sprache. Das System findet die Textstellen der Sammlung, die davon handeln, auch wenn dort andere Wörter stehen als in Ihrer Frage, und schreibt eine kurze Antwort. Jede Aussage der Antwort nennt Autor, Jahr und Seite, sodass Sie den Aufsatz aufschlagen und nachprüfen können.

## Für jedes Fach, nicht für eines

Die Beispiele in dieser Einführung stammen aus der Linguistik, weil die erste Sammlung, die mit CEMENT MIXER verarbeitet wird, eine linguistische ist. Es sind nur Beispiele. Die Software weiß nichts über Linguistik oder über irgendein anderes Fach. Was erfasst werden soll und welches Vokabular gilt, sind Einstellungen, die jede Forschungsgruppe für ihre eigene Sammlung schreibt. Eine Gruppe aus der Geschichtswissenschaft, der Psychologie oder der Medizin kann dieselbe Software mit eigenen Einstellungen nutzen. Was dazu gehört, beschreibt die Seite [Was Ihr Fach dafür braucht](your-field.md).

## Was es nicht ist

- **Kein Chatbot, der Ihr Fach kennt.** Das System gibt wieder, was in den Aufsätzen steht, die Sie ihm gegeben haben, und es zeigt, wo.
- **Kein Ersatz für das Lesen.** Es sagt Ihnen, welche von 50.000 Aufsätzen Sie lesen sollten und an welcher Stelle.
- **Nicht fehlerfrei.** Automatisches Lesen von Aufsätzen macht Fehler. Das System ist so gebaut, dass die Fehlerrate an von Menschen geprüften Aufsätzen gemessen und mit jedem Ergebnis berichtet wird. Siehe [Kann man den Ergebnissen trauen?](trust.md)
- **Keine Quelle für Aufsätze.** Es arbeitet mit PDFs, die Sie nutzen dürfen. Siehe [Ihre Daten und wo das System läuft](data.md).

## Wie es weitergeht

- [Was Sie fragen können](questions.md) zeigt ausgearbeitete Beispiele.
- [Was mit einem Aufsatz geschieht](how-it-works.md) erklärt die Schritte ohne technische Voraussetzungen.
- Das [Glossar](glossary.md) erklärt alle Fachbegriffe dieser Einführung.
