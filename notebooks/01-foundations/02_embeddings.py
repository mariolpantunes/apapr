# %% [markdown]
# # DEMO D2 — Embedding (latent) space: words, then movies and users (trainer notebook)
#
# A model turns every item into a short list of numbers, an **embedding** (a point in a **latent space**; for this course the two names mean the same).
# Items used in similar ways land near each other. Two examples, both squeezed to 2D and 3D with **PCA** (the directions with the most variation):
#
# 1. **Words**: real 768-number embeddings of man, woman, king, queen (2D), then boy, girl, prince, princess (3D), from the local `embed-gemma:300m` model of the FLM stack;
# 2. **Movies and users**: the Netflix-prize idea, a table of star ratings becomes one 2D plane holding both (SVD, pure numpy).
#
# Needs for part 1: the FLM stack up (`make flm-up`). Runs in about 5 s.

# %%
import os

import matplotlib.pyplot as plt
import numpy as np
import requests
from sklearn.decomposition import PCA

from apapr import plotlib as ap
from apapr.models import FLM

ap.setup("01")
URL = os.environ.get("FLM_BASE_URL", "http://localhost:52625/v1")
WORDS = ["man", "woman", "boy", "girl", "king", "queen", "prince", "princess"]

# %% [markdown]
# ## Real embeddings from the local model
# One request, 8 vectors of 768 numbers. Nothing is invented here: these are the numbers the model uses.

# %%
def embed(texts):
    r = requests.post(f"{URL}/embeddings", json={"model": FLM["embed"], "input": texts}, timeout=120).json()
    x = np.array([d["embedding"] for d in r["data"]])
    return x / np.linalg.norm(x, axis=1, keepdims=True)


try:
    W = embed(WORDS)
except (requests.RequestException, KeyError, ValueError) as e:
    raise RuntimeError("FLM embedding endpoint not reachable: run `make flm-up`") from e
if (W @ W.T).sum() - len(W) > 0.97 * len(W) * (len(W) - 1):
    raise RuntimeError("FLM embedding endpoint is degraded (near-identical vectors): run `make flm-down flm-up`")
Wc = W - W.mean(axis=0)  # single words share a large common part: remove it before comparing
vec = dict(zip(WORDS, Wc, strict=True))
print(W.shape, "-> every word is a point in", W.shape[1], "dimensions")
GENDER = [("man", "woman"), ("boy", "girl"), ("king", "queen"), ("prince", "princess")]
ROYALTY = [("man", "king"), ("woman", "queen"), ("boy", "prince"), ("girl", "princess")]
AGE = [("boy", "man"), ("girl", "woman"), ("prince", "king"), ("princess", "queen")]

# %% [markdown]
# ## Words in 2D: man, woman, king, queen
# PCA keeps the two directions of largest variation of the four vectors. If the space captured *gender* and *royalty*,
# the arrow man→woman is parallel to king→queen, and `king - man + woman` lands near `queen`.

# %%
target = vec["king"] - vec["man"] + vec["woman"]
others = [w for w in WORDS if w not in ("king", "man", "woman")]
cos = {w: float(vec[w] @ target / (np.linalg.norm(vec[w]) * np.linalg.norm(target))) for w in others}
print("king - man + woman is closest to:", sorted(cos, key=cos.get, reverse=True)[:3], {w: round(c, 2) for w, c in cos.items()})
f, ax = ap.fig("col", 2.2)
four = ["man", "woman", "king", "queen"]
pca2 = PCA(n_components=2, random_state=0).fit(Wc[[WORDS.index(w) for w in four]])
xy = dict(zip(four, pca2.transform(Wc[[WORDS.index(w) for w in four]]), strict=True))
print("PCA 2D keeps %.0f%% of the variation of these four words" % (100 * pca2.explained_variance_ratio_.sum()))
for pairs, color in [(GENDER, ap.RED), (ROYALTY, ap.BLUE)]:
    for a, b in pairs:
        if a in xy and b in xy:
            ax.annotate("", xy=xy[b], xytext=xy[a], arrowprops={"arrowstyle": "->", "color": color, "lw": 1.0, "alpha": 0.85})
