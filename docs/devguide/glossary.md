# Glossary for developers

This page lists the technology used in CEMENT MIXER and the terms you will meet when working on it. Each entry says in one or two sentences what the thing is and what it is used for here. It is a companion to [How we work](workflow.md); the basic git words (`main`, branch, commit, pull request, review, CI, rebase, squash merge, migration) are explained there and not repeated.

The terms of the system itself (project, stage, view, mention, canonical term and so on) are defined in `ARCH.md`, section 2, and in the [glossary of the introduction](../userguide/intro/glossary.md).

You do not need to know all of this before you start. Look things up when they come up.

## Git and GitHub

| Term | Meaning |
|---|---|
| **Git** | The version control system. It records every state of the files and lets several people work on them in parallel. |
| **Repository (repo)** | The project folder together with its complete history. |
| **GitHub** | The website that hosts the shared copy of the repository and provides pull requests, issues and reviews. Git is the tool; GitHub is one place to use it. |
| **Clone** | Your own full copy of the repository on your machine. |
| **Remote, `origin`** | A copy of the repository somewhere else. `origin` is the conventional name for the one you cloned from, here the one on GitHub. |
| **Fetch, pull, push** | `fetch` downloads what is new on the remote without touching your files. `pull` does that and also updates your current branch. `push` uploads your commits. |
| **Staging (`git add`)** | Choosing which changed files go into the next commit. A commit contains only what was staged. |
| **`HEAD`** | Git's name for the commit you are currently working on. |
| **Diff** | The list of lines added and removed between two states. It is what a reviewer reads. |
| **Merge conflict** | Git cannot combine two changes because both touched the same lines. A person has to decide what the result should be. |
| **Force-push** | Overwriting a branch on the remote with your local version. Needed after a rebase of your own branch; `--force-with-lease` refuses if someone else has pushed in the meantime. |
| **Protected branch** | A branch that GitHub does not let anyone push to directly. `main` is one. |
| **Green** | All automatic checks pass. Red means at least one fails. |
| **Issue** | A numbered entry on GitHub for a task, a bug or a question. Each milestone has one. |
| **`gh`** | GitHub's command-line tool. It opens pull requests and shows issues from the terminal. |
| **Worktree** | A second working folder for the same repository, on another branch. It lets two agents work at the same time without overwriting each other's files. |
| **`.gitignore`** | The list of files git should not record, such as the virtual environment or build output. |

## Python project and packaging

| Term | Meaning |
|---|---|
| **Package** | Python code organised so that it can be installed and imported by name (`import cementmixer`), as opposed to a loose collection of scripts. |
| **Module** | One part of a package. In `ARCH.md` it means the top-level parts such as `parse` or `extract`. |
| **`src` layout** | The package lives in `src/cementmixer/` and not in the repository root. This prevents importing the code by accident without installing it. |
| **`pyproject.toml`** | The one file that describes the package: name, version, dependencies and the settings of the tools below. |
| **Dependency** | A library that the package needs in order to run. |
| **Optional dependencies (extras)** | Groups of additional libraries needed only for some purposes. Here: `dev` for the checking tools and `docs` for building the documentation. |
| **Virtual environment (`venv`)** | A private Python installation in the folder `.venv`. Libraries installed there do not interfere with other projects on your machine. |
| **pip** | The standard program for installing Python libraries. |
| **Editable install (`pip install -e`)** | Installs the package as a link to your working folder, so that changes to the code take effect without reinstalling. |
| **uv** | The program this project uses instead of calling `pip` directly: it creates the virtual environment and installs exactly the versions in the lock file (`uv sync`). |
| **Hatchling** | The build backend: the program that turns the source folder into an installable package. You rarely deal with it directly. |
| **Package index (PyPI)** | The public server from which `pip` downloads libraries, and where CEMENT MIXER will be released. |
| **Lock file** | A file listing the exact version of every installed library, so that everyone and CI use the same ones. |
| **CLI, console command** | A command-line interface: a program started by typing its name in a terminal. Installing the package provides the command `cementmixer`. |
| **Type hints** | Annotations that say which kind of value a function takes and returns, for example `def stem(paper_id: str) -> str`. Python ignores them when running; mypy checks them. |
| **Type stubs** | Separate files with type hints for a library that ships none itself (`types-PyYAML`, `lxml-stubs`). |
| **Docstring** | The description in triple quotes directly below a function, class or module. |
| **NumPy style** | A fixed layout for docstrings with sections such as `Parameters` and `Returns`. Sphinx turns it into the reference documentation. |
| **`logging`** | Python's built-in module for status and error messages with levels (debug, info, warning, error). Used instead of `print`. |
| **`pathlib`** | Python's built-in module for file paths as objects instead of strings. |

