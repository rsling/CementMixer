# CEMENT MIXER

## Purpose

CEMENT MIXER is a toolchain and downstream user interface for structured information extraction and RAG over collections of research papers (10^5 to 10^6 papers target size). 

## Development style

Go slow, don't ever go full-on "agentic".
Discuss the structure of the modules with me first in /plan mode. I want control over which classes and functions are implemented for which purpose.

## Code robustness and documentation

We use Sphinx for documentation.

Always implement unit and integration tests in tests/ where applicable and document how you did it in a file docs/tests/<module-or-class-name>.md.

Whenever you implement anything, thoroughly document it in NumPy style in docstrings.

Document any user-executable script in its separate markdown file in docs/userguide/<scriptname>.md for Sphinx.

