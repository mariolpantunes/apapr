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
# A tiny convolutional network (CNN): layer 1 slides 4 small stroke detectors (3x3 pixels) over the image, layer 2 slides 8 detectors
# over the result, and a last step turns the 8 maps into 10 probabilities. Total: 2 346 weights — a billion-parameter language model
# is about half a million times larger, same principle.

# %%
def build():
    inp = keras.Input((28, 28, 1))
    x = layers.Conv2D(4, 3, activation="relu", name="layer1")(inp)  # 4 stroke detectors -> four 26x26 maps
    x = layers.MaxPooling2D()(x)
    x = layers.Conv2D(8, 3, activation="relu", name="layer2")(x)  # 8 detectors of combinations -> eight 11x11 maps
    x = layers.MaxPooling2D()(x)
    out = layers.Dense(10, activation="softmax", name="probs")(layers.Flatten()(x))
    return keras.Model(inp, out)


(xtr, ytr), (xte, yte) = keras.datasets.mnist.load_data()
xtr, xte = (xtr / 255.0)[..., None].astype("float32"), (xte / 255.0)[..., None].astype("float32")


def fit(m):
    m.compile("adam", "sparse_categorical_crossentropy", metrics=["accuracy"])
    m.fit(xtr, ytr, epochs=15, batch_size=128, validation_split=0.1, verbose=2)


model = build()
load_or_fit(model, "mnist_cnn", fit)
model.compile("adam", "sparse_categorical_crossentropy", metrics=["accuracy"])
print("test accuracy: %.4f" % model.evaluate(xte, yte, verbose=0)[1])
# ten sample digits, one per class (the first of each class in the test set)
idx = [int(np.where(yte == d)[0][0]) for d in range(10)]
samples = {"x": xte[idx], "y": yte[idx]}
model.summary()

# %% [markdown]
# ## Each layer as pictures
# Layer 1 returns four 26x26 maps, layer 2 eight 11x11 maps: a map is bright where its detector found its stroke.
# Every map is rescaled to its own maximum (the ReLU makes values >= 0) so the contrast is always full.

# %%
probe_model = keras.Model(model.input, [model.get_layer(n).output for n in ("layer1", "layer2", "probs")])


def probe(img):
    a1, a2, p = probe_model.predict(img[None, ..., None].astype("float32"), verbose=0)
    return np.asarray(a1[0]), np.asarray(a2[0]), np.asarray(p[0])


def draw_maps(f, spec, maps, title, ncols):
    n = maps.shape[-1]
    sub = spec.subgridspec(-(-n // ncols), ncols, wspace=0.06, hspace=0.06)
    for k in range(n):
        ax = f.add_subplot(sub[k // ncols, k % ncols])
        m = maps[..., k]
        ax.imshow(m / (m.max() + 1e-9), cmap="magma", vmin=0, vmax=1, interpolation="nearest")
        ax.axis("off")
        if k == 0:
            ax.text(0, 1.1, title, fontsize=6, transform=ax.transAxes, ha="left", va="bottom")


def show(img, name=None):
    a1, a2, p = probe(img)
    f = plt.figure(figsize=(ap.FULL, 1.5))
    gs = f.add_gridspec(1, 4, width_ratios=[1, 2.2, 2.6, 2.2], wspace=0.25)
    ax = f.add_subplot(gs[0, 0])
    ax.imshow(img, cmap="gray")
    ax.set_title("input", fontsize=6)
    ax.axis("off")
    draw_maps(f, gs[0, 1], a1, "layer 1: 4 stroke maps", 2)
    draw_maps(f, gs[0, 2], a2, "layer 2: 8 part maps", 4)
    bx = f.add_subplot(gs[0, 3])
    bx.bar(CLASSES, p, color=["#009E73" if i == p.argmax() else "#8C8C8C" for i in range(10)])
    bx.set_ylim(0, 1)
    bx.set_title("output: probabilities", fontsize=6)
    bx.tick_params(labelsize=6)
    if name:
        ap.save(f, name)
    else:
        ap.fill_width(f)  # the live figure scales with the width of the notebook
    return p


# %%
conf = [probe(x[..., 0])[2].max() for x in samples["x"]]
k = int(np.argmax(conf))  # the clearest sample goes on the slide
p = show(samples["x"][k][..., 0], "d_mnist_layers")
print("sample digit", int(samples["y"][k]), "-> predicted", p.argmax(), "with probability %.3f" % p.max())

# %% [markdown]
# ## What layer 1 learned
# Each of the 4 detectors of layer 1 is a 3x3 grid of numbers (its weights) that slides over the image.
# Top row: the grid. **Red = a bright pixel here raises the detector, blue = it lowers it.** Nobody drew them.
# Bottom row: where each detector lights up on a handwritten 7 (bright = it found its pattern).

# %%
w = model.get_layer("layer1").get_weights()[0][:, :, 0, :]  # 3 x 3 x 4
seven = samples["x"][7][..., 0]
maps = probe(seven)[0]
vmax = np.abs(w).max()
f, axes = ap.fig("full", 2.1, ncols=5, nrows=2, squeeze=False, gridspec_kw={"width_ratios": [1, 1, 1, 1, 1], "hspace": 0.35})
for i in range(4):
    ax = axes[0, i]
    ax.imshow(w[:, :, i], cmap="RdBu_r", vmin=-vmax, vmax=vmax, interpolation="nearest")
    for (r, c), v in np.ndenumerate(w[:, :, i]):
        ax.text(c, r, f"{v:+.1f}", ha="center", va="center", fontsize=5, color="white" if abs(v) > 0.55 * vmax else "black")
    ax.set_title(f"detector {i + 1}", fontsize=6.5, fontweight="bold")
    ax.axis("off")
    bx = axes[1, i]
    bx.imshow(maps[..., i] / (maps[..., i].max() + 1e-9), cmap="magma", vmin=0, vmax=1, interpolation="nearest")
    bx.axis("off")
axes[0, 4].axis("off")
axes[0, 4].text(0, 0.5, "the grid it slides\nover the image\n\nred: bright pixel\nraises it\nblue: lowers it", fontsize=6, va="center")
axes[1, 4].imshow(seven, cmap="gray")
axes[1, 4].set_title("input: a 7", fontsize=6.5)
axes[1, 4].axis("off")
axes[1, 0].text(-0.08, 0.5, "where it lights up", fontsize=6, rotation=90, va="center", ha="right", transform=axes[1, 0].transAxes)
ap.save(f, "d_mnist_filters")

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

    CANVAS = 224  # fixed size in pixels: the drawing area never scales with the notebook width
    canvas = Canvas(width=CANVAS, height=CANVAS, sync_image_data=True, layout=widgets.Layout(width=f"{CANVAS}px", height=f"{CANVAS}px"))
    canvas.fill_style, canvas.stroke_style, canvas.line_width, canvas.line_cap = "black", "white", 14, "round"
    canvas.fill_rect(0, 0, CANVAS, CANVAS)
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
        canvas.fill_rect(0, 0, CANVAS, CANVAS)

    b1, b2 = widgets.Button(description="Predict"), widgets.Button(description="Clear")
    b1.on_click(predict), b2.on_click(clear)
    display(widgets.VBox([canvas, widgets.HBox([b1, b2]), out]))  # noqa: F821
except ImportError:
    print("ipycanvas not installed: pip install ipycanvas (the sample digits above need nothing)")
