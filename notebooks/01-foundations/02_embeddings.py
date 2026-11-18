# %% [markdown]
# # DEMO D2 — What does a model "see" in a sentence? (trainer notebook)
#
# A model turns every text into a long list of numbers, an **embedding** (a point in a latent space with hundreds of dimensions).
# Text used in similar ways lands near each other. We ask the local embedding model of the FLM stack (`embed-gemma:300m`,
# 768 numbers per text) for the vectors of 24 short sentences about four topics of office work and squeeze them to 2D three ways, to *look* at the latent space:
#
# - **PCA**: the two directions with the most variation (linear, fast);
# - **NNMF**: non-negative matrix factorisation, each text is a mix of two non-negative "parts" (pyNNMF);
# - **Autoencoder**: a small network that learns to rebuild the vector from only 2 numbers.
#
# Needs: the FLM stack up (`make flm-up`). Live and full runs are the same (about 10 s).

# %%
import json
import os
from pathlib import Path

import numpy as np
import requests
from pynnmf import nmf_mu
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.neural_network import MLPRegressor

from apapr import plotlib as ap

ap.setup("01")
URL = os.environ.get("FLM_BASE_URL", "http://localhost:52625/v1")
GROUPS = {
    "plans": [
        "The activity plan lists five objectives for the year.",
        "Each objective has an indicator and a deadline.",
        "The department submits its plan in January.",
        "The plan allocates budget to every activity.",
        "The rectorate approves the annual plan.",
        "The plan mentions two new training courses.",
    ],
    "reports": [
        "The execution report shows 92 percent of the budget spent.",
        "Every objective is assessed against its indicator.",
        "The report was sent to the personnel board.",
        "The quarterly report summarises the achieved results.",
        "Deviations from the plan are explained in a note.",
        "The final report closes the fiscal year.",
    ],
    "meetings": [
        "The council meets on the first Monday of the month.",
        "Minutes of the meeting were circulated today.",
        "The agenda includes the budget revision.",
        "She chairs the coordination meeting at ten.",
        "The meeting approved the recruitment calendar.",
        "Attendance was recorded by the secretary.",
    ],
    "budget": [
        "The invoice was charged to the training budget.",
        "The procurement office opened a tender.",
        "The laptop costs 799 euros plus tax.",
        "The payment order needs two signatures.",
        "The budget line was exceeded by 3 percent.",
        "An audit reviews all expense documents.",
    ],
}
SENTENCES = [w for ws in GROUPS.values() for w in ws]
# the classic example: two axes, gender and royalty
WORDS = ["man", "woman", "boy", "girl", "king", "queen", "prince", "princess"]
LABELS = [g for g, ws in GROUPS.items() for _ in ws]

# %% [markdown]
# ## Real embeddings from the local model
# One request, 24 vectors of 768 numbers. Nothing is invented here: these are the numbers the model uses.

# %%
CACHE = Path("../../assets/results/embeddings_demo.json")
FULL = bool(os.environ.get("APAPR_FULL"))  # APAPR_FULL=1 right after `make flm-down flm-up` refreshes the saved vectors
SAVE = os.environ.get("APAPR_SAVE", "words,sentences").split(
    ","
)  # which parts to refresh (the endpoint is good for ~25 texts only)


def embed(texts):
    """Unit-length embeddings from the FLM endpoint (a failed call returns None)."""
    try:
        r = requests.post(f"{URL}/embeddings", json={"model": "embed-gemma:300m", "input": texts}, timeout=120).json()
        x = np.array([d["embedding"] for d in r["data"]])
        return x / np.linalg.norm(x, axis=1, keepdims=True)
    except (requests.RequestException, KeyError, ValueError):
        return None


def spread(x):
    """Mean cosine between different rows: the embeddings of different words are never nearly identical."""
    c = x @ x.T
    return (c.sum() - len(x)) / (len(x) * (len(x) - 1))


def healthy_words(x):
    return spread(x) < 0.97  # degraded vectors: every word almost identical (cosine > 0.99)


