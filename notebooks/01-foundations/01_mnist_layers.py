# %% [markdown]
# # DEMO D1 — What does each layer of a neural network learn? (trainer notebook)
#
# A small neural network (Keras 3, JAX backend, CPU) learns to read handwritten digits (MNIST).
# Nobody tells it which features to use: the first layer discovers **stroke detectors**, the second layer combines
# strokes into **parts**, and the last layers turn those parts into **ten probabilities**.
#
# 1. load the stored network (if its file is missing it is trained once, about 30 s, and stored);
# 2. look at what the first layer learned (its weights as pictures);
# 3. draw your own digit and watch the activations of every layer and the final probabilities.
#
# Needs no model server. Only the trained network is stored (`assets/models/`); every plot and number below is recomputed on each run.
# Keras downloads MNIST once (11 MB) into its own folder.

# %%
import os

os.environ.setdefault("KERAS_BACKEND", "jax")

import keras
import matplotlib.pyplot as plt
import numpy as np
from keras import layers

from apapr import plotlib as ap
from apapr.models import load_or_fit

ap.setup("01")
SEED = 2026
keras.utils.set_random_seed(SEED)
CLASSES = [str(i) for i in range(10)]

# %% [markdown]
# ## The network
# A small fully connected network (an MLP): 784 pixels -> 32 neurons -> 16 neurons -> 10 probabilities.
# Total: 25 818 weights — a billion-parameter language model is about forty thousand times larger, same principle.

# %%
def build():
    inp = keras.Input((28, 28, 1))
    x = layers.Flatten()(inp)
    x = layers.Dense(32, activation="relu", name="layer1")(x)
    x = layers.Dense(16, activation="relu", name="layer2")(x)
    out = layers.Dense(10, activation="softmax", name="probs")(x)
    return keras.Model(inp, out)


(xtr, ytr), (xte, yte) = keras.datasets.mnist.load_data()
xtr, xte = (xtr / 255.0)[..., None].astype("float32"), (xte / 255.0)[..., None].astype("float32")


def fit(m):
    m.compile("adam", "sparse_categorical_crossentropy", metrics=["accuracy"])
    m.fit(xtr, ytr, epochs=15, batch_size=128, validation_split=0.1, verbose=2)


model = build()
load_or_fit(model, "mnist_mlp", fit)
model.compile("adam", "sparse_categorical_crossentropy", metrics=["accuracy"])
print("test accuracy: %.4f" % model.evaluate(xte, yte, verbose=0)[1])
# ten sample digits, one per class (the first of each class in the test set)
idx = [int(np.where(yte == d)[0][0]) for d in range(10)]
samples = {"x": xte[idx], "y": yte[idx]}
model.summary()

# %% [markdown]
# ## What layer 1 learned
# Each of the 32 neurons of layer 1 looks at all 784 pixels. Its 784 weights, drawn as a 28x28 picture, show what it looks for:
# red = "a bright pixel here raises me", blue = "a bright pixel here lowers me". Nobody drew them.

# %%
w = model.get_layer("layer1").get_weights()[0].reshape(28, 28, 32)
order = np.argsort(w.reshape(-1, 32).std(0))[::-1][:8]  # the eight most contrasted neurons
f, axes = ap.fig("full", 2.2, ncols=4, nrows=2, squeeze=False)
for ax, i in zip(axes.ravel(), order):
    m = np.abs(w[:, :, i]).max()
    ax.imshow(w[:, :, i], cmap="RdBu_r", vmin=-m, vmax=m)
    ax.set_title(f"neuron {i + 1}", fontsize=6)
    ax.axis("off")
ap.save(f, "d_mnist_filters")

# %% [markdown]
# ## Activations of every layer for one digit
# `probe(img)` returns the activity of the 32 + 16 neurons and the ten output probabilities for a 28x28 image.

# %%
probe_model = keras.Model(model.input, [model.get_layer(n).output for n in ("layer1", "layer2", "probs")])


def probe(img):
    a1, a2, p = probe_model.predict(img[None, ..., None].astype("float32"), verbose=0)
    return np.asarray(a1[0]), np.asarray(a2[0]), np.asarray(p[0])


