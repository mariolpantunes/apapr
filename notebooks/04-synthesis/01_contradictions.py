# %% [markdown]
# # DEMO D1/D2 — Contradictions first, then an auditable synthesis (trainer notebook)
#
# Session 04 workflow, scripted: three synthetic contributions, one planted conflict.
# The agent lists the disagreements (D1), then writes a synthesis with a source map (D2).
# The deck's live demo runs the same steps in the goose GUI.
#
# Needs: the FLM stack up (`make flm-up`). Chat model: `gemma4-it:e2b` (32 768 context).

# %%
import json
import os
from pathlib import Path

import requests

BASE = "http://localhost:52625/v1"
MODEL = "gemma4-it:e2b"
DATA = Path("../../synthetic_data")


def chat(messages, max_tokens=700):
    r = requests.post(
        f"{BASE}/chat/completions",
        json={"model": MODEL, "messages": messages, "max_tokens": max_tokens, "temperature": 0.3},
        timeout=120,
    )
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]


files = ["contribution_1.md", "contribution_2.md", "contribution_3.md"]
docs = {f: (DATA / f).read_text() for f in files}
blob = "\n\n".join(f"=== {f} ===\n{t}" for f, t in docs.items())
print({f: len(t) for f, t in docs.items()}, "chars — fits the window: CAG")

# %% [markdown]
# ## DEMO D1 — the contradiction list, before any synthesis

# %%
messages = [
    {"role": "system", "content": "You consolidate inputs for institutional reports. Be precise; quote sources."},
    {"role": "user", "content": f"{blob}\n\nList every statement where these files disagree. "
        "Quote both sides for each, with the file name. Then classify: different dates, different owners, or a real conflict."},
]
contradictions = chat(messages)
print(contradictions[:1600])

# %% [markdown]
# ## DEMO D2 — synthesis with per-paragraph sources (the traceability map)

# %%
messages.append({"role": "assistant", "content": contradictions})
messages.append({"role": "user", "content": "Now write the synthesis of the 2027 plan, under 300 words, "
    "impersonal institutional register. Resolve disagreements by the rule: the unit that owns the data decides; "
    "escalate real conflicts. End with a map: every paragraph number, the source files behind it."})
synthesis = chat(messages)
print(synthesis[:1800])

# %% [markdown]
# ## Verification: does every cited file exist, and does a spot-check agree?

# %%
import re

cited = sorted(set(re.findall(r"contribution_\d\.md", synthesis)))
print("files cited in the synthesis:", cited)
print("all exist and were given  :", cited == [f for f in files if f in cited])
print("planted conflict mentioned:", "4" in contradictions and "3" in contradictions)

# %%
results = {"contradiction_chars": len(contradictions), "synthesis_chars": len(synthesis),
           "files_cited": cited}
Path("../../assets/results").mkdir(parents=True, exist_ok=True)
if not os.environ.get("APAPR_REPLOT"):
    Path("../../assets/results/synthesis_demo.json").write_text(json.dumps(results, indent=2))
print(results)