def healthy_sentences(x):
    """Sentences of the same topic must be clearly closer than sentences of different topics."""
    c, lab = x @ x.T, np.array(LABELS)
    same = np.mean([c[i, j] for i in range(len(lab)) for j in range(i) if lab[i] == lab[j]])
    diff = np.mean([c[i, j] for i in range(len(lab)) for j in range(i) if lab[i] != lab[j]])
    return same - diff > 0.15


saved = json.loads(CACHE.read_text()) if CACHE.exists() else {}


def get(name, texts, ok):
    """Embeddings of one part: live from the FLM model when they pass the sanity check, otherwise the saved real vectors."""
    x = embed(texts)
    if x is not None and ok(x):
        print(f"{name}: from the live FLM model")
        if FULL and name in SAVE:
            saved[name] = {"texts": texts, "vectors": x.tolist()}
        return x
    # Known issue of the FLM NPU runtime: after ~25 texts the endpoint can return near-identical vectors.
    print(
        f"{name}: FLM embedding endpoint is degraded (restart: make flm-down flm-up): using the saved vectors of the same model"
    )
    return np.array(saved[name]["vectors"])


W = get("words", WORDS, healthy_words)  # words first: they are few, and the endpoint is good only at the start
X = get("sentences", SENTENCES, healthy_sentences)
if FULL:
    CACHE.write_text(json.dumps({"model": "embed-gemma:300m", **saved}))
print(X.shape, "-> every sentence is a point in", X.shape[1], "dimensions")

# %% [markdown]
# ## Three ways to squeeze 768 numbers into 2
# NNMF needs non-negative numbers, so we shift the matrix by its minimum first (the geometry is unchanged).

# %%
pca = PCA(n_components=2, random_state=0).fit_transform(X)
_, w, _, _ = nmf_mu(X - X.min(), 2, n=500, seed=0, init="nndsvd")
ae = MLPRegressor(hidden_layer_sizes=(64, 2, 64), activation="tanh", max_iter=3000, random_state=0).fit(X, X)
code = np.tanh(np.tanh(X @ ae.coefs_[0] + ae.intercepts_[0]) @ ae.coefs_[1] + ae.intercepts_[1])
lab = np.array(LABELS)


def nn1(z):
    """Share of points whose nearest neighbour (in this picture) has the same topic."""
    dist = np.linalg.norm(z[:, None] - z[None], axis=2)
    np.fill_diagonal(dist, np.inf)
    return float(np.mean(lab[dist.argmin(1)] == lab))


print("topic separation: silhouette (1 = perfect, 0 = mixed) and nearest neighbour of the same topic")
print("  full 768 dimensions", round(silhouette_score(X, LABELS), 2), round(nn1(X), 2))
for name, xy in [("PCA", pca), ("NNMF", w), ("Autoencoder", code)]:
    print(" ", name, "in 2D", round(silhouette_score(xy, LABELS), 2), round(nn1(xy), 2))

# %%
colors = dict(zip(GROUPS, [ap.GREEN, ap.BLUE, ap.ORANGE, ap.RED], strict=True))
f, axes = ap.fig("full", 1.9, ncols=3)
for ax, (name, xy) in zip(axes, [("PCA", pca), ("NNMF", w), ("Autoencoder", code)], strict=True):
    for g in GROUPS:
        idx = [i for i, lab in enumerate(LABELS) if lab == g]
        ax.scatter(xy[idx, 0], xy[idx, 1], s=14, color=colors[g], label=g, edgecolor="white", linewidth=0.3)
    ax.set(title=name, xticks=[], yticks=[])
axes[1].legend(
    loc="upper center", bbox_to_anchor=(0.5, -0.04), ncol=4, fontsize=6, handletextpad=0.2, columnspacing=1.0
)
ap.save(f, "d1_embeddings")

# %% [markdown]
# ## What to say in class
# - The model was never told "budget is a topic": the groups appear by themselves, because sentences used in similar places are close.
# - The three methods draw different pictures of the same 768-dimensional cloud; the groups survive in all of them.
# - Questions of a user are placed in the same space: the answer is built from what lies close to it.

