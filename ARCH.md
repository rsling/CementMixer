# Linglitter — Project Overview

*A corpus-analysis infrastructure for the history of linguistics, 2001–2025.*

## What it is

We have ~40,000 linguistics papers spanning 2001–2025 (books excluded for now). Linglitter is the infrastructure to do two things with them:

1. **Retrieval** — a semantic search system (RAG) over the whole corpus, so we can ask real research questions and get back relevant passages, cited down to the printed page.
2. **Structured extraction** — pulling typed facts out of every paper: statistical methods used, corpora drawn on, theoretical frameworks, software tools, and languages studied.

The extraction half powers the flagship output: **a methodological trends paper tracking how linguistics research has changed over ~25 years.**

## The trends paper

The goal is to *quantify* shifts in the field that are usually only described impressionistically. For example:

- The share of syntax papers using mixed-effects models by year — the quantitative turn, actually measured.
- BNC vs. COCA vs. CHILDES vs. custom-built corpora over time.
- The rise and fall of theoretical frameworks (Minimalism, HPSG, Construction Grammar, Optimality Theory, …) by real usage rather than reputation.
- Which languages get studied — whether typological coverage is broadening or staying Anglocentric.

A version of this was attempted ~10 years ago with manual extraction and student assistants; it didn't scale. Linglitter is the scalable retry.

## The pipeline in one breath

PDF → **GROBID** (produces structured TEI-XML, the single source of truth) → derived markdown/text → embeddings into **Qdrant** for retrieval.

In parallel, a **local LLM** (Qwen 2.5 72B / Llama 3.3 70B) does free-text extraction of the typed facts, followed by a **normalization pass** that clusters messy free-text mentions ("LMEM," "mixed model," "lme4 analysis") into canonical buckets so the trend charts actually mean something.

## Two design principles worth knowing up front

**Uniform extraction quality.** We deliberately run the *same* local model over the entire corpus for the trends paper, rather than routing high-citation papers to a stronger model. Non-uniform quality would be a confound: papers extracted with a higher-recall model would spuriously appear to use more methods, correlating with whatever the selection criterion was. Frontier models (Sonnet) are used only on a stratified validation sample — to measure and correct the local model's systematic errors, not to do primary extraction.

**Everything is decoupled and auditable.** Each pipeline stage is a separate pass; raw TEI is preserved; "considered and rejected" alternatives are documented. No framework magic, thin swappable abstractions. The normalization work is designed to be distributed across colleagues.

## Where a new collaborator plugs in

The natural entry point is the **normalization pass (Pass 2)**: clustering free-text mentions into a controlled vocabulary, with human review of the emerging canonical labels. It's where domain expertise matters most, and the work is built to be shared. The resulting controlled vocabulary is itself a publishable research artefact.


# Linglitter: Filesystem & Storage Layout

Reference for how per-paper data is named, laid out on disk, and split between the filesystem and SQLite. Reflects decisions made up to the start of the extraction pass.

## Core principles

1. **Stable per-paper stem.** Every file belonging to a paper shares one stem: the underscore-mangled DOI (every non-alphanumeric character replaced by `_`). Example: DOI `10.1353/lan.2025.a969615` → stem `10_1353_lan_2025_a969615`. The stem is the same key used as the primary key in the master DB, the filename across all artifact types, and the join key in SQLite.

2. **Files self-identify.** Because the stem is in every filename (not just a parent directory), any single file is identifiable on its own — after a copy, a grep hit, an email attachment, whatever. No file's identity depends on its directory position.

3. **One source of truth per fact.** The authoritative DOI lives in the master DB and in the per-paper metadata sidecar, never inferred back from the (lossy) mangled filename. Derived artifacts are never treated as authoritative for anything their source already holds.

4. **Disk holds resolved artifacts; SQLite holds the run-by-run record.** Anything multi-valued, historical, or queryable (audit rows, conflicts, job state) lives in SQLite. Disk gets exactly one resolved file per artifact type per paper. On-disk duplication of in-DB data is treated as clutter and avoided.

## Directory structure

