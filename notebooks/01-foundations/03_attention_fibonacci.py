# %% [markdown]
# # DEMO D3 — An attention layer learns to read the right numbers (trainer notebook)
#
# Task: given the last **K numbers** of a Fibonacci-like sequence (each number is the sum of the two before it), predict the next one.
# The model has one **attention layer** and one output layer. Nobody tells it that the answer is "the last two numbers added":
# it has to *discover* where to look. That is exactly what attention does in a language model, with words instead of numbers.
#
# - the query is the last position ("what comes next?");
# - the keys are all positions (value plus position label);
# - the softmax gives one weight per position: **where the model looks**.
#
# CPU only (Keras 3, JAX). The four small models are trained once (seconds) and stored in `assets/models/`; the plots and numbers are recomputed on every run.

# %%
import os

os.environ.setdefault("KERAS_BACKEND", "jax")
import keras
import numpy as np
from keras import layers

from apapr import plotlib as ap
from apapr.models import load_or_fit

ap.setup("01")
SEED, K = 2026, 6
keras.utils.set_random_seed(SEED)
rng = np.random.default_rng(SEED)


def make_data(n, k, scale=1.0, smudge=0.0):
    """n Fibonacci-like windows of k numbers (random start), the next number as target; both divided by the window maximum.
    `smudge` > 0 corrupts every number except the last two by up to +-smudge (a noisy record: only the last two are reliable)."""
    a = rng.integers(1, 10, size=(n, 2)).astype("float64") * scale
    seq = np.zeros((n, k + 1))
    seq[:, :2] = a
    for i in range(2, k + 1):
        seq[:, i] = seq[:, i - 1] + seq[:, i - 2]
    x, y = seq[:, :k], seq[:, k]
    m = x.max(1, keepdims=True)
    xin = x.copy()
    xin[:, : k - 2] *= 1 + smudge * rng.uniform(-1, 1, size=(n, k - 2))
    return (xin / m)[..., None].astype("float32"), (y / m[:, 0]).astype("float32"), m[:, 0]


# %% [markdown]
# ## The model: one attention layer
# Scaling by the window maximum means the model sees *shapes*, not sizes: the same rule must work for 1, 2, 3, 5 and for 100, 200, 300, 500.

# %%
def build(k, d=16):
    inp = keras.Input((k, 1))
    val = layers.Dense(d, name="value_embedding")(inp)  # what each number says
    pos = layers.Embedding(k, d, name="position_embedding")(keras.ops.arange(k)[None, :])  # where it sits
    key = val + pos
    query = layers.Lambda(lambda t: t[:, -1:, :])(key)  # the last position asks "what comes next?"
    mha = layers.MultiHeadAttention(num_heads=1, key_dim=d, name="attention")
    out, scores = mha(query, val, key=key, return_attention_scores=True)
    y = layers.Dense(1, name="next_number")(layers.Flatten()(out))
    return keras.Model(inp, y), keras.Model(inp, scores)


def train(k, epochs=60, smudge=0.0):
    """The attention model for windows of k numbers and a given smudge level: stored once in assets/models/, loaded afterwards."""
    model, att = build(k)

    def fit(m):
        x, y, _ = make_data(12000, k, smudge=smudge)
        m.compile(keras.optimizers.Adam(5e-3), "mse")
        m.fit(x, y, epochs=epochs, batch_size=512, validation_split=0.1, verbose=0)

    load_or_fit(model, f"attention_fib_k{k}_s{smudge:.2f}", fit)
    return model, att


SMUDGE = 0.5
model, att = train(K)  # clean Fibonacci windows
model_s, att_s = train(K, smudge=SMUDGE)  # older numbers smudged by up to 50 %
for name, m, sm in (("clean", model, 0.0), ("smudged", model_s, SMUDGE)):
    xv, yv, _ = make_data(2000, K, smudge=sm)
    print("%-8s mean squared error on 2000 new windows: %.6f" % (name, float(np.mean((np.asarray(m.predict(xv, verbose=0))[:, 0] - yv) ** 2))))

