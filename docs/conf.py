import sys
from pathlib import Path
sys.path.insert(0, str(Path("../src").resolve()))   # so autodoc can import cementmixer

project = "CEMENT MIXER"
extensions = [
    "sphinx.ext.autodoc",       # pull docs from docstrings
    "sphinx.ext.napoleon",      # NumPy-style docstrings
    "sphinx.ext.intersphinx",   # cross-link to pydantic/lxml/etc.
    "sphinx.ext.viewcode",      # "[source]" links on each entry
    "sphinx_autodoc_typehints",
    "myst_parser",              # Markdown support
]
napoleon_google_docstring = False   # NumPy style only (CONTRIBUTING.md)
napoleon_numpy_docstring = True
html_theme = "furo"
