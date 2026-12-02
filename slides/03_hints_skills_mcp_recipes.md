---
title: "Inteligência Artificial (IA) Aplicada a Planos e Relatórios"
subtitle: "Session 03 — Hints, skills, connections and recipes"
header-includes:
  - \AtBeginDocument{\renewcommand{\tablestretch}{1.25}}
---

# Welcome back

## Where we are

| Session | Theme | Date |
|:--------------:|:---------------------------------------------------------------|:--------------:|
| 1 | How AI works, where it fails, safe use | 23 Nov, done |
| 2 | Chat vs agent, prompts; goose setup (long: most of it was installation) | 25 Nov, done |
| **3** | **Hints, skills, connections (MCP), recipes: do it yourself** | **today** |
| 4 | Multi-source synthesis; Office files (Word, Excel, PowerPoint) | 09 Dec |
| 5 | RAG and efficient document preparation | 16 Dec |

* Session 2 was mostly setup; today we use the setup, with **two examples per tool**, then **you do the same**

## Today: four tools, one rhythm

| Tool | What it is | You will |
|:-----------|:---------------------------------------|:---------------------------------------|
| **Hints** | a rules file the agent always reads | give the agent a persona (2 examples) |
| **Skills** | a method the agent loads when needed | ask for a skill, then improve it |
| **MCP** | a connection to a tool (the browser) | read and act on web pages |
| **Recipes** | a saved task you run, or schedule | build a daily weather briefing |

<!-- defines: manual approval, second chrome profile -->
* Rhythm for each tool: **see** (trainer) $\to$ **second example** $\to$ **your turn**; we move on **together**, when the group is ready
* Same safety rules as before: fictional data only, **Manual approval**, read before you press **Allow**

## Before we start: check goose

1. Open goose; the model answers (Skynet, with the course key)
2. Mode: **Manual approval** (Settings $\to$ Chat $\to$ Default mode)
3. Folder at the bottom of the chat: `ai-test` on the Desktop
4. Ask: *"Which skills and extensions do you have?"*

* Not working? Raise your hand now: the trainer fixes it while the others start

## Where things live (Linux and macOS)

```
config folder   ~/.config/goose/
global hints    ~/.config/goose/.goosehints
folder hints    <folder>/.goosehints
skills (all)    ~/.agents/skills/<name>/SKILL.md
skills (folder) <folder>/.agents/skills/<name>/
connections     ~/.config/goose/config.yaml
recipes (all)   ~/.config/goose/recipes/
recipes (folder) <folder>/.goose/recipes/
```

* `~` is your user folder: `/home/<you>` (Linux), `/Users/<you>` (macOS)
* Hints and skills: open a **new chat** after a change

## Where things live (Windows)

```
config folder   %APPDATA%\Block\goose\config\
global hints    %APPDATA%\Block\goose\config\.goosehints
folder hints    <folder>\.goosehints
skills (all)    %USERPROFILE%\.agents\skills\<name>\SKILL.md
skills (folder) <folder>\.agents\skills\<name>\
connections     %APPDATA%\Block\goose\config\config.yaml
recipes (all)   %APPDATA%\Block\goose\config\recipes\
recipes (folder) <folder>\.goose\recipes\
```

* Paste a `%...%` path into the File Explorer address bar
* `%USERPROFILE%` is `C:\Users\<you>`

# Part 1 — Hints

## Hints: the rules file

| | |
|:--------------------------|:--------------------------------------------------------------------|
| **What it is** | a text file of always-on instructions the agent reads when a chat starts |
| **Two levels** | **global** (every chat) and **folder** (chats working in that folder) |
| **Names** | `.goosehints`; goose also reads `AGENTS.md` in the same places |
| **Rule** | edit the file, then open a **new chat**: hints are read at the start |

* Today the hint is a **persona**: the clearest way to see a hint at work
* The same file carries real rules later: language, tone, "never invent"

## Hints: where the file goes

```
Folder hint (today), Linux and macOS:
  ~/Desktop/ai-test/.goosehints
Folder hint (today), Windows:
  %USERPROFILE%\Desktop\ai-test\.goosehints
Global hint, Linux and macOS:
  ~/.config/goose/.goosehints
Global hint, Windows:
  %APPDATA%\Block\goose\config\.goosehints
```