# %% [markdown]
# ## Where does the model look?
# Average attention weight per position over 2000 unseen windows. In a clean Fibonacci window **every pair of neighbours gives the answer**
# (the whole sequence is determined by any two terms), so attention has no reason to prefer the last two and spreads out.
# When the older numbers are smudged, only the last two are reliable and attention must find them.

# %%
xt, _, _ = make_data(2000, K)
xs, _, _ = make_data(2000, K, smudge=SMUDGE)
w_clean = np.asarray(att.predict(xt, verbose=0))[:, 0, 0, :].mean(0)
w_smudge = np.asarray(att_s.predict(xs, verbose=0))[:, 0, 0, :].mean(0)
print("clean   :", np.round(w_clean, 3), " last two: %.3f" % w_clean[-2:].sum())
print("smudged :", np.round(w_smudge, 3), " last two: %.3f" % w_smudge[-2:].sum())
f, axes = ap.fig("col", 1.8, ncols=2, sharey=True)
for ax, w, title in zip(axes, (w_clean, w_smudge), ("clean", "smudged")):
    ax.bar(range(1, K + 1), w, color=["#8C8C8C"] * (K - 2) + ["#009E73"] * 2)
    ax.set_title(title)
    ax.set_xticks(range(1, K + 1))
axes[0].set_ylabel("attention weight")
f.supxlabel("position in the window (newest on the right)", fontsize=6.5, y=-0.06)
ap.save(f, "d_attention_fib_weights")

# %% [markdown]
# ## Does it predict? Including numbers it never saw
# Training windows start with numbers 1-9. Test with starts 100 times larger, and with the real Fibonacci sequence 1, 1, 2, 3, 5, 8.

# %%
def predict_next(seq):
    seq = np.asarray(seq, float)
    m = seq.max()
    return float(model.predict((seq / m)[None, :, None].astype("float32"), verbose=0)[0, 0] * m)


for s in ([1, 1, 2, 3, 5, 8], [3, 7, 10, 17, 27, 44], [200, 500, 700, 1200, 1900, 3100]):
    print(s, "-> predicted %.1f, true %d" % (predict_next(s), s[-1] + s[-2]))
xb, yb, _ = make_data(2000, K, scale=100.0)
err_big = np.abs(np.asarray(model.predict(xb, verbose=0))[:, 0] - yb) / yb
print("mean relative error on starts 100x larger: %.4f" % err_big.mean())

# %% [markdown]
# ## Sweep: how unreliable must the old numbers be before attention focuses?
# K = 6 fixed; the older numbers are smudged by 0 %, 25 %, 50 % and 100 %. Share of attention on the last two numbers
# (uniform attention would give 2/6 = 0.33). Each point is one training run, so small wiggles are noise.

# %%
rows = []
for sm in (0.0, 0.25, 0.5, 1.0):
    m_k, a_k = train(K, smudge=sm)
    xk, yk, _ = make_data(2000, K, smudge=sm)
    e = np.abs(np.asarray(m_k.predict(xk, verbose=0))[:, 0] - yk) / yk
    wk = np.asarray(a_k.predict(xk, verbose=0))[:, 0, 0, :].mean(0)
    rows.append((sm, float(e.mean()), float(wk[-2:].sum())))
    print("smudge %3.0f%%  mean relative error %.4f  attention on the last two numbers %.3f" % (100 * rows[-1][0], rows[-1][1], rows[-1][2]))
f, ax = ap.fig("col", 1.6)
ax.plot([100 * r[0] for r in rows], [r[2] for r in rows], marker="o", color="#009E73", label="learned")
ax.axhline(2 / K, ls="--", color="#8C8C8C", label="uniform attention")
ax.set_xlabel("smudge of the older numbers (%)")
ax.set_ylabel("weight on the last two")
ax.set_ylim(0, 1.05)
ax.legend(frameon=False)
ap.save(f, "d_attention_fib_sweep")

# %% [markdown]
# ## Failure case: a sequence that is not Fibonacci
# The model applies the rule it learned ("add the last two") even where it is wrong: it has no notion of *why*.

# %%
s = [2, 4, 6, 8, 10, 12]
print(s, "-> the model says %.1f; the true next number is 14 (the rule 'add two' differs from 'add the last two' = 22)" % predict_next(s))
