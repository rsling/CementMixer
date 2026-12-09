# CEMENT MIXER — Corpus Engine for Mass Extraction and Normalization, Targeting Meta-analysis, Inference, X-checking, and Error Retrieval

CEMENT MIXER is a set of tools to turn large corpora of research literature into fresh knowledge cement. It supports meta and trend analyses, bibliometrics, efficient literature review, summarisation, contradiction detection, meta inference. The internal test corpus size is 50k papers. Significantly larger corpora might require more parallelisation, sharding, etc. than implemented in CEMENT MIXER.

CEMENT MIXER is general software: it contains no field-specific code. Everything specific to one corpus — what to extract, which vocabularies, which models and machines — lives in a *project*, a directory of configuration files. A small demo project built from open-access papers is bundled for trying things out. Real projects are kept outside this repository; the first one is Linglitter, a corpus of linguistics research literature. Other fields can reuse the software by writing their own project.

CEMENT MIXER is based on a number of existing technologies/tools, such as GROBID, free models served by llama.cpp or Ollama (alternatively, frontier-model APIs), Qdrant, and many Python libraries. The architecture is described in `ARCH.md`.

The project is written with Claude Code but under tight human control.

## The official project anthem is Slim Gaillard's _Cement Mixer (Put-Ti, Put-Ti)_.

Slim Gaillard Trio: https://www.youtube.com/watch?v=46goi51dHY0

Alvino Rey version: https://www.youtube.com/watch?v=BLkFyzzcbSQ
