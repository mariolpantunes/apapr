# %% [markdown]
# # DEMO D1/D2 — Critique, then the checklist, on a draft with planted errors
#
# Session 05 workflow, scripted: `draft_with_errors.md` carries planted errors
# (a wrong figure, an invented conclusion, a lost contribution). The AI critique
# finds some; the checklist against the source files finds the rest.
#
# Needs: the FLM stack up (`make flm-up`). Chat model: `gemma4-it:e2b`.

# %%
import json
import os
import re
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


draft = (DATA / "draft_with_errors.md").read_text()
print(len(draft), "chars")

# %% [markdown]
# ## DEMO D1 — the AI critique, before any rewrite

# %%
messages = [
    {"role": "system", "content": "You review institutional drafts. Critique structure, clarity, register. Do not rewrite yet."},
    {"role": "user", "content": f"Draft:\n{draft}\n\nCritique it: structure, clarity, redundancy, register. "
        "List each issue separately."},
]
critique = chat(messages)
print(critique[:1500])

# %% [markdown]
# ## DEMO D2 — the checklist: numbers against the source table

# %%
import pandas as pd

df = pd.read_csv(DATA / "execution_2026.csv")
ground = {
    "total_budget": int(df["Budget EUR"].sum()),
    "total_executed": int(df["Executed EUR"].sum()),
}
claims = re.findall(r"(\d[\d.,]*)\s*EUR", draft)
print("ground truth :", ground)
print("numbers in the draft:", claims[:10])

# %%
messages.append({"role": "assistant", "content": critique})
messages.append({"role": "user", "content": f"Source table:\n{df.to_string(index=False)}\n\n"
    "Check every number and date in the draft against this table and list the mismatches. "
    "Also check completeness: which of the table's activities never appear in the draft?"})
checklist = chat(messages)
print(checklist[:1500])

# %% [markdown]
# ## What only the checklist pass could find (planted errors)

# %%
print("planted wrong figure present  :", "6 750" in draft)  # source says 7 650
print("draft has an invented total   :", any(int(c.replace('.', '').replace(',', '')) not in
      {ground['total_budget'], ground['total_executed']} | set(df['Budget EUR']) | set(df['Executed EUR'])
      for c in claims))

# %%
results = {"critique_chars": len(critique), "checklist_chars": len(checklist), **ground}
Path("../../assets/results").mkdir(parents=True, exist_ok=True)
if not os.environ.get("APAPR_REPLOT"):
    Path("../../assets/results/review_demo.json").write_text(json.dumps(results, indent=2))
print(results)
