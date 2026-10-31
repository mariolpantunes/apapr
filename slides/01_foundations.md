---
title: "IA Aplicada a Planos e Relatórios"
subtitle: "Session 01 — Foundations of AI for Technical Writing"
---

# Welcome

## About this course

* Trainer: Mário Antunes — DETI, Universidade de Aveiro
* 6 sessions × 3 h (18 h), hands-on, no coding required
* Focus tool: **goose** (GUI version) — an AI agent for everyday document work
* Goal: a full plan/report workflow — structure, data, synthesis, review, production

## Rules of the course

* **Synthetic data only** in the exercises — never real internal documents in public tools
* AI output is a **draft**: every institutional document needs human verification
* The final deliverable is a real draft, so save every prompt that works

# How an LLM works

## Tokens, attention, auto-regression

```{=latex}
\begin{center}
\begin{tikzpicture}
  \node[fillbox=cblue, text width=2.2cm] (in) {Text in\\ tokens};
  \node[fillbox=corange, text width=2.2cm, right=4mm of in] (emb) {Embeddings\\ meaning as\\ numbers};
  \node[fillbox=cgreen, text width=2.2cm, right=4mm of emb] (att) {Attention\\ every token\\ sees the others};
  \node[fillbox=cred, text width=2.2cm, right=4mm of att] (out) {Probabilities\\ next token};
  \draw[flow] (in) -- (emb); \draw[flow] (emb) -- (att); \draw[flow] (att) -- (out);
  \draw[flow] (out.south) -- ++(0,-0.6) -| node[note, pos=0.25, below] {auto-regressive: output feeds back as input} (in.south);
\end{tikzpicture}
\end{center}
```

* The model predicts the next token, again and again — fluent, not fact-checked
* Everything it "knows" is compressed in its weights, with a **cut-off date**

## Latent space, in one picture

```{=latex}
\begin{center}
\begin{tikzpicture}[scale=0.9]
  \draw[->] (-0.3,0) -- (5.3,0) node[right] {dim 1};
  \draw[->] (0,-0.3) -- (0,3.6) node[above] {dim 2};
  \fill[cblue] (0.9,1.0) circle (2.4pt) node[note, below left] {objective};
  \fill[cblue] (1.4,1.4) circle (2.4pt) node[note, above right] {goal};
  \fill[corange] (3.6,2.7) circle (2.4pt) node[note, above] {budget};
  \fill[corange] (4.0,2.2) circle (2.4pt) node[note, below right] {cost};
  \fill[cgreen] (2.6,0.5) circle (2.4pt) node[note, below right] {report};
  \node[note] at (4.9,0.7) {meaning = position};
\end{tikzpicture}
\end{center}
```

# Hallucination

## Why models invent — and where it bites

* Plausible is not true: no fact database inside the model
* **Multi-document work raises the risk**: repetition and conflicting sources confuse the model
  (documented in research on multi-document summarization)
* Dangerous zones: numbers, dates, names, legal references, quotations

## Detection: the institutional checklist

* Ask for **quotations** from the source; open and compare
* Ground the answer: give the document, ask *only from it*
* Cross-check numbers against the original table — never trust a re-typed figure

# Confidentiality and the law

## What never goes into a public tool

* Unpublished internal documents, personal data (names, IDs, evaluations)
* Draft strategic decisions before they are approved
* Use **institutional** accounts and tools approved by the University

## GDPR and the EU AI Act

* **GDPR**: personal data — purpose, minimization, legal basis
* **EU AI Act, Art. 50**: transparency duties apply from **2 August 2026** — during this course:
  mark AI-generated content; users must know when they interact with AI
* For UA documents: state AI assistance per the University's rules

# Practice

## First task with the assistant

* Give goose a synthetic activity list and ask for a structured plan outline
* Break the outline on purpose: ask for objectives — then verify them against the source
* Write down one prompt that worked: **page 1 of your prompt library**
