"""Generate docs/api/*.rst (autosummary stubs) from the public API of every module."""

from __future__ import annotations

import importlib
import inspect
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent / "api"
ROOT.mkdir(exist_ok=True)

SECTIONS = [
    ("visibgraph.core", "Visibility graphs",
     "The VisibilityGraph container: degrees, spans, edge weights, windows, set operations, tables."),
    ("visibgraph.construct", "Construction",
     "Natural, horizontal, directed, weighted, limited penetrable, parametric, difference, bottom and dual-perspective, "
     "sliding-window, online, multiplex and image visibility graphs."),
    ("visibgraph.measures", "Measures",
     "Degree distributions and exact references, exponential and power-law fits, Hurst exponent, irreversibility, motifs, "
     "global and node features, horizons, distances."),
    ("visibgraph.symbolic", "Symbolization", "Baselines, SPC zones, thresholds, quantiles, SAX and ordinal patterns."),
    ("visibgraph.spc", "Run rules", "Western Electric and Nelson rules, the reference classifier, run lengths and ARL."),
    ("visibgraph.labelled", "Labelled visibility graphs",
     "Label-aware features, state transition networks, label-aggregated graphs, visibility matrices and enrichment."),
    ("visibgraph.segment", "Segmentation",
     "Window features, divergence profiles, PELT, binary segmentation, exact contiguous modularity, scalograms, scores."),
    ("visibgraph.networks", "Other series networks", "Ordinal partition networks, quantile graphs, recurrence networks."),
    ("visibgraph.surrogates", "Surrogates", "Shuffle, phase, IAAFT and block surrogates; surrogate tests with rank p-values."),
    ("visibgraph.ml", "Machine learning", "The VisibilityFeatures transformer and the WERuleClassifier for scikit-learn."),
    ("visibgraph.viz", "Static visualizations", "Matplotlib views of series, graphs, labels, distributions, segmentations and scales."),
    ("visibgraph.interactive", "Interactive figures", "Plotly sight lines and arc diagrams."),
    ("visibgraph.io", "Import and export", "NetworkX, igraph, ts2vg; GraphML, GEXF, GML, Pajek, JSON, CSV."),
    ("visibgraph.accessor", "pandas accessor", "The series.vg accessor."),
    ("visibgraph.datasets", "Data sets", "The six-sigma benchmark, bundled series and generators."),
]


def kind(obj):
    if inspect.isclass(obj):
        return "class"
    if callable(obj):
        return "function"
    return "data"


def main():
    index = ["API reference", "=" * 13, "",
             "The public API of ``visibgraph`` by module. Builders take a series ``y`` (array or pandas Series) and "
             "optional time stamps ``t``; analysis functions take a :class:`~visibgraph.VisibilityGraph` ``G``. "
             "The notation is the one of the :doc:`book <../book>`.", "",
             ".. toctree::", "   :maxdepth: 1", ""]
    for modname, title, blurb in SECTIONS:
        mod = importlib.import_module(modname)
        names = list(getattr(mod, "__all__", []))
        classes = [n for n in names if kind(getattr(mod, n)) == "class"]
        funcs = [n for n in names if kind(getattr(mod, n)) == "function"]
        data = [n for n in names if kind(getattr(mod, n)) == "data"]
        slug = modname.split(".")[-1]
        lines = [f"{title}", "=" * len(title), "", f".. currentmodule:: {modname}", "",
                 f".. automodule:: {modname}", "   :no-members:", "", blurb, ""]
        for heading, items, tmpl in [("Classes", classes, "autosummary/class.rst"),
                                     ("Functions", funcs, "autosummary/function.rst"), ("Constants", data, None)]:
            if not items:
                continue
            lines += [heading, "-" * len(heading), "", ".. autosummary::", "   :toctree: generated/"]
            if tmpl:
                lines.append(f"   :template: {tmpl}")
            lines.append("")
            lines += [f"   {n}" for n in items]
            lines.append("")
        (ROOT / f"{slug}.rst").write_text("\n".join(lines))
        index.append(f"   {slug}")
    (ROOT / "index.rst").write_text("\n".join(index) + "\n")
    print("api pages written")


if __name__ == "__main__":
    main()
