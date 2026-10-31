---
title: "IA Aplicada a Planos e Relatórios"
subtitle: "Session 02 — Structuring Documents and Activity Plans"
---

# From prompt to agent

## LLM vs agent

```{=latex}
\begin{center}
\begin{tikzpicture}
  \node[fillbox=cblue, text width=4.0cm] (llm) {\textbf{LLM}\\ one turn: text in $\to$ text out\\ you do every step};
  \node[fillbox=cgreen, text width=4.0cm, right=4mm of llm] (ag) {\textbf{Agent}\\ plans, uses tools, executes\\ multi-step, with approval};
  \draw[flow] (llm) -- node[note, above, text width=1.4cm] {+ tools,\\ loops} (ag);
\end{tikzpicture}
\end{center}
```

* Document work is multi-step: outline, draft sections, check, format — agent territory
* **goose** (GUI): reads files, follows recipes, asks for approval before acting

# Outlines first

## Outline-guided drafting

* Research result: **explicit outlines** improve goal-oriented LLM writing
  (outline-guided generation, WritingPath 2024)
* Never ask for the full document at once: agree the skeleton, then fill section by section

```{=latex}
\begin{center}
\begin{tikzpicture}
  \node[fillbox=cblue, text width=2.0cm] (g) {Goals};
  \node[fillbox=cgreen, text width=2.0cm, right=3mm of g] (o) {Outline\\ sections};
  \node[fillbox=corange, text width=2.0cm, right=3mm of o] (d) {Draft per\\ section};
  \node[fillbox=cred, text width=2.0cm, right=3mm of d] (r) {Review\\ + verify};
  \draw[flow] (g) -- (o); \draw[flow] (o) -- (d); \draw[flow] (d) -- (r);
\end{tikzpicture}
\end{center}
```

## Objectives and strategic alignment

* Give the model the strategy (or an extract) and ask for **aligned** objectives
* Test each objective: specific, measurable, attributed, realistic, dated — with the AI, the check is still yours
* Ask the model to critique its own proposal against the strategy before you accept it

# goose: hints and skills

## Teaching the agent your way

* **Hint** (always in context): role, tone, language, institutional rules
  (example: the FORGE hints file — one file, same rules for every agent)
* **Skill** (on demand): a saved recipe — "how we draft an activity plan"
* Build once, reuse forever; the skill encodes the workflow, not just the prompt

## MCP: reaching files and services

* **Model Context Protocol**: standard plugs for files, data, applications
* Example: crepe MCP — decks, reports, document conversion
* Every connection is a door: minimum permissions, approve actions, revoke when done

# Practice

## Build the plan skeleton

* In goose (GUI): write a hint for your unit; brainstorm a plan structure for a synthetic department
* Ask for objectives aligned to a given strategy extract; critique and improve them
* Deliverable: plan skeleton + the prompts used; save the best as a **skill**
