> visibgraph requires Python 3.10 or newer and depends on NumPy, SciPy, NetworkX, pandas and matplotlib. The six-sigma benchmark of the paper is generated on the fly (bit-exact with the published generator);

Source: https://complexsystemsintelligence.github.io/visibgraph/installation.html

# Installation

`visibgraph` requires Python 3.10 or newer and depends on NumPy, SciPy, NetworkX, pandas and matplotlib.

```bash
pip install visibgraph

```

## Optional extras

```bash
pip install "visibgraph[interactive]"   # plotly figures
pip install "visibgraph[interop]"       # igraph, ts2vg, ruptures
pip install "visibgraph[ml]"            # scikit-learn transformers and classifiers
pip install "visibgraph[all]"           # all of the above
pip install "visibgraph[dev]"           # everything, plus pytest, ruff, build and twine

```

The six-sigma benchmark of the paper is generated on the fly (bit-exact with the published generator); the Nile, lynx, sunspot and Tennessee Eastman data are bundled with the package.

## From source

```bash
git clone https://github.com/ComplexSystemsIntelligence/visibgraph.git
cd visibgraph
pip install -e ".[dev]"
pytest

```

## Building the documentation and the book

```bash
python docs/build_api_pages.py
sphinx-build -b html docs docs/_build/html      # executes every gallery example
book/build.sh                                   # needs TeX Live with latexmk, biber and
                                                # the raleway, plex and libertinus packages
python book/epub/make_epub.py                   # EPUB edition (needs tex4ebook)
python book/web/make_web.py                     # web edition

```