Flat-by-type. PDFs are **not** sharded into DOI-prefix subdirectories — APFS handles a flat ~37k-entry directory fine, DOI prefixes cluster too unevenly to shard cleanly, and a derived directory tree would be a second source of truth for "where is this paper" that the master DB already answers.

```
pdf/    10_1353_lan_2025_a969615.pdf
tei/    10_1353_lan_2025_a969615.tei.xml
md/     10_1353_lan_2025_a969615.md
meta/   10_1353_lan_2025_a969615.meta.json
extr/   10_1353_lan_2025_a969615.extraction.json
```

One directory per artifact type, one file per paper inside each. This makes per-stage batch operations ("reprocess all TEIs", "rsync just the markdown") one-liners against a single directory, which matches how the pipeline actually runs — per stage, rarely per paper.

### Why flat-by-type over directory-per-paper

A `papers/{stem}/source.pdf` layout would put fixed generic filenames (`source.pdf`, `tei.xml`) inside per-paper directories. That makes a file unidentifiable once separated from its directory, and duplicates the stem in both path and filename. Flat-by-type keeps every file self-identifying and keeps stage-wide operations trivial.

## File types

| Extension | Directory | Produced by | What it holds |
|---|---|---|---|
| `.pdf` | `pdf/` | acquisition | Source PDF, as collected. Input to GROBID. |
| `.tei.xml` | `tei/` | GROBID | Canonical structured extraction (TEI-XML). The single source of truth from which markdown and text are derived; never re-derived. |
| `.md` | `md/` | `tei_to_markdown.py` | Human-readable markdown derived from TEI. Page-break markers, section hierarchy. Disposable — regenerable from TEI. |
| `.meta.json` | `meta/` | metadata pass | Paper-level metadata sidecar: authoritative DOI, bibliographic fields, provenance of metadata reconciliation. |
| `.extraction.json` | `extr/` | structured extraction pass | The **resolved** per-paper structured extraction (one `PaperExtraction`). See below. |

### Why qualified extensions

`.tei.xml` rather than bare `.xml`, and `.meta.json` rather than bare `.json`, so that a future second XML or JSON artifact can't collide. `.md` and `.pdf` have no plausible sibling and stay bare. Double extensions glob cleanly (`*.tei.xml`).

## The extraction sidecar: resolved output, not raw runs

`.extraction.json` is the serialized `PaperExtraction` — **one resolved extraction per paper**, 1:1 with the paper like every other sidecar.

The structured-extraction pass runs multiple model/prompt variants per paper (for recall) and may apply a frontier-model (Sonnet) override on validation-sample papers. All of those individual runs are recorded **in SQLite** (`paper_extractions`, multiple rows per paper, distinguished by `extraction_model` + `extraction_prompt_variant` + `extraction_version`). The sidecar on disk is the single *resolved* result: the union/merge of variants with any override applied.

This keeps winner-selection in SQL, where it belongs, rather than in the filesystem via variant-suffixed filenames. There is deliberately **no** scenario where raw per-model/per-prompt JSON sits on disk — that information is handled in the DB, and on disk it would be clutter.

### Schema kept on mentions

