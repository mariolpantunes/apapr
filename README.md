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

## 2. Syllabus (6 sessions × 3 h = 18 h)

Dates (per group calendar): 23/11, 25/11, 02/12, 09/12, 16/12/2026 + one session to schedule.

| # | Session | Topics | Deliverable |
|:-:|:--|:--|:--|
| 01 | Foundations of AI for technical writing | How an LLM works: tokens, transformer, auto-regressive generation, latent space; hallucination (it grows with multi-document work); confidentiality and GDPR/EU AI Act — Art. 50 transparency duties apply from 2 Aug 2026 | Page 1 of the prompt library |
| 02 | Structuring documents and activity plans | Outline-guided drafting (research: explicit outlines improve LLM output); brainstorming structures; objectives and strategic alignment; **goose GUI**: hints and skills (FORGE) | Plan skeleton with AI-assisted objectives |
| 03 | Data analysis for reports | From raw tables to narrative: asking questions of data, extraction, synthesis; Markdown and Pandoc as the production pipeline (goose + crepe MCP) | Data-to-narrative section with the prompts used |
| 04 | Multi-source summarization and synthesis | Consolidating contributions; consistency conflicts; hallucination risk in multi-document work; grounded answers (RAG/CAG) | Synthesis of 3+ synthetic contributions |
| 05 | Review, style and fact-checking | Tone and register for institutional documents; AI-assisted revision; verification checklist: consistency, facts, sources; planted-error exercise | Reviewed and verified report draft |
| 06 | Final practical project | End-to-end draft of a plan or report with AI support; presentation and peer discussion | Final draft (assessed, 0–20) |

Evaluation: quality of the final plan/report draft (rubric in `grelhas/grelha_projeto.md`).

## 3. Repository layout

```
apapr
├── Makefile / Makefile.inc   pandoc-beamer build (faa layout)
├── slides/                   one deck per session, make slides/NN_name.pdf
├── demos/                    GUI-only trainer demos (goose desktop app)
├── dados_sinteticos/         synthetic UA-like documents and tables
├── grelhas/                  rubrics and checklists
└── assets/                   figures, logos
```

## 4. Building the slides

```bash
make 01_foundations.pdf -C slides   # one deck
make                                # everything (see build.log)
```

## 5. License

Code and materials: MIT License — see [LICENSE](LICENSE).
Slides and handouts © Mário Antunes.
