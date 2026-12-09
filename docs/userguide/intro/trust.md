# Can you trust the results?

A system that reads 50,000 papers automatically makes mistakes. A result is usable in research only if you know how many and of what kind. CEMENT MIXER is designed around this question.

## Measured against people

The system's entries are compared with entries made by people. A sample of papers is drawn so that it covers the collection well, for example across decades and types of paper. People code these papers with the same form the system uses. This sample is the reference.

For every kind of fact, two figures are then reported:

- **Precision.** Of the papers for which the system says "uses method X", how many really do?
- **Recall.** Of the papers that really use method X, how many did the system find?

The two can differ a lot, and which one matters depends on your question. Both are always reported.

## Corrected figures with a margin of error

Knowing the error rate allows more than a warning. The human-coded sample and the automatic entries for the whole collection are combined statistically. The result is a corrected estimate, for example of the share of papers per year that use a method, with a confidence interval. You get the precision of a large collection without having to assume that the automatic reading is free of error.

## Agreement between two models is not accuracy

It is tempting to let a second language model check the first. Two models can agree and both be wrong, because they tend to make similar mistakes. CEMENT MIXER therefore reports agreement between models as agreement and nothing more. Accuracy is always measured against people.

## Using is not the same as mentioning

A paper that criticises a method, compares it with another or lists it under future work must not be counted as using it. Every entry therefore has a role, such as *used*, *discussed* or *mentioned*. Counts are normally based on *used* only.

## Several independent readings

The same collection can be read several times, by different models or with different instructions. For every entry the system records how many of the readings support it. You can require, for example, that at least two of three readings agree. A stricter requirement gives fewer false entries and more missed ones; the system reports both effects.

Where the readings disagree about a role, the more cautious one is taken by default. For a small selection of papers, such cases can be put before a person to decide.

## Every result can be traced

For each entry the system keeps the wording found in the paper and its context, and it records which model, which instructions and which software versions produced it. The original output of every reading is kept permanently. A result can therefore be inspected, questioned and reproduced later.

Answers from the search always cite author, year and page. Printed page numbers are used only where the system has verified them; otherwise the page of the PDF file is cited and the paper is marked.

## Known weaknesses

- **Scanned papers.** Text recognition introduces errors, more so in older prints. The system records which papers were scanned, so that you can analyse them separately or leave them out.
- **Languages other than English.** The program that recovers the structure of a paper works best on English text.
- **Books.** The system is built for texts of the length of a paper. Books can be included only chapter by chapter.
- **Unusual layout.** Papers with heavy formatting, many tables or complex examples are read less reliably. Papers that could not be processed are marked and not silently dropped.
- **Coverage.** A result describes the collection, not the field. What is missing from the collection is missing from every answer.

## What remains your job

Check the cited passages before you rely on an answer, and report automatic counts together with their measured error. The system is built to make both easy.
