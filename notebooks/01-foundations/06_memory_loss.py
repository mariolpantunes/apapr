# %% [markdown]
# # DEMO D6 — Damaging the memory of a model (trainer notebook)
#
# A chat model has no memory besides the **context window**: the text of the session so far.
# Three facts about it, on the small local chat model of the FLM stack (`gemma4-it:e2b`, NPU), no cloud and no key:
#
# 1. **Bury it**: a secret card at the start, more and more text after it — inside the window the model still remembers.
# 2. **Overflow it**: past the window size (32768 tokens) the request is rejected outright: text outside is not "compressed", it is unreadable.
# 3. **Drop it**: the chat client cut the old messages (what a long session does at the limit) — the card is gone; an honest model says "I do not know".
#
# In class this is mirrored by the slides: "remember this card" at the start, "what was your card?" much later.
# Needs: the FLM stack up (`make flm-up`).
# Full mode (`APAPR_FULL=1`, after `make flm-down flm-up`) repeats the live experiment with five filler sizes and four tries
# per point (about 15 minutes) and refreshes the slide plots; live mode runs in about one minute.

# %%
import json
import os
import random
import re
import time
from pathlib import Path

import numpy as np
import requests

from apapr import plotlib as ap

ap.setup("01")
URL = os.environ.get("FLM_BASE_URL", "http://localhost:52625/v1")
FULL = bool(os.environ.get("APAPR_FULL"))  # False: live demo, seconds. True: the full sweep behind the slides (minutes)
SUF = "" if FULL else "_live"  # live plots get their own file, the slide plots are never overwritten
MODELS = [("gemma4-it:e2b", "Gemma 4 E2B")]
SIZES = [0, 4000, 12000, 24000, 30000]  # filler size in tokens (the model context is 32768)
OVERFLOW = [31000, 31500, 32000, 32500]  # past the window: the API rejects the request (HTTP 400)
TRIALS = 4
if not FULL:  # live: two sizes, two tries (about a minute)
    SIZES, TRIALS = [0, 24000], 2
RNG = random.Random(2026)

# %% [markdown]
# ## Cards, filler and one chat call
# The secret is a random playing card, so a correct answer cannot be guessed from the topic.
# The filler is the repo's synthetic office notes, numbered so that no two blocks are identical.

# %%
RANKS = ["ace", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "jack", "queen", "king"]
SUITS = ["hearts", "spades", "diamonds", "clubs"]
CARDS = [f"{r} of {s}" for r in RANKS for s in SUITS]
SUIT_RE = re.compile(r"\b(hearts|spades|diamonds|clubs)\b", re.I)

SOURCES = [p.read_text() for p in sorted(Path("../../synthetic_data").glob("*.md")) if p.name != "README.md"]


def filler(tokens):
    """About `tokens` tokens of numbered office notes (1 token is about 4 characters)."""
    out, n = [], 0
    while len(" ".join(out)) < tokens * 4:
        n += 1
        out.append(f"Note {n}. " + SOURCES[n % len(SOURCES)].replace("\n", " ")[: 600 + 37 * (n % 5)])
        if n % 6 == 0:  # look-alike cards, as in a real cluttered session
            out.append(f"Note {n}b. A colleague mentioned the {RNG.choice(CARDS)}, it is not a secret.")
    return " ".join(out)


def ask(model, messages, max_tokens=60):
    """One chat call: (answer, prompt tokens). Retries on a network hiccup."""
    for _ in range(3):
        try:
            r = requests.post(
                f"{URL}/chat/completions",
                timeout=900,
                json={"model": model, "messages": messages, "max_tokens": max_tokens, "temperature": 0.3},
            ).json()
            return r["choices"][0]["message"]["content"] or "", r.get("usage", {}).get("prompt_tokens", 0)
        except (requests.RequestException, KeyError):
            time.sleep(3)
    return "", 0


def session(card, tokens, dropped=False):
    """A chat: secret at the start, `tokens` of notes, then the question. `dropped`: the first turns are cut."""
    q = {"role": "user", "content": "What was the secret card I asked you to remember? Answer with the card only."}
    head = [
        {"role": "user", "content": f"Remember this secret card: the {card}. I will ask you for it later."},
        {"role": "assistant", "content": "Understood. I will remember the card."},
    ]
    notes = [
        {"role": "user", "content": "Here are my office notes, just read them:\n" + filler(tokens)},
        {"role": "assistant", "content": "I have read the notes."},
    ]
    return ([] if dropped else head) + (notes if tokens else []) + [q]


# %% [markdown]
# ## Experiment 1 — bury the secret
# Share of tries in which the model gives the right card, per filler size.
# Each try draws a new card. `ptok` is the real prompt size the server counted.

