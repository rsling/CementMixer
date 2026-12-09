# CEMENT MIXER — Architecture

This document describes the architecture of CEMENT MIXER, the software. It contains nothing about any particular corpus. Real projects are maintained outside this repository; the only project inside it is the bundled demo (section 11).

Every decision carries a status marker:

- **[decided]** — settled; change only with a reason recorded here.
- **[proposed]** — introduced in the December 2026 revision to resolve a gap or contradiction; awaiting confirmation.
- **[open]** — not yet decided; listed again in section 13.
- **[rejected]** — considered and turned down; kept so the argument is not repeated.

## 1. Purpose and scope

CEMENT MIXER turns a collection of research documents (PDFs) into two things:

1. **Structured extraction** — typed facts pulled out of every document (for example: methods used, software used), normalized to a controlled vocabulary and stored in SQL, so that questions like "share of documents using X per year" become queries.
2. **Retrieval** — hybrid semantic search over the full text, with answers cited down to the printed page.

Scope and limits:

- Tested scale is about 50,000 documents on a handful of machines. The design must not preclude 10^5–10^6, but sharding and parallelism beyond a single orchestrator are not implemented. **[decided]**
- Documents are **paper-sized texts** (articles, single chapters). Whole books are not supported as one document. If books are needed later, they enter as individual chapters, each treated like a paper with its own identifier and metadata; chapters are roughly paper-sized, so no separate book pipeline is planned. **[decided]**
- CEMENT MIXER is general software. It contains no domain-specific code: no hard-coded extraction targets, vocabularies, journal lists, model names, machine names or credentials. Everything specific to one corpus lives in a *project* (section 2). **[decided]**
- It is general by configuration, not by framework. Plug-in hooks exist only where a real project has needed one. **[decided]**
- No orchestration or LLM framework. Stages are plain, separate passes; abstractions are thin and swappable. **[decided]**

## 2. Concepts

| Term | Meaning |
|---|---|
| **Project** | A directory holding everything specific to one corpus: configuration, extraction schema, prompts, seed vocabularies, and the location of its data root and database. The software is always run against a project. |
| **Document** | One paper-sized item of the corpus (article, chapter, report, …), identified by a `paper_id`. |
| **Stage** | One pass of the pipeline over the corpus (section 4). Stages are run separately and are restart-safe. |
| **Artefact** | A file produced by a stage for one document. |
| **Extraction run** | One fully specified extractor configuration (model, runtime, prompt variant, schema, parameters) applied to the corpus. |
| **View** | A named rule that selects which extraction runs feed a result set (section 7.4). |
| **Mention** | One occurrence of an extraction target in a document, as free text. |
| **Canonical term** | An entry of the controlled vocabulary that mentions are normalized to. |

## 3. Data flow

```
 sources ──► acquire ──► remediate ──► parse (GROBID) ──► TEI-XML  (canonical)
                                            │                │
                                            │ on failure     ├──► derive: markdown (reading view), full-text index
                                            ▼                ├──► metadata: reconcile with external registries
                                     fallback parser         ├──► extract (LLM) ──► normalize ──► terms per document
                                     (flagged)               └──► chunk ──► embed ──► vector store
                                                                                          │
                                 validate (gold sample, estimators) ◄── terms             ▼
                                                                                retrieval API ──► user interface
```

Principles that hold across all stages:

1. **One canonical structured source.** The TEI-XML produced by GROBID is the single source of truth for a document's text and structure. Everything else is derived from it and can be regenerated. **[decided]**
2. **One source of truth per fact.** The database is authoritative for identity, bibliographic data, run history and job state. A derived artefact is never read back as an authority for something its source already holds. **[decided]**
3. **Disk holds one resolved artefact per document and type; the database holds everything multi-valued, historical or queryable.** **[decided]**
4. **Every result is traceable** to the tool versions, model, prompt and input that produced it (section 7.2). **[decided]**

## 4. Stages

### 4.1 Acquire
Collects PDFs and initial metadata from the sources listed in the project (for scholarly literature: Crossref, OpenAlex, Unpaywall; local folders for everything else). Must be incremental: new documents can be fed in at any time and later stages pick them up. **[decided]** Details of source adapters: **[open]**.

