> Communities of a visibility graph tend to be stretches of time, which earlier studies exploited with heuristic community detection (Louvain, particle swarm optimization) followed by repair of non-contiguous communities.

Source: https://complexsystemsintelligence.github.io/visibgraph/auto_examples/05_segmentation/plot_03_modularity_dp.html

# Optimal contiguous modularity segmentation

Communities of a visibility graph tend to be stretches of time, which earlier studies exploited with heuristic community detection (Louvain, particle swarm optimization) followed by repair of non-contiguous communities. Restricting the communities to runs of consecutive nodes makes the problem exactly solvable. Modularity is a sum over communities, so the best segmentation into $K$ contiguous blocks obeys a Bellman recursion; with the internal edge counts of all blocks ending at $b$ updated incrementally, the whole table for $K=1..K_{\max}$ costs $O(K_{\max}N^2)$ and returns the certified optimum for every $K$.

Visibility edges are short, so the ordinary (configuration) null model of modularity rewards cutting any series into many balanced pieces: its profile $Q^*_K$ keeps rising. The *span* null model compares the edges of a segment with the edges expected between observations at the same temporal distances, which removes this locality bias; the number of segments is chosen by comparing the gains $Q^*_K-Q^*_{K-1}$ with those of surrogate series.

```Python
import matplotlib.pyplot as plt

import visibgraph as vg
from visibgraph import viz

```

## Segmenting the natural visibility graph

```Python
y, true = [vg.datasets.regime_switching](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.datasets.regime_switching.html#visibgraph.datasets.regime_switching)((250, 250, 250, 250), ("noise", "periodic", "chaos", "ar"), random_state=3)
G = vg.nvg(y)
conf = vg.modularity_segmentation(G, None, max_segments=12, min_size=20, null="configuration")
res = vg.modularity_segmentation(G, "auto", max_segments=12, min_size=20, null="span", surrogate="shuffle")
print("configuration null:", conf)
print("span null, surrogate stopping rule:", res)
print(vg.segmentation_scores(true, res.boundaries, len(y), margin=25))
louv = [vg.segment.community_segmentation](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.segment.community_segmentation.html#visibgraph.segment.community_segmentation)(G, "louvain")
print(f"Louvain: Q={louv['modularity']:.4f}, {louv['n_communities']} communities, "
      f"{louv['noncontiguous_fraction']:.1%} of the nodes in non-contiguous pieces")
fig = [plt.figure](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.figure.html#matplotlib.pyplot.figure)(figsize=(11, 6.2))
gs = fig.add_gridspec(2, 3, height_ratios=[1, 1.4])
[viz.plot_segmentation](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_segmentation.html#visibgraph.viz.plot_segmentation)(y, res.boundaries, ax=fig.add_subplot(gs[0, :]), true=true,
                      title=f"Optimal contiguous segmentation of the NVG, span null model (K={res.n_segments})")
ax = fig.add_subplot(gs[1, 0])
ax.plot(conf.profile.index, conf.profile / conf.profile.max(), "o-", ms=3, color="#8A96A3", label="configuration null")
ax.plot(res.profile.index, res.profile / res.profile.max(), "o-", ms=3, color="#285780", label="span null")
ax.axvline(res.n_segments, color="#D55E00", lw=1)
ax.set_xlabel("number of segments $K$")
ax.set_ylabel("$Q^*_K$ / max")
ax.legend(frameon=False, fontsize=8)
ax.set_title("Modularity profiles", fontsize=10, loc="left")
[viz.plot_adjacency](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.viz.plot_adjacency.html#visibgraph.viz.plot_adjacency)(G, ax=fig.add_subplot(gs[1, 1]), segments=res.boundaries, title="Visibility matrix and segments")
ax = fig.add_subplot(gs[1, 2])
ax.scatter(range(len(y)), louv["labels"], s=2, color="#285780")
ax.set_xlabel("time")
ax.set_ylabel("Louvain community")
ax.set_title("Louvain communities (unconstrained)", fontsize=10, loc="left")
fig.tight_layout()

```

![Optimal contiguous segmentation of the NVG, span null model (K=3), Modularity profiles, Visibility matrix and segments, Louvain communities (unconstrained)](https://complexsystemsintelligence.github.io/visibgraph/_images/sphx_glr_plot_03_modularity_dp_001.png)

```
configuration null: ModularitySegmentation(K=12, Q=0.8360, boundaries=[96, 196, 303, 411, 484, 574, 665, 737, 831, 885, 962])
span null, surrogate stopping rule: ModularitySegmentation(K=3, Q=0.0237, boundaries=[196, 477])
{'precision': 0.5, 'recall': 0.3333333333333333, 'f1': 0.4, 'covering': 0.6216833677166147, 'ari': 0.54081361791981, 'hausdorff': 273.0}
Louvain: Q=0.8445, 18 communities, 1.1% of the nodes in non-contiguous pieces

```

## Parameter study: the resolution

```Python
for null in ("configuration", "span", "spatial"):
    for K in (2, 4):
        r = vg.modularity_segmentation(G, K, min_size=20, null=null)
        print(f"{null:13s} K={K}: boundaries {r.boundaries} (true {true})")

```

```
configuration K=2: boundaries [576] (true [250, 500, 750])
configuration K=4: boundaries [303, 595, 831] (true [250, 500, 750])
span          K=2: boundaries [196] (true [250, 500, 750])
span          K=4: boundaries [196, 411, 484] (true [250, 500, 750])
spatial       K=2: boundaries [973] (true [250, 500, 750])
spatial       K=4: boundaries [196, 831, 973] (true [250, 500, 750])

```

**Total running time of the script:** (0 minutes 1.465 seconds)

[Gallery generated by Sphinx-Gallery](https://sphinx-gallery.github.io)
