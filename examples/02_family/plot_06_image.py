"""
Visibility graphs of images and spatial fields
==============================================

A two-dimensional field maps to a graph on its pixels: two pixels on the same
row or column (and optionally diagonal) are linked if they see each other along
that line (Lacasa and Iacovacci, 2017). Every line is an ordinary series, so an
uncorrelated field has mean degree close to 8 with rows and columns
(:math:`\\mathrm{IHVG}_4`) and 16 with diagonals (:math:`\\mathrm{IHVG}_8`).
Smooth fields have fewer long lines of sight; edges and textures show up in the
*degree image*.
"""

import matplotlib.pyplot as plt
import numpy as np
from scipy import ndimage

import visibgraph as vg
from visibgraph import viz
from visibgraph.viz._style import BRAND, CATEGORICAL, despine

# %%
# Random, smooth and structured fields
# ------------------------------------
# [snippet:image]
rng = np.random.default_rng(0)
noise = rng.random((120, 120))
smooth = ndimage.gaussian_filter(rng.normal(size=(120, 120)), 4)
xx, yy = np.meshgrid(np.linspace(-3, 3, 120), np.linspace(-3, 3, 120))
structured = np.sin(3 * xx) * np.cos(2 * yy) + 0.3 * rng.normal(size=xx.shape) + (xx**2 + yy**2 < 2)
F = vg.image_visibility_graph(structured, kind="hvg", directions=8)
print(F, "mean degree", F.degree().mean().round(2))
# [/snippet:image]
viz.plot_degree_image(F, title="Degree image of a structured field (IHVG$_8$)")

# %%
# Parameter study: smoothing lowers the degree
# --------------------------------------------
sig = [0, 0.5, 1, 2, 4, 8]
fig, ax = plt.subplots(figsize=(5.2, 3.3))
for d, c in zip((4, 8), (BRAND, CATEGORICAL[1])):
    kk = [vg.image_visibility_graph(ndimage.gaussian_filter(noise, s) if s else noise, directions=d).degree_image()[15:-15, 15:-15].mean()
          for s in sig]
    ax.plot(sig, kk, "o-", color=c, ms=4, label=f"IHVG$_{d}$")
ax.set_xlabel("smoothing (Gaussian filter width, pixels)")
ax.set_ylabel("mean degree (interior)")
ax.legend(frameon=False)
despine(ax)
ax.set_title("Image HVG of filtered noise", fontsize=10, loc="left")
fig.tight_layout()
_ = (smooth, plt)