## Checks and tests

| Term | Meaning |
|---|---|
| **Formatter** | A program that rewrites code into one uniform layout (line breaks, spaces, quotes), so nobody has to discuss layout. |
| **Linter** | A program that reads code without running it and reports likely mistakes and bad habits, such as unused imports. |
| **Ruff** | The formatter (`ruff format`) and linter (`ruff check`) used here. |
| **mypy** | The type checker. It reads the type hints and reports where the code contradicts them, for example passing a number where text is expected. |
| **Strict mode** | The mypy setting used here: every function must have type hints, and nothing is left unchecked. |
| **import-linter** | Checks rules about which module may import which. Here it enforces that stages do not import each other. Its command is `lint-imports`. |
| **pytest** | The test framework. It finds functions named `test_…` in `tests/`, runs them and reports which fail. |
| **Unit test** | A test of one function or class on its own, without network or external services. Fast, and run on every pull request. |
| **Integration test** | A test of several parts working together with real services, here on the demo project. Slower, and run nightly. |
| **Marker** | A label on a test, such as `@pytest.mark.integration`, that lets pytest select or leave out a group of tests. |
| **Fake endpoint** | A stand-in used in unit tests that answers like a real service (GROBID, an LLM) with prepared responses. |
| **`# noqa`** | A comment telling Ruff to ignore one rule on that line. Here it must name the rule and the reason. |
| **`# type: ignore`** | The same for mypy. |

## Documentation

| Term | Meaning |
|---|---|
| **Sphinx** | The program that builds the documentation website (and PDFs) from the files in `docs/` and from the docstrings in the code. |
| **Markdown** | The simple text format with `#` headings and `**bold**` in which the documentation pages are written. |
| **reStructuredText (reST)** | The older text format that Sphinx uses by default. You will see it inside docstrings. |
| **MyST (`myst-parser`)** | The Sphinx extension that allows pages in Markdown instead of reST. |
| **toctree** | The block in a page that lists its sub-pages. A page that is in no toctree does not appear in the navigation, and Sphinx warns about it. |
| **autodoc** | The Sphinx extension that pulls the docstrings out of the code into the reference documentation. |
| **napoleon** | The Sphinx extension that understands NumPy-style docstrings. |
| **`sphinx-autodoc-typehints`** | Shows the type hints of a function in its documentation, so they need not be repeated in the docstring. |
| **intersphinx** | Links names from other libraries to their own documentation. |
| **viewcode** | Adds a link to the source code next to each documented function. |
| **Furo** | The visual theme of the documentation website. |
| **`sphinx-build -W`** | Builds the documentation and treats every warning as an error. This is the form CI uses. |
| **LaTeX builder** | The Sphinx mode that produces PDFs. Used for the printable introduction. |

## Python libraries used in the code

| Library | What it does here |
|---|---|
| **lxml** | Reads and searches XML. Used to read the TEI files that GROBID produces. |
| **Pydantic** | Describes the expected shape of data as Python classes and checks incoming data against it. Used for project configuration, HTTP responses and model output; an invalid input is rejected with a clear error instead of causing trouble later. |
| **PyYAML** | Reads YAML files, the format of the project configuration. |
| **httpx** | Sends HTTP requests to services such as GROBID, the registries and LLM endpoints. |
| **pikepdf** | Opens, repairs and rewrites PDF files. |
| **OCRmyPDF** | Adds a text layer to scanned PDFs by running OCR on the page images. |
| **qdrant-client** | The Python interface to the Qdrant vector store. Its *local mode* runs a small stand-in inside the test process, without a server. |
| **sqlite3** | Python's built-in interface to SQLite databases. |

## Data formats and identifiers

| Term | Meaning |
|---|---|
| **PDF text layer** | The machine-readable text stored in a PDF behind the visible page. Scans have none until OCR adds one. |
| **OCR** | Optical character recognition: turning the image of a page into text. |
| **XML** | A text format in which content is wrapped in nested, named tags, such as `<title>…</title>`. |
| **TEI** | A long-established XML vocabulary for scholarly texts. GROBID writes the content of a paper (header, sections, sentences, references) as TEI, and this file is the canonical form of a document in the system. |
| **JSON** | A text format for nested data (lists and key-value pairs). The usual format of HTTP services and of model output. |
| **YAML** | A text format for the same kind of data as JSON, easier for people to write. Used for configuration. |
| **CSV** | A table as plain text, one row per line. |
| **DOI** | Digital Object Identifier: the permanent identifier of a publication, such as `10.1234/abcd.5678`. |
| **ISBN, arXiv ID** | Identifiers for books and for preprints on arXiv. Together with DOIs they are the *schemes* a `paper_id` can have. |
| **Hash, SHA-256** | A short fingerprint computed from a file or text. The same input always gives the same hash and any change gives a different one, so a hash shows whether two things are identical without comparing them in full. |
| **Digest** | Another word for a hash, usually of a model file. It identifies exactly which file was used. |
| **Unicode normalization (NFKC)** | Bringing different encodings of the same visible character into one form, so that equal-looking strings compare as equal. |
| **Case folding** | Lower-casing for comparison in a way that works across languages. |

