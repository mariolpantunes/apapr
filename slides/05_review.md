---
title: "Inteligência Artificial (IA) Aplicada a Planos e Relatórios"
subtitle: "Session 05 — Review, Style and Fact-Checking"
---

# Welcome back

## Where we stand

* Sessions 02–04: skeleton, data, synthesis — all AI-assisted, all checked
* Today the loop closes: **review** is where you earn the signature
* The exercise: a draft with errors planted on purpose — find them all

## What you take home today

* A **revision loop**: critique before rewrites, fixes one by one
* A tone-and-register pass you can defend to your hierarchy
<!-- defines: consistency --><!-- defines: facts --><!-- defines: sources --><!-- defines: completeness -->* A **verification checklist**: consistency, facts, sources, completeness
* The planted errors of `draft_with_errors.md`, found and explained

# Reviewing with AI

## Tone and register

* Institutional documents have a register: impersonal, precise, no marketing
* Ask the agent to rewrite to the register — and to **flag** where it was unsure
* Compare two versions side by side; keep the human judgement on nuance

## The revision loop

```{=latex}
\begin{center}
\begin{tikzpicture}
  \node[fillbox=cblue, text width=2.6cm] (d) {Draft};
  \node[fillbox=cgreen, text width=2.6cm, right=5mm of d] (c) {AI critique\\ (structure, clarity)};
  \node[fillbox=corange, text width=2.6cm, right=5mm of c] (f) {Fix\\ (human decides)};
  \node[fillbox=cred, text width=2.6cm, right=5mm of f] (v) {Verify\\ (checklist)};
  \draw[flow] (d) -- (c); \draw[flow] (c) -- (f); \draw[flow] (f) -- (v);
  \draw[flow] (v.south) ++(-1.0,0) -- ++(0,-0.5) -| node[note, pos=0.25, below] {iterate until clean} (d.south);
\end{tikzpicture}
\end{center}
```

## Why critique before rewrite

* "Improve this text" loses your voice and your checks in one step
* Critique first gives a **list** you accept or reject, item by item
* The critique is also cheaper to verify than the rewrite
* A wholesale rewrite can silently drop a **limitation** you needed

## What the AI critique is good at

* Structure: sections in the wrong order, a conclusion that adds new facts
* Clarity: sentences nobody can parse, terms used before definition
* Redundancy: the same point in three sections
* Register: marketing words inside an institutional document

## What it misses

* A wrong number that **reads** well — it has no access to your source files
* A missing contribution nobody mentioned in the prompt
* Tone shifts inside a paragraph
* The checklist catches these; the model alone does not

# Fact-checking

## The verification checklist

* **Consistency**: no contradiction with the source data or the rest of the document
* **Facts**: numbers, dates, names, values — against the original files
* **Sources**: quotations exist and say what the text claims
* **Completeness**: nothing important from the inputs silently dropped

## The planted-error exercise

* A synthetic draft with planted errors: a wrong figure, an invented conclusion, a lost contribution
* Find them with the checklist — with the agent's help, then without it
* The signature on the report is **your** responsibility, not the tool's

## Run the checklist twice

* First **with** the agent: it finds style, structure, most numbers
* Then **without**: you and the source files, line by line
* The second pass finds what the first could not: what is **absent**
* Log every error found, and which pass found it — your checklist improves

# Live demo

## DEMO D1: the AI critique of a flawed draft

* `draft_with_errors.md` on the table; critique before any rewrite
* The agent lists structure, clarity and register issues — accept or reject each
* Watch what it does **not** flag: the wrong number reads perfectly well

## DEMO D2: the checklist against the sources

* Numbers, dates and quotations checked against the source table
* The invented conclusion falls; the lost contribution reappears

# Practice

## Review and verify

* Take the session-04 synthesis; run the AI critique; fix; run the checklist
* Find the planted errors in `draft_with_errors.md` (synthetic)

## Deliverable

* Reviewed draft + the list of errors found, with the prompts used
* For each error: which pass found it — agent, checklist, or you
* One improvement to your checklist, from an error it missed

# Close

## What you take home

* **Critique before rewrite**: a list you accept item by item
* The checklist is the safety net the model does not have
* Run it **with** the agent and **without** — absence needs a human
* The signature is yours: the tool reviews, you decide

## What to remember

* "Improve this text" is not a review — critique first, fix item by item
* Numbers against files, quotations against sources, always
* What the model misses: wrong numbers that read well, silent omissions
* Next session (16 Dec): the **final project** — the whole pipeline, your task
