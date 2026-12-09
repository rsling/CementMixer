# Kann man den Ergebnissen trauen?

Ein System, das 50.000 Aufsätze automatisch liest, macht Fehler. Ein Ergebnis ist für die Forschung nur brauchbar, wenn man weiß, wie viele es sind und welcher Art. CEMENT MIXER ist um diese Frage herum entworfen.

## An Menschen gemessen

Die Einträge des Systems werden mit Einträgen von Menschen verglichen. Dazu wird eine Stichprobe von Aufsätzen so gezogen, dass sie die Sammlung gut abdeckt, zum Beispiel über Jahrzehnte und Typen von Aufsätzen hinweg. Menschen kodieren diese Aufsätze mit demselben Formular, das auch das System verwendet. Diese Stichprobe ist der Maßstab.

Für jede Art von Fakten werden dann zwei Kennzahlen berichtet:

- **Precision (Genauigkeit).** Von den Aufsätzen, für die das System „verwendet Methode X“ angibt: Wie viele tun es wirklich?
- **Recall (Trefferquote).** Von den Aufsätzen, die Methode X wirklich verwenden: Wie viele hat das System gefunden?

Die beiden Werte können weit auseinanderliegen, und welcher wichtiger ist, hängt von Ihrer Frage ab. Es werden immer beide berichtet.

## Korrigierte Zahlen mit Fehlerspanne

Wer die Fehlerrate kennt, kann mehr tun als warnen. Die von Menschen kodierte Stichprobe und die automatischen Einträge für die ganze Sammlung werden statistisch verbunden. Das Ergebnis ist eine korrigierte Schätzung, zum Beispiel des Anteils der Aufsätze pro Jahr, die eine Methode verwenden, mit einem Konfidenzintervall. Sie erhalten die Genauigkeit einer großen Sammlung, ohne annehmen zu müssen, dass das automatische Lesen fehlerfrei ist.

## Übereinstimmung zweier Modelle ist keine Richtigkeit

Es liegt nahe, ein zweites Sprachmodell das erste prüfen zu lassen. Zwei Modelle können aber übereinstimmen und beide falsch liegen, weil sie zu ähnlichen Fehlern neigen. CEMENT MIXER berichtet Übereinstimmung zwischen Modellen deshalb als Übereinstimmung und als nichts sonst. Richtigkeit wird immer an Menschen gemessen.

## Verwenden ist nicht Erwähnen

Ein Aufsatz, der eine Methode kritisiert, sie mit einer anderen vergleicht oder sie unter künftigen Vorhaben nennt, darf nicht als Anwendung gezählt werden. Jeder Eintrag hat deshalb eine Rolle, etwa *verwendet*, *diskutiert* oder *erwähnt*. Auszählungen beruhen in der Regel nur auf *verwendet*.

## Mehrere unabhängige Durchgänge

Dieselbe Sammlung kann mehrmals gelesen werden, von verschiedenen Modellen oder mit verschiedenen Anweisungen. Für jeden Eintrag hält das System fest, wie viele Durchgänge ihn stützen. Sie können zum Beispiel verlangen, dass mindestens zwei von drei Durchgängen übereinstimmen. Eine strengere Anforderung führt zu weniger falschen und zu mehr übersehenen Einträgen; das System berichtet beide Wirkungen.

Sind sich die Durchgänge über eine Rolle uneinig, gilt in der Voreinstellung die vorsichtigere. Für eine kleine Auswahl von Aufsätzen können solche Fälle einem Menschen zur Entscheidung vorgelegt werden.

## Jedes Ergebnis lässt sich zurückverfolgen

Zu jedem Eintrag bewahrt das System den Wortlaut aus dem Aufsatz und seinen Kontext auf, und es hält fest, welches Modell, welche Anweisungen und welche Softwareversionen ihn erzeugt haben. Die ursprüngliche Ausgabe jedes Durchgangs bleibt dauerhaft erhalten. Ein Ergebnis kann deshalb später eingesehen, angezweifelt und reproduziert werden.

Antworten der Suche nennen immer Autor, Jahr und Seite. Gedruckte Seitenzahlen werden nur verwendet, wo das System sie überprüft hat; andernfalls wird die Seite der PDF-Datei genannt und der Aufsatz gekennzeichnet.

## Bekannte Schwächen

- **Gescannte Aufsätze.** Die Texterkennung bringt Fehler mit sich, bei älteren Drucken mehr. Das System hält fest, welche Aufsätze gescannt waren, sodass Sie sie getrennt auswerten oder ausschließen können.
- **Andere Sprachen als Englisch.** Das Programm, das den Aufbau eines Aufsatzes ermittelt, arbeitet mit englischem Text am besten.
- **Bücher.** Das System ist für Texte von der Länge eines Aufsatzes gebaut. Bücher können nur kapitelweise aufgenommen werden.
- **Ungewöhnliches Layout.** Aufsätze mit aufwendiger Formatierung, vielen Tabellen oder komplexen Beispielen werden weniger zuverlässig gelesen. Aufsätze, die nicht verarbeitet werden konnten, werden gekennzeichnet und nicht stillschweigend weggelassen.
- **Abdeckung.** Ein Ergebnis beschreibt die Sammlung, nicht das Fach. Was in der Sammlung fehlt, fehlt in jeder Antwort.

## Was Ihre Aufgabe bleibt

Prüfen Sie die zitierten Textstellen, bevor Sie sich auf eine Antwort stützen, und berichten Sie automatische Auszählungen zusammen mit ihrem gemessenen Fehler. Das System ist so gebaut, dass beides leichtfällt.
