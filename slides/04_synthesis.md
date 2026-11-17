---
title: "Inteligência Artificial (IA) Aplicada a Planos e Relatórios"
subtitle: "Session 04 — Multi-Source Summarization and Synthesis"
---

# Welcome back

## Where we stand

* Last session: one table to one section, every number verified
* Today: **many** sources to one report — the hardest case for a model
* The inputs disagree on purpose: a department's real contributions do too

## What you take home today

* Why hallucination **grows** with the number of documents
* CAG and RAG: two ways to keep the answer **grounded**
* A contradiction list before any synthesis — and a **traceability** map after
* One auditable synthesis of three synthetic contributions

# Consolidating contributions

## The consolidation problem

* A report gathers inputs from many units: different formats, overlaps, conflicts
* Merging by hand is slow; naive AI merging invents agreement that is not there
* Research: made-up content **grows** when one text must sum up many (Belém 2025)

## Why more documents make it worse

* Each extra source adds **conflicts** the model must resolve silently
* The model blends similar details across documents: a **false consensus**
* Repetition of a claim makes the model more confident, not more **correct**
* Lesson from session 01: more documents do not mean better — **ground** then check

## Grounded synthesis

```{=latex}
\begin{center}
\begin{tikzpicture}
  \node[fillbox=cblue, text width=2.4cm] (docs) {Contributions\\ (3+ files)};
  \node[fillbox=cgreen, text width=2.8cm, right=6mm of docs] (r) {Retrieve\\ per claim};
  \node[fillbox=corange, text width=2.8cm, right=6mm of r] (g) {Synthesize\\ with citations};
  \draw[flow] (docs) -- (r); \draw[flow] (r) -- (g);
\end{tikzpicture}
\end{center}
```

* **CAG**: few short contributions go whole into the context window
* **RAG**: many documents — the agent retrieves per claim, answers citing the source
* Rule: every claim in the synthesis must trace back to a contribution

## CAG or RAG?

* Few documents, small total: **CAG** — everything in the window, nothing retrieved
* Many documents, or a repeating yearly cycle: **RAG** — retrieve per claim
* Both need the same discipline: **citations** per claim, checked against the source
* Our exercise today: three files, so CAG — the discipline is the same

# Conflicts and consistency

## What to do when sources disagree

* Ask the agent to list **contradictions** before writing the synthesis
* Decide the resolution rule: latest date, owner of the data, or escalate to the source unit
* Never let the model average a disagreement into a false consensus

## Traceability

* Keep a mapping: every synthesis paragraph, the source file(s) behind it
* The agent can produce this mapping — ask for it as output, not as a favour
* Traceability is what makes an institutional synthesis **auditable**

## The contradiction prompt

* "List every statement where the files disagree; quote both sides"
* Then: "classify each: different dates, different owners, or a real conflict"
* Only after agreement on the list: "write the synthesis, cite per paragraph"
* The list is also your **review sheet**: check the synthesis against it

# Live demo

## DEMO D1: contradictions first

* Three synthetic contributions on the same 2027 plan
* The agent lists the disagreements, quotes both sides, classifies them
* The known planted conflict: 4 of 4 sessions claimed by one file, 3 by another

## DEMO D2: the auditable synthesis

* Synthesis written only after the disagreement list is agreed
* Every paragraph carries its source files — we check one, live

# Practice

## Synthesize the inputs

* Three synthetic contributions (`contribution_1..3.md`) on the same plan, one conflict
* In goose: the disagreement list first, then the synthesis with citations

## Deliverable

* Synthesis + contradiction list + the prompts used
* The traceability map: paragraph, source files
* Mark the one claim you would escalate — and to whom

# Close

## What you take home

* More sources, more conflicts: list them **before** the synthesis
* CAG when it fits the window, RAG when it does not — citations either way
* Traceability makes a synthesis **auditable**, not just readable
* Escalate real conflicts; never average a disagreement

## What to remember

* **Contradictions first**, synthesis second — always in that order
* Every paragraph names its sources; check at least one at random
* A false consensus is worse than a flagged disagreement
* Next session (16 Dec): the **review loop** — critique, checklist, planted errors
