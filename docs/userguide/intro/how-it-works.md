# What happens to a paper

This page follows one paper through the system. No technical knowledge is assumed; terms are explained where they first occur and again in the [glossary](glossary.md).

```text
PDFs
 |
 1  collect
 2  make readable
 |
 +--> 3  fill in the form
 |    4  tidy up the names  -->  table of facts  -->  6  check
 |
 +--> 5  make searchable    -->  search with page references
```

## Step 1: Collect

The PDF files and their basic bibliographic data (authors, title, year, journal) are brought together in one place. They can come from a folder you already have, or be fetched from open registries of scholarly literature. New papers can be added at any time; they simply go through the same steps.

## Step 2: Make readable

A PDF describes how a page looks, not what the text means. Before anything else can happen, the system has to recover the content:

- Damaged files are repaired.
- Scanned papers, which are only images of pages, are passed through text recognition (OCR). The system notes which papers were scanned, because recognised text contains more errors.
- A specialised program then works out the structure of the paper: title, authors, section headings, paragraphs, sentences, footnotes, the reference list, and on which page each sentence stands.

The bibliographic data are compared with public registries, and disagreements are recorded and not silently decided. The system also works out which printed page number belongs to which page of the PDF, so that references point to the page you would cite.

The structured text produced in this step is the basis for everything that follows.

## Step 3: Fill in the form

For each collection, a research group writes down what it wants to know about every paper. You can think of it as a form with questions such as "Which statistical methods occur in this paper?" or "Is the paper empirical, theoretical or a review?"

A language model reads the whole paper and fills in the form.

```{admonition} What is a language model?
A language model is a program that has been trained on very large amounts of text and can, as a result, read a text and answer questions about it in a useful way. The programs behind current chat assistants are language models. CEMENT MIXER does not use one for conversation. It uses one for a narrow task: read this paper, fill in this form, and quote the words from the paper that support each entry.
```

For every entry the model records the wording found in the paper, a few words of context, the section it appeared in, and a role: whether the paper *uses* the thing, *discusses* it or only *mentions* it.

The same collection can be read several times, with different models or different instructions. Each reading is stored separately and can be compared with the others.

## Step 4: Tidy up the names

Authors write "mixed model", "mixed-effects regression", "linear mixed effects model" and "LMM". To count anything, these have to be recognised as one thing.

The group supplies a starting vocabulary of the terms it expects. Wordings that are already known are assigned automatically. The rest are grouped by similarity and proposed to people, who confirm or correct them. Each decision is stored, so it has to be made only once.

After this step the table of facts exists: for every paper, a clean list of what it uses, discusses and mentions.

## Step 5: Make searchable

For the search, each paper is divided into short passages of a few sentences. Each passage is stored together with its paper, section and page.

```{admonition} What is search by meaning?
An ordinary search finds a passage only if it contains the words you typed. Search by meaning uses a language model to turn each passage into a list of numbers that represents its content, so that passages about similar things get similar numbers. Your question is treated in the same way, and the passages closest to it are returned. CEMENT MIXER combines both kinds of search, because exact technical terms matter in research.
```

When you ask a question, the system retrieves the most relevant passages and gives them to a language model with the instruction to answer from these passages only and to cite them. This is why every statement in an answer comes with a page reference.

## Step 6: Check

A sample of papers is coded by people, with the same form. Comparing their entries with the system's shows how often the system is right, separately for each kind of fact. The page [Can you trust the results?](trust.md) explains this step, which matters most for research use.

## What stays the same for every field

All six steps are the same for every collection. What differs is the form in step 3, the vocabulary in step 4 and the choice of models. These are settings, written by the research group that owns the collection.