### 4.2 Remediate
Repairs damaged PDFs (`pikepdf`) and adds a text layer to scans (`ocrmypdf`). Records per document whether OCR was applied, because OCR quality is a covariate for everything downstream. **[decided]**

### 4.3 Parse
GROBID `processFulltextDocument`, pinned to an exact 0.9.x version named in the project configuration and recorded per document. **[decided]**

Request parameters **[decided]**:

- `consolidateHeader=1` — verify header metadata against Crossref (contact address from the environment).
- `consolidateCitations=0` — reference consolidation is a separate, later stage (4.5). Running it inline would couple roughly 50 registry lookups per document, and their failures, to text extraction.
- `includeRawCitations=1`, `includeRawAffiliations=1`.
- `segmentSentences=1` — sentence elements `<s>`.
- `teiCoordinates=persName,figure,ref,biblStruct,formula,head,note,title,s,p`.

Server settings (JVM heap, concurrency) are project configuration, since they depend on the machine.

**Fallback.** When GROBID fails on a document, a second parser produces markdown directly and the document is flagged `text_source = fallback`. The fallback parser is one of the current vision-language document parsers, selected by a bake-off on a sample of the project's own PDFs; it must have a licence compatible with BSD-2-Clause distribution. **[open]** `pymupdf4llm` as fallback: **[rejected]** (AGPL).

### 4.4 Derive
From TEI, with `lxml` and no framework **[decided]**:

- **Markdown**, a human-reading view with section hierarchy and page-break markers as HTML comments (`<!-- page 5 -->`). Disposable; never an input to another stage. **[decided]**
- **Full-text index** in SQLite FTS5, for exact-string search. No plain-text file on disk. **[decided]**

Chunking for retrieval reads TEI directly, not markdown (section 8.1). **[decided]**

### 4.5 Metadata
Reconciles bibliographic data from GROBID's header, the acquisition source and external registries; logs conflicts instead of silently picking a winner. Resolves cited references as a separate, rate-limited, restartable pass (against a registry API, a local matching service, or a downloaded snapshot — **[open]**).

**Printed page numbers** are derived per document as an offset between PDF page index and printed page. The offset is trusted only if verified: the printed page range must match the PDF page count, or the PDF's own page labels must agree. Cover sheets added by publishers and archives make the naive offset wrong. Documents that fail the check are flagged and cited by PDF page. **[decided]**

### 4.6 Extract
Section 7.

### 4.7 Normalize
Section 7.5.

### 4.8 Index and retrieve
Section 8.

### 4.9 Validate
Section 9.

### 4.10 Job model
One **orchestrator** process on one machine owns the database and the data root. Workers are stateless HTTP services (GROBID servers, LLM endpoints, the vector store) that may run on any number of machines; the orchestrator distributes requests among the endpoints listed in the project configuration. **[decided]**

The database is never opened from more than one machine. A distributed queue with SQLite shared over a network filesystem: **[rejected]** (file locking is unreliable there).

Job state is one row per document and stage (status, endpoint, attempts, last attempt, tool version, error). Every stage can be interrupted and resumed, and distinguishes "attempted and failed" from "not attempted".

## 5. Project configuration

A project is a directory. **[decided]**

```
myproject/
  project.yaml        # paths, endpoints, models, views, validation settings; has a config version
  schema.yaml         # extraction schema: mention categories and paper attributes
  prompts/            # prompt templates, one file per variant
  vocab/              # seed vocabularies (CSV or JSON)
  sources.yaml        # acquisition sources
```

Rules:

- The command line takes the project directory: `cementmixer <stage> --project <dir>`. **[decided]**
- Configuration is validated on load (Pydantic); an invalid project fails before any work starts. **[decided]**
- Secrets and personal data (API keys, the contact address sent to registries) come from environment variables, never from files in a repository. **[decided]**
- Language-dependent settings — embedding model, full-text tokenizer, prompt language — are project configuration. **[decided]**
- The extraction schema is declarative (`schema.yaml`). **[decided]** It needs no programming from an adopting group and keeps storage and normalization generic; it is limited to the mention/attribute shape of section 7.1. A Python module with arbitrary models supplied by the project: **[rejected]**.
- Real projects live in their own repositories or directories, outside this one. **[decided]**

## 6. Storage