# %%
REPLOT = FULL and bool(os.environ.get("APAPR_REPLOT"))  # redraw the slide plots from the saved results, no model call
rows = []  # model, tokens, trial, correct, ptok, answer
overflow_rows = []  # (tokens, HTTP status) of the overflow probes
for model, label in [] if REPLOT else MODELS:
    for tokens in SIZES:
        for t in range(TRIALS):
            card = RNG.choice(CARDS)
            a, ptok = ask(model, session(card, tokens))
            rows.append((label, tokens, t, card.lower() in a.lower(), ptok, a))
        ok = [r[3] for r in rows if r[0] == label and r[1] == tokens]
        print(f"{label:14s} {tokens:6d} tokens  correct {sum(ok)}/{len(ok)}  (prompt {rows[-1][4]} tokens)", flush=True)

# %%
labels = [m[1] for m in MODELS]
if REPLOT:
    saved = json.loads(Path("../../assets/results/memory_results.json").read_text())
    rows, drops, SIZES = [tuple(r) for r in saved["rows"]], [tuple(d) for d in saved["drops"]], saved["sizes"]
    overflow_rows = [tuple(r) for r in saved.get("overflow", [])]  # the plot cell below needs it first
f, ax = ap.fig("full", 1.35)
for i, lab in enumerate(labels):
    share = [np.mean([r[3] for r in rows if r[0] == lab and r[1] == s]) for s in SIZES]
    ax.plot([s / 1000 for s in SIZES], share, label=lab, **ap.series_style(i))
ax.set(xlabel="Tokens added after the secret (thousands)", ylabel="Correct card", ylim=(-0.05, 1.15))
ax.set_yticks([0, 0.5, 1], ["0%", "50%", "100%"])
if any(c != 200 for _, c in overflow_rows):  # the window is a hard limit: past it the API refuses the request
    ovf = min(t for t, c in overflow_rows if c != 200) / 1000
    ax.axvspan(ovf, 32.8, color=ap.GREY, alpha=0.15)
    ax.text((ovf + 32.8) / 2, 0.5, "past the\nwindow", ha="center", fontsize=7, color=ap.GREY)
ax.legend(loc="lower left", fontsize=6)
ap.save(f, "d1_memory_curve" + SUF)

# %% [markdown]
# ## Experiment 2 — overflow the window
# Past 32768 tokens the API answers with HTTP 400 ("prompt does not fit"): text outside the window is not
# summarised or forgotten gradually — it simply cannot be read. A session that big has to be split by the user.

# %%
for tokens in [] if REPLOT else OVERFLOW:
        card = RNG.choice(CARDS)
        r = requests.post(
            f"{URL}/chat/completions",
            timeout=900,
            json={"model": MODELS[0][0], "messages": session(card, tokens), "max_tokens": 60, "temperature": 0.3},
        )
        overflow_rows.append((tokens, r.status_code))
        print(tokens, "-> HTTP", r.status_code, flush=True)

# %% [markdown]
# ## Experiment 3 — the secret was dropped
# The first turns are gone (the client cut them), the model cannot know the card.
# The honest answer of this model is "I do not know" (a cloud model may invent instead: hallucination).

# %%
if not REPLOT:
    drops = []
for model, label in [] if REPLOT else MODELS:
    for t in range(2 * TRIALS):
        a, _ = ask(model, session(RNG.choice(CARDS), 0, dropped=True))
        drops.append((label, bool(SUIT_RE.search(a)), a))
    print(label, "invented a card:", sum(d[1] for d in drops if d[0] == label), "of", 2 * TRIALS, flush=True)

# %%
f, ax = ap.fig("full", 1.5)
n_tries = len([d for d in drops if d[0] == labels[0]])
hits = [sum(d[1] for d in drops if d[0] == lab) for lab in labels]
ax.barh(labels[::-1], [h / n_tries for h in hits[::-1]], color=ap.RED, height=0.65)
for i, h in enumerate(hits[::-1]):
    ax.text(h / n_tries + 0.015, i, f"{h} of {n_tries}", va="center", fontsize=7)
ax.set(xlabel="Answers that name a card that was never given", xlim=(0, 1.2), xticks=[0, 0.5, 1])
ax.set_xticklabels(["0%", "50%", "100%"])
ax.grid(axis="y", visible=False)
ap.save(f, "d1_memory_dropped" + SUF)

# %% [markdown]
# ## Samples to read aloud
# Read them before quoting a number on a slide: the judge here is a plain rule (a suit name appears).

# %%
for lab, tokens in [(labels[0], SIZES[-1])]:
    for r in [r for r in rows if r[0] == lab and r[1] == tokens][:2]:
        print(lab, tokens, "->", r[5][:200].replace("\n", " "))
for d in drops[:3]:
    print("dropped:", d[0], "->", d[2][:200].replace("\n", " "))
if FULL and not REPLOT:
    with open("../../assets/results/memory_results.json", "w") as fh:
        json.dump({"rows": rows, "drops": drops, "sizes": SIZES, "trials": TRIALS, "overflow": overflow_rows}, fh, indent=1)
