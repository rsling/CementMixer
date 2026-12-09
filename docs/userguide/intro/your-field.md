# What it takes for your field

CEMENT MIXER contains nothing about any particular field. Everything specific to one collection is kept in a *project*: a folder with a handful of settings files. Setting up a project requires knowledge of the field, not programming.

## What a project consists of

**The papers.** PDF files, with a list of their basic bibliographic data if you have one.

**The form.** A list of what the system is to record about each paper. It has two kinds of entry:

- *Things that occur in a paper*, in groups you define. For each group you write a short description, give a few examples, and say which roles are possible (for example *used*, *discussed*, *mentioned*).
- *Properties of the paper as a whole*, each with a fixed list of values, such as the type of paper.

A small example, as it would be written:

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

**The starting vocabulary.** For each group, a list of the terms you expect, with their common variants. It does not have to be complete; it grows as the system finds wordings you did not think of.

**The instructions.** A text that tells the language model, in ordinary language, what to look for.

**A few test questions.** A small set of real questions for which you know the relevant passages. They are used to tune the search for your collection.

**Technical settings.** Which models are used and on which machines. This part is written by whoever runs the installation.

## What it costs

**Time of people who know the field.**

- Defining the form. This is the most important decision and deserves discussion in the group: it determines what you can count later.
- Coding a sample of papers by hand, as the reference for measuring errors. See [Can you trust the results?](trust.md)
- Confirming or correcting the system's proposals for which wordings mean the same thing.

**Someone with technical experience** to install the software and run it.

**Computing.** Either a few capable machines for local language models, or a budget for an external provider. See [Your data and where it runs](data.md).

How much of each is needed depends on the size of the collection and on how much you want to record. First figures will be available once the first real collection has been processed.

## The first project: Linglitter

The first collection processed with CEMENT MIXER is Linglitter, a collection of research literature in linguistics. It is maintained separately from the software. Its form, vocabulary and instructions are examples of what a project looks like, and its results will show what the system can do on a real collection.

## Trying it out

CEMENT MIXER will come with a small demonstration project of a few hundred openly available papers. It is meant for trying the system before you commit your own collection.

## What the system does not adapt to

- The form has a fixed shape: things that occur in a paper, with roles, and properties of the paper. Other kinds of information, such as relations between things, are not supported.
- Texts must be about the length of a paper.
- Reading quality depends on the language of the papers and on the models available for it. This should be tested on a sample of your own papers first.