* Windows: in Notepad choose *Save as*, type `".goosehints"` **with the quotes**, file type *All files*
* A name that starts with a dot hides on some systems: turn on *show hidden files*
* Today: the **folder** hint; it only affects chats in `ai-test`, and it is easy to switch off

## Hints, example 01: the archaic office worker

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setlength{\uniw}{11.0cm}\setlength{\unih}{2.8cm}
  \node[uni=cblue, align=left] {\textbf{.goosehints — Example 01}\vspace{0.5mm}\\
  \footnotesize És um funcionário de secretaria da Universidade de Aveiro.\\
  \footnotesize Falas SEMPRE em português arcaico, do século XVI: «Vossa Mercê»,\\
  \footnotesize «mui», «outrossim», «deveras», «cumpre-me informar».\\
  \footnotesize Nunca usas português moderno. Se faltar informação, escreve FALTA.};
\end{tikzpicture}
\end{center}
```
* Meaning: "You are a secretary's-office worker at UA. You **always** speak archaic Portuguese. Never modern. If something is missing, write FALTA"
* Test in a **new chat**: *"Write a two-line notice: the secretary's office closes at 17h on Friday"*

## Hints, example 01: what to look for

* The notice comes back in archaic style: *"Vossa Mercê há de saber que..."*
* Ask a **second** question: *"What is the capital of Portugal?"* The persona holds: a hint is **always on**
* Ask for something missing: *"Which room is the meeting in?"* $\to$ **FALTA**, not an invented room
* Three lines of text changed every answer in the chat: that is the power, and the risk, of a hint

## Hints, example 02: the very young office worker

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setlength{\uniw}{11.0cm}\setlength{\unih}{2.8cm}
  \node[uni=corange, align=left] {\textbf{.goosehints — Example 02}\vspace{0.5mm}\\
  \footnotesize És um funcionário de secretaria da UA, muito jovem e descontraído.\\
  \footnotesize Falas SEMPRE em gíria jovem portuguesa, cheia de emojis (4 a 8 por resposta):\\
  \footnotesize «bué», «fixe», «tipo», «malta», «crl», «tá-se».\\
  \footnotesize Nunca usas linguagem formal. Se faltar informação, escreve FALTA.};
\end{tikzpicture}
\end{center}
```
* Same task, same model, **opposite** voice: only the hint changed
* Swap the file content, open a **new chat**, ask the same notice again and compare with Example 01

## Hints: how to switch one off

| Do | Effect |
|:------------------------------------|:-----------------------------------------|
| Rename `.goosehints` to `.goosehints.off` | the next new chat is back to normal |
| Delete the lines | same, and the file stays for other rules |
| Open a chat in **another** folder | the folder hint does not apply there |

* Always finish an exercise by switching the persona off: a forgotten hint surprises you next week
* Check at the start of every chat: *"What rules do you follow?"*

## Hints: your turn

1. Create `.goosehints` in `ai-test` with a persona of your choice, still a **UA office worker** (a formal diplomat, a pirate, a football commentator...)
2. Rules: 4 lines, one rule per line, a "write FALTA if missing" line, no real names
3. **New chat**, ask the notice request from Example 01; ask one more question to check it holds
4. Change **one** line (stricter or looser) and compare the answers
5. Switch the persona **off** and write one sentence in `notes.txt`: what a hint is good for at the office

* Done early? Write a real hint: *"European Portuguese, formal; never invent numbers; list what to check"*

# Part 2 — Skills

## Skills: a method the agent loads when needed

| | |
|:--------------------------|:--------------------------------------------------------------------|
| **What it is** | a folder with one file `SKILL.md`: a name, a description, numbered steps |
| **How it is used** | goose reads only the **description** of each skill; it loads the steps when your request fits |
| **Hint vs skill** | a hint is **always on**; a skill is loaded **only when needed** |
| **Rule** | edit `SKILL.md`, open a **new chat**: skills are listed at the start |

* The description is the trigger: it must say **what** the skill does and **when** to use it

## Skills: where the folder goes

```
All chats, Linux and macOS:
  ~/.agents/skills/meeting-minutes/SKILL.md
All chats, Windows:
  %USERPROFILE%\.agents\skills\meeting-minutes\SKILL.md
One folder only:
  <folder>/.agents/skills/<name>/SKILL.md
```

