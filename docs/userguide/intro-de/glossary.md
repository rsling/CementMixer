# Glossar

Fachbegriffe, die in dieser Einführung vorkommen, und einige, die Ihnen begegnen können, wenn über das System gesprochen wird. Wo der englische Ausdruck gebräuchlich ist, steht er in Klammern.

**API.** Ein Weg, auf dem ein Programm über ein Netzwerk einen Dienst eines anderen nutzt. „Ein Modell über eine API nutzen“ heißt, dass der Text an einen externen Anbieter geschickt wird und das Ergebnis zurückkommt.

**Attribut.** Eine Eigenschaft eines Aufsatzes als Ganzes, mit einem Wert aus einer festen Liste. Beispiel: Typ des Aufsatzes (empirisch, theoretisch, Überblick).

**Durchgang (extraction run).** Ein vollständiges Lesen der Sammlung mit einem Modell und einem Satz von Anweisungen. Eine Sammlung kann mehrere haben.

**Embedding.** Eine Zahlenreihe, die den Inhalt einer Textstelle abbildet und von einem Sprachmodell erzeugt wird. Textstellen über Ähnliches erhalten ähnliche Zahlen. Darauf beruht die Suche nach Bedeutung.

**Erwähnung (mention).** Ein im Aufsatz gefundener Wortlaut für etwas, wonach das System sucht, so wie er im Text steht.

**Extraktion.** Einen Aufsatz lesen und Fakten über ihn in einem festen Formular festhalten.

**Goldstichprobe (gold sample).** Eine Stichprobe von Aufsätzen, die von Menschen kodiert wurde. Sie ist der Maßstab, an dem die Fehler des Systems gemessen werden.

**Hybride Suche.** Eine Suche, die die Suche nach Bedeutung mit der Suche nach genauen Wörtern verbindet.

**Kanonischer Begriff.** Der eine vereinbarte Name, unter dem verschiedene Schreibweisen für dieselbe Sache zusammengeführt werden. Beispiel: „mixed-effects model“ für „mixed model“, „LMM“ und „mixed-effects regression“.

**Kategorie.** Eine Gruppe von Dingen, nach denen das System in jedem Aufsatz sucht. Beispiel: statistische Methoden.

**Konfidenzintervall.** Ein Bereich um einen Schätzwert, der ausdrückt, wie unsicher er ist.

**Lokales Modell.** Ein Sprachmodell, das auf eigenen Rechnern läuft, sodass kein Text nach außen geschickt wird.

**Normalisierung.** Die Zuordnung der verschiedenen Schreibweisen aus den Aufsätzen zu kanonischen Begriffen.

**OCR.** Optische Zeichenerkennung: die Umwandlung des Bildes einer gescannten Seite in Text.

**Precision (Genauigkeit).** Der Anteil der Einträge des Systems, die richtig sind.

**Projekt.** Der Ordner mit Einstellungen, der eine Sammlung beschreibt: was erfasst wird, das Vokabular, die Anweisungen und die technischen Einstellungen.

**RAG.** Retrieval-augmented generation. Der technische Name dafür, eine Frage zu beantworten, indem zuerst einschlägige Textstellen herausgesucht werden und dann ein Sprachmodell nur aus diesen Textstellen eine Antwort schreibt. So arbeitet die Suche mit Seitenangaben.

**Recall (Trefferquote).** Der Anteil der Einträge, die hätten gemacht werden sollen und die das System gefunden hat.

**Rolle.** Wie sich ein Aufsatz zu etwas verhält, das er nennt: Er *verwendet* es, *diskutiert* es oder *erwähnt* es nur.

**Schema.** Der technische Name für das Formular: die Liste der Kategorien und Attribute, die ein Projekt festlegt.

**Sicht (view).** Eine Regel, die festlegt, auf welchen Durchgängen ein Ergebnis beruht. Beispiel: eine Sicht mit durchgehend einem einzigen Modell für Statistiken und eine mit dem jeweils besten verfügbaren Durchgang für die Suche.

**Sprachmodell.** Ein Programm, das an sehr großen Textmengen trainiert wurde und einen Text lesen und Fragen dazu beantworten kann. Oft LLM genannt, für *large language model*.

**Suche nach Bedeutung.** Eine Suche, die Textstellen mit demselben Inhalt wie Ihre Frage findet, auch wenn dort andere Wörter stehen. Auch *semantische Suche* genannt.
