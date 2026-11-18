# %% [markdown]
# # DEMO D1 — What does each layer of a neural network learn? (trainer notebook)
#
# A small convolutional network (Keras 3, JAX backend, CPU) learns to read handwritten digits (MNIST).
# Nobody tells it which features to use: the first layer discovers **edge detectors**, the second layer combines
# edges into **strokes and parts**, and the last layers turn those parts into **ten probabilities**.
#
# 1. train (or load the cached weights): about 40 s on a laptop CPU, once;
# 2. look at what the first layer learned (its filters);
# 3. draw your own digit and watch the activations of every layer and the final probabilities.
#
# Needs no model server. Training needs the MNIST download (11 MB, once); the cached weights and ten sample digits
# in `assets/results/` make the later runs offline, as on a locked-down Windows PC.

# %%
import os

os.environ.setdefault("KERAS_BACKEND", "jax")
from pathlib import Path

import keras
import matplotlib.pyplot as plt
import numpy as np
from keras import layers

from apapr import plotlib as ap

ap.setup("01")
SEED = 2026
keras.utils.set_random_seed(SEED)
RES = Path("../../assets/results")
WEIGHTS, SAMPLES = RES / "mnist_cnn.weights.h5", RES / "mnist_samples.npz"
CLASSES = [str(i) for i in range(10)]

# %% [markdown]
# ## The network
# Two convolution layers (small windows that slide over the image) followed by a decision layer.
# Total: 14 410 trainable weights — about a hundred thousand times smaller than a billion-parameter model than a language model, same principle.

# %%
def build():
    inp = keras.Input((28, 28, 1))
    x = layers.Conv2D(8, 3, activation="relu", name="conv1")(inp)
    x = layers.MaxPooling2D(2, name="pool1")(x)
    x = layers.Conv2D(16, 3, activation="relu", name="conv2")(x)
    x = layers.MaxPooling2D(2, name="pool2")(x)
    x = layers.Flatten()(x)
    x = layers.Dense(32, activation="relu", name="dense")(x)
    out = layers.Dense(10, activation="softmax", name="probs")(x)
    return keras.Model(inp, out)


model = build()
if WEIGHTS.exists() and SAMPLES.exists():
    model.load_weights(WEIGHTS)
    print("loaded cached weights", WEIGHTS)
else:
    (xtr, ytr), (xte, yte) = keras.datasets.mnist.load_data()
    xtr, xte = (xtr / 255.0)[..., None].astype("float32"), (xte / 255.0)[..., None].astype("float32")
    model.compile("adam", "sparse_categorical_crossentropy", metrics=["accuracy"])
    model.fit(xtr, ytr, epochs=3, batch_size=128, validation_split=0.1, verbose=2)
    print("test accuracy: %.4f" % model.evaluate(xte, yte, verbose=0)[1])
    RES.mkdir(exist_ok=True)
    model.save_weights(WEIGHTS)
    idx = [int(np.where(yte == d)[0][0]) for d in range(10)]
    np.savez_compressed(SAMPLES, x=xte[idx], y=yte[idx])
model.summary()
samples = np.load(SAMPLES)

# %% [markdown]
# ## Layer 1 learned edge detectors
# Each square is a 3x3 window of weights. Light pixels = "this pixel should be bright", dark = "dark".
# Nobody drew them: they appear because edges help to tell digits apart.

# %%
w = model.get_layer("conv1").get_weights()[0][:, :, 0, :]
f, axes = ap.fig("full", 1.3, ncols=8, squeeze=False)
for i, ax in enumerate(axes[0]):
    ax.imshow(w[:, :, i], cmap="gray")
    ax.set_title(f"filter {i + 1}", fontsize=6)
    ax.axis("off")
ap.save(f, "d_mnist_filters")

# %% [markdown]
# ## Activations of every layer for one digit
# `probe(img)` returns the activation maps of conv1, conv2 and the ten output probabilities for a 28x28 image.

# %%
probe_model = keras.Model(model.input, [model.get_layer(n).output for n in ("conv1", "conv2", "probs")])


def probe(img):
    a1, a2, p = probe_model.predict(img[None, ..., None].astype("float32"), verbose=0)
    return np.asarray(a1[0]), np.asarray(a2[0]), np.asarray(p[0])


def show(img, name=None):
    a1, a2, p = probe(img)
    f = plt.figure(figsize=(ap.FULL, 2.6))
    gs = f.add_gridspec(3, 8, height_ratios=[1, 1, 1])
    ax = f.add_subplot(gs[0, 0])
    ax.imshow(img, cmap="gray")
    ax.set_title("input", fontsize=6)
    ax.axis("off")
    for i in range(8):
        a = f.add_subplot(gs[1, i])
        a.imshow(a1[:, :, i], cmap="viridis")
        a.axis("off")
        if i == 0:
            a.set_title("layer 1: edges", fontsize=6, loc="left")
    order = np.argsort(a2.reshape(-1, a2.shape[-1]).max(0))[::-1][:8]
    for j, k in enumerate(order):
        a = f.add_subplot(gs[2, j])
        a.imshow(a2[:, :, k], cmap="viridis")
        a.axis("off")
        if j == 0:
            a.set_title("layer 2: strokes and parts (8 strongest of 16)", fontsize=6, loc="left")
    bx = f.add_subplot(gs[0, 2:])
    bx.bar(CLASSES, p, color=["#009E73" if i == p.argmax() else "#8C8C8C" for i in range(10)])
    bx.set_ylim(0, 1)
    bx.set_title("output: probability of each digit", fontsize=6)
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
    g = rgba[..., 3].astype("float32") / 255.0 if rgba[..., 3].max() > 0 else rgba[..., 0].astype("float32") / 255.0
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
