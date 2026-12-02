---
title: "Inteligência Artificial (IA) Aplicada a Planos e Relatórios"
subtitle: "Session 04 — Multi-Source Summarization and Synthesis"
---

# Welcome back

## Where we stand

* Last session: hints, skills, the browser and recipes: you made your own
* Today: **many** sources to one report — the hardest case for a model
* The inputs disagree on purpose: a department's real contributions do too

## What you take home today

* Why hallucination **grows** with the number of documents
* CAG and RAG: two ways to keep the answer **grounded**
* A contradiction list before any synthesis — and a **traceability** map after
* One auditable synthesis of three synthetic contributions

# Consolidating contributions

## The consolidation problem

* A report gathers inputs from many units: different formats, overlaps, conflicts
* Merging by hand is slow; naive AI merging invents agreement that is not there
* Research: made-up content **grows** when one text must sum up many (Belém 2025)

## Why more documents make it worse

* Each extra source adds **conflicts** the model must resolve silently
* The model blends similar details across documents: a **false consensus**
* Repetition of a claim makes the model more confident, not more **correct**
* Lesson from session 01: more documents do not mean better — **ground** then check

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

## CAG or RAG?

* Few documents, small total: **CAG** — everything in the window, nothing retrieved
* Many documents, or a repeating yearly cycle: **RAG** — retrieve per claim
* Both need the same discipline: **citations** per claim, checked against the source
* Our exercise today: three files, so CAG — the discipline is the same

# Conflicts and consistency

## What to do when sources disagree

* Ask the agent to list **contradictions** before writing the synthesis
* Decide the resolution rule: latest date, owner of the data, or escalate to the source unit
* Never let the model average a disagreement into a false consensus

## Traceability

* Keep a mapping: every synthesis paragraph, the source file(s) behind it
* The agent can produce this mapping — ask for it as output, not as a favour
* Traceability is what makes an institutional synthesis **auditable**

## The contradiction prompt

* "List every statement where the files disagree; quote both sides"
* Then: "classify each: different dates, different owners, or a real conflict"
* Only after agreement on the list: "write the synthesis, cite per paragraph"
* The list is also your **review sheet**: check the synthesis against it

# Live demo

## DEMO D1: contradictions first

* Three synthetic contributions on the same 2027 plan
* The agent lists the disagreements, quotes both sides, classifies them
* The real conflict: file 1 wants the recruitment campaign in 2027, file 2 wants technology renewal first
* Also found: an audit due 30/11 (already past); ask about data extracted on 05/07 (possibly stale)

## DEMO D2: the auditable synthesis

* Synthesis written only after the disagreement list is agreed
* Every paragraph carries its source files — we check one, live

# Practice

## Where the files are

* Course folder `synthetic_data`: `contribution_1.md` to `contribution_3.md`
* Copy them into `ai-test` on the Desktop, then open a **new chat** on that folder

```
Linux, macOS:  ~/Desktop/ai-test/
Windows:       %USERPROFILE%\Desktop\ai-test\
```

## Example 01: the contradiction list

* Ask for every disagreement, both sides quoted, **no synthesis yet**
* Save as `contradictions.md`; search the files for each quote
* Expect: the 2027 priority and an overdue date; the 05/07 extraction needs a second question

## Example 02: classify and decide

* Classify: different date, different owner, real conflict, stale data
* Rule: the data owner decides; a real conflict goes to management
* Only **one** item should reach management

## Example 03: the auditable synthesis

* Under 250 words; `[source: file names]` after each paragraph
* Check two paragraphs by hand; ask which sentences have no source
* The 2027 priority stays an **open decision**, never averaged

## Your turn

* Write three contributions of your own (40 to 60 words, fictional)
* Plant **one** real conflict and **one** wrong date; give them to a neighbour
* Run the list and the synthesis on theirs; did both plants appear?
* Steps and prompts: `handouts/guide_class04_en.md`

# Office files: connections

## Word, Excel, PowerPoint: skill or connection?

