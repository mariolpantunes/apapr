# %% [markdown]
# # DEMO D3 — The curse of dimensionality (trainer notebook)
#
# Two effects of many dimensions, both easy to see:
#
# 1. **Data hunger**: to keep 10 sample points on every axis you need $10^d$ points. It explodes.
# 2. **Distances lose meaning**: take 1000 random points and one query; in 2 dimensions the nearest point is far closer than the
#    farthest, in hundreds of dimensions they are almost equally far, so "nearest" tells you little.
#
# Pure numpy, no model, runs in a few seconds. The language-model embeddings of DEMO D1 have 768 dimensions.

# %%
import numpy as np

from apapr import plotlib as ap

ap.setup("01")
rng = np.random.default_rng(2026)
N_POINTS, TRIALS = 1000, 20
DIMS = [2, 3, 5, 10, 20, 50, 100, 200, 400, 768]

# %% [markdown]
# ## Distance contrast across dimensions
# For each dimension: 1000 random points in the unit cube and one random query. The spread `(farthest - nearest) / nearest`
# says how much farther the farthest point is than the nearest one (averaged over 20 draws). Near 0: everything is equally far.

# %%
spread = []
for d in DIMS:
    vals = []
    for _ in range(TRIALS):
        pts, q = rng.random((N_POINTS, d)), rng.random(d)
        dist = np.linalg.norm(pts - q, axis=1)
        vals.append((dist.max() - dist.min()) / dist.min())
    spread.append(float(np.mean(vals)))
print("Frame: The curse of dimensionality —", {d: round(s, 2) for d, s in zip(DIMS, spread, strict=True)})

# %%
f, axes = ap.fig("full", 1.55, ncols=2)
ds = np.arange(1, 11)
axes[0].semilogy(ds, 10.0**ds, marker="o", ms=3, color=ap.RED)
axes[0].set(xlabel="Dimensions", ylabel="Points for 10 per axis", xticks=[1, 4, 7, 10], title="Data needed")
axes[1].loglog(DIMS, spread, marker="o", ms=3, color=ap.BLUE)
axes[1].axvline(768, color=ap.GREY, lw=0.8, ls="--")
axes[1].annotate(
    "768: a text\nembedding",
    (768, spread[-1] * 5),
    ha="right",
    fontsize=6.5,
    xytext=(-4, 0),
    textcoords="offset points",
)
axes[1].set(xlabel="Dimensions", ylabel="Far vs near spread", title="Distance contrast")
f.subplots_adjust(wspace=0.5)
ap.save(f, "d1_curse")
