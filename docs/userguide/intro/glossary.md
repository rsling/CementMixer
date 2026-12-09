# Glossary

Technical terms used in this introduction, and a few you may meet when people talk about the system.

**API.** A way for one program to use a service offered by another over a network. "Using a model through an API" means that the text is sent to an external provider and the result comes back.

**Attribute.** A property of a paper as a whole, with one value from a fixed list. Example: type of paper (empirical, theoretical, review).

**Canonical term.** The one agreed name under which different wordings for the same thing are brought together. Example: "mixed-effects model" for "mixed model", "LMM" and "mixed-effects regression".

**Category.** A group of things the system looks for in every paper. Example: statistical methods.

**Confidence interval.** A range around an estimate that expresses how uncertain it is.

**Embedding.** A list of numbers that represents the content of a passage, produced by a language model. Passages about similar things get similar numbers. This is the basis of search by meaning.

**Extraction.** Reading a paper and recording facts about it in a fixed form.

**Extraction run.** One complete reading of the collection with one model and one set of instructions. A collection can have several.

**Gold sample.** A sample of papers coded by people. It is the reference against which the system's errors are measured.

**Hybrid search.** Search that combines search by meaning with search for exact words.

**Language model.** A program trained on very large amounts of text that can read a text and answer questions about it. Often called LLM, for *large language model*.

**Local model.** A language model that runs on your own machines, so that no text is sent elsewhere.

**Mention.** One wording found in a paper for something the system looks for, as it appears in the text.

**Normalization.** Assigning the different wordings found in the papers to canonical terms.

**OCR.** Optical character recognition: turning the image of a scanned page into text.

**Precision.** Of the entries the system made, the share that are correct.

**Project.** The folder of settings that describes one collection: what to record, the vocabulary, the instructions and the technical settings.

**RAG.** Retrieval-augmented generation. The technical name for answering a question by first retrieving relevant passages and then letting a language model write an answer from these passages only. This is how the search with page references works.

**Recall.** Of the entries that should have been made, the share that the system found.

**Role.** How a paper relates to something it names: it *uses* it, *discusses* it or only *mentions* it.

**Schema.** The technical name for the form: the list of categories and attributes that a project defines.

**Search by meaning.** Search that finds passages about the same content as your question, even if they use other words. Also called *semantic search*.

**View.** A rule that says which extraction runs a result is based on. Example: one view with a single model throughout for statistics, and one with the best available reading of each paper for searching.
