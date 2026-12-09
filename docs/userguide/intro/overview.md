# What CEMENT MIXER does

```{note}
CEMENT MIXER is under construction. This introduction describes what the system is designed to do. What already works, and what comes when, is on the page [Status and timeline](status.md).
```

## The problem

A research field produces far more papers than anyone can read. A single subfield easily has tens of thousands of them. Questions about the field as a whole are therefore hard to answer:

- How many papers used a given method, and how has that changed over twenty years?
- Which papers worked with a particular kind of data, and what did they find?
- Where exactly, in which paper and on which page, has a particular claim been made?

Today such questions are answered by reading a small sample, by keyword search in a library catalogue, or not at all. Keyword search finds words, not content: a paper that criticises a method and a paper that uses it look the same.

## What you get

You give CEMENT MIXER a collection of research papers as PDF files. It is built for collections of about 50,000 papers. It gives you two things.

**A table of facts about every paper.** You decide in advance what you want to know about each paper, for example which statistical methods it uses, which software, which languages it studies, and whether it is empirical or theoretical. The system reads every paper and fills in these facts. Different names for the same thing are brought together under one name, so that "mixed model", "mixed-effects regression" and "GLMM" are not counted as three methods. The result is an ordinary table that you can count, filter and plot. A question such as "what share of the papers per year used mixed models?" then takes seconds.

**A search that answers with page references.** You ask a question in ordinary language. The system finds the passages in the collection that deal with it, even where they use other words than yours, and writes a short answer. Every statement in the answer cites author, year and page, so that you can open the paper and check.

## Any field, not one field

The examples in this introduction come from linguistics, because the first collection processed with CEMENT MIXER is a linguistics one. They are only examples. The software knows nothing about linguistics or about any other field. What is to be extracted and which vocabulary is used are settings that each research group writes for its own collection. A group in history, psychology or medicine can use the same software with its own settings. The page [What it takes for your field](your-field.md) describes what that involves.

## What it is not

- **Not a chatbot that knows your field.** It reports what is in the papers you gave it, and it shows where.
- **Not a replacement for reading.** It tells you which of 50,000 papers to read and where to look in them.
- **Not free of errors.** Automatic reading of papers makes mistakes. The system is built so that the error rate is measured against papers checked by people and reported with every result. See [Can you trust the results?](trust.md)
- **Not a source of papers.** It works on PDFs that you are entitled to use. See [Your data and where it runs](data.md).

## Where to go next

- [What you can ask](questions.md) shows worked examples.
- [What happens to a paper](how-it-works.md) explains the steps without assuming technical knowledge.
- The [glossary](glossary.md) explains every technical term used in this introduction.