def show(img, name=None):
    a1, a2, p = probe(img)
    f = plt.figure(figsize=(ap.FULL, 1.5))
    gs = f.add_gridspec(1, 4, width_ratios=[1, 3, 2, 2.4], wspace=0.55)
    ax = f.add_subplot(gs[0, 0])
    ax.imshow(img, cmap="gray")
    ax.set_title("input", fontsize=6)
    ax.axis("off")
    for col, (vals, title) in enumerate([(a1, "layer 1: 32 neurons"), (a2, "layer 2: 16 neurons")], start=1):
        b = f.add_subplot(gs[0, col])
        b.bar(range(len(vals)), vals, color="#0072B2" if col == 1 else "#E69F00", width=0.8)
        b.set_title(title, fontsize=6)
        b.set_xticks([])
        b.tick_params(labelsize=6)
    bx = f.add_subplot(gs[0, 3])
    bx.bar(CLASSES, p, color=["#009E73" if i == p.argmax() else "#8C8C8C" for i in range(10)])
    bx.set_ylim(0, 1)
    bx.set_title("output: ten probabilities", fontsize=6)
    bx.tick_params(labelsize=6)
    if name:
        ap.save(f, name)
    return p


conf = [probe(x[..., 0])[2].max() for x in samples["x"]]
k = int(np.argmax(conf))  # the clearest sample goes on the slide
p = show(samples["x"][k][..., 0], "d_mnist_layers")
print("sample digit", int(samples["y"][k]), "-> predicted", p.argmax(), "with probability %.3f" % p.max())

# %% [markdown]
# ## Ten digits, ten predictions (a number that goes on the slide)

# %%
pred = [int(probe(x[..., 0])[2].argmax()) for x in samples["x"]]
print("true:     ", list(map(int, samples["y"])))
print("predicted:", pred)

# %% [markdown]
# ## Now draw your own digit
# Draw with the mouse, press **Predict**. Try an ambiguous 4/9 or 1/7: the probabilities show the doubt.
# (Needs `ipycanvas`; without it the cell prints a hint and the sample digits above remain.)

# %%
def to_mnist(rgba):
    """Canvas pixels -> 28x28 image in the MNIST style: digit scaled into 20x20, centred by centre of mass."""
    g = rgba[..., :3].astype("float32").mean(-1) / 255.0  # the canvas is opaque: white strokes on black
    ys, xs = np.nonzero(g > 0.1)
    if len(ys) == 0:
        return np.zeros((28, 28), "float32")
    g = g[ys.min() : ys.max() + 1, xs.min() : xs.max() + 1]
    scale = 20.0 / max(g.shape)
    h, wd = max(1, round(g.shape[0] * scale)), max(1, round(g.shape[1] * scale))
    small = np.asarray(keras.ops.image.resize(g[None, ..., None], (h, wd), antialias=True))[0, ..., 0]
    out = np.zeros((28, 28), "float32")
    out[(28 - h) // 2 : (28 - h) // 2 + h, (28 - wd) // 2 : (28 - wd) // 2 + wd] = small
    cy, cx = [(np.arange(28)[:, None] * out).sum() / out.sum(), (np.arange(28)[None, :] * out).sum() / out.sum()]
    return np.roll(out, (round(13.5 - cy), round(13.5 - cx)), axis=(0, 1))


try:
    import ipywidgets as widgets
    from ipycanvas import Canvas

    canvas = Canvas(width=224, height=224, sync_image_data=True)
    canvas.fill_style, canvas.stroke_style, canvas.line_width, canvas.line_cap = "black", "white", 14, "round"
    canvas.fill_rect(0, 0, 224, 224)
    state = {"down": False, "last": None}

    def down(x, y):
        state.update(down=True, last=(x, y))

    def move(x, y):
        if state["down"]:
            canvas.stroke_line(*state["last"], x, y)
            state["last"] = (x, y)

    def up(x, y):
        state["down"] = False

    canvas.on_mouse_down(down), canvas.on_mouse_move(move), canvas.on_mouse_up(up)
    out = widgets.Output()

    def predict(_):
        with out:
            out.clear_output(wait=True)
            img = to_mnist(np.asarray(canvas.get_image_data())[..., :4].astype("uint8"))
            p = show(img)
            print("predicted", p.argmax(), "with probability %.2f" % p.max())
            plt.show()

    def clear(_):
        canvas.fill_rect(0, 0, 224, 224)

    b1, b2 = widgets.Button(description="Predict"), widgets.Button(description="Clear")
    b1.on_click(predict), b2.on_click(clear)
    display(widgets.VBox([canvas, widgets.HBox([b1, b2]), out]))  # noqa: F821
except ImportError:
    print("ipycanvas not installed: pip install ipycanvas (the sample digits above need nothing)")
