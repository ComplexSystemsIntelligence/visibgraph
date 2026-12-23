"""visibgraph: visibility graphs of time series — construction, analysis, segmentation and visualization.

A visibility graph turns a series into a network: every observation is a node,
and two observations are linked if they "see" each other. visibgraph builds the
whole family of visibility graphs (natural, horizontal, directed, weighted,
limited penetrable, parametric, difference, dual-perspective, sliding-window,
online, multiplex and image visibility graphs), measures them (exact reference
distributions, exponents, irreversibility, motifs, global and node features,
surrogate tests), labels them with the zones of statistical process control
as proposed by Ferenczi, Kummer and Abonyi (2026), segments series through
them (including an exact contiguous-modularity dynamic program), and draws
them (sight lines, arc diagrams, visibility matrices, horizon and barrier
profiles, zone ladders, scalograms, dashboards). Graphs convert to NetworkX,
igraph, pandas and scikit-learn.
"""

from . import accessor, construct, datasets, io, labelled, measures, ml, networks, segment, spc, surrogates, symbolic
from .construct import (
    FieldVisibilityGraph,
    MultiplexVisibilityGraph,
    OnlineHVG,
    bottom_visibility_graph,
    difference_visibility_graph,
    dual_perspective_visibility_graph,
    horizontal_visibility_graph,
    hvg,
    image_visibility_graph,
    limited_penetrable_hvg,
    limited_penetrable_visibility_graph,
    lphvg,
    lpvg,
    multiplex_visibility_graph,
    natural_visibility_graph,
    nvg,
    parametric_visibility_graph,
    pnvg,
    sliding_windows,
    visibility_graph,
    window_graphs,
)
from .core import EDGE_WEIGHTS, VisibilityGraph
from .labelled import label_aggregated_graph, label_enrichment, label_visibility_matrix, state_transition_network
from .measures import (
    cut_profile,
    degree_distribution,
    exponential_fit,
    graph_features,
    horizons,
    hurst_exponent,
    irreversibility,
    motif_profile,
    node_features,
    power_law_fit,
)
from .segment import divergence_profile, modularity_segmentation, pelt, scalogram, segmentation_scores, window_features
from .spc import classify_we, nelson_rules, visibility_run_lengths, western_electric
from .surrogates import surrogate_test
from .symbolic import SPC_ZONES, Baseline, estimate_baseline, spc_zones

__version__ = "1.0.1"

__all__ = [
    "EDGE_WEIGHTS",
    "SPC_ZONES",
    "Baseline",
    "FieldVisibilityGraph",
    "MultiplexVisibilityGraph",
    "OnlineHVG",
    "VisibilityGraph",
    "__version__",
    "accessor",
    "bottom_visibility_graph",
    "classify_we",
    "construct",
    "cut_profile",
    "datasets",
    "degree_distribution",
    "difference_visibility_graph",
    "divergence_profile",
    "dual_perspective_visibility_graph",
    "estimate_baseline",
    "exponential_fit",
    "graph_features",
    "horizons",
    "horizontal_visibility_graph",
    "hurst_exponent",
    "hvg",
    "image_visibility_graph",
    "io",
    "irreversibility",
    "label_aggregated_graph",
    "label_enrichment",
    "label_visibility_matrix",
    "labelled",
    "limited_penetrable_hvg",
    "limited_penetrable_visibility_graph",
    "lphvg",
    "lpvg",
    "measures",
    "ml",
    "modularity_segmentation",
    "motif_profile",
    "multiplex_visibility_graph",
    "natural_visibility_graph",
    "nelson_rules",
    "networks",
    "node_features",
    "nvg",
    "parametric_visibility_graph",
    "pelt",
    "pnvg",
    "power_law_fit",
    "scalogram",
    "segment",
    "segmentation_scores",
    "sliding_windows",
    "spc",
    "spc_zones",
    "state_transition_network",
    "surrogate_test",
    "surrogates",
    "symbolic",
    "visibility_graph",
    "visibility_run_lengths",
    "western_electric",
    "window_features",
    "window_graphs",
]


def __getattr__(name):  # lazy import of the plotting modules (matplotlib, plotly)
    if name in ("viz", "interactive"):
        import importlib

        return importlib.import_module(f".{name}", __name__)
    raise AttributeError(f"module 'visibgraph' has no attribute {name!r}")
