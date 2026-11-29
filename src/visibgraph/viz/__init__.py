"""Static visualizations of visibility graphs (matplotlib).

Every function returns the matplotlib ``Axes`` it drew on (multi-panel views
return the ``Figure``) and accepts an ``ax`` argument where it draws a single
panel; none calls ``plt.show()``.

=======================  ==============================================================================
family                   functions
=======================  ==============================================================================
time axis                :func:`plot_visibility` (lines of sight), :func:`plot_horizon` (horizon chart),
                         :func:`plot_barriers` (barrier profile), :func:`plot_control_chart` (SPC zones)
arcs and matrices        :func:`plot_arcs`, :func:`plot_adjacency` (visibility matrix), :func:`plot_label_matrix`
networks                 :func:`plot_graph`, :func:`plot_zone_ladder`, :func:`plot_network`
distributions            :func:`plot_degree_distribution`, :func:`plot_motif_profile`
windows and segments     :func:`plot_feature_timeline`, :func:`plot_divergence`, :func:`plot_segmentation`,
                         :func:`plot_modularity_profile`, :func:`plot_scalogram`
multivariate and images  :func:`plot_multiplex`, :func:`plot_degree_image`
overview                 :func:`plot_dashboard`
=======================  ==============================================================================
"""

from ._style import BRAND, CATEGORICAL, OKABE_ITO, ZONE_COLORS
from .arcs import plot_adjacency, plot_arcs, plot_label_matrix
from .distributions import (
    plot_degree_distribution,
    plot_divergence,
    plot_feature_timeline,
    plot_modularity_profile,
    plot_motif_profile,
    plot_scalogram,
    plot_segmentation,
)
from .graphs import plot_graph, plot_network, plot_zone_ladder
from .multi import plot_dashboard, plot_degree_image, plot_multiplex
from .series import plot_barriers, plot_control_chart, plot_horizon, plot_visibility

__all__ = [
    "BRAND",
    "CATEGORICAL",
    "OKABE_ITO",
    "ZONE_COLORS",
    "plot_adjacency",
    "plot_arcs",
    "plot_barriers",
    "plot_control_chart",
    "plot_dashboard",
    "plot_degree_distribution",
    "plot_degree_image",
    "plot_divergence",
    "plot_feature_timeline",
    "plot_graph",
    "plot_horizon",
    "plot_label_matrix",
    "plot_modularity_profile",
    "plot_motif_profile",
    "plot_multiplex",
    "plot_network",
    "plot_scalogram",
    "plot_segmentation",
    "plot_visibility",
    "plot_zone_ladder",
]