### 6.1 Document identity
- `paper_id` is the primary key everywhere: a scheme-prefixed identifier such as `doi:10.1234/abcd.5678`, `isbn:9780000000000`, `arxiv:2401.00001` or `local:<project-assigned>`. DOIs are lower-cased first (they are case-insensitive). **[decided]** Requiring DOIs now and generalizing later: **[rejected]** (it means changing the primary key after data exists).
- The **stem** is the file-name form of the identifier: every non-alphanumeric character replaced by `_`. For the `doi` scheme the stem is built from the DOI alone (`10_1234_abcd_5678`); for other schemes it is prefixed with the scheme (`isbn_9780000000000`). **[decided]**
- The stem is lossy, so it is never parsed back into an identifier. It has a UNIQUE constraint; a collision stops the import with an error instead of overwriting files. **[decided]**

### 6.2 Filesystem
Flat by artefact type, one file per document in each directory, the stem in every file name. **[decided]**

```
pdf/    {stem}.pdf
tei/    {stem}.tei.xml
md/     {stem}.md
meta/   {stem}.meta.json
extr/   {stem}.{view}.extraction.json
```

- Files identify themselves without their directory; stage-wide operations are one-liners on a single directory.
- No sharding into subdirectories; current filesystems handle flat directories of this size, and a derived directory tree would be a second answer to "where is this document".
- A directory per document with generic file names (`papers/{id}/source.pdf`): **[rejected]**.
- Qualified extensions (`.tei.xml`, `.meta.json`) so that a later second XML or JSON artefact cannot collide.
- Paths are not stored in the database; they follow from stem and type. **[decided]**

| Artefact | Produced by | Status |
|---|---|---|
| `.pdf` | acquire / remediate | Input. |
| `.tei.xml` | parse | Canonical. Regenerated only by a deliberate re-parse; GROBID version recorded. |
| `.md` | derive (or fallback parser) | Reading view. Regenerable, except for fallback documents, where it is the only text. |
| `.meta.json` | metadata | Deterministic export of the document's database record, so that a copied file set is self-describing. The pipeline never reads it back. **[decided]** |
| `.{view}.extraction.json` | extract | Deterministic export of the resolved extraction for one view. Never read back. Raw per-run output is not written to disk. **[decided]** |

### 6.3 Database
One SQLite database per project, single writer (the orchestrator). The schema carries a version and is changed only through numbered migrations, because installations will upgrade across releases. **[decided]**

Tables **[proposed]** — column lists are the starting point for the per-module design discussion, not final:

```sql
schema_version   (version, applied_at)

papers           (paper_id PK, stem UNIQUE, doi UNIQUE NULL, doc_type, title, authors JSON,
                  year, container, page_first, page_last,
                  page_offset, page_offset_status,      -- verified | unverified | none
                  ocr_applied, text_source,             -- tei | fallback
                  parser_version, token_count, added_at)

jobs             (paper_id, stage, status, endpoint, attempts, last_attempt,
                  tool_version, error,  PK (paper_id, stage))

metadata_conflicts (paper_id, field, source, value, resolved_value, noted_at)

cited_refs       (ref_id PK, paper_id, raw_citation, cited_doi, cited_paper_id, status)

fulltext         FTS5 (paper_id, body)

extraction_runs  (run_id PK, label UNIQUE, provider, model, model_digest,
                  runtime, runtime_version, params JSON,
                  prompt_variant, prompt_sha256, schema_sha256, input_policy, created_at)

paper_extractions (paper_id, run_id, endpoint, input_sha256, input_tokens,
                  output JSON, created_at,  PK (paper_id, run_id))

mentions         (paper_id, run_id, category, match_key, raw_text, role,
                  context_snippet, section, extra JSON,
                  PK (paper_id, run_id, category, match_key))

attributes       (paper_id, run_id, attribute, value)

canonical_terms  (canonical_id PK, category, label, source, external_id,
                  UNIQUE (category, label))

term_aliases     (category, match_key, canonical_id, status,   -- auto | reviewed
                  reviewer, reviewed_at,  PK (category, match_key))

paper_terms      (view, paper_id, category, canonical_id, role, role_source,  -- auto | reviewed
                  role_conflict, support, n_runs, mention_count,
                  PK (view, paper_id, category, canonical_id))

paper_attributes (view, paper_id, attribute, value, value_source, conflict, support, n_runs)

view_papers      (view, paper_id, complete, built_from_sha256)

role_reviews     (view, paper_id, category, canonical_id, role, reviewer, reviewed_at)

gold_samples     (sample, paper_id, stratum)
gold_terms       (sample, paper_id, category, canonical_id, role, annotator)
```