## Services and infrastructure

| Term | Meaning |
|---|---|
| **Server, service** | A program that keeps running and waits for requests from other programs. |
| **HTTP** | The protocol of the web. The services here are also addressed with it: a request goes out, a response comes back. |
| **API** | The defined set of requests a service accepts. "Through an API" often means specifically: from a commercial provider over the internet. |
| **Endpoint** | The address of one service, such as `http://somehost:8070`. A project lists its endpoints in its configuration. |
| **Orchestrator** | The one process that owns the database, decides what is done next and sends requests to the workers. |
| **Worker** | A service that does the heavy computing (parsing, running a model) on request. |
| **Stateless** | A service that remembers nothing between requests. It can be restarted or duplicated without losing anything. |
| **Environment variable** | A named value set in the shell outside the program, such as `export SOME_KEY=…`. Secrets are passed this way so that they never end up in a file in the repository. |
| **API key** | The secret text that identifies you to a paid or restricted service. |
| **Rate limit** | The maximum number of requests per time span that a service accepts from one user. |
| **Container (Docker)** | A packaged program together with everything it needs, started with one command and isolated from the rest of the machine. GROBID and Qdrant are usually run this way. |
| **Compose file** | A file that describes several containers to be started together. |
| **GROBID** | A program that reads scholarly PDFs and returns their content as structured TEI-XML: title, authors, sections, sentences, references, with page coordinates. It runs as a server; `processFulltextDocument` is the request that converts a whole paper. |
| **JVM, heap** | GROBID is written in Java and runs in the Java Virtual Machine. The heap is the amount of memory the JVM may use. |
| **Consolidation** | GROBID's term for checking the metadata it has read against Crossref. |
| **Crossref** | The organisation that registers most DOIs of scholarly publications. It offers a free API for bibliographic metadata. |
| **OpenAlex** | An open catalogue of scholarly works, authors, journals and citations, with a free API. |
| **Unpaywall** | A service that finds a legal open-access copy for a DOI, if one exists. |
| **ACL Anthology** | The open archive of computational linguistics papers; a candidate source for the demo project. |
| **Qdrant** | The vector store: a database server that stores embeddings and finds the stored passages most similar to a query. |

## Database

| Term | Meaning |
|---|---|
| **SQL** | The language for asking questions of, and changing, databases that consist of tables. |
| **SQLite** | A complete SQL database in a single file, without a server. Each project has one. |
| **Schema** | Two meanings here. The *database schema* is the set of tables and columns. The *extraction schema* is the project's list of things to extract (`schema.yaml`). |
| **Primary key (PK)** | The column or columns that identify each row of a table uniquely. For documents it is `paper_id`. |
| **UNIQUE constraint** | A rule by which the database refuses a second row with the same value in a column. |
| **Single writer** | Only one process writes to the database. SQLite is built for this, which is why only the orchestrator opens it. |
| **FTS5** | SQLite's built-in full-text search. It finds documents that contain given words quickly. |
| **Derived table** | A table computed from other tables. It can be deleted and rebuilt and is never edited by hand. |

## Retrieval

| Term | Meaning |
|---|---|
| **Chunk** | A passage of a document, a few sentences long, that is indexed and retrieved as one unit. |
| **Overlap** | The amount of text that neighbouring chunks share, so that nothing is lost at a boundary. |
| **Embedding** | A list of numbers (a *vector*) that represents the content of a text. Texts about similar things get similar vectors. |
| **Embedding model** | The model that produces embeddings. It is a different, much smaller model than the one that writes answers. |
| **Dimension** | The length of the vector an embedding model produces, for example 1024. All vectors in one collection must have the same. |
| **Dense vector** | An ordinary embedding: every position holds a number. Good at meaning. |
| **Sparse vector** | A vector with one position per word of the vocabulary, almost all zero. Good at exact terms. |
| **Hybrid search** | Searching with dense and sparse vectors and combining the results. |
| **Fusion** | The step that combines the two result lists into one ranking. |
| **Collection, point, payload** | Qdrant's words. A collection is like a table; a point is one stored vector; the payload is the data attached to it (document, pages, section, text). |
| **Upsert** | Insert, or overwrite if it already exists. |
| **HNSW** | The index structure Qdrant uses to find similar vectors quickly: a graph in which the search moves from neighbour to neighbour. |
| **Memory-mapped** | The data stays on disk and the operating system loads only the parts in use, so the store can be larger than the memory. |
| **Reranker** | A model that takes the first results of a search and sorts them again more carefully. Slower than the search, more precise. |
| **RAG** | Retrieval-augmented generation: first retrieve relevant passages, then let a language model write an answer from these passages only. |

