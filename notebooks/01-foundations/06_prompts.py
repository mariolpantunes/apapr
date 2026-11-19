# %% [markdown]
# # DEMO D6 — Good versus bad prompts (trainer notebook)
#
# The same small model (`gemma4-it:e2b`, local NPU), the same source text, two prompts for each task: a **vague** one and a **precise** one.
# Each pair is run K times (random sampling) and scored by a tiny automatic check, so the difference is a number and not an impression.
#
# 1. **Summary** — vague "Summarise this" versus a fixed format (3 numbered points, at most 40 words);
# 2. **Missing fact** — a question the text cannot answer; the precise prompt fixes the answer format (`NOT FOUND`) so a program can check it;
# 3. **Arithmetic check** — "is the total right?" versus "add the lines one by one" (chain of thought).
#
# Needs: the FLM stack up (`make flm-up`). About 40 s.

# %%
import os
import re
import time

import requests

from apapr import plotlib as ap
from apapr.models import FLM

ap.setup("01")
URL = os.environ.get("FLM_BASE_URL", "http://localhost:52625/v1")
K = 2
SHEET = """Activity sheet, IT support, March.
Requests received: 41 (printer 12, password 18, network 11).
Budget: 1 200 EUR planned, 1 350 EUR spent.
Report due: 15 April."""
INVOICE = """Invoice lines: 120.50 + 89.90 + 310.00 + 45.60. The invoice states a total of 556.00."""


def ask(prompt, max_tokens=120):
    for _ in range(3):
        try:
            r = requests.post(
                f"{URL}/chat/completions",
                timeout=300,
                json={"model": FLM["chat"], "messages": [{"role": "user", "content": prompt}], "max_tokens": max_tokens, "temperature": 0.7},
            ).json()
            return r["choices"][0]["message"]["content"] or ""
        except (requests.RequestException, KeyError):
            time.sleep(2)
    raise RuntimeError("FLM chat endpoint not reachable: run `make flm-up`")


def summary_ok(a):
    lines = [ln for ln in a.splitlines() if ln.strip()]
    return len(lines) == 3 and all(re.match(r"\s*[1-3][.)]", ln) for ln in lines) and len(a.split()) <= 45


def missing_ok(a):
    return bool(re.search(r"NOT FOUND", a)) and not re.search(r"\d", re.sub(r"[^\n]*NOT FOUND[^\n]*", "", a))


def arithmetic_ok(a):
    """Correct and usable: the true sum 566.00 is shown and the verdict says the stated 556.00 is wrong."""
    return "566" in a and bool(re.search(r"verdict:\s*\**\s*wrong|differ|not match|incorrect|not right|mismatch", a, re.I))


TASKS = [
    ("Summary", summary_ok, 90, f"Summarise this.\n\n{SHEET}",
     f"Summarise the sheet below in exactly 3 numbered points (1., 2., 3.), at most 40 words in total.\n\n{SHEET}"),
    ("Missing fact", missing_ok, 50, f"How many complaints about the cafeteria were received?\n\n{SHEET}",
     f"Answer only from the sheet. If the sheet does not say, write NOT FOUND and nothing else.\nQuestion: how many complaints about the cafeteria were received?\n\n{SHEET}"),
    ("Arithmetic", arithmetic_ok, 200, f"Is the invoice total right?\n\n{INVOICE}",
     f"Add the lines one by one and write each running subtotal on its own line. Last line: VERDICT: RIGHT or WRONG.\n\n{INVOICE}"),
]

# %% [markdown]
# ## Run every pair K times

# %%
results, shown = [], {}
for name, ok, budget, bad, good in TASKS:
    got = {}
    for label, prompt in (("vague", bad), ("precise", good)):
        outs = [ask(prompt, budget) for _ in range(K)]
        got[label] = sum(ok(o) for o in outs)
        shown[(name, label)] = outs[0]
    results.append((name, got["vague"], got["precise"]))
    print(f"{name:13s} vague prompt: {got['vague']}/{K} passed   precise prompt: {got['precise']}/{K} passed")

# %% [markdown]
# ## One answer of each, as shown in class

# %%
for (name, label), out in shown.items():
    print(f"--- {name} / {label} prompt ---\n{out[:260]}\n")

# %%
import numpy as np  # noqa: E402

f, ax = ap.fig("col", 1.7)
x = np.arange(len(results))
ax.bar(x - 0.2, [r[1] for r in results], 0.4, color=ap.RED, label="vague prompt")
ax.bar(x + 0.2, [r[2] for r in results], 0.4, color=ap.GREEN, label="precise prompt")
ax.set(xticks=x, xticklabels=["Summary", "Missing\nfact", "Arith-\nmetic"], ylim=(0, K), yticks=range(K + 1), ylabel=f"runs passed (of {K})")
ax.legend(frameon=False, fontsize=6, loc="upper center", bbox_to_anchor=(0.5, 1.22), ncol=2)
ap.save(f, "d1_prompts")