`mentions` and `attributes` are the per-run output of `paper_extractions` in relational form. `paper_terms` and `paper_attributes` — the relations that aggregate queries read — are derived tables, rebuilt by the merge rule of section 7.4 and never edited by hand. `view_papers.built_from_sha256` records the configuration, runs, aliases and reviews a document's rows were built from, so stale rows are detectable.

## 7. Structured extraction

### 7.1 Schema
The extraction schema is data supplied by the project, not code in the software. It has two kinds of element. **[decided]**

**Mention categories.** Each has a name, a description and examples (used to build the prompt), a list of allowed roles, and optional extra fields. Every mention, in every category, carries:

| Field | Content |
|---|---|
| `raw_text` | The exact string as it appears. |
| `context_snippet` | About 50 words around it, for disambiguation during normalization. |
| `section` | The section heading it appeared under, if known. |
| `role` | One of the category's roles, or null. |

Roles exist on every category because a document that discusses, compares or criticises something must not be counted as using it. A typical set is `used` / `discussed` / `mentioned`; the project defines the actual values and lists them from strongest to weakest, which is the precedence order used in merging (7.4).

**Paper attributes.** Document-level fields, each either free text or one of a fixed list (for example document type: empirical / theoretical / review). They supply the denominators and groupings for aggregate queries.

Example `schema.yaml`:

```yaml
categories:
  - name: stat_methods
    description: Statistical methods applied to data in this document.
    roles: [used, discussed, mentioned]
  - name: tools
    description: Software used to collect or analyse data.
    roles: [used, mentioned]
    extra_fields: {version: string}
attributes:
  - name: paper_type
    values: [empirical, theoretical, review, other]
```

The Pydantic models used for constrained decoding are generated from this definition at run time.

### 7.2 Extraction runs and provenance
An extraction run records everything needed to tell two runs apart and to repeat one: provider, model, model file digest (for local models), runtime and its version, decoding parameters including seed, prompt variant and hash of the prompt text, hash of the schema, and the input policy. Each per-document result additionally records the endpoint that served it, a hash of the input text and its token count. **[decided]**

Raw output of every run is kept in `paper_extractions` permanently. Re-running normalization or changing a view never calls a model again. **[decided]**

### 7.3 Input and output
- **Input is the whole document body**, not selected sections. Selecting by section heading gives documents with conventional headings better input than documents without, which is a systematic quality difference between kinds of document. **[decided]** Selection by heading patterns: **[rejected]** as default; a project may configure an input policy if documents exceed the model's context.
- The document comes first in the prompt and the instructions last, so that several prompt variants over the same document share a cached prefix. **[decided]**
- Output is enforced by the runtime's schema-constrained decoding (local) or native structured output (API). No parsing-retry loop and no wrapper library. **[decided]**

### 7.4 Views and merging
A view names a set of extraction runs and the settings of the merge rule. Typical projects define one view restricted to a single uniform extractor configuration (for aggregate statistics, where uneven extraction quality across documents would be a confound) and one "best available" view (for reading and retrieval filters). Which views exist is project policy. **[decided]**

Merging happens at the level results are reported — document × canonical term — and therefore after normalization. Agreement between runs cannot be judged on strings: three runs that report the same thing in three wordings would count as three unsupported mentions. **[decided]**

Merge rule **[decided]**:

1. **Strings are only deduplicated.** Within one run, document and category, mentions with the same `match_key` (raw text after Unicode NFKC normalization, case folding, whitespace collapsing and stripping of surrounding punctuation) are collapsed into one. All mentions of all runs are kept in `mentions`; nothing is dropped at this level.
2. **Role within a run.** A category's roles are listed in the schema from strongest to weakest; that order is the precedence. If one run gives several roles for the same canonical term in a document, the strongest wins: a document that uses and also discusses something uses it.
3. **Support per canonical term.** `support` is the number of distinct runs in the view with at least one mention that maps to the term; `n_runs` is the number of runs in the view.
4. **Role across runs.** The majority role among supporting runs wins. A tie sets `role_conflict` and is resolved by the view's `tie_break` setting: `weaker` (default; favours precision) or `stronger` (favours recall).
5. **Optional human review of ties.** With `review_ties` enabled for a view (default: disabled), tied roles are also placed in a review queue, which can be restricted to a selection of documents by any metadata filter. A reviewer's decision is stored in `role_reviews` and overrides the automatic resolution (`role_source = reviewed`); until a tie is reviewed, the `tie_break` result stands, so results are always defined. The intended use is an analysis of a subset of the corpus, where the number of ties is small enough to check by hand.
6. **Paper attributes.** Single-valued attributes are resolved by majority with the same tie-break and review option, using the order of values in the schema as precedence; multi-valued attributes are treated like terms.
7. **Completeness.** With `require_complete` set (default), a document for which any run of the view is missing is marked incomplete in `view_papers` and has no rows in the view. Merging it from fewer runs would give it lower recall than the rest. A "best available" view switches this off.
8. **Threshold.** All terms are stored with their `support`. A minimum support per category, set in the view, is applied when the view is queried or exported, so changing it needs no rebuild. Keeping `support` also leaves open the alternative of using it as a weight, calibrated on the gold sample, instead of a cut-off. **[open]** which of the two a project uses is decided per analysis; the threshold is the default.

The rule is deterministic and implemented in one place. `paper_terms`, `paper_attributes` and the exported sidecars are rebuilt by it from `mentions`, `attributes`, `term_aliases` and `role_reviews`.

Accepting terms on lower support raises recall and lowers precision. Acceptance criteria for a configuration must therefore state both. **[decided]**

### 7.5 Normalization
Free text is extracted first and normalized afterwards; forcing a controlled vocabulary at extraction time is brittle and lossy. **[decided]**

1. **Seed.** Canonical terms and aliases are loaded from the project's `vocab/` files in one plain format (category, label, aliases, optional external identifier). Converting any external registry into that format is the project's job, outside the core. **[decided]**
2. **Match.** Mentions whose `match_key` equals a known alias are linked automatically.
3. **Cluster.** Remaining mentions are grouped by embedding similarity, then merged and labelled with LLM assistance.
4. **Review.** People confirm or correct proposed canonical labels; `term_aliases.status` records what has been reviewed and by whom. The work is designed to be shared among several reviewers. Review tooling: **[open]**.
5. **Incremental.** New documents go through match first; only unmatched mentions reach review.

## 8. Retrieval

### 8.1 Chunking
Chunks are built from TEI sentences, grouped up to a target size without crossing section boundaries, so page spans are exact even across page breaks. Fallback documents are chunked from their markdown, with page information from page markers only. Target size and overlap: **[open]**; chunking is cheap to redo.

Chunk payload **[decided]**: `paper_id`, `chunk_id`, `doc_type`, `pdf_page_start/end`, `printed_page_start/end` (when verified), `section`, `year`, `container`, `text`, plus canonical term IDs of the document from the reading view once normalization is stable.

### 8.2 Vector store
A thin interface — `upsert_chunks`, `query`, `delete_by_paper_id` — with one implementation. **[decided]**

Implementation: **Qdrant server** (single binary or container). **[decided]** Reasons: filtering during graph traversal for selective filters; sparse vectors alongside dense for hybrid search with server-side fusion, which matters for technical terminology; memory-mapped storage with ample headroom at this scale. The Python client's local mode is for tests only: it is not the server engine and is unsuitable beyond a few thousand points. An in-process engine instead of a server: **[rejected]** for now (multi-user access is required; the embedded product is still beta).

Each collection records the embedding model and dimension.

### 8.3 Models
- **Embedding model**: project configuration, chosen by a retrieval test on the project's own queries. **[open]** per project.
- **Reranker**: **[open]**.
- **Answer generation**: through the model interface of section 10; answers cite `Author (Year: page)` from chunk payload. **[decided]**

### 8.4 Evaluation
Each project keeps a small set of real questions with known relevant passages; changes to chunking, embedding or fusion are judged against it. **[decided]**

