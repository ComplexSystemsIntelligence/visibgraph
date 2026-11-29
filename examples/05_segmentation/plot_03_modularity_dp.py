"""
Optimal contiguous modularity segmentation
==========================================

Communities of a visibility graph tend to be stretches of time, which earlier
studies exploited with heuristic community detection (Louvain, particle swarm
optimization) followed by repair of non-contiguous communities. Restricting
the communities to runs of consecutive nodes makes the problem exactly
solvable. Modularity is a sum over communities, so the best segmentation into
:math:`K` contiguous blocks obeys a Bellman recursion; with the internal edge
counts of all blocks ending at :math:`b` updated incrementally, the whole table
for :math:`K=1..K_{\\max}` costs :math:`O(K_{\\max}N^2)` and returns the
certified optimum for every :math:`K`.

Visibility edges are short, so the ordinary (configuration) null model of
modularity rewards cutting any series into many balanced pieces: its profile
:math:`Q^*_K` keeps rising. The *span* null model compares the edges of a
segment with the edges expected between observations at the same temporal
distances, which removes this locality bias; the number of segments is chosen
by comparing the gains :math:`Q^*_K-Q^*_{K-1}` with those of surrogate series.
"""

import matplotlib.pyplot as plt

import visibgraph as vg
from visibgraph import viz

# %%
# Segmenting the natural visibility graph
# ---------------------------------------
# [snippet:dp]
y, true = vg.datasets.regime_switching((250, 250, 250, 250), ("noise", "periodic", "chaos", "ar"), random_state=3)
G = vg.nvg(y)
conf = vg.modularity_segmentation(G, None, max_segments=12, min_size=20, null="configuration")
res = vg.modularity_segmentation(G, "auto", max_segments=12, min_size=20, null="span", surrogate="shuffle")
print("configuration null:", conf)
print("span null, surrogate stopping rule:", res)
print(vg.segmentation_scores(true, res.boundaries, len(y), margin=25))
louv = vg.segment.community_segmentation(G, "louvain")
print(f"Louvain: Q={louv['modularity']:.4f}, {louv['n_communities']} communities, "
      f"{louv['noncontiguous_fraction']:.1%} of the nodes in non-contiguous pieces")
# [/snippet:dp]
fig = plt.figure(figsize=(11, 6.2))
gs = fig.add_gridspec(2, 3, height_ratios=[1, 1.4])
viz.plot_segmentation(y, res.boundaries, ax=fig.add_subplot(gs[0, :]), true=true,
                      title=f"Optimal contiguous segmentation of the NVG, span null model (K={res.n_segments})")
ax = fig.add_subplot(gs[1, 0])
ax.plot(conf.profile.index, conf.profile / conf.profile.max(), "o-", ms=3, color="#8A96A3", label="configuration null")
ax.plot(res.profile.index, res.profile / res.profile.max(), "o-", ms=3, color="#285780", label="span null")
ax.axvline(res.n_segments, color="#D55E00", lw=1)
ax.set_xlabel("number of segments $K$")
ax.set_ylabel("$Q^*_K$ / max")
ax.legend(frameon=False, fontsize=8)
ax.set_title("Modularity profiles", fontsize=10, loc="left")
viz.plot_adjacency(G, ax=fig.add_subplot(gs[1, 1]), segments=res.boundaries, title="Visibility matrix and segments")
ax = fig.add_subplot(gs[1, 2])
ax.scatter(range(len(y)), louv["labels"], s=2, color="#285780")
ax.set_xlabel("time")
ax.set_ylabel("Louvain community")
ax.set_title("Louvain communities (unconstrained)", fontsize=10, loc="left")
fig.tight_layout()

# %%
# Parameter study: the resolution
# -------------------------------
for null in ("configuration", "span", "spatial"):
    for K in (2, 4):
        r = vg.modularity_segmentation(G, K, min_size=20, null=null)
        print(f"{null:13s} K={K}: boundaries {r.boundaries} (true {true})")
