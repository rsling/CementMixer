import sys
from pathlib import Path

sys.path.insert(0, str(Path("../src").resolve()))  # so autodoc can import cementmixer

project = "CEMENT MIXER"
extensions = [
    "sphinx.ext.autodoc",  # pull docs from docstrings
    "sphinx.ext.napoleon",  # NumPy-style docstrings
    "sphinx.ext.intersphinx",  # cross-link to pydantic/lxml/etc.
    "sphinx.ext.viewcode",  # "[source]" links on each entry
    "sphinx_autodoc_typehints",
    "myst_parser",  # Markdown support
]
napoleon_google_docstring = False  # NumPy style only (CONTRIBUTING.md)
napoleon_numpy_docstring = True
html_theme = "furo"

# PDF handouts of the introduction, one per language (LaTeX builder):
#   sphinx-build -b latex docs docs/_build/latex-en && make -C docs/_build/latex-en
#   sphinx-build -b latex -D language=de docs docs/_build/latex-de && make -C docs/_build/latex-de
# Each build writes both .tex files; use the English PDF from the first and the
# German PDF from the second, so that each gets its own hyphenation and labels.
latex_documents = [
    # (start document, output file, title, author, document class, toctree only)
    (
        "userguide/intro/index",
        "cementmixer-introduction.tex",
        "CEMENT MIXER: An Introduction",
        "",
        "howto",
        True,
    ),
    (
        "userguide/intro-de/index",
        "cementmixer-einfuehrung.tex",
        "CEMENT MIXER: Eine Einführung",
        "",
        "howto",
        True,
    ),
]