# %% [markdown]
# ## The classic example: man, woman, king, queen
# Eight words with two hidden axes, **gender** (man/woman, boy/girl, king/queen, prince/princess) and **royalty** (man/king,
# woman/queen, boy/prince, girl/princess). Nobody told the model about the axes: if its latent space captured them, the arrows
# of the same kind come out parallel, and `king - man + woman` lands near `queen`.

# %%
pw = PCA(n_components=2, random_state=0).fit_transform(W)
Wc = W - W.mean(axis=0)  # single words share a large common part: remove it before comparing
vec = dict(zip(WORDS, Wc, strict=True))
target = vec["king"] - vec["man"] + vec["woman"]
others = [w for w in WORDS if w not in ("king", "man", "woman")]
cos = {w: float(vec[w] @ target / (np.linalg.norm(vec[w]) * np.linalg.norm(target))) for w in others}
print(
    "king - man + woman is closest to:",
    sorted(cos, key=cos.get, reverse=True)[:3],
    {w: round(c, 2) for w, c in cos.items()},
)
f, ax = ap.fig("col", 2.2)
GENDER = [("man", "woman"), ("boy", "girl"), ("king", "queen"), ("prince", "princess")]
ROYALTY = [("man", "king"), ("woman", "queen"), ("boy", "prince"), ("girl", "princess")]
words = ["man", "woman", "king", "queen"]
idx = [WORDS.index(w) for w in words]
xy = dict(zip(words, PCA(n_components=2, random_state=0).fit_transform(W[idx]), strict=True))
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
# ## Add a third direction: 3D
# With `boy`, `girl`, `prince`, `princess` the eight words form a **cube**: one edge direction is gender, one is royalty, and the
# third is **age** (adult vs child). We estimate the three directions from the real embeddings (the mean arrow of each kind) and project the eight words on them; arrows of the same kind stay roughly parallel.

# %%
import matplotlib.pyplot as plt  # noqa: E402

GENDER_AX = [("man", "woman"), ("boy", "girl"), ("king", "queen"), ("prince", "princess")]
AGE = [("boy", "man"), ("girl", "woman"), ("prince", "king"), ("princess", "queen")]
d = lambda a, b: Wc[WORDS.index(b)] - Wc[WORDS.index(a)]  # noqa: E731
axes3 = [np.mean([d(a, b) for a, b in pairs], axis=0) for pairs in (GENDER_AX, ROYALTY, AGE)]
Q, _ = np.linalg.qr(np.array(axes3).T)  # three orthonormal directions: gender, royalty, age
p3 = Wc @ Q
xyz = dict(zip(WORDS, p3, strict=True))
f = plt.figure(figsize=(ap.FULL, 2.7))
ax = f.add_subplot(projection="3d")
for pairs, color in [(GENDER_AX, ap.RED), (ROYALTY, ap.BLUE), (AGE, ap.GREEN)]:
    for a, b in pairs:
        ax.plot(*zip(xyz[a], xyz[b]), color=color, lw=1.2, alpha=0.85)
for w, (x, y, z) in xyz.items():
    ax.scatter([x], [y], [z], s=16, color="black")
    ax.text(x, y, z + 0.02, w, fontsize=8, ha="center")
ax.set(xticks=[], yticks=[], zticks=[], xlabel="gender", ylabel="royalty", zlabel="age")
ax.view_init(elev=20, azim=-62)
ax.set_box_aspect(None, zoom=0.95)
ap.save(f, "d1_embeddings_analogy3d")


def parallelism(pairs):
    """Mean cosine between the arrows of one kind (1 = perfectly parallel)."""
    v = np.array([Wc[WORDS.index(b)] - Wc[WORDS.index(a)] for a, b in pairs])
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    c = v @ v.T
    return float((c.sum() - len(v)) / (len(v) * (len(v) - 1)))


for name, pairs in [("gender", GENDER_AX), ("royalty", ROYALTY), ("age", AGE)]:
    print(f"{name}: arrows of the same kind point the same way, mean cosine {parallelism(pairs):.2f} (full 768 dimensions)")
