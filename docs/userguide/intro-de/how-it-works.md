# Was mit einem Aufsatz geschieht

Diese Seite folgt einem Aufsatz durch das System. Technisches Wissen wird nicht vorausgesetzt; Begriffe werden dort erklärt, wo sie zuerst vorkommen, und noch einmal im [Glossar](glossary.md).

```text
PDFs
 |
 1  sammeln
 2  lesbar machen
 |
 +--> 3  Formular ausfüllen
 |    4  Namen vereinheitlichen  -->  Tabelle mit Fakten  -->  6  prüfen
 |
 +--> 5  durchsuchbar machen     -->  Suche mit Seitenangaben
```

## Schritt 1: Sammeln

Die PDF-Dateien und ihre bibliografischen Grundangaben (Autorinnen und Autoren, Titel, Jahr, Zeitschrift) werden an einem Ort zusammengeführt. Sie können aus einem Ordner stammen, den Sie schon haben, oder aus offenen Verzeichnissen wissenschaftlicher Literatur abgerufen werden. Neue Aufsätze können jederzeit hinzukommen; sie durchlaufen einfach dieselben Schritte.

## Schritt 2: Lesbar machen

Eine PDF-Datei beschreibt, wie eine Seite aussieht, nicht, was der Text bedeutet. Bevor irgendetwas anderes geschehen kann, muss das System den Inhalt zurückgewinnen:

- Beschädigte Dateien werden repariert.
- Gescannte Aufsätze, die nur aus Bildern der Seiten bestehen, durchlaufen eine Texterkennung (OCR). Das System hält fest, welche Aufsätze gescannt waren, weil erkannter Text mehr Fehler enthält.
- Ein spezialisiertes Programm ermittelt dann den Aufbau des Aufsatzes: Titel, Autorinnen und Autoren, Abschnittsüberschriften, Absätze, Sätze, Fußnoten, das Literaturverzeichnis, und auf welcher Seite jeder Satz steht.

Die bibliografischen Angaben werden mit öffentlichen Verzeichnissen abgeglichen. Widersprüche werden festgehalten und nicht stillschweigend entschieden. Das System ermittelt außerdem, welche gedruckte Seitenzahl zu welcher Seite der PDF-Datei gehört, damit Belege auf die Seite verweisen, die Sie zitieren würden.

Der strukturierte Text aus diesem Schritt ist die Grundlage für alles Weitere.

## Schritt 3: Das Formular ausfüllen

Für jede Sammlung schreibt eine Forschungsgruppe auf, was sie über jeden Aufsatz wissen möchte. Man kann es sich als Formular vorstellen, mit Fragen wie „Welche statistischen Methoden kommen in diesem Aufsatz vor?“ oder „Ist der Aufsatz empirisch, theoretisch oder ein Überblick?“

Ein Sprachmodell liest den ganzen Aufsatz und füllt das Formular aus.

```{admonition} Was ist ein Sprachmodell?
Ein Sprachmodell ist ein Programm, das an sehr großen Textmengen trainiert wurde und deshalb einen Text lesen und Fragen dazu brauchbar beantworten kann. Die Programme hinter den heutigen Chat-Assistenten sind Sprachmodelle. CEMENT MIXER verwendet ein Sprachmodell nicht für Gespräche, sondern für eine eng umrissene Aufgabe: diesen Aufsatz lesen, dieses Formular ausfüllen und die Wörter aus dem Aufsatz anführen, die jeden Eintrag stützen.
```

Zu jedem Eintrag hält das Modell den Wortlaut aus dem Aufsatz fest, einige Wörter Kontext, den Abschnitt, in dem er stand, und eine Rolle: ob der Aufsatz die Sache *verwendet*, *diskutiert* oder nur *erwähnt*.

Dieselbe Sammlung kann mehrmals gelesen werden, mit verschiedenen Modellen oder verschiedenen Anweisungen. Jeder Durchgang wird getrennt gespeichert und lässt sich mit den anderen vergleichen.

## Schritt 4: Die Namen vereinheitlichen

In den Aufsätzen steht „mixed model“, „mixed-effects regression“, „linear mixed effects model“ und „LMM“. Um irgendetwas zählen zu können, muss all das als dieselbe Sache erkannt werden.

Die Gruppe liefert ein Ausgangsvokabular mit den Begriffen, die sie erwartet. Bereits bekannte Schreibweisen werden automatisch zugeordnet. Die übrigen werden nach Ähnlichkeit gruppiert und Menschen vorgelegt, die die Vorschläge bestätigen oder berichtigen. Jede Entscheidung wird gespeichert und muss deshalb nur einmal getroffen werden.

Nach diesem Schritt liegt die Tabelle mit Fakten vor: für jeden Aufsatz eine bereinigte Liste dessen, was er verwendet, diskutiert und erwähnt.

## Schritt 5: Durchsuchbar machen

Für die Suche wird jeder Aufsatz in kurze Textstellen von wenigen Sätzen zerlegt. Jede Textstelle wird zusammen mit Aufsatz, Abschnitt und Seite gespeichert.

```{admonition} Was ist eine Suche nach Bedeutung?
Eine gewöhnliche Suche findet eine Textstelle nur, wenn sie die eingegebenen Wörter enthält. Die Suche nach Bedeutung verwandelt jede Textstelle mit Hilfe eines Sprachmodells in eine Zahlenreihe, die ihren Inhalt abbildet, sodass Textstellen über Ähnliches ähnliche Zahlen erhalten. Mit Ihrer Frage geschieht dasselbe, und die Textstellen, die ihr am nächsten liegen, werden zurückgegeben. CEMENT MIXER verbindet beide Arten der Suche, weil es in der Forschung auf genaue Fachbegriffe ankommt.
```

Wenn Sie eine Frage stellen, sucht das System die einschlägigsten Textstellen heraus und gibt sie einem Sprachmodell mit der Anweisung, nur aus diesen Textstellen zu antworten und sie zu belegen. Deshalb steht bei jeder Aussage einer Antwort eine Seitenangabe.

## Schritt 6: Prüfen

Eine Stichprobe von Aufsätzen wird von Menschen kodiert, mit demselben Formular. Der Vergleich ihrer Einträge mit denen des Systems zeigt, wie oft das System richtig liegt, getrennt für jede Art von Fakten. Diesen Schritt, der für die Nutzung in der Forschung am wichtigsten ist, erklärt die Seite [Kann man den Ergebnissen trauen?](trust.md)

## Was für jedes Fach gleich bleibt

Alle sechs Schritte sind für jede Sammlung gleich. Verschieden sind das Formular in Schritt 3, das Vokabular in Schritt 4 und die Wahl der Modelle. Das sind Einstellungen, die von der Forschungsgruppe geschrieben werden, der die Sammlung gehört.