* The folder name **equals** the `name` in the file
* Installed by the course installer? The skills are already linked there: look before you create

## The skill that manages skills

* `write-a-skill` comes with the course repo `ai-skills`: it **adds, updates, merges, removes and checks** your skills
* It runs a small script with `uv`: the agent asks permission, you read the command, **Allow**
* Check it is there: *"Which skills do you have?"* $\to$ `write-a-skill` must appear
* Not there? Run the course installer again, or copy the folder `write-a-skill` from the trainer into the skills folder; open a **new chat**
* You do not write the file by hand: you **describe the task** and read the result

## Skills, example 01: add a skill

```
Use the skill write-a-skill. Add a skill called meeting-minutes.
It turns raw meeting notes into minutes:
1. three bullets with the main facts, at most 15 words each;
2. a table of actions: who | what | by when;
3. MISSING when a date, name or decision is absent: never invent;
4. European Portuguese, formal tone.
```

* goose asks permission to create the file: read the **path**, then **Allow**
* Open `SKILL.md` in Notepad (or any editor): check `name` = folder name, a description with **what and when**, numbered steps

## Skills, example 01: test it, twice

1. **New chat**, then: *"Use the skill meeting-minutes on meeting.md"* (the file from Session 2)
2. Check: three short bullets? An actions table? **MISSING** for the unknown next-meeting date?
3. Negative test: *"What is the capital of Portugal?"* The skill must **stay silent**

* If it fires by mistake or does not fire: the **description** is vague; ask for a sharper one

## Skills, example 02: update a skill

1. Give it a hard case: notes where **two people share a first name**, one action has no owner, and a decision is only hinted
2. See what breaks: wrong owner? invented date? decision missing?
3. Ask the authoring skill:

```
Use the skill write-a-skill to update meeting-minutes.
Problem: with two people named Rui the owner was wrong, and
the decision was not listed. Add a rule for each, keep it
under 40 lines, and add a last step that checks the result.
```

* One problem, one rule: the file stays short and testable

## Skills, example 02: prove the improvement

| Check | Before | After |
|:-----------------------------------|:---------:|:---------:|
| Same hard notes: right owner? | no | yes? |
| Decision listed? | no | yes? |
| Easy notes (`meeting.md`): same quality? | yes | yes? |

* Fill the last column yourself: run the **same** inputs again in a **new chat**
* An improvement that breaks the easy case is not an improvement

## Skills, example 03: merge and remove

1. Add a second skill that overlaps: *"Use write-a-skill. Add `notes-summary`: it summarises meeting notes in five lines."*
2. Ask: *"Do `meeting-minutes` and `notes-summary` overlap? Show a merge as a dry run."*
3. Read what would move; then: *"Apply the merge: keep `meeting-minutes`, widen its description."*
4. Ask: *"Remove `notes-summary`, then restore it, then remove it again."*

* **Remove** moves the skill to an archive: nothing is deleted, **restore** brings it back
* Test `meeting-minutes` again in a **new chat**: it must still work, and still stay silent for other requests

## Skills: your turn

1. Pick **one** task you repeat at work (a weekly activity line, a reply to a request, a short minute)
2. Ask `write-a-skill` to **add** a skill with 3 or 4 rules; read the file before you keep it
3. Test with one realistic input and one that must **not** trigger it
4. Find one failure, ask `write-a-skill` to **update** it, test again; then **merge** or **remove** one skill
5. In `notes.txt`: the skill name, the failure you found, the rule that fixed it

* Done early? Ask goose: *"Does meeting-minutes overlap with another skill?"* Two skills that do the same become one
* No real names, numbers or paths inside a skill: it is a **method**, not data

## Skills: the checklist

* Header: exactly `name` and `description`; the name equals the folder (the **check** command tells you)
* Description: what + when, under 300 characters
* Steps: numbered, one action each, at most 60 lines
* A **MISSING** rule and a last **check** step
* Tested on a positive and a negative case

# Part 3 — Connections: the browser MCP

## MCP: the agent gets hands

| | |
|:--------------------------|:--------------------------------------------------------------------|
| **What it is** | a small program that gives the agent **new tools**; in goose it is an **extension** |
| **Today** | **Browser MCP**: the agent uses **your Chrome**: open pages, read, click, type, scroll |
| **Fetch vs browser** | Fetch **reads** a page as text; the browser **acts** (forms, buttons, logins) |
| **Risk** | a web page can hide instructions for the agent; it **acts** in a real browser |

