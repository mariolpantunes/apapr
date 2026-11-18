# %% [markdown]
# # DEMO D3 — A latent space of movies and users (trainer notebook)
#
# A streaming service knows only who rated what. From a table of ratings, a model can **encode movies and users into the same 2D plane**:
# a movie sits near the users who like it, and similar movies sit close together. Nobody tells the model what the two axes mean.
#
# This is the same idea as an embedding space of words, with a table of ratings instead of text. The ratings here are synthetic
# (generated from hidden tastes plus noise), the method is matrix factorisation (SVD), pure numpy, runs in under a second.

# %%
import numpy as np

from apapr import plotlib as ap

ap.setup("01")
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