for w, (x, y) in xy.items():
    ax.scatter([x], [y], s=16, color="black", zorder=3)
    ax.annotate(w, (x, y), fontsize=7.5, xytext=(3, 3), textcoords="offset points")
ax.margins(0.18)
ax.set(xticks=[], yticks=[])
ax.plot([], [], color=ap.RED, label="gender")
ax.plot([], [], color=ap.BLUE, label="royalty")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=2, fontsize=7, frameon=False)
ap.save(f, "d1_embeddings_analogy")

# %% [markdown]
# ## Words in 3D: add boy, girl, prince, princess
# Eight words, PCA to three dimensions: the arrows of one kind stay roughly parallel, the points form a (slightly bent) **cube** with gender,
# royalty and age as edges. The axes of PCA have no names: we name them after looking.

# %%
pca3 = PCA(n_components=3, random_state=0).fit(Wc)
xyz = dict(zip(WORDS, pca3.transform(Wc), strict=True))
print("PCA 3D keeps %.0f%% of the variation of the eight words" % (100 * pca3.explained_variance_ratio_.sum()))
f = plt.figure(figsize=(2.1, 2.0))
ax = f.add_subplot(projection="3d")
for pairs, color in [(GENDER, ap.RED), (ROYALTY, ap.BLUE), (AGE, ap.GREEN)]:
    for a, b in pairs:
        ax.plot(*zip(xyz[a], xyz[b]), color=color, lw=1.2, alpha=0.85)
for w, (x, y, z) in xyz.items():
    ax.scatter([x], [y], [z], s=16, color="black")
    ax.text(x, y, z + 0.02, w, fontsize=7, ha={"woman": "right", "girl": "left"}.get(w, "center"))
ax.set(xticks=[], yticks=[], zticks=[], xlabel="PC 1", ylabel="PC 2", zlabel="PC 3")
ax.plot([], [], color=ap.RED, label="gender")
ax.plot([], [], color=ap.BLUE, label="royalty")
ax.plot([], [], color=ap.GREEN, label="age")
ax.legend(loc="upper left", fontsize=6.5, frameon=False)
ax.view_init(elev=20, azim=-62)
ax.set_box_aspect(None, zoom=0.95)
ap.save(f, "d1_embeddings_analogy3d")


def parallelism(pairs):
    """Mean cosine between the arrows of one kind in the 3D picture (1 = perfectly parallel)."""
    v = np.array([xyz[b] - xyz[a] for a, b in pairs])
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    c = v @ v.T
    return float((c.sum() - len(v)) / (len(v) * (len(v) - 1)))


for name, pairs in [("gender", GENDER), ("royalty", ROYALTY), ("age", AGE)]:
    print(f"{name}: arrows of the same kind, mean cosine {parallelism(pairs):.2f} (PCA 3D)")

# %% [markdown]
# ## What to say in class
# - Nobody told the model about gender or royalty: the directions appear because words are used in similar ways.
# - The picture is a *projection*: 768 numbers squeezed to 2 or 3, some structure is lost (the cube is bent).
# - The same space holds sentences, and a user's question: the answer is built from what lies close to it.

# %% [markdown]
# # Part 2: movies and users (the Netflix-prize idea)
# A streaming service knows only who rated what. From a table of ratings, a model can **encode movies and users into the same 2D plane**:
# a movie sits near the users who like it, and similar movies sit close together. Nobody tells the model what the two axes mean.
# The ratings here are synthetic (generated from hidden tastes plus noise); the method is matrix factorisation (SVD, a PCA of the table).

# %%
rng = np.random.default_rng(2026)
# Hidden truth, used only to *generate* the ratings: (action, romance) strength of each movie, taste of each user.
MOVIES = {
    "Die Hard": (0.9, 0.1),
    "Mad Max": (1.0, 0.0),
    "The Matrix": (0.8, 0.2),
    "Titanic": (0.2, 0.9),
    "Notting Hill": (0.0, 1.0),
    "Pride & Prejudice": (0.0, 0.9),
    "Speed": (0.9, 0.2),
    "Casablanca": (0.3, 0.8),
}
USERS = {
    "Ana": (0.1, 0.9),
    "Bruno": (0.9, 0.1),
    "Carla": (0.2, 0.8),
    "Diogo": (1.0, 0.1),
    "Eva": (0.5, 0.5),
    "Filipe": (0.8, 0.3),
}
M = np.array(list(MOVIES.values()))
U = np.array(list(USERS.values()))
R = 1 + 4 * (U @ M.T) / 1.0 + rng.normal(0, 0.25, (len(U), len(M)))
R = np.clip(R, 1, 5)