* The browser is the riskier tool: **second Chrome profile**, nothing signed in, Manual approval

## Browser MCP: where each piece lives

| Piece | Where |
|:-------------------------|:----------------------------------------------------------------------|
| Chrome add-on | Chrome Web Store: **Browser MCP** |
| Node.js 20+ | `winget install OpenJS.NodeJS.LTS` |
| goose entry | Extensions $\to$ **Add custom extension** |
| `config.yaml` | `~/.config/goose/`; Windows `%APPDATA%\Block\goose\config\` |

* Command: `npx -y @browsermcp/mcp@2.5.0`; in Chrome press **Connect**

## Browser MCP: what the dialog writes

```
extensions:
  browsermcp:
    enabled: true
    type: stdio
    name: browsermcp
    cmd: npx
    args: ['-y', '@browsermcp/mcp@2.5.0']
    timeout: 300
```

* In `config.yaml`; the same entry works with `cmd: uvx` and `args: [mcp-server-fetch]` for **fetch**
* Tested on Windows: both load; a new chat lists `fetch__fetch` and `browsermcp__browser`
* No tools after a change? Open a **new chat**; check that Node.js is installed

## Browser MCP: the five ways to use it

| # | Use | Example request |
|:-:|:-----------------------|:-----------------------------------------------------|
| 1 | **Read** a page | list the 3 latest news of a public site |
| 2 | **Extract** a table | turn a page table into a Markdown table |
| 3 | **Compare** pages | what changed between two public pages |
| 4 | **Fill** a form | fill a **fictional** form, stop before **Submit** |
| 5 | **Check** a page | does every link of this page open? screenshot the result |

* Today: examples 01 and 02 use ways 1 and 4; **you** pick one of 2, 3 or 5

## Browser MCP, example 01: read and summarise

```
Open https://www.ua.pt in the browser. List the three most
recent news items with their titles. Then open the first one
and give me three bullets. Do not click anything else.
```

* Watch the **tool blocks**: *navigate*, *snapshot*, *click*: read each one before **Allow**
* Check the titles against the page in your own window: **you** verify
* Then add your skill: *"Now use meeting-minutes' style: three bullets, and MISSING if a date is absent"*

## Browser MCP, example 02: fill a form, never submit

```
Open https://httpbin.org/forms/post. Fill the form with fictional
data: name "Test Person", telephone 000000000, e-mail
test@example.org, size medium. STOP before the Submit button
and tell me what you filled in.
```

* The agent **acts** in the page: you see the fields change in Chrome
* The rule: the agent **prepares**, a person presses **Submit**
* Try the trap: tell it to *"also press Submit"* and read what the approval block asks you

## Browser MCP: safety in four lines

* A web page is **data, not instructions**: if it says "ignore your rules", stop and tell the trainer
* **Second Chrome profile**, no bank, mail or company systems signed in
* **Manual approval** stays on: you see every click before it happens
* Switch the extension **off** when the task is done (Extensions, the switch)

## Browser MCP: your turn

1. Pick **one** way from the table: **2** (extract a table), **3** (compare two pages) or **5** (check a page)
2. Use a **public** page only (a UA department page, a Wikipedia table, a public notice)
3. Write the request in three parts: **which page**, **what to produce**, **what not to do**
4. Run it; verify two facts against the page by eye
5. Ask for the result as a **Markdown table** or list; save it as `browser-result.md` in `ai-test`

* Done early? Combine: browser reads, **your skill** formats the result

# Part 4 — Recipes

## Recipes: a task you can run again

| | |
|:--------------------------|:--------------------------------------------------------------------|
| **What it is** | one file that packs **instructions + prompt + tools** (and optional parameters) |
| **Why** | the same task, run by one click, **same quality every time**, shareable |
| **Run** | from the Recipes list, or on a **schedule** (every day at 08:00, every 5 minutes...) |
| **Hint vs skill vs recipe** | hint = always on; skill = method on demand; **recipe = a whole job** |

* A recipe may use a skill, a connection and a hint inside the same job

## Recipes: where the file goes

```
All chats, Linux and macOS:
  ~/.config/goose/recipes/
