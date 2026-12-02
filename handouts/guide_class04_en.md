---
title: "Guide: many sources, one synthesis"
subtitle: "AI Applied to Plans and Activity Reports, class 04, goose"
lang: en
---

# Overview

Four short parts, each with **two examples** and **your turn**. Work in the folder `ai-test` on the Desktop. **Fictional data only.** Keep **Manual approval** and read every request before you press **Allow**.

| Part | Topic | You make |
|:--|:--|:--|
| 1 | Contradictions first | a list of disagreements between three files |
| 2 | An auditable synthesis | a short synthesis with a source map, checked |
| 3 | Your own three sources | a synthesis of a case you invented, swapped and checked |
| 4 | Office files | the synthesis as a Word file, a table as an Excel file |

# Where things live

The three contributions are in the course folder `synthetic_data`: `contribution_1.md`, `contribution_2.md`, `contribution_3.md` (about 50 words each). Copy them into `ai-test`.

| System | `ai-test` folder | Copy command (from the course folder) |
|:--|:--|:--|
| Linux, macOS | `~/Desktop/ai-test/` | `cp synthetic_data/contribution_*.md ~/Desktop/ai-test/` |
| Windows | `%USERPROFILE%\Desktop\ai-test\` | `copy synthetic_data\contribution_*.md %USERPROFILE%\Desktop\ai-test\` |

Or drag the three files with the File Explorer or Finder. Your results go to the same folder: `contradictions.md`, `synthesis.md`, `notes.txt`. Start every example in a **new chat** with the folder `ai-test`, so the agent sees only these files.

# Part 1. Contradictions first

Three units wrote about the same 2027 plan. A model that merges them at once often invents agreement. We ask for the disagreements **before** any synthesis.

## Example 01: the list

Ask:

```
Read contribution_1.md, contribution_2.md and contribution_3.md.
List every statement where the files disagree, or where a date
or a number cannot be right. Quote both sides with the file name.
Do not write a synthesis. Save the list as contradictions.md.
```

Read the list against the files. You should find these two; models often miss the third, so ask for it if it is absent:

- **Priority for 2027:** file 1 wants the recruitment campaign again, file 2 wants technology renewal first. A real conflict: a decision for management.
- **A date already passed:** file 3 expects the audit on 30/11, but class 04 is on 09/12.
- **A possibly stale source:** file 1 uses data extracted on 05/07/2026, five months old. Ask: *Which numbers may be out of date, and who should confirm them?*

If the agent invented a quote, search the file for the words. A quote you cannot find is a hallucination.

## Example 02: classify and decide

Ask in the same chat:

```
Classify each item of contradictions.md as one of: different date,
different owner, real conflict, or stale data. Add a column: who
decides. Rule: the unit that owns the data decides; a real conflict
goes to management. Update contradictions.md.
```

Check: only **one** real conflict should reach management. If the agent calls everything a conflict, say so and ask again.

## Your turn

1. In a new chat, ask for the same list again. Is it the same? Write in `notes.txt` one item that appeared or disappeared.
2. Edit `contribution_2.md`: change one number (for example 15 990 EUR to 19 990 EUR). Ask for the list again: does the agent find your planted change?
3. Undo your edit.

# Part 2. An auditable synthesis

## Example 01: write it with sources

Ask, after the list is agreed:

```
Using only the three files and contradictions.md, write the
synthesis of the 2027 plan: under 250 words, impersonal institutional
register. Resolve each disagreement by the rule we agreed; escalate
real conflicts, do not average them. After each paragraph write
[source: file names]. Save as synthesis.md.
```

## Example 02: check the sources

1. Pick **two** paragraphs at random. Open the files named in `[source: ...]` and find each number by hand.
2. Ask: *Which sentences of synthesis.md have no source in the three files?* Remove or fix them.
3. Ask: *Did synthesis.md average any disagreement? Show me where.* The 2027 priority must appear as an **open decision**, never as "both are important".

## Your turn

1. Ask for the same synthesis as a table: topic | decision | source file | status (done, pending, open).
2. Find one claim the agent wrote that is not in the files. Write it in `notes.txt` with the question that revealed it.
3. Ask: *Which is the one claim you are least sure of?* Does it match your own doubt?

# Part 3. Your own three sources

1. Invent a small case (a department, a plan, a year) and write **three** contributions of 40 to 60 words each, as `mine_1.md`, `mine_2.md`, `mine_3.md`. Fictional only. Plant **one** real conflict and **one** wrong date.
2. Give them to a neighbour. Do not tell them what you planted.
3. Each person runs Part 1 and Part 2 on the neighbour's files.
4. Compare: did the list find both plants? Did the synthesis keep the conflict open? Write the result in `notes.txt`.

Optional (you did this in class 03): ask `write-a-skill` to turn your steps into a skill `synthesis-check`: list the disagreements, classify them, write with sources, check two paragraphs.

# Part 4. Office files: Word and Excel connections

A skill tells the agent **what** to write; a connection (MCP) **writes the file**. Three servers, installed with `uv tool` (open source, run on your PC):

| File | Install | Command in goose |
|:--|:--|:--|
| Excel | `uv tool install excel-mcp-server` | `excel-mcp-server stdio --allow-dir <ai-test folder>` |
| Word | `uv tool install office-word-mcp-server` | `word_mcp_server` |
| PowerPoint | `uv tool install office-powerpoint-mcp-server` | `ppt_mcp_server` |

Run `uv tool update-shell` once, then **close and reopen goose**. In goose: Extensions, **Add custom extension**, Standard IO, one per server, timeout 300. Open a new chat with the folder `ai-test`. The files open in Word and in LibreOffice.

## Example 01: synthesis to Word

```
Use the Word extension. Create report-2027.docx in this folder
from synthesis.md: a title, one heading per paragraph, and a
last heading "Open decisions" with the conflicts for management.
Keep the [source: ...] marks. Do not change synthesis.md.
```

Open the file: real headings (Navigation pane)? Sources kept? Anything added that is not in `synthesis.md`?

## Example 02: numbers to Excel

```
Use the Excel extension. Create execution.xlsx from
execution_2026.csv: a header row, one row per activity, and
a total with a SUM formula. Do not type the total as a number.
```

Click the total cell: it must show `=SUM(...)`. Change one value: the total must change.

## Your turn

Pick Word or Excel. Write your own synthesis, or a table of the conflicts with a *who decides* column, as a file. Find one thing to fix, ask the agent to fix it, compare. In `notes.txt`: what the connection did better than the skill alone, and one risk.

Safety: work on a copy; read the file path in each approval block; `--allow-dir` keeps Excel in one folder; switch the extension off when you finish. Servers that drive LibreOffice itself exist (`mcp-libre`) but need LibreOffice and a helper process: the trainer only shows them.

# Troubleshooting

| Problem | What to do |
|:--|:--|
| The agent does not see the files | Open a new chat with the folder `ai-test`; check the three files are inside |
| The list is empty | Ask: *Quote the numbers and dates of each file in a table, then compare them* |
| Invented quotes | Search the file for the words; ask the agent to quote only what you can find |
| The synthesis averages a conflict | Say: *The 2027 priority is an open decision for management. Rewrite that paragraph.* |
| A long answer is cut | Ask for the answer in two parts |
| goose cannot start an Office server | Run `uv tool update-shell`, close and reopen goose; check `excel-mcp-server --version` in a terminal |

# Before you leave

- `contradictions.md`, `synthesis.md`, `notes.txt` in `ai-test`.
- No real data was used. Next session (16 Dec): RAG and efficient document preparation.