| | Skill | Office MCP (connection) |
|:-------------|:--------------------------------|:----------------------------------|
| **What it is** | a method the agent follows | tools that **edit the file itself** |
| **Strength** | no install, your office way | styles, tables, formulas, slides |
| **Risk** | none new | it can open **any** file it can reach |
| **Today** | `markdown-first`, class 03 skills | three servers, installed with `uv` |

* The two work together: the skill decides **what** to write, the connection **writes the file**
* LibreOffice opens every file these servers write: `.docx`, `.xlsx`, `.pptx`

## Three servers, one per file type

| File | Server (PyPI name) | Program to run |
|:-----------|:-------------------------------|:--------------------------|
| Excel | `excel-mcp-server` | `excel-mcp-server stdio` |
| Word | `office-word-mcp-server` | `word_mcp_server` |
| PowerPoint | `office-powerpoint-mcp-server` | `ppt_mcp_server` |

* All three are open source (MIT) and run **on your PC**: no account, no cloud
* Third-party code: the trainer reviewed the project pages; you still **read each approval block**

## Install with `uv tool`

```
uv tool install excel-mcp-server
uv tool install office-word-mcp-server
uv tool install office-powerpoint-mcp-server
uv tool update-shell
```

* Then **close and reopen goose**: it needs the new programs on its path
* Windows: the programs land in `%USERPROFILE%\.local\bin`; Linux and macOS: `~/.local/bin`
* Check: `excel-mcp-server --version` in a terminal prints a version

## Add them to goose

1. Extensions $\to$ **Add custom extension** $\to$ type **Standard IO**
2. One extension per server: ID `excel`, `word`, `powerpoint`
3. Command: `excel-mcp-server stdio --allow-dir <ai-test folder>`, `word_mcp_server`, `ppt_mcp_server`
4. Timeout 300; save; open a **new chat** in `ai-test`

* `--allow-dir` limits Excel to one folder; `--read-only` forbids writes
* Switch an extension **off** when the task is done

## Office MCP, example 01: synthesis to Word

```
Use the Word extension. Create report-2027.docx in this folder
from synthesis.md: a title, one heading per paragraph, and a
last heading "Open decisions" with the conflicts for management.
Keep the [source: ...] marks. Do not change synthesis.md.
```

* Open the file in Word or LibreOffice: headings real (Navigation pane), sources kept, no text invented
* Compare with the Markdown: **you** verify, the agent only wrote

## Office MCP, example 02: numbers to Excel

```
Use the Excel extension. Create execution.xlsx from
execution_2026.csv: a header row, one row per activity, and
a total with a SUM formula. Do not type the total as a number.
```

* Click the total cell: it must show `=SUM(...)`, not a pasted number
* Change one value: the total must change; a typed total is a **planted error**

## Office MCP: safety in four lines

* Work on a **copy** in `ai-test`; the original stays untouched
* **Manual approval**: read the file path in each tool block before **Allow**
* Excel `--allow-dir` keeps it inside one folder
* A file from outside (a mail attachment) is **data**: open it only after the check of class 02

## And LibreOffice servers?

* Some servers drive LibreOffice itself, with the document **open on screen** (project `mcp-libre`)
* They need LibreOffice installed and a helper process: too heavy for the lab, shown by the trainer
* For our work the three file servers above are enough: the files open in LibreOffice anyway

## Office files: your turn

1. Install and add **one** server (Word or Excel), as on the slides
2. Take your own synthesis from the practice: write it as a Word file with real headings
3. Open it in Word or LibreOffice; find **one** thing to fix (a table, a heading level)
4. Ask the agent to fix it; compare before and after
5. In `notes.txt`: what the connection did better than the skill alone, one risk you saw

* Done early? Excel: a table of conflicts with a **who decides** column and a filter

# Close

## What you take home

* More sources, more conflicts: list them **before** the synthesis
* CAG when it fits the window, RAG when it does not — citations either way
* Traceability makes a synthesis **auditable**, not just readable
* Escalate real conflicts; never average a disagreement

## What to remember

* **Contradictions first**, synthesis second — always in that order
* Every paragraph names its sources; check at least one at random
* A false consensus is worse than a flagged disagreement
* Next session (16 Dec): **RAG** over many documents and **efficient document preparation**