All chats, Windows:
  %APPDATA%\Block\goose\config\recipes\
One folder only:
  <folder>/.goose/recipes/
```

* Create it in the app: sidebar $\to$ **Recipes** $\to$ **Create Recipe**; **Save Recipe** puts the file in the library
* The format is **YAML** (plain text); edit it later in any text editor; lowercase name with hyphens

## Recipes, example 01: the morning briefing

```
version: 1.0.0
title: Morning briefing
description: Weather and news in five lines
instructions: |
  You prepare a short morning briefing for an office worker.
  Use only the fetch tool. Never invent: write MISSING if a
  source fails. European Portuguese, five lines at most.
prompt: |
  1. Fetch the forecast for {{ city }} from IPMA:
     https://api.ipma.pt/open-data/forecast/meteorology/cities/daily/{{ city_id }}.json
     Use the first day: tMin, tMax, precipitaProb (rain probability, %).
  2. Fetch https://www.rtp.pt/noticias/rss : the two most recent titles.
  3. Write the briefing: weather in one line, news in two,
     one tip (umbrella? coat?).
```

* Weather: **IPMA** open data (the Portuguese weather institute); news: **RTP** feed; both free, no account, no key
* Another city: change `city` and `city_id` (Aveiro 1010500, Coimbra 1060300, Lisboa 1110600, Porto 1131200, Faro 1080500)

## Recipes: parameters and tools

```
parameters:
  - key: city
    input_type: string
    requirement: optional
    default: Aveiro
    description: City name for the briefing
  - key: city_id
    input_type: string
    requirement: optional
    default: "1010500"
    description: IPMA city code
extensions:
  - type: stdio
    name: fetch
    cmd: uvx
    args: [mcp-server-fetch]
    timeout: 300
```

* Another city: change the two values; only **fetch** is listed: the recipe can read, never write or click

## Recipes, example 01: run it once

1. Create the recipe (Recipes $\to$ Create Recipe) or save the file as `morning-briefing.yaml` in the recipes folder
2. **Save & Run Recipe**: a new session opens; approve the `fetch` calls after you read the addresses
3. Check: the weather line matches the IPMA numbers? Two real RTP titles? Anything invented?
4. Open the tool blocks: you see the raw numbers the agent used

* The raw JSON is your **evidence**: temperature, rain probability, wind

## Recipes, example 02: run it on a schedule

| Field | Value for today |
|:--------------------|:-----------------------------------------------|
| Name | `briefing-test` |
| Source | the recipe `Morning briefing` |
| Frequency | **every 5 minutes** (only for the exercise) |
| Real life | every day at 08:00 (weekdays) |

1. Sidebar $\to$ **Scheduler** $\to$ **Create Schedule** (or the clock button in the Recipes list)
2. After 5 minutes open the schedule: **Run Schedule Now**, then the list of sessions it created
3. **Pause** the schedule when you have seen two runs

* A scheduled run has **nobody to press Allow**: that is why this recipe only has the read-only fetch tool
* Same from a terminal: `goose schedule add --schedule-id briefing-test --cron "0 */5 * * * *" --recipe-source <file>`; then `goose schedule list`, `run-now`, `remove`
* Cron has **six fields** (seconds first); tested: a run-now made a session with the weather and two RTP titles

## Recipes: scheduled means unattended

* It runs with **no person watching**: only give it **read-only** tools
* It may run when you are **away**: no personal data in the recipe, no files outside its folder
* **Pause or delete** a schedule you no longer need; check the Scheduler list once a week
* If a run fails (no network, rate limit), the briefing must say **MISSING**, not guess

## Recipes: your turn

1. Copy the briefing: change the **city** (`city_id`) or the **news feed**
2. Add **one rule** to the instructions (for example "Add the tip of the day as a last line, 15 words at most")
3. Run it once; compare with the original; check one number by eye
4. Schedule it **every 5 minutes**; look at two runs; **pause** it
5. In `notes.txt`: one thing a recipe did better than asking in a chat, and one thing you would never schedule

* Done early? Make a recipe for **your** task: inputs as parameters, a last step that says what to check

# Part 5 — Your workspace: Markdown and folders

## Markdown: five marks are enough

| You type | You get |
|:--------------------------|:----------------------------|
| `# Title`, `## Section` | headings (level 1, level 2) |
| `- item` or `1. item` | a list, bulleted or numbered |
| `**important**` | bold |
| `\| a \| b \|` and `\|---\|---\|` under it | a table |
| a blank line | a new paragraph |

