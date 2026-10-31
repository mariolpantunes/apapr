---
title: "IA Aplicada a Planos e Relatórios"
subtitle: "Session 06 — Final Practical Project"
---

# The full workflow

## Everything together

```{=latex}
\begin{center}
\begin{tikzpicture}
  \node[fillbox=cblue, text width=2.4cm] (s) {Structure\\ (S02)};
  \node[fillbox=cgreen, text width=2.4cm, right=4mm of s] (d) {Data\\ (S03)};
  \node[fillbox=corange, text width=2.4cm, right=4mm of d] (y) {Synthesis\\ (S04)};
  \node[fillbox=cred, text width=2.4cm, right=4mm of y] (r) {Review\\ (S05)};
  \node[fillbox=cpurple, text width=2.4cm, right=4mm of r] (p) {Produce\\ (Markdown\\ + Pandoc)};
  \draw[flow] (s) -- (d); \draw[flow] (d) -- (y); \draw[flow] (y) -- (r); \draw[flow] (r) -- (p);
\end{tikzpicture}
\end{center}
```

* The project is this pipeline, applied to a real task of your unit with synthetic or anonymized data
* Run it as a **skill** in goose: the workflow written down, reusable after the course

## Project rules

* Real internal content only if it is already public or anonymized
* Every AI-assisted claim verified; sources listed
* Transparency: state AI assistance per the University's rules (EU AI Act from Aug 2026)

# Presentation

## Presenting the draft

* 8 minutes per trainee: the task, the workflow, the verification, the result
* Discussion: what transferred to the real job, what did not
* Assessed with the rubric: task, workflow, quality, verification, confidentiality (0–20)

## Wrap-up

* You leave with: a prompt library, plan/report skills for goose, a reproducible pipeline
* Keep the habits: grounded answers, verification always, minimal connections, transparency
