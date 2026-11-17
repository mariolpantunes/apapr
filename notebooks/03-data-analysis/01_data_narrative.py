# %% [markdown]
# # DEMO D1/D2 — Questions of a table, then a report section (trainer notebook)
#
# Session 03 workflow, scripted: the agent reads `execution_2026.csv`, we ask questions,
# quote every number back from the file, and turn the checked findings into a section.
# The deck's live demo runs the same steps in the goose GUI.
#
# Needs: the FLM stack up (`make flm-up`). Chat model: `gemma4-it:e2b`.

# %%
import json
import os
from pathlib import Path

import pandas as pd
import requests

BASE = "http://localhost:52625/v1"
MODEL = "gemma4-it:e2b"
CSV = Path("../../synthetic_data/execution_2026.csv")


def chat(messages, max_tokens=600):
    r = requests.post(
        f"{BASE}/chat/completions",
        json={"model": MODEL, "messages": messages, "max_tokens": max_tokens, "temperature": 0.3},
        timeout=120,
    )
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]


df = pd.read_csv(CSV)
df["deviation"] = df["Executed EUR"] - df["Budget EUR"]
print(df[["Activity", "Budget EUR", "Executed EUR", "deviation"]].to_string(index=False))

# %% [markdown]
# ## DEMO D1 — ground truth computed in pandas (the check the agent must match)

# %%
ground = {
    "total_budget": int(df["Budget EUR"].sum()),
    "total_executed": int(df["Executed EUR"].sum()),
    "execution_rate": round(df["Executed EUR"].sum() / df["Budget EUR"].sum(), 3),
    "top_deviations": df.reindex(df["deviation"].abs().sort_values(ascending=False).index)
    ["Activity"].head(2).tolist(),
    "n_done": int((df["Status"] == "done").sum()),
    "n_rows": len(df),
}
print(json.dumps(ground, indent=2))

# %% [markdown]
# ## The agent answers the same questions — then we verify against `ground`

# %%
table = CSV.read_text()
messages = [
    {"role": "system", "content": "You analyse tables for institutional reports. Show every calculation."},
    {"role": "user", "content": f"Table (CSV):\n{table}\n\nQuestions: total budget, total executed, "
        "execution rate, the two activities with the largest absolute deviation, how many are done. "
        "Quote each answer's row back."},
]
agent_answer = chat(messages)
print(agent_answer[:1500])

# %% [markdown]
# ## DEMO D2 — findings to a report section (grounded, no new numbers)

# %%
messages.append({"role": "assistant", "content": agent_answer})
messages.append({"role": "user", "content": "Write a report section 'Execution of the 2026 plan', under 200 words, "
    "impersonal institutional register, using ONLY the numbers above. "
    "After the text, list every number used and the activity row it comes from."})
section = chat(messages)
print(section[:1200])

# %% [markdown]
# ## Verification: does every number in the section match the file?

# %%
import re

numbers_in_section = re.findall(r"(?:EUR\s*)?(\d[\d\s.,]*)", section)
found = [n.replace(".", "").replace(",", "").strip() for n in numbers_in_section]
print("numbers claimed:", [n for n in found if n][:12])
print("ground truth   :", ground["total_budget"], ground["total_executed"], f"{ground['execution_rate']:.1%}")

# The point of the exercise, visible live: the model's own totals are wrong
# (compare 'numbers claimed' with the pandas ground truth). This is exactly
# the failure the deck teaches: an unverified number in a report is a
# hallucination with a source — and the source here is the model itself.

# %%
results = dict(ground)
results["section_chars"] = len(section)
Path("../../assets/results").mkdir(parents=True, exist_ok=True)
if not os.environ.get("APAPR_REPLOT"):
    Path("../../assets/results/data_narrative.json").write_text(json.dumps(results, indent=2))
print(results)
