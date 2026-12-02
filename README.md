# IA Aplicada à Elaboração de Planos e Relatórios de Atividade

Internal training course (Universidade de Aveiro) for managers, senior staff and
administrative personnel involved in the planning and reporting cycle:
using generative AI to draft, structure, consolidate and verify institutional plans and reports.

Trainer: [**Mário Antunes**](https://www.ua.pt/en/p/80336171) ([`mario.antunes@ua.pt`](mailto:mario.antunes@ua.pt)),
DETI / Universidade de Aveiro.

---

## 1. Overview

A hands-on course on **goose** (GUI version) applied to institutional writing:
from how language models work to a full plan/report workflow — structuring, data-grounded
narratives, multi-source synthesis, review and fact-checking, and Markdown + Pandoc production.
Practice is light and fast: **no code, no logic** — the goose desktop app, everyday files,
FORGE-style hints and skills, and crepe MCP as the extension example. Each session ends with a
deliverable the trainee keeps.

## 2. Syllabus (5 sessions = 18 h)

Dates (per group calendar): 23/11, 25/11, 02/12, 09/12 (09h30–13h00) and 16/12 (09h00–13h00), 2026.

| # | Session | Topics | Deliverable |
|:-:|:--|:--|:--|
| 01 | Foundations of AI for technical writing | How an LLM works: tokens, transformer, auto-regressive generation, latent space; hallucination (it grows with multi-document work); confidentiality and GDPR/EU AI Act — Art. 50 transparency duties apply from 2 Aug 2026 | Page 1 of the prompt library |
| 02 | Agent setup with goose: prompts, hints, skills, connections | Chat vs agent; prompts and chain of thought; Markdown as working format; **goose GUI**: install, permission mode, hints, skills, extensions (Outlook, browser and Office shown); masking before sharing; three use cases (`slides/02_agents_prompts.md`) | Working goose setup with hints and a first skill |
| 03 | Hints, skills, connections and recipes in goose: do it yourself | Hints (persona examples), skills (write and improve with `write-a-skill`), Browser MCP (read, extract, fill a form), recipes (a scheduled weather and news briefing); file locations on Linux, Windows and macOS; two examples per tool, then the trainee repeats (`slides/03_hints_skills_mcp_recipes.md`, `handouts/guide_class03_en.md`) | A persona hint (switched off), one improved skill, one browser result, one scheduled recipe |
| 04 | Multi-source summarization and synthesis | Consolidating contributions; consistency conflicts; hallucination risk in multi-document work; grounded answers (RAG/CAG) | Contradiction list and a checked synthesis of 3 synthetic contributions (`slides/04_synthesis.md`, `handouts/guide_class04_en.md`) |
| 05 | RAG and efficient document preparation (16 Dec, 4 h) | Retrieval over many documents (RAG); preparing documents for the agent: Markdown, templates, folders, conversion; AI-assisted revision and the verification checklist | A prepared document set and a verified report draft |

There is no final project.

## 3. Repository layout

```
apapr
├── Makefile / Makefile.inc   pandoc-beamer build (faa layout)
├── slides/                   one deck per session, make slides/NN_name.pdf
├── handouts/demos/           GUI-only trainer demo runbooks (goose desktop app)
├── src/demos/tools/          helper scripts: winpc.sh (RDP / SSH to a Windows PC)
├── notebooks/                per-session demo notebooks (percent sources + built .ipynb)
├── synthetic_data/           synthetic UA-like documents and tables
├── rubrics/                  rubrics and checklists
└── assets/                   figures, logos, saved results
```

## 4. Building the slides

```bash
make 01_foundations.pdf -C slides   # one deck
make                                # everything (see build.log)
```

## 5. Demo notebooks (FLM stack)

The slide plots and numbers come from the notebooks in `notebooks/01-foundations/`,
`notebooks/02-structuring/`, `notebooks/03-data-analysis/`, `notebooks/04-synthesis/`
and `notebooks/05-review/` (one folder per session)
(embeddings, memory experiments on the local models). They need the FLM stack up:

```bash
make flm-up && make venv            # local models + Python environment
make run-notebooks                  # live demo mode (about 2 minutes)
make run-notebooks-full             # full sweep: refreshes the slide plots
# Demos recompute everything on every run; only trained Keras models are stored (assets/models/):
# a missing model file is trained once and saved, an existing one is loaded.
```

Notebook outputs go to `/tmp/apapr-nb`; slide plots are written to
`assets/figures/plots/01/` and the numbers to `assets/results/`.

## 6. License

Code and materials: MIT License — see [LICENSE](LICENSE).
Slides and handouts © Mário Antunes.
