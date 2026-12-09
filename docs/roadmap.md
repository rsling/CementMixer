# Roadmap

This roadmap orders the implementation of the architecture in `ARCH.md`. Section numbers and open items refer to that document. The roadmap decides sequence and scope per milestone; it does not change any architectural decision.

Every milestone carries a status marker:

- **[planned]** — not started.
- **[active]** — in progress.
- **[done]** — exit criterion met, tests and documentation included.
- **[dropped]** — removed from the roadmap; kept with the reason.

## Planning constraints

- Phase 1 is staffed with one coder and one Claude instance for the first one to two months. It contains only the critical path of the extraction pipeline.
- Phase 2 starts when two more coders join. It runs in three parallel tracks: extraction, retrieval and inference (validation and corrected estimators, section 9).
- A milestone is sized for one to two weeks. That includes the design discussion of the module, unit and integration tests, the test description in `docs/tests/` and the user guide page for every command.
- Everything the later tracks depend on must exist before the additional coders arrive. Retrieval depends only on M1 and M2, so it can start after one month even if M3 and M4 are still in progress.

## Phase 1: basic extraction pipeline

| # | Milestone | Scope | Exit criterion | Status |
|---|---|---|---|---|
| M1 | Foundation | Package skeleton; CI with ruff, mypy, pytest and import-linter; Sphinx build. `common`: identifiers and stems, paths, project configuration (Pydantic), database access with migrations, job table. `cli` skeleton. Demo project stub. | `cementmixer` loads and validates the demo project, creates the database at schema version 1, and rejects an invalid project before any work starts. | **[planned]** |
| M2 | Ingest and parse | `acquire` with the local-folder source only (PDFs plus a metadata manifest). `remediate`. `parse` against GROBID with distribution among configured endpoints; no fallback parser. | The demo PDFs become TEI files. An interrupted run resumes. Failed and not-attempted documents are distinguishable in `jobs`. | **[planned]** |
| M3 | Single-run extraction | `models`: extraction interface with the OpenAI-compatible adapter. Generation of Pydantic models from `schema.yaml`. Prompt assembly with the document first. `extract` with full run provenance (7.2). `mentions` and `attributes` filled. | One extraction run over the demo corpus is stored. A second prompt variant produces a distinct run. | **[planned]** |
| M4 | Terms per document | `normalize`, steps 1 and 2 of section 7.5 only (seed vocabulary, alias match). The complete merge rule of section 7.4. Views. `paper_terms`, `paper_attributes` and the `.extraction.json` export. | "Share of documents using X per year" is one SQL query on the demo corpus. Changing a view triggers no model call. | **[planned]** |

Each milestone is planned at two weeks, about eight weeks in total.

### Left out of phase 1

- **Derive and metadata reconciliation.** Extraction reads TEI directly. Year and title come from the acquisition manifest until the metadata stage exists (B1).
- **Fallback parser.** GROBID failures are recorded, not recovered (A3).
- **Registry source adapters.** Crossref, OpenAlex and Unpaywall follow in A3; the local folder is sufficient for the demo project.
- **Anthropic adapter.** The model interface is built in M3; the second adapter follows in A1.
- **Clustering and review in normalization.** Mentions without a matching alias stay unmatched in M4 (A1, A2).

### Risk

M4 carries the most logic: eight merge rules plus views. If it overruns, it is split into alias matching with single-run views first and multi-run merging second.

## Phase 2: three parallel tracks

Each milestone is one to two weeks unless noted.

### Track A: extraction

| # | Scope | Depends on | Status |
|---|---|---|---|
| A1 | Anthropic adapter. Multi-run views exercised on real runs. Clustering of unmatched mentions with LLM-assisted labelling. Incremental normalization. | M4 | **[planned]** |
| A2 | Review workflow for aliases and for role ties (open item 5). | A1 | **[planned]** |
| A3 | Registry source adapters (open item 3). Fallback parser: bake-off, licence check and integration (open item 1). | M2 | **[planned]** |
| A4 | Resolution of cited references (open item 2). | B1 | **[planned]** |

### Track B: retrieval

| # | Scope | Depends on | Status |
|---|---|---|---|
| B1 | `derive`: markdown reading view and full-text index. `metadata`: reconciliation, conflict log, verified page offsets, `.meta.json` export. Serves as onboarding for the track. | M2 | **[planned]** |
| B2 | Chunking from TEI. Embedding interface. Vector store interface with the Qdrant implementation. | B1 | **[planned]** |
| B3 | Hybrid query. Retrieval API. Evaluation harness on the project's question set (8.4). Chunk size, overlap and reranker settled (open item 6). | B2 | **[planned]** |
| B4 | Answer generation with page citations. | B3 | **[planned]** |
| B5 | Web interface with filters generated from the schema (open item 7). Likely two milestones once the technology is chosen. | B3 | **[planned]** |

### Track C: inference

| # | Scope | Depends on | Status |
|---|---|---|---|
| C1 | Stratified sampling. Import of human annotations into the gold tables. | M1, M2 | **[planned]** |
| C2 | Precision and recall per category at the level document × canonical term. | M4, C1 | **[planned]** |
| C3 | Corrected aggregates with confidence intervals (open item 8). | C2 | **[planned]** |

### Release

| # | Scope | Depends on | Status |
|---|---|---|---|
| R1 | Compose file for the external services. Quick start on the demo project. Release on the package index. | all tracks | **[planned]** |

## Decisions that gate the schedule

1. **Demo corpus source and licence** (open item 4) is needed in M2, because the demo project is the test corpus for every later milestone.
2. **The proposed table list of section 6.3** is confirmed per milestone, not at once: `schema_version`, `papers` and `jobs` in M1; the extraction tables in M3; the term and view tables in M4; the remaining tables in the milestone that first writes them.
3. **The annotation scheme for the gold sample** is agreed while M4 is in progress. Human annotation takes calendar time outside the coding team and must not start only when C1 does.
