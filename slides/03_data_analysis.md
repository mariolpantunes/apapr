---
title: "Inteligência Artificial (IA) Aplicada a Planos e Relatórios"
subtitle: "Session 03 — Data to Narrative: Tables, Analysis, Drafts"
---

# Welcome back

## Where we stand

* Last session: agents, outline-first drafting, hints and skills
* Your recipe is saved as a **skill** — today we feed it data
* The gap to close: a table says nothing; the report must **interpret** it
* Hands-on: goose on the lab machines, synthetic execution data

## What you take home today

<!-- defines: markdown --><!-- defines: pandoc --><!-- defines: ask, do not eyeball -->* A question-driven way to read a table: ask, never just look
* Numbers you can trust: every figure traced back to the **file**
* A data-grounded report **section** with the prompts that made it
* One source, many outputs: Markdown through **Pandoc** to Word (DOCX) and PDF

# From table to narrative

## The reporting data problem

* Raw tables do not explain themselves; the report must interpret them
* The agent can read the data — **you** own the interpretation and the responsibility
* An unverified number in a report is a **hallucination with a source**: yours

## Asking questions of data

* Start factual: totals, trends, extremes — then "what changed and when?"
* Ask for the numbers to be **quoted back** from the table, and verify them
* Ask for 3 alternative readings before choosing the one the report defends
* The model sees rows; it does not see the **meeting** that produced them

## The pipeline in one picture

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

## What the agent can and cannot compute

* The agent can run code: sums, rates, comparisons over the whole file
* It can also **mis-add**: ask for the method, not only the result
* Rule: every number that reaches the report is **recomputed or checked**
* A chart drawn by the agent is a draft too: read the axis, the scale, the caption

# The production pipeline

## Markdown and Pandoc

* **Markdown**, the plain-text format agents write best: structure without lock-in — the format agents write best
* **Pandoc**: converts the same source to DOCX, PDF, slides — one source, many outputs
* The agent runs the conversion: draft in Markdown, deliver in the institutional template
* The conversion is **reproducible**; the copy-paste into Word is not

## goose + crepe MCP

* crepe: an MCP extension that produces reports, decks and documents from Markdown
* Workflow: data questions, findings, Markdown draft, conversion — inside one agent session
* You approve every step: the agent writes, the agent converts, **you sign**

## Prompting for data work

* Give the file and the question, not "tell me about this table"
* Ask for the **calculation shown**: "compute X from column Y, show the totals"
* Ask for **uncertainty**: "which findings depend on two rows only?"
* End with the check: "list every number you used and its row in the file"

# Live demo

## DEMO D1: questions of a synthetic table

* `execution_2026.csv`: a department's year, activities against budget
* Totals, trend, the two biggest deviations — each number quoted back
* The two biggest deviations are the report's **lead**: interpretation follows

## DEMO D2: from findings to a report section

* The checked findings become a Markdown section — grounded, no new numbers
* Converted with crepe/Pandoc to DOCX in the institutional style

# Practice

## Data to narrative

* Give goose `execution_2026.csv` (synthetic execution of a department's activities)
* Ask: totals, trend, the two biggest deviations; verify the numbers against the file
* Turn the findings into a report section; convert it with crepe/Pandoc

## Deliverable

* One data-grounded section with the prompts used
* The verification list: every number, its source row
* Note which prompt produced which paragraph — your library grows

# Close

## What you take home

<!-- defines: ask, do not eyeball -->* **Ask, do not eyeball**: questions first, then verification
* Every number **traced** to the file before it reaches the report
* One source, many outputs: Markdown plus Pandoc, reproducible
* The agent computes; **you interpret** and sign

## What to remember

* A table becomes narrative through **questions**, not description
* Show the calculation, quote the number back, check the row
* Draft in Markdown, deliver in the template — never copy-paste prose
* Next session (9 Dec): **synthesis** — many sources, one report, contradictions