### 8.5 User interface and access
A retrieval API and a web interface whose filters are generated from the project's schema. Technology: **[open]**. Access control is not built in; installations serving licensed full text must sit behind the institution's authentication, and the user guide says so. **[proposed]**

## 9. Validation

Extraction output is validated against **human-coded** documents. Agreement between two models is reported as agreement, never as accuracy. **[decided]**

The software provides **[decided]**:

- drawing a stratified sample, with stratification variables and sizes from project configuration (any metadata columns; strata must be coarse enough to be filled);
- import of human annotations into `gold_samples` / `gold_terms`;
- precision and recall per category at the level results are reported: document × canonical term, after normalization;
- estimators that combine machine labels on the full corpus with the gold sample to give corrected aggregates with confidence intervals (prediction-powered inference; design-based supervised learning). Choice of implementation: **[open]**.

A stronger model may serve as a second annotator or for adjudication, as a separate extraction run.

## 10. Model and service interfaces

Extraction, embedding and answer generation each sit behind a small interface with two adapters: any OpenAI-compatible HTTP endpoint (llama.cpp, Ollama and similar local runtimes) and the Anthropic API. Model names and endpoint lists are project configuration. **[decided]**

A project may run entirely locally, entirely through an API, or mixed; that is policy, not architecture. When several machines or runtimes serve one run, the endpoint is recorded per result, since backends are not bit-identical.

vLLM as the assumed local runtime: **[rejected]** as a default (no first-class support on Apple Silicon or on integrated AMD graphics); it remains usable through the OpenAI-compatible adapter where it runs.

## 11. Package structure

Package `cementmixer`, sources under `src/`. Proposed top-level modules **[proposed]** — classes and functions inside each are designed module by module, in discussion, before implementation:

| Module | Responsibility |
|---|---|
| `common` | identifiers and stems, paths, project configuration, database access and migrations |
| `acquire`, `remediate`, `parse`, `derive`, `metadata` | stages 4.1–4.5 |
| `extract`, `normalize` | section 7 |
| `index`, `retrieve` | section 8 |
| `validate` | section 9 |
| `models` | adapters of section 10 |
| `cli` | the `cementmixer` command |

Import rules, enforced with import-linter **[decided]**:

- stages import `common` and `models`, never each other;
- nothing in `cementmixer` imports from a project or example.

**Demo project.** The repository bundles one project: a few hundred open-access papers (ACL Anthology or a comparable open collection) with its own configuration, schema, prompts and vocabulary. **[decided]** It serves three purposes: the quick start in the user guide, the corpus for integration tests, and the check that the core works from configuration alone. For the last purpose its schema is written for the demo corpus and is not a copy of any real project's schema. Exact source and licence terms of the demo papers: **[open]**.

## 12. Shipping

- Single console command `cementmixer`. **[decided]**
- Installable from the package index; user guide with installation and a quick start on the bundled demo project. **[decided]**
- A compose file starting the external services (GROBID, Qdrant, an LLM endpoint). **[proposed]**
- No AGPL-licensed dependency in the core. **[decided]**
- Database migrations and a versioned project configuration (sections 5, 6.3). **[decided]**
- Known limits stated in the user guide: GROBID is weakest on non-English text, books and heavily formatted material; access control is the installation's responsibility.

## 13. Open items

1. Fallback parser: bake-off and licence check (4.3).
2. Reference resolution backend (4.5).
3. Acquisition source adapters (4.1).
4. Demo project: source collection and licence terms (11).
5. Review tooling for normalization and for role ties (7.4, 7.5).
6. Chunk size and overlap; reranker (8.1, 8.3).
7. User interface technology (8.5).
8. Estimator implementation (9).

## 14. Glossary

- **TEI-XML** — the XML format GROBID emits; the canonical representation of a document.
- **Stem** — file-name form of a `paper_id` (6.1).
- **Sidecar** — a per-document file accompanying the PDF (`.meta.json`, `.extraction.json`).
- **Match key** — normalized form of a mention's text used for deduplication and alias lookup (7.4).
- **Hybrid search** — retrieval combining dense (embedding) and sparse (term-based) vectors.
- **Gold sample** — documents annotated by people, used as reference in validation.
