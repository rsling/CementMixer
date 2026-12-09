# CEMENT MIXER

## Purpose

CEMENT MIXER is a toolchain and downstream user interface for structured information extraction and RAG over collections of research papers. It is tested at about 50k papers; the design must not preclude 10^5 to 10^6.

The architecture is in ARCH.md. Every decision there has a status marker; do not silently deviate from a decided item.

## Generality

CEMENT MIXER is the software. Linglitter is the first project that uses it (a linguistics corpus). Linglitter's plan, configuration, schema and prompts live in a separate repository, never in this one. The only project inside this repository is the demo project (a few hundred open-access papers). The software must be shippable and reusable for other corpora and other fields.

Never put domain-specific code or data into the package: no hard-coded extraction targets, vocabularies, journal lists, access to field-specific databases, model names, machine names or credentials. All of that belongs in project configuration.

Keep it general by configuration. Do not add plug-in hooks or extension points that no existing project needs.

## Development style

Go slow, don't ever go full-on "agentic".
Discuss the structure of the modules with me first in /plan mode. I want control over which classes and functions are implemented for which purpose.

## Code robustness and documentation

We use Sphinx for documentation.

Always implement unit and integration tests in tests/ where applicable and document how you did it in a file docs/tests/<module-or-class-name>.md.

Whenever you implement anything, thoroughly document it in NumPy style in docstrings.

Document any user-executable script in its separate markdown file in docs/userguide/<scriptname>.md for Sphinx.

