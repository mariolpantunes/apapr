---
title: "IA Aplicada a Planos e Relatórios"
subtitle: "Session 03 — Data Analysis for Reports"
---

# From table to narrative

## The reporting data problem

* Raw tables do not explain themselves; the report must interpret them
* The agent can read the data — **you** own the interpretation and the responsibility

```{=latex}
\begin{center}
\begin{tikzpicture}
  \node[fillbox=cblue, text width=2.6cm] (t) {Table\\ (CSV, Excel)};
  \node[fillbox=cgreen, text width=2.6cm, right=5mm of t] (q) {Questions\\ (ask, not\\ eyeball)};
  \node[fillbox=corange, text width=2.6cm, right=5mm of q] (n) {Findings\\ (checked)};
  \node[fillbox=cred, text width=2.6cm, right=5mm of n] (r) {Narrative\\ (report)};
  \draw[flow] (t) -- (q); \draw[flow] (q) -- (n); \draw[flow] (n) -- (r);
\end{tikzpicture}
\end{center}
```

## Asking questions of data

* Start factual: totals, trends, extremes — then ask "what changed and when?"
* Ask for **quotations of the numbers** back from the table, and verify them
* Ask for 3 alternative readings before choosing the one the report defends

# The production pipeline

## Markdown and Pandoc

* **Markdown**: structure without lock-in — the format agents write best
* **Pandoc**: converts the same source to DOCX, PDF, slides — one source, many outputs
* The agent runs the conversion: draft in Markdown, deliver in the institutional template

## goose + crepe MCP

* crepe: an MCP extension that produces reports, decks and documents from Markdown
* Workflow: data questions, findings, Markdown draft, conversion — inside one agent session
* You approve every step; the conversion is reproducible, the copy-paste is not

# Practice

## Data to narrative

* Give goose `execucao_2026.csv` (synthetic execution of a department's activities)
* Ask: totals, trend, the two biggest deviations; verify the numbers against the file
* Turn the findings into a report section; convert it with crepe/Pandoc
* Deliverable: one data-grounded section with the prompts used