## Language models

### Basics

| Term | Meaning |
|---|---|
| **LLM** | Large language model: a program trained on very large amounts of text that continues a given text, and in doing so can answer questions and follow instructions. |
| **Transformer** | The kind of neural network that all current LLMs are built on. |
| **Weights, parameters** | The numbers learned in training that make up the model. A model file is essentially these numbers. Size is given in billions: a "12B" model has twelve billion parameters. |
| **Token** | The unit in which a model reads and writes: a word or a piece of a word. A page of English is roughly 500 to 700 tokens. Length limits, speed and API prices are all counted in tokens. |
| **Tokenizer** | The part that splits text into tokens. Each model has its own, so token counts differ between models. (SQLite's full-text search also has a tokenizer; that one simply splits text into words.) |
| **Context window** | The maximum number of tokens a model can take in at once, input and output together. A document that does not fit cannot be processed in one piece. |
| **Prompt** | The text given to the model: here, the document followed by the instructions. |
| **System prompt** | A separate first part of the prompt with general instructions on how the model should behave. |
| **Prompt variant** | One of several wordings of the instructions for the same task. Each variant yields a separate extraction run. |
| **Chat template** | The model-specific markup that separates system prompt, user input and answer. The runtime applies it; a wrong template gives poor results without any error. |
| **Inference** | Running a trained model to get output. (In statistics, and in the name of track C, inference means drawing conclusions from data, which is unrelated.) |
| **Training, fine-tuning** | Training creates the weights. Fine-tuning continues training an existing model on special data. CEMENT MIXER does neither; it only uses models. |
| **Hallucination** | Output that is fluent and plausible but wrong or not supported by the input. The reason why extraction is validated against a gold sample and answers cite pages. |

### Kinds of model

| Term | Meaning |
|---|---|
| **Frontier model** | One of the most capable models at a given time, usually available only through a provider's API. |
| **Open-weight model** | A model whose weights can be downloaded and run on your own machines. Also loosely called an open or free model. |
| **Local model** | An open-weight model running on your own hardware, so that no text leaves it. |
| **Dense model** | A model in which all parameters are used for every token. The ordinary case. |
| **MoE** | Mixture of experts. The model contains many sub-networks ("experts") and uses only a few of them for each token. It therefore runs about as fast as a much smaller model, but still needs memory for all its parameters. |
| **Reasoning model (thinking)** | A model that first writes out intermediate reasoning and then the answer. Often better on hard tasks; slower, and the reasoning also costs tokens. |
| **VLM** | Vision-language model: a model that takes images as well as text. Candidates for the fallback parser are VLMs that read page images. |
| **Instruct or chat model** | A model trained to follow instructions, as opposed to a *base* model that only continues text. Use the instruct version. |

### Running models locally

| Term | Meaning |
|---|---|
| **Runtime** | The program that loads a model file and runs it. Its name and version are recorded with every extraction run. |
| **llama.cpp, `llama-server`** | A widely used open-source runtime that works on ordinary CPUs, GPUs and Apple machines. `llama-server` is its server program, which offers a model as an HTTP endpoint. |
| **Ollama** | A runtime that is easier to operate: it downloads, manages and serves models with one command each, and gives less control over details. |
| **vLLM** | A runtime built for high throughput on dedicated server GPUs. Not the default here, but usable where it runs. |
| **OpenAI-compatible endpoint** | A server that accepts requests in the format introduced by OpenAI's API. Nearly all runtimes offer this, so one piece of code can talk to all of them. |
| **Anthropic API** | The commercial service through which Anthropic's Claude models are used. The second kind of endpoint CEMENT MIXER supports. |
| **Adapter** | A small piece of code that translates between the system's own interface and one kind of service. |
| **Hugging Face** | The website from which most open-weight models are downloaded. |
| **GGUF** | The file format for models used by llama.cpp and Ollama. |
| **Quantization** | Storing the weights with fewer bits each, so the model needs less memory and runs faster, at some cost in quality. Labels such as `Q4_K_M` or `Q8_0` name the level; around four bits is a common compromise. |
| **VRAM** | The memory of a graphics card. A model must fit into it, together with its context, to run fast. |
| **GPU offload** | Putting all or some layers of a model on the GPU. Layers that do not fit run on the CPU, far more slowly. |
| **Unified memory** | On Apple Silicon and on integrated graphics, CPU and GPU share one memory, so large models fit without a large graphics card. |
| **Tokens per second** | The usual measure of speed. Reading the prompt is much faster than writing the output. |
| **Parallel slots, batching** | A runtime can serve several requests at once. This raises total throughput; each slot needs its own share of the context memory. |
| **Bit-identical** | Giving exactly the same output for the same input. Different hardware and runtimes do not, even with the same model and seed, which is why the endpoint is recorded per result. |

### Controlling the output

| Term | Meaning |
|---|---|
| **Sampling** | A model computes a probability for every possible next token and one is drawn. This is why the same prompt can give different outputs. |
| **Temperature** | How much randomness sampling allows. At 0 the most probable token is always taken; higher values give more varied output. |
| **Seed** | The starting value of the random number generator. A fixed seed makes a run repeatable on the same machine and runtime. |
| **Decoding parameters** | Temperature, seed and the other settings of sampling. |
| **Structured output** | Output in a prescribed machine-readable form, usually JSON, instead of free text. |
| **JSON Schema** | A standard way to describe the allowed shape of a JSON document. Pydantic generates it from its classes. |
| **Constrained decoding** | The runtime allows only those next tokens that keep the output valid under a given schema. The result is always well-formed, so no repair or retry is needed. It guarantees the form, not the truth of the content. |
| **Prompt cache, cached prefix** | A runtime or API can keep its internal state for the beginning of a prompt and reuse it when the next prompt begins with the same text. This is why the document comes first and the instructions last: several prompt variants then share the expensive part. |

## Validation and statistics

| Term | Meaning |
|---|---|
| **Gold sample** | Documents coded by people, used as the reference against which the system's output is measured. |
| **Annotator, adjudication** | An annotator is a person (or model) who codes documents. Adjudication is deciding the cases in which annotators disagree. |
| **Precision** | Of the entries the system made, the share that are correct. |
| **Recall** | Of the entries that should have been made, the share that the system found. |
| **Stratified sample, stratum** | A sample drawn separately from groups of the corpus (strata), for example per decade, so that every group is represented. |
| **Confidence interval** | A range around an estimate that expresses how uncertain it is. |
| **Covariate** | A property recorded because it may influence the result, such as whether OCR was applied. |
| **Confound** | A factor that distorts a comparison because it varies together with what is being compared. |
| **Prediction-powered inference (PPI)** | A statistical method that combines many machine labels with a small human-coded sample to obtain estimates that are corrected for the machine's errors and have valid confidence intervals. |
| **Design-based supervised learning (DSL)** | A related method for the same purpose, built on a random sample for human coding. |
| **Bake-off** | An informal word for comparing several candidate tools on the same sample and choosing by the results. |

## Licences

| Term | Meaning |
|---|---|
| **Licence** | The terms under which software may be used and passed on. Every dependency has one, and they must be compatible with ours. |
| **BSD-2-Clause** | The licence of CEMENT MIXER. Very permissive: anyone may use, change and redistribute the code if the copyright notice is kept. |
| **AGPL** | A licence requiring that anyone who offers the software, or something built on it, as a network service must publish their complete source code under the same licence. That would bind every user of CEMENT MIXER, so AGPL libraries are excluded from the core. |
| **Open access** | Publications that may be read, and often redistributed, free of charge. The demo project uses only such papers. |

## Working with Claude

| Term | Meaning |
|---|---|
| **Claude Code** | Anthropic's programming assistant for the terminal. It reads the repository, proposes and writes code and runs commands, under your control. |
| **Agent** | An LLM that does not only answer but carries out steps itself: reading files, editing them, running commands. One Claude Code session is one agent. |
| **Session** | One conversation with Claude Code. A new session knows nothing of earlier ones apart from what is in the repository. |
| **`CLAUDE.md`** | The file with the project's standing instructions, which every session reads at its start. |
| **`CLAUDE.local.md`** | The same for your personal preferences. It is not shared with the team. |
| **Plan mode** | A mode in which Claude only reads and proposes and cannot change files. Used to agree on the structure of a module before any code is written. |
