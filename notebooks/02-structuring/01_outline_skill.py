# %% [markdown]
# # DEMO D1 — Outline-guided drafting with the local model (trainer notebook)
#
# Session 02 workflow, scripted: agree the skeleton first, then fill section by section.
# The deck's live demo runs the same steps in the goose GUI; this notebook shows the calls.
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


def chat(messages, max_tokens=600):
    r = requests.post(
        f"{BASE}/chat/completions",
        json={"model": MODEL, "messages": messages, "max_tokens": max_tokens, "temperature": 0.3},
        timeout=120,
    )
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]


def load(name):
    return (DATA / name).read_text()


# %% [markdown]
# ## Step 1 — the material and the skeleton

# %%
activities = load("activity_list.md")[:4000]
strategy = load("department_strategy.md")[:3000]

messages = [
    {"role": "system", "content": "You draft institutional plans in an impersonal register. English only."},
    {"role": "user", "content": f"Activity list:\n{activities}\n\nStrategy extract:\n{strategy}\n\n"
        "Propose ONLY the outline (sections with one-line descriptions) of a 2027 activity plan. Do not write the sections."},
]
outline = chat(messages)
print(outline[:1200])

# %% [markdown]
# ## Step 2 — fill one section only, then verify

# %%
messages.append({"role": "assistant", "content": outline})
messages.append({"role": "user", "content": "Write section 2 only, under 150 words, grounded in the activity list. "
    "After the text, list every number you used and where it comes from."})
section2 = chat(messages)
print(section2)

# %% [markdown]
# ## Step 3 — the model critiques its own objectives

# %%
messages.append({"role": "assistant", "content": section2})
messages.append({"role": "user", "content": "Now critique your own section against the strategy extract: "
    "which objective is not measurable, not dated, or not attributed? Be specific."})
critique = chat(messages)
print(critique[:1000])

# %% [markdown]
# # DEMO D2 — From recipe to skill (the recipe, written down)
#
# The GUI demo saves the working recipe as a goose skill. Here the recipe itself is printed,
# so the trainer can show what a skill file contains before anyone writes one.

# %%
recipe = """---
name: activity-plan
description: Draft a department activity plan skeleton from an activity list, aligned to the strategy.

Steps:
1. Read ../synthetic_data/activity_list.md and ../synthetic_data/department_strategy.md.
2. Propose the outline only; wait for approval.
3. Fill one section per turn, grounded in the list; quote every number used.
4. Critique the section against the strategy before accepting it.
Rules: synthetic data only; impersonal institutional register; flag anything unsure.
"""
print(recipe)
Path("../../handouts/demos/s02_outline_skill.md").write_text(
    "# Demo S02 — Outline-guided drafting as a goose skill (recipe of DEMO D2)\n\n"
    "1. Hint first: institutional register, synthetic data, English drafts.\n"
    "2. DEMO D1 steps: skeleton, one section per turn, critique.\n"
    "3. Save the recipe as a skill (name: activity-plan); rerun on a second department.\n")

# %%
results = {"outline_chars": len(outline), "section2_chars": len(section2), "critique_chars": len(critique)}
Path("../../assets/results").mkdir(parents=True, exist_ok=True)
if not os.environ.get("APAPR_REPLOT"):
    Path("../../assets/results/structuring_demo.json").write_text(json.dumps(results, indent=2))
print(results)
