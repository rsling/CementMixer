# Was Ihr Fach dafür braucht

CEMENT MIXER enthält nichts über ein bestimmtes Fach. Alles, was zu einer einzelnen Sammlung gehört, liegt in einem *Projekt*: einem Ordner mit einer Handvoll Einstellungsdateien. Ein Projekt einzurichten verlangt Fachkenntnis, keine Programmierkenntnis.

## Woraus ein Projekt besteht

**Die Aufsätze.** PDF-Dateien, dazu eine Liste ihrer bibliografischen Grundangaben, falls Sie eine haben.

**Das Formular.** Eine Liste dessen, was das System zu jedem Aufsatz erfassen soll. Es hat zwei Arten von Einträgen:

- *Dinge, die in einem Aufsatz vorkommen*, in Gruppen, die Sie festlegen. Für jede Gruppe schreiben Sie eine kurze Beschreibung, geben einige Beispiele und sagen, welche Rollen möglich sind (zum Beispiel *verwendet*, *diskutiert*, *erwähnt*).
- *Eigenschaften des Aufsatzes als Ganzes*, jeweils mit einer festen Liste von Werten, etwa der Typ des Aufsatzes.

Ein kleines Beispiel, so wie es geschrieben würde:

```yaml
categories:
  - name: stat_methods
    description: Statistical methods applied to data in this document.
    roles: [used, discussed, mentioned]
  - name: tools
    description: Software used to collect or analyse data.
    roles: [used, mentioned]
attributes:
  - name: paper_type
    values: [empirical, theoretical, review, other]
```

**Das Ausgangsvokabular.** Für jede Gruppe eine Liste der Begriffe, die Sie erwarten, mit ihren gängigen Varianten. Es muss nicht vollständig sein; es wächst, wenn das System Schreibweisen findet, an die Sie nicht gedacht haben.

**Die Anweisungen.** Ein Text, der dem Sprachmodell in gewöhnlicher Sprache sagt, wonach es suchen soll.

**Einige Testfragen.** Eine kleine Menge echter Fragen, zu denen Sie die einschlägigen Textstellen kennen. Mit ihnen wird die Suche auf Ihre Sammlung abgestimmt.

**Technische Einstellungen.** Welche Modelle auf welchen Rechnern verwendet werden. Diesen Teil schreibt, wer die Installation betreibt.

## Was es kostet

**Zeit von Menschen, die das Fach kennen.**

- Das Formular festlegen. Das ist die wichtigste Entscheidung und sollte in der Gruppe besprochen werden: Sie bestimmt, was Sie später zählen können.
- Eine Stichprobe von Aufsätzen von Hand kodieren, als Maßstab für die Fehlermessung. Siehe [Kann man den Ergebnissen trauen?](trust.md)
- Die Vorschläge des Systems bestätigen oder berichtigen, welche Schreibweisen dasselbe bedeuten.

**Jemand mit technischer Erfahrung**, um die Software zu installieren und zu betreiben.

**Rechenleistung.** Entweder einige leistungsfähige Rechner für lokale Sprachmodelle oder ein Budget für einen externen Anbieter. Siehe [Ihre Daten und wo das System läuft](data.md).

Wie viel davon jeweils nötig ist, hängt von der Größe der Sammlung ab und davon, wie viel Sie erfassen wollen. Erste Zahlen wird es geben, sobald die erste echte Sammlung verarbeitet ist.

## Das erste Projekt: Linglitter

Die erste Sammlung, die mit CEMENT MIXER verarbeitet wird, ist Linglitter, eine Sammlung linguistischer Forschungsliteratur. Sie wird getrennt von der Software gepflegt. Ihr Formular, ihr Vokabular und ihre Anweisungen sind Beispiele dafür, wie ein Projekt aussieht, und ihre Ergebnisse werden zeigen, was das System an einer echten Sammlung leistet.

## Ausprobieren

CEMENT MIXER wird ein kleines Demonstrationsprojekt mit einigen Hundert frei zugänglichen Aufsätzen mitbringen. Es ist dafür gedacht, das System auszuprobieren, bevor Sie Ihre eigene Sammlung einbringen.

## Woran sich das System nicht anpasst

- Das Formular hat eine feste Gestalt: Dinge, die in einem Aufsatz vorkommen, mit Rollen, und Eigenschaften des Aufsatzes. Andere Arten von Information, etwa Beziehungen zwischen Dingen, werden nicht unterstützt.
- Die Texte müssen ungefähr die Länge eines Aufsatzes haben.
- Die Qualität des Lesens hängt von der Sprache der Aufsätze ab und von den Modellen, die es für sie gibt. Das sollte zuerst an einer Stichprobe Ihrer eigenen Aufsätze geprüft werden.