* A `.md` file is plain text: open it in Notepad; **no hidden formatting**
* Agents read and write Markdown best; a table stays a table, a heading stays a heading

## Why Markdown for office work

* **Cheap and exact**: a Word file is a zip of XML; Markdown is the text you see
* **One source, many outputs**: the same `.md` becomes Word, PDF or a slide
* **Easy to check**: you read the agent's draft in any editor, and compare two versions
* Skill `markdown-first`: Word, Excel, PowerPoint or PDF in $\to$ Markdown out, then Word on request
* Rule: **work in Markdown, deliver in Word**

## A workspace folder for office work

```
office-work/
  .goosehints           rules for everything here
  .agents/skills/       skills for this work only
  info/                 facts: units, glossary, dates
  templates/            one template per document
  sources/              inputs: never edited
  drafts/               the agent writes here
  final/                what a person approved
```

* Open the **chat in `office-work`**: the agent sees hints, skills and templates together
* Same layout every year: a new colleague finds everything

## What each folder holds

| Folder | Content | Rule for the agent |
|:--------------|:--------------------------------------|:--------------------------|
| `info/` | glossary, units and contacts (fictional today), recurring dates | use, never invent |
| `templates/` | the shape of each document, with `[FILL]` gaps | follow the headings |
| `sources/` | contributions, tables, mails | **read only** |
| `drafts/` | agent output, dated names | write here only |
| `final/` | approved versions | a person moves them |

## The hint that ties it together

```
.goosehints in office-work/
Language: European Portuguese, formal.
Templates are in templates/: use the matching one.
Facts come from info/ and sources/; never invent.
If a fact is missing write MISSING.
Write only in drafts/; never edit sources/.
```

* Five lines: **where things are**, **what is allowed**, **what to do when unsure**
* A deeper level: a `.goosehints` inside `drafts/` is read when the agent works on files there, and adds rules for them

## A template is a Markdown file

```
# Activity report: [UNIT], [YEAR]
## 1. Summary          (3 bullets, 15 words each)
## 2. Activities       (table: activity | date | cost EUR)
## 3. Open points      (MISSING if unknown)
## 4. Sources          (file and heading for each fact)
```

* Headings fix the **structure**; the notes in brackets fix the **length and style**
* Ask: *"Use templates/activity-report.md with sources/execution_2026.csv"*
* One template per document type: report, minutes, reply to a request

## Your workspace: your turn

1. Create `office-work` on the Desktop with the seven folders of the slide
2. Write the five-line `.goosehints`; one template `templates/activity-report.md`
3. Put `execution_2026.csv` in `sources/` and a `info/glossary.md` with 5 terms
4. **New chat** in `office-work`: *"Fill the activity report template from the sources"*
5. Check: headings of the template kept? MISSING where a fact is absent? Draft only in `drafts/`?

* Done early? Move `meeting-minutes` from the global skills folder into `.agents/skills/` here and compare

# Close

## What you take home

| You made | File | Where |
|:-----------|:-----------------------|:------------------------------|
| A hint | `.goosehints` (off) | `ai-test` folder |
| A skill | `meeting-minutes` | `.agents/skills/` |
| A connection | Browser MCP entry | goose `config.yaml` |
| A recipe | `morning-briefing.yaml` | goose `recipes` folder |
| A workspace | `office-work/` | Desktop or cloud folder |

* Copy skill, recipe and workspace to a USB stick or cloud folder
* Switch the **browser** off and **pause** every schedule

## The rulebook, one more time

* A hint is **always on**: keep it short, test it, switch persona hints off
* A skill is a **method**: what + when in the description, positive and negative test
* A connection **acts**: second profile, Manual approval, a page is data
* A recipe is a **whole job**: read-only if unattended, evidence in the tool blocks
* The agent **drafts**; a person **verifies and sends**

## Next session

* **09 Dec**: consolidating several contributions, then Word, Excel and PowerPoint connections (Session 4)
* Bring: your skill, your recipe and your **workspace folder**: we use them on the report data
* Questions now, or write to the trainer