# %% [markdown]
# ## What the service sees: a table of stars

# %%
print("%-8s" % "" + " ".join("%-6s" % n[:6] for n in MOVIES))
for name, row in zip(USERS, R, strict=True):
    print("%-8s" % name + " ".join("%-6.1f" % v for v in row))

# %% [markdown]
# ## Encode everything into 2 numbers
# SVD keeps the two strongest patterns of the table. Each movie gets 2 coordinates, each user gets 2 coordinates, and
# `rating ≈ user · movie`. These coordinates are the **latent representation**.

# %%
Ru = R - R.mean()
u, s, vt = np.linalg.svd(Ru, full_matrices=False)
users2 = u[:, :2] * np.sqrt(s[:2])
movies2 = vt[:2].T * np.sqrt(s[:2])
print("share of the variation kept by 2 numbers: %.1f%%" % (100 * (s[:2] ** 2).sum() / (s**2).sum()))
recon = users2 @ movies2.T + R.mean()
print("mean absolute error of the 2-number rebuild: %.2f stars (scale 1-5)" % np.abs(recon - R).mean())

# %%
f, ax = ap.fig("col", 2.3)
ax.scatter(*movies2.T, s=22, color=ap.BLUE, label="movies", zorder=3)
ax.scatter(*users2.T, s=22, color=ap.ORANGE, marker="s", label="users", zorder=3)
for n, (x, y) in zip(MOVIES, movies2, strict=True):
    ax.annotate(n, (x, y), fontsize=5.5, xytext=(2, 2), textcoords="offset points", color=ap.BLUE)
for n, (x, y) in zip(USERS, users2, strict=True):
    ax.annotate(n, (x, y), fontsize=5.5, xytext=(2, -6), textcoords="offset points", color=ap.ORANGE)
ax.axhline(0, color="#CCCCCC", lw=0.5, zorder=0)
ax.axvline(0, color="#CCCCCC", lw=0.5, zorder=0)
ax.set(xticks=[], yticks=[], xlabel="latent axis 1", ylabel="latent axis 2")
ax.legend(frameon=False, fontsize=6, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2)
ap.save(f, "d1_latent_movies")

# %% [markdown]
# ## Name the axes (we do, the model does not)
# Axis 1 separates the action movies from the romances; users who love action sit on the same side as the action movies.
# The model found the *direction*; the word "action" is ours.

# %%
order = np.argsort(movies2[:, 0])
print("movies along latent axis 1:", [list(MOVIES)[i] for i in order])
print("users along latent axis 1: ", [list(USERS)[i] for i in np.argsort(users2[:, 0])])

# %% [markdown]
# ## Use it: predict a rating nobody gave
# Hide one rating (Eva, Titanic), rebuild the table from 2 numbers per row, compare.

# %%
iu, im = list(USERS).index("Eva"), list(MOVIES).index("Titanic")
mask = np.ones_like(R, bool)
mask[iu, im] = False
fill = R.copy()
fill[~mask] = R[mask].mean()
for _ in range(200):  # fill the hole with the low-rank estimate, repeat
    uu, ss, vv = np.linalg.svd(fill - fill.mean(), full_matrices=False)
    low = (uu[:, :2] * ss[:2]) @ vv[:2] + fill.mean()
    fill[~mask] = low[~mask]
print("Eva on Titanic: hidden rating %.1f, predicted from the latent space %.1f" % (R[iu, im], fill[iu, im]))

# %% [markdown]
# ## Failure case: a brand-new user
# A user who has rated nothing has no coordinates: the model cannot place them (the "cold start" problem). Latent spaces encode
# what was in the data, nothing more.
