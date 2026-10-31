---
title: "IA Aplicada a Planos e Relatórios"
subtitle: "Session 04 — Multi-Source Summarization and Synthesis"
---

# Consolidating contributions

## The consolidation problem

* A report gathers inputs from many units: different formats, overlaps, contradictions
* Manual consolidation is slow; naive AI consolidation invents coherence that is not there
* Research: hallucination **grows** in multi-document summarization (repetition, diversity, conflicts)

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

# Conflicts and consistency

## What to do when sources disagree

* Ask the agent to list **contradictions** before writing the synthesis
* Decide the resolution rule: latest date, owner of the data, or escalate to the source unit
* Never let the model average a disagreement into a false consensus

## Traceability

* Keep a mapping: every synthesis paragraph, the source file(s) behind it
* The agent can produce this mapping — ask for it as output, not as a favour
* Traceability is what makes an institutional synthesis auditable

# Practice

## Synthesize the inputs

* Three synthetic contributions (`contributo_1..3.md`) on the same plan, with one contradiction
* In goose: ask first for the contradiction list, then the synthesis with citations
* Deliverable: synthesis + contradiction list + the prompts used
