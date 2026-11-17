---
title: "Inteligência Artificial (IA) Aplicada a Planos e Relatórios"
subtitle: "Session 02 — Agents, Outlines and Structured Drafting"
---

# Welcome back

## Where we stand

* Last session: how the model works — tokens, attention, context window
* Where it fails: **hallucination**, numbers, confidentiality
* The rules: synthetic data, verify everything, disclose AI assistance
<!-- defines: agent -->* Today: from **chat** to **agent** — and our first full document workflow
* Hands-on from now on: goose (GUI) on the lab machines, local model

## What you take home today

<!-- defines: skill --><!-- defines: agent -->* The difference between an **agent** — a model that calls tools — and a plain LLM
<!-- defines: outline -->* An **outline-first** workflow: skeleton agreed, then filled section by section
<!-- defines: mcp --><!-- defines: hints -->* **Hints and skills**: teaching the agent your unit's way of writing
* Connections (MCP): what they open, and how to keep them **minimal**
* Your first saved **skill**: a reusable recipe for plan skeletons

# Agents

## LLM versus agent

```{=latex}
\begin{center}
\begin{tikzpicture}
  \node[fillbox=cblue, text width=4.0cm] (llm) {\textbf{LLM}\\ one turn: text in $\to$ text out\\ you do every step};
  \node[fillbox=cgreen, text width=4.0cm, right=4mm of llm] (ag) {\textbf{Agent}\\ plans, uses tools, executes\\ multi-step, with approval};
  \draw[flow] (llm) -- node[note, above, text width=1.4cm] {+ tools,\\ loops} (ag);
\end{tikzpicture}
\end{center}
```

* An agent wraps the model in a **loop**: plan, call a tool, read the result, repeat
* Tools: read files, search, run scripts, draft documents — each under **approval**
* Document work is multi-step: outline, draft, check, format — **agent territory**

## What the agent loop looks like

```{=latex}
\begin{center}
\begin{tikzpicture}
  \node[fillbox=cblue, text width=2.2cm] (t) {Task};
  \node[fillbox=cgreen, text width=2.2cm, right=4mm of t] (p) {Plan};
  \node[fillbox=corange, text width=2.2cm, right=4mm of p] (a) {Act\\ (tool)};
  \node[fillbox=cred, text width=2.2cm, right=4mm of a] (o) {Observe};
  \draw[flow] (t) -- (p); \draw[flow] (p) -- (a); \draw[flow] (a) -- (o);
  \draw[flow] (o.north) ++(0,0.3) -| node[note, pos=0.25, above] {until done} (p.north);
\end{tikzpicture}
\end{center}
```

* The model proposes the **next step**; the tool run gives it new information
* Errors are caught mid-loop, not at the end — you see each step
* Cost of the loop: more tokens, more time, more places to go wrong
* Rule: one conversation, **one task** — and keep the plan visible

## Where the model still fails inside an agent

* The agent reads a file — and can still **misread a number** in it
* It can run a tool with the **wrong arguments** — you approve, you check
* Long sessions drift: old instructions fall out of the context window
* The agent is a fast junior colleague: supervise the plan, **verify the outputs**

# Outlines first

## Outline-guided drafting

* Research result: **explicit outlines** improve goal-oriented LLM writing
  (WritingPath 2024)
* Never ask for the full document at once: agree the **skeleton** first
* Then fill section by section — each section a small, checkable task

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

## Why the skeleton comes first

* The outline is cheap: fixing it costs one prompt, fixing a report costs a rewrite
* The model writes **better** with a short scope: one section, one purpose
* You can review the structure **before** any prose exists
* The skeleton also carries the strategy: what the document must **argue**

## Objectives and strategic alignment

* Give the model the strategy (or an extract) and ask for **aligned** objectives
* Test each objective: specific, measurable, attributed, realistic, dated
* The AI drafts, the check is still yours — accept nothing untested
* Ask the model to **critique its own** proposal against the strategy

# Teaching the agent your way

## Hints: the rules that are always there

<!-- defines: hint -->* A **hint** file sits in the context of every session: role, tone, language, house rules
* Example from this course: institutional register, synthetic data, English drafts
* Write it once, keep it short — every word competes for context space
* The hint is not a magic spell: the agent still needs your **verification**

## Skills: the recipes on demand

* A **skill** is a saved recipe the agent loads when the task needs it
* "How we draft an activity plan": structure, sources, checks, output format
* Build once, reuse forever — the skill encodes the **workflow**, not just the words
* Your prompt library grows into skills: the deliverable of this session

## Hints versus skills, in one table

<!-- defines: hint -->* **Hint**: always in context, short — *how you work*, rules of the house
* **Skill**: loaded for a task — *how the task is done*, the recipe
* Start with a hint; promote a reused recipe to a skill
* Both are plain Markdown files you can read and edit

# Connections

## MCP: reaching files and services

* **Model Context Protocol**: standard plugs for files, data, applications
* One protocol, many servers: local files, document tools, data sources
* The agent sees a tool's **description** and decides when to call it
* Example in this course: crepe — decks, reports and document conversion

## Every connection is a door

* Each MCP server can **read or change** something on your machine
* Minimum permissions: connect only what the task needs, **revoke when done**
* Approve actions one by one while you do not trust the recipe yet
* Cloud connections send data **out of the machine** — synthetic data only

## Prompts that work for document drafting

* Give the **material** and the **format**: "from this activity list, a plan skeleton with sections…"
* Ask for the **outline first**, approve it, then say "write section 2 only"
* Ask for **alternatives**: "3 options for the objectives, with the trade-offs"
* End every drafting prompt with the check: "mark anything you are unsure of"

# Live demo

## DEMO D1: outline-guided drafting in goose

* Skeleton from the synthetic activity list — **agreed before any prose**
* Then one section, aligned to the strategy — and the model's own critique

## DEMO D2: from recipe to skill

* The recipe that worked, saved as a skill — structure, checks, format
* Rerun it on a second synthetic department — **same result, minutes**

# Practice

## Build the plan skeleton

* In goose (GUI): write a hint for your unit; brainstorm a plan structure for a synthetic department
* Ask for objectives aligned to the strategy extract; critique and improve them
* Save the best recipe as a **skill**

## Deliverable

* The plan skeleton + the prompts used, saved in your folder
* The skill file, ready to share with your unit
* Bring one real (non-confidential) task from your service next session

# Close

## What you take home

* An **agent** does the steps; you own the plan and the verification
* **Skeleton first**: outline agreed, sections filled one by one
* **Hints** for the house rules; **skills** for the recipes you reuse
* Connections: minimum permissions, synthetic data, revoke when done

## What to remember

* Never ask for the full document at once — **skeleton, then sections**
* The agent's plan is visible: read it before you approve it
* A recipe that worked twice becomes a **skill**
* Next session (2 Dec): **data to narrative** — tables, analysis, report sections
