import sys
from pathlib import Path
sys.path.insert(0, str(Path("../src").resolve()))   # so autodoc can import cementmixer

project = "CEMENT MIXER"
extensions = [
    "sphinx.ext.autodoc",       # pull docs from docstrings
    "sphinx.ext.napoleon",      # Google/NumPy-style docstrings
    "sphinx.ext.intersphinx",   # cross-link to pydantic/lxml/etc.
    "sphinx.ext.viewcode",      # "[source]" links on each entry
    "sphinx_autodoc_typehints",
    "myst_parser",              # Markdown support
]
html_theme = "furo"
