---
title: "IA Aplicada a Planos e Relatórios"
subtitle: "Session 05 — Review, Style and Fact-Checking"
---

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

* Ask for critique **before** rewrites: structure, clarity, redundancy, register
* Accept fixes one by one; a wholesale rewrite loses your voice and your checks

# Fact-checking

## The verification checklist

* **Consistency**: no contradiction with the source data or the rest of the document
* **Facts**: numbers, dates, names, values — against the original files
* **Sources**: quotations exist and say what the text claims
* **Completeness**: nothing important from the inputs silently dropped

## The planted-error exercise

* A synthetic draft contains planted errors: a wrong figure, an invented conclusion, a lost contribution
* Find them with the checklist — with the agent's help, then without it
* The signature on the report is **your** responsibility, not the tool's

# Practice

## Review and verify

* Take the session-04 synthesis; run the AI critique; fix; run the checklist
* Find the planted errors in `rascunho_com_erros.md` (synthetic)
* Deliverable: reviewed draft + the list of errors found, with the prompts used
