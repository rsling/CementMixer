# What you can ask

This page shows the kinds of question CEMENT MIXER is designed to answer. The examples come from linguistics. They are only examples: in another field the methods, data types and questions are different, and the system works in the same way.

The names, years and page numbers in the sample answers are invented to show the form of an answer.

## Trends over time

> What share of the empirical papers used mixed-effects models, year by year?

The answer is a table with one row per year, which you can plot as a curve. It comes from the [table of facts](overview.md): every paper has an entry for its type (empirical, theoretical, review) and a list of the statistical methods it uses.

Two details matter here:

- The system distinguishes a paper that **uses** a method from one that only **discusses** or **mentions** it. A paper that warns against mixed-effects models is not counted as using them.
- The figures can be reported with a margin of error that is based on a comparison with papers checked by people. See [Can you trust the results?](trust.md)

## Lists of papers

> Which papers since 2010 analysed eye-tracking data with the software R?

The answer is a list of papers with their bibliographic data. You can narrow it further by year, journal, type of paper or any other fact that was extracted, and you can export it.

This is the same table as above, read row by row. Whatever you asked the system to record about each paper can be combined freely in such a query.

## Finding passages

> What has been said about the reliability of acceptability judgements?

The answer is a short text that summarises what the papers in the collection say, followed by the passages it is based on. Every statement carries a reference:

> Several studies report that informal judgements and formal experiments largely agree for clear cases (Example and Sample 2013: 221; Placeholder 2016: 48). Disagreement is reported mainly for …

The search works by meaning, so it also finds passages that speak of "grammaticality ratings" or "intuitions". You can open each cited paper at the cited page and check the statement.

## Searching for an exact wording

> Which papers contain the string "garden path"?

Sometimes you want the exact words and nothing else: a technical term, the name of a corpus, an example sentence. For this there is a plain full-text search over all papers.

## Preparing a literature review

The table and the search can be combined. A typical sequence:

1. Use the table to select the papers of interest, for example all empirical papers on language acquisition since 2000 that used corpus data.
2. Ask questions within this selection only.
3. Follow the page references into the papers and read.

The system does the part of a literature review that does not scale by hand: finding out which of many thousands of papers are relevant, and where.

## What you cannot ask

- **Questions about things that are not in the papers.** The system reports what the collection contains. If the collection is incomplete, so are the answers.
- **Questions of judgement.** It does not tell you which paper is good or which theory is right.
- **Counts of things nobody asked it to record.** The table contains the facts that were defined when the collection was set up. A new kind of fact means that the papers are read again for it. The passage search is not affected by this limit; it always covers the full text.
