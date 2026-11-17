---
title: "Inteligência Artificial (IA) Aplicada a Planos e Relatórios"
subtitle: "Session 06 — Final Practical Project"
---

# The full workflow

## Everything together

<!-- defines: structure --><!-- defines: data --><!-- defines: synthesis --><!-- defines: review --><!-- defines: synthetic -->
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

* The pipeline on a real task of your unit, synthetic or anonymised data
* Run it as a **skill** in goose: written down, reusable after the course

## The pipeline, gate by gate

* **Structure**: skeleton agreed before any prose (session 02)
* **Data**: every number traced to the file (session 03)
* **Synthesis**: contradiction list first, sources per paragraph (session 04)
* **Review**: critique, checklist, second pass without the agent (session 05)
* A gate you cannot pass is a gate you **escalate**, not skip

## Choosing the task

* One real document your unit must produce in the next months
* Real content only if already public or anonymised — synthetic otherwise
* Scope for one working day: a section of a plan, not the plan of a decade
* Write down the task, the inputs and the **confidentiality class** before starting

# Project rules

## What you must respect

* Real internal content only if it is already public or anonymised
* Every AI-assisted claim verified; sources listed
* Transparency: state AI assistance per the University's rules (EU AI Act from Aug 2026)

## Confidentiality check before you start

* Classify the inputs: public, internal, personal — **personal data stays out**
* Anonymise: names and identification numbers out, roles and synthetic values in
* The tool and its retention setting written into the project file
* If in doubt: synthetic data, and say so in the presentation

## The deliverables

* The document, produced through the pipeline, in the institutional format
* The **skill file**: the workflow as goose will reuse it
* The verification log: every check run, what it found, what it missed
* A short report of the prompts that mattered — your prompt library, final form

# Presentation

## Presenting the draft

* 8 minutes per trainee: the task, the workflow, the verification, the result
* Discussion: what transferred to the real job, what did not
* Assessed with the rubric: task, workflow, quality, verification, confidentiality (0–20)

## What the rubric rewards

* The workflow visible: gates in order, nothing skipped silently
* Verification that actually **found** something — an empty log is suspect
* Confidentiality decisions stated, not implied
* The skill reusable by a colleague without you in the room

# Wrap-up

## What you leave with

* A prompt library that grew from one line to a set of skills
* Plan and report workflows for goose, written down and reusable
* A reproducible pipeline: Markdown plus Pandoc, one source, many outputs
* The habit set: grounded answers, verification always, minimal connections, transparency

## The course in five rules

* **Ground** the answer: give the document, ask only from it
* **Verify** every number, name, date and quotation against the source
* **Synthetic** data in the tools; personal data nowhere
* **Disclose** AI assistance, per the University's rules
* You sign the document: the tool is a draft-maker, **you are the author**

## Thank you

* Course: IA Aplicada a Planos e Relatórios — UNAVE, Universidade de Aveiro
* Trainer: Mário Antunes, DETI / UA
* Materials and notebooks: the course repository (goose skills, demos, rubrics)
* Questions after today: by e-mail — the skills keep working after the course
