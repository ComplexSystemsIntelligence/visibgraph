"""
Monitoring a stream with labelled visibility graphs
===================================================

A classifier trained on labelled windows can watch a stream. Here a random
forest learns the label-aware features (zone counts, zone-aggregated
visibility, transitions) of 10-point event windows of the benchmark, and then
scans a new in-control stream of 2000 points into which eight violations were
injected with the benchmark's own injector. Each window uses only the current
and the nine preceding points, so the monitor is causal; the HVG of the
stream is built once and every window graph is cut out of it. The probability
of "any rule" is compared with the alarms of the WE rule engine on the same
windows.
"""

import random

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

import visibgraph as vg
from visibgraph.datasets.benchmark import inject_we_violation
from visibgraph.viz._style import BRAND, GRAY, INK, VERM, despine

# %%
# Training on event windows
# -------------------------
# [snippet:train]
names = list(vg.SPC_ZONES.names)
bench = vg.datasets.load_six_sigma_benchmark(n_per_class=600)
Xw, Zw, _ = bench.windows(width=10, random_state=1)
F = pd.DataFrame([vg.labelled.label_features(vg.hvg(x, labels=z, label_names=names)) for x, z in zip(Xw, Zw)])
rf = RandomForestClassifier(n_estimators=300, random_state=0, n_jobs=-1).fit(F, bench.rule.astype(str))
# [/snippet:train]

# %%
# A stream with eight injected violations
# ---------------------------------------
# [snippet:stream]
nr, pr = np.random.RandomState(5), random.Random(5)
stream = nr.normal(size=2000)
base = vg.Baseline(0.0, 1.0)
truth = []
for k, rule in enumerate([1, 2, 3, 4, 2, 4, 3, 1]):
    seg = slice(150 + 230 * k, 250 + 230 * k)
    new, d, s, L = inject_we_violation(stream[seg], rule, 0.0, 1.0, nr, pr)
    stream[seg] = new
    truth.append((seg.start + s, L, rule, d))
G = vg.hvg(stream, labels=vg.spc_zones(stream, base), label_names=names)
wins = vg.sliding_windows(len(stream), 10, 1)
Fs = pd.DataFrame([vg.labelled.label_features(G.window(s, e)) for s, e in wins])
P = pd.DataFrame(rf.predict_proba(Fs), columns=rf.classes_, index=[e - 1 for _, e in wins])
we = vg.western_electric(stream, base)
# [/snippet:stream]
fig, axes = plt.subplots(2, 1, figsize=(11, 5.2), sharex=True, gridspec_kw={"height_ratios": [1.2, 1]})
axes[0].plot(stream, color=GRAY, lw=0.5)
for s, L, rule, _d in truth:
    axes[0].axvspan(s, s + L, color=VERM, alpha=0.3, linewidth=0)
    axes[0].text(s, 4.3, f"R{rule}", color=VERM, fontsize=8)
for _, r in we.iterrows():
    axes[0].plot([r["start"], r["end"]], [-4.3, -4.3], color=INK, lw=3)
axes[0].set_ylim(-4.6, 4.8)
axes[0].set_title("Stream with injected violations (vermilion) and WE rule-engine alarms (black bars)", fontsize=9, loc="left")
despine(axes[0])
axes[1].fill_between(P.index, 0, 1 - P["0"], color=BRAND, alpha=0.7, linewidth=0)
axes[1].axhline(0.5, color=INK, lw=0.6, ls=":")
axes[1].set_ylabel("P(any rule)")
axes[1].set_xlabel("sample (window end)")
axes[1].set_title("Labelled-HVG monitor (random forest on 10-point windows)", fontsize=9, loc="left")
despine(axes[1])
fig.tight_layout()

# %%
# Parameter study: alarm threshold
# --------------------------------
inj = np.zeros(len(stream), bool)
for s, L, _, _ in truth:
    inj[s:s + L + 9] = True                     # a window ending up to 9 samples after the pattern still sees it
for thr in (0.5, 0.7, 0.9):
    alarm = (1 - P["0"]) > thr
    hits = sum(alarm.loc[s:s + L + 9].any() for s, L, _, _ in truth)
    false = int((alarm & ~inj[alarm.index]).sum())
    print(f"threshold {thr}: {hits}/8 violations flagged, {false} false-alarm windows of {(~inj).sum()}")
print("WE rule engine:", len(we), "alarm episodes,", sum(((we.start <= s + L) & (we.end >= s)).any() for s, L, _, _ in truth), "/8 violations hit")