The sidecar preserves the mention-level `role` discriminators from the plan — `object_of_study` vs. `comparison` vs. `mentioned` for languages, `primary`/`comparison`/`mentioned` for corpora. A flat list would lose the discriminator that stops survey/review articles (which namecheck many languages and corpora they don't actually use) from polluting typological-coverage and corpus-usage counts. The human-readable view is generated on the fly from this JSON (or from the DB), never persisted, since a stored projection goes stale the moment extraction is re-run.

### Regeneration is derived and must be deterministic

The resolved `.extraction.json` is *derived* from the SQLite audit rows: union the variants, apply the override, write the winner. That regeneration logic lives in one deterministic place (same shape as the `tei_to_markdown.py` step), so the sidecar and the `paper_extractions` table can't silently drift. This is the failure mode the disk/DB split exists to prevent.

## What lives in SQLite, not on disk

- **Master bibliographic table** — DOI (primary key), basic bibliographic info, filename/stem. The authoritative answer to "where is this paper" and "what is its real DOI", so collisions from the lossy filename mangling are a non-issue.
- **Paths + queryable fields** — title, authors, year, journal, doi, doc_type, extraction_status, etc.
- **`paper_extractions`** — the multi-row audit trail: one row per model/prompt-variant run, raw `PaperExtraction` JSON, model + prompt-variant + version + timestamp. The source from which the resolved sidecar is regenerated.
- **References / citations tables.**
- **Metadata conflict log** — conflicts found during metadata reconciliation across sources.
- **Job/queue state** — restart-safe per-paper job tracking for the sharded GROBID run (stem + status + machine + last attempt).

## Summary

| Concern | Where it lives |
|---|---|
| One resolved artifact per paper per type | Disk, flat-by-type, shared stem |
| Authoritative DOI / bibliographic facts | Master DB (+ `.meta.json` sidecar) |
| Run-by-run extraction history | SQLite `paper_extractions` |
| Winner selection across variants | SQL, then materialized to `.extraction.json` |
| Human-readable extraction view | Generated on the fly, never stored |
| Canonical structured source | `.tei.xml` (TEI), everything else derived |


# Linglitter: Extraction & Indexing Pipeline — Plan
 
Context for a `/plan` session in Claude Code. Decisions made, open items flagged.
 
## Scope
 
Build the extraction and indexing layer for ~45k papers and books (growing ~2k papers + ~100 books/year). Two outputs downstream: RAG retrieval system for colleagues + methodological review paper requiring structured per-paper extraction.
 
## Architecture decisions
 
### Extraction: GROBID as primary, single source of truth
 
- Run GROBID across the corpus on the M1 Max (and shard to the Z2 Mini boxes for parallelism).
- TEI-XML is the canonical structured artefact. Everything else is **derived** from TEI — no parallel pymupdf4llm pipeline as a separate source of truth.
- Keep pymupdf4llm as a **fallback only** for PDFs where GROBID fails entirely. Flag fallback cases in SQLite so we know which papers have structured vs unstructured text.
### GROBID configuration
 
Hit `processFulltextDocument` with:
 
- `consolidateHeader=1` — CrossRef-verify header metadata (with polite-pool `mailto`)
- `consolidateCitations=1` — CrossRef-verify references (rate-limit accordingly; expensive)
- `includeRawCitations=1` — keep original citation strings for debugging
- `includeRawAffiliations=1` — useful for the deferred bibliometrics project
- `segmentSentences=1` — emit `<s>` sentence boundaries
- `teiCoordinates=persName,figure,ref,biblStruct,formula,head,note,title,s,p` — enables page/coordinate tracking on these elements
Server tuning:
 
- JVM heap: bump to 8–16 GB
- Concurrency: start at 10–16 per machine, watch CPU/memory before pushing higher
- Log failures explicitly; distinguish "consolidation attempted and failed" from "consolidation succeeded"
### Page-number handling
 
- GROBID gives **PDF page** in `coords` attributes (1-indexed, first number in `coords="3,72.0,142.5,468.0,12.0"`).
- Printed page numbers are derived: extract page range from `<biblStruct>` header (`<biblScope unit="page" from="234" to="267"/>`), then offset by PDF page. Example: PDF page 5 of an article spanning pp. 234–267 → printed page 238.
- Caveat: edited volumes and books are messier — handle these as special cases later.
- For page-accurate spans across page breaks: work at sentence (`<s>`) level, not paragraph.
### File layout per paper
 
```
papers/{paper_id}/
  source.pdf
  tei.xml         # canonical, never re-derive
  text.md         # human-readable, page-break markers, section hierarchy
  text.txt        # plain text for grep / SQLite FTS5
  meta.json       # paper-level metadata sidecar
```
 
SQLite stores paths + queryable fields (title, authors, year, journal, doi, doc_type, extraction_status, etc.) plus references/citations tables.
 
### TEI → Markdown/text conversion
 
- Roll our own with `lxml`. Maybe ~100 lines. Aligns with the "no frameworks when visibility matters" principle.
- Page break markers as HTML comments (`<!-- page 5 -->`) — survives markdown processors, easy to grep, easy to parse back into chunk metadata.
- Inline citation handling: keep readable for v1 ("as Smith (2010) argued"). Re-evaluate later. Markdown is the stable artefact; re-embedding is cheap if we change our minds.
### Chunk metadata schema (target shape)
 
```python
{
    "paper_id": "...",
    "chunk_id": "...",
    "doc_type": "article" | "book" | "chapter",
    "pdf_page_start": 5,
    "pdf_page_end": 5,
    "printed_page_start": 238,
    "printed_page_end": 238,
    "section": "3.2 Methods",
    "year": 2018,
    "journal": "...",
    "text": "..."
}
```
 
This lets us format citations as "Name (Year: 238)" at query time.
 
### Vector store: Qdrant (leaning, not final)
 
Moving away from ChromaDB. Reasons:
 
- Filterable HNSW (in-traversal, not post-filter) — important for selective filters like year + journal + section.
- Native sparse vectors (BM25-style) for proper hybrid search — important for technical linguistics terminology that dense embeddings gloss over.
- Better storage flexibility: HNSW index in RAM, full-precision vectors memmapped to disk. Comfortable headroom for 10+ year growth.
- Embedded mode (no server) for single-user simplicity, matching Chroma's DX.
- Single Rust binary, predictable memory, WAL + snapshots for durability.
Scale check: ~2M chunks today (40.5k papers × ~20 chunks + 4.5k books × ~200 chunks ≈ 1.7M; round up), growing ~60k chunks/year. After 10 years, ~2.3M. Trivial for Qdrant.
 
**Action**: write a thin retrieval interface (`upsert_chunks`, `query`, `delete_by_paper_id`) so the backend choice is swappable. Decouple now, swap later if needed.
 
### What we are NOT building yet
 
- The chunking strategy itself — markdown is the stable input; chunking happens later and can be re-run.
- Structured per-paper extraction (statistical methods, corpora, frameworks) — separate pass after TEI is in place.
- Fine-tuning workflow — deferred.
## Open items / decisions to make in `/plan`
 
1. **Run order**: start GROBID on what we have now, in parallel with writing the TEI→MD/text converter. By the time GROBID finishes pass 1, derivations are ready.
2. **Storage location for TEI**: files on disk + path column in SQLite (decided — easier to grep/debug than blobs).
3. **Sharding GROBID across Mac Studio + 2× Z2 Mini**: design the work queue, failure logging, restart-safe job tracking. Likely a simple SQLite-backed job table with paper_id + status + machine + last_attempt.
4. **CrossRef consolidation rate**: with `consolidateCitations=1` we will hit CrossRef hard. Confirm polite-pool throughput is sufficient; possibly stage citation consolidation as a separate pass to avoid coupling its failures to text extraction.
5. **Glossa gap and the remaining ~2/3 of PDFs**: still in acquisition phase; extraction pipeline must be restart-safe so we can feed new PDFs as they arrive.
6. **Qdrant final decision**: spend an afternoon prototyping with Qdrant embedded mode against a sample of ~100 papers' chunks before committing. Verify hybrid search + filtering work as expected on real linguistics queries.
## Immediate next steps
 
1. Stand up GROBID on the Mac Studio with the config above.
2. Build the SQLite-backed job queue + worker for distributing PDFs across the three machines.
3. Write `tei_to_markdown.py` and `tei_to_text.py` (lxml-based) against a handful of test TEIs.
4. Prototype Qdrant embedded mode with a sample collection; confirm the retrieval interface abstraction works against both Chroma and Qdrant.
5. Iterate.
 

# Linglitter: Structured Extraction — Plan
 
Deferred pass. Runs after the TEI extraction and indexing pipeline is in place. Feeds the methodological trends paper and (as Qdrant payload filters) the RAG system.
 
## Scope
 
Per-paper extraction of typed facts into SQL, enabling aggregation queries like "share of syntax papers using GLMMs by year" or "frequency of BNC vs. other corpora over time." Not a goal of the RAG retrieval layer — retrieval ranks chunks against queries, it doesn't aggregate.
 
Targets (initial):
 
- **Statistical methods** (ANOVA, GLMM, t-test, Bayesian regression, ...)
- **Corpora** (BNC, COCA, CHILDES, custom-built, ...)
- **Theoretical frameworks** (Minimalism, HPSG, LFG, Construction Grammar, Optimality Theory, ...)
- **Software/tools** (R, lme4, Praat, ELAN, PsychoPy, ...) — cheap to extract alongside, useful signal
- **Languages studied** — useful for typological-coverage angle of the trends paper
Out of scope for v1: anything requiring deep semantic understanding of claims (hypotheses tested, findings, theoretical contributions). Those are RAG territory.
 
## Architecture
 
### Two-pass design
 
The hard problem is normalization, not extraction. "Linear mixed-effects model," "LMEM," "mixed model," and "lme4 analysis" all need to land in one bucket for the trend chart to mean anything. Same for framework names, corpus names, etc. Forcing a controlled vocabulary at extraction time is brittle and lossy; extracting free text and normalizing after is more robust.
 
**Pass 1: Free-text extraction.** Per paper, emit lists of mentions as they appear in the text. Preserve exact strings. Multiple mentions of the same thing are fine — dedup happens later.
 
**Pass 2: Normalization.** Cluster free-text mentions into canonical forms. LLM-assisted, with human review of the emerging controlled vocabulary. Output: a `canonical_terms` table mapping raw strings → canonical IDs, plus a `paper_terms` join table. Normalization workload can be distributed across well-informed colleagues, which is a design feature, not a bug — it also builds buy-in for the infrastructure.
 
This separation also means we can re-run normalization with a refined vocabulary without re-running extraction (expensive), and we can extend the controlled vocabulary as the corpus grows.
 
### Input granularity
 
Don't send full papers. Abstract + methods section is enough for stats, software, and corpora. Framework and language identification often needs intro/discussion too. Per-paper input budget: maybe 15–25k tokens of selected sections, not the whole TEI.
 
Section selection uses GROBID's `<head>` elements — match against a small list of section-name patterns ("Method", "Methods", "Materials and Methods", "Procedure", "Analysis", "Statistical analysis", "Participants", ...). Fallback: send abstract + first/last 5k tokens of body when no matching headers are found.
 
### Extraction engine: local-first with frontier validation
 
**Primary extractor**: local model on the Z2 Mini / M1 Max boxes. Candidates: Qwen 2.5 72B and Llama 3.3 70B at decent quants — both fit comfortably in 128 GB unified memory. Choice between them, or use of both, decided by the pilot (see below).
 
**Why local-first**:
 
- Reproducibility — the trends paper benefits from an extraction step that can be re-run indefinitely without API dependency.
- No vendor lock-in; aligns with the broader project principle.
- Funds are available but not unlimited; uniform Sonnet extraction across 45k papers is unnecessary given local model quality on this task.
- No time pressure; multi-week runs on the local boxes are fine.
**Frontier model (Sonnet or equivalent) is used for validation, not primary extraction**. See "Stratified validation sample" below. Frontier extractions on individual papers overwrite local extractions in the database for those papers, but the original local-model extraction is always preserved.
 
### Decoupling extraction quality from citation weight
 
Tempting alternative considered and rejected: send influential papers (by citation count) to Sonnet, keep local-model output for the rest, possibly with a probabilistic cutoff. Rejected because **non-uniform extraction quality across the population is a confound for the trends paper**: papers extracted with higher-recall models will appear to use more methods, which would correlate spuriously with whatever the selection criterion is (citations, influence, recency, ...).
 
**Decision**: extraction quality is uniform across the corpus for the purposes of the trends paper. The local model runs on everything. Sonnet is used only for the stratified validation sample (below) and, optionally, as a secondary read on the RAG/reading view of the database — but the trends paper queries only the local-model column.
 
### Stratified validation sample
 
To measure and correct for systematic local-model errors, run Sonnet on a stratified sample, comparing extractions paper-by-paper against the local-model output.
 
**Stratification: by journal × year.** In linguistics, journals are the best available approximation of methodological/theoretical camps — they cluster method clubs, specific-theory playgrounds, and subfield conventions more cleanly than any subfield taxonomy we could impose ourselves. Stratifying by journal × year captures both the "what camp does this paper belong to" axis and the "how have methods shifted over time" axis directly.
 
Caveats:
 
- Borderline papermill or low-quality PhD-thesis journals don't cluster as cleanly. They're noisier strata but the stratification still holds; we just expect higher within-stratum variance there.
- Some journals span subfields (e.g., *Language*, *Linguistics*). They form their own stratum; finer-grained subfield analysis is downstream.
Sample size: aim for roughly 500–1000 papers total, with cell sizes proportional to journal × year cell sizes in the full corpus (with a minimum of ~3 per cell where data allows). Exact size pending budget calculation.
 
The validation sample produces:
 
1. A per-stratum estimate of recall and precision for each extraction target (stats, corpora, frameworks, tools, languages).
2. Correction factors that can be applied to trend chart aggregations.
3. Detected systematic blind spots in the local model — failure cases worth a prompt revision pass.
### Multi-model and prompt-variant strategy for the primary extractor
 
Local-model ensembling helps with recall, which is the failure mode that most hurts the trends paper. But returns diminish quickly with similar models, so prompt-variant ensembling within a single model is the higher-leverage starting point.
 
**Pilot strategy (run before committing to full-corpus extraction)**:
 
1. Pick ~50 papers spanning subfields and years; hand-code ground truth for all five extraction targets.
2. Run Qwen 72B with three prompt variants; union the mention sets for recall.
3. Measure recall against the gold standard.
4. If recall is good (say ≥90%) on the gold set, ship single-model + prompt-variant union for the full corpus.
5. If not, add Llama 70B as a second model and union across models *and* prompts. Re-measure.
6. The validation sample (above) then characterizes the gap between this configuration and Sonnet.
**Why this order matters**: prompt variation often gives more recall lift than model variation for the same compute budget, because two similar-size dense transformer LLMs trained on broadly similar data tend to have correlated errors. Prompt variants force the model to "look at" the input differently, which uncorrelates the errors more effectively than swapping in a sibling model.
 
**Precision via agreement**: where multiple models or prompt variants disagree, flag the mention for review during the normalization pass rather than dropping it. The disagreement signal is itself useful — it's where the controlled vocabulary needs the most care.
 
### Structured output mechanism
 
Pydantic models defining the schema; structured-output enforcement via the model runtime (vLLM/llama.cpp grammar-constrained decoding for local, native structured outputs for the API model). Avoids the parsing-retry dance. No Instructor/Outlines/BAML wrapper.
 
If we ever want provider portability, the Pydantic schemas are the portable artefact; swapping the runtime is a localized change.
 
### Schema (initial)
 
```python
class StatMethodMention(BaseModel):
    raw_text: str           # exact string as it appears
    context_snippet: str    # ±50 words around the mention, for normalization disambiguation
    section: str | None     # which section it appeared in
 
class CorpusMention(BaseModel):
    raw_text: str
    context_snippet: str
    role: Literal["primary", "comparison", "mentioned"] | None  # if extractable
 
class FrameworkMention(BaseModel):
    raw_text: str
    context_snippet: str
 
class ToolMention(BaseModel):
    raw_text: str
    version: str | None
    context_snippet: str
 
class LanguageMention(BaseModel):
    raw_text: str           # "Italian", "Mandarin Chinese", "ASL", ...
    role: Literal["object_of_study", "comparison", "mentioned"] | None
 
class PaperExtraction(BaseModel):
    paper_id: str
    stat_methods: list[StatMethodMention]
    corpora: list[CorpusMention]
    frameworks: list[FrameworkMention]
    tools: list[ToolMention]
    languages: list[LanguageMention]
    extraction_model: str              # which LLM ran this
    extraction_prompt_variant: str | None  # which prompt template (for ensembling)
    extraction_version: int            # schema version, for re-runs
```
 
`context_snippet` matters: at normalization time, "mixed model" in a stats context is GLMM; "mixed model" elsewhere could be something else. The snippet disambiguates.
 
### Normalization pass
 
After Pass 1 has run across the corpus:
 
1. Collect all unique `raw_text` values per category.
2. Cluster them — embedding-based for an initial grouping, then LLM-assisted merging of clusters with human review for the canonical label.
3. Maintain a `canonical_terms` table: `(canonical_id, category, canonical_label, aliases JSON)`.
4. Maintain a `paper_terms` table: `(paper_id, canonical_id, raw_text, context_snippet, mention_count)`.
5. New papers entering the corpus run Pass 1, then go through a *fast* normalization step that tries to match against existing canonical terms; only unmatched mentions surface for review.
The canonical vocabulary is itself a research artefact — worth publishing alongside the trends paper.
 
### Storage
 
SQLite, same database as the rest of the pipeline. Tables:
 
- `paper_extractions` — paper_id, raw JSON of the full `PaperExtraction`, extraction model + version + prompt variant, timestamp. Multiple rows per paper allowed (one per model/prompt-variant run); the `extraction_model` field distinguishes them.
- `canonical_terms` — as above
- `paper_terms` — as above; this is the table the trend queries hit. Built from local-model extractions for the trends paper view; can be rebuilt from any extraction subset.
Raw JSON in `paper_extractions` is the audit trail — if normalization needs re-running, we re-derive `paper_terms` from it without re-calling the LLM.
 
### Two views of the database
 
- **Trends paper view**: `paper_terms` aggregated from local-model extractions only (uniform quality). Validation-sample corrections applied at the aggregation/charting layer.
- **RAG/reading view**: best-available extraction per paper — Sonnet where it exists (from the validation sample or any future selective re-runs), local-model otherwise. Used as Qdrant payload for filtered retrieval.
Both views read from the same `paper_extractions` table; they're SQL views, not separate tables.
 
### Qdrant integration
 
Once normalization stabilizes, attach canonical term IDs as Qdrant payload fields on chunks (paper-level facts propagated to all chunks of that paper). Enables filtered retrieval like "passages about prosody in papers using ToBI from 2015–2020" via filterable HNSW. Uses the RAG/reading view of the data, not the trends-paper view.
 
## Open items
 
1. **Section selection heuristics**: how robust is GROBID's `<head>` segmentation on the corpus? Worth sampling 50 papers and checking before committing to header-based selection.
2. **Books and chapters**: longer, less standardized structure. Probably needs a separate extraction prompt with different section-selection logic. Defer until articles are working.
3. **Edge case — review articles**: a survey of methods will mention dozens of methods it isn't *using*. The `role` discriminator on mentions partially handles this, but the prompt needs to be careful.
4. **Normalization granularity**: how fine? Is "GLMM" one bucket or do we split by link function / random-effects structure? Probably one bucket for v1; finer granularity is a follow-up paper.
5. **Validation sample size and budget**: confirm exact sample size against ~$5k Sonnet budget. Likely lands in the 500–1000 paper range.
6. **Model selection (Qwen vs. Llama vs. both)**: settled by the 50-paper pilot.
7. **Prompt-variant design**: how many variants, how different. Three feels right; needs empirical confirmation.
8. **Within-stratum variance for noisy journals**: how much does the borderline-papermill stratum mess up the validation-correction math? Worth a sensitivity check.
## Run order (when we get here)
 
1. **Pilot**: 50 papers, hand-coded gold standard, Qwen 72B with three prompt variants, measure recall and precision per target.
2. Decide single-model vs. dual-model based on pilot results.
3. Iterate on prompt and schema; freeze configuration for the full run.
4. **Pass 1 full corpus**: local-model extraction across all 45k papers. Sharded across M1 Max + 2× Z2 Mini. Restart-safe job queue.
5. **Validation sample**: 500–1000 papers stratified by journal × year, extracted with Sonnet. Computes per-stratum recall/precision estimates.
6. **Normalization workflow**: produce v1 canonical vocabulary; involve colleagues.
7. Generate `paper_terms` (trends view from local-model extractions; RAG view with Sonnet overrides where present).
8. Sanity queries (counts by year, by stratum, etc.) + validation-correction factors applied.
9. Propagate to Qdrant payload (RAG view).
10. Trends paper analysis begins.
## Not in scope here
 
- TEI/MD extraction — covered in `linglitter_extraction_plan.md`.
- Chunking strategy — separate concern.
- RAG retrieval — Qdrant hybrid search, covered in extraction plan.
- Fine-tuning — deferred pending evaluation of structured-extraction + frontier-model workflow for creative use cases.
 

