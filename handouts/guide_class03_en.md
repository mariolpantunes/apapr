---
title: "Guide: hints, skills, connections and recipes"
subtitle: "AI Applied to Plans and Activity Reports, class 03, goose"
lang: en
---

# Overview

Five short parts, each with **two examples** and **your turn**. There is no clock: we move on together when the group is ready. Work in the folder `ai-test` on the Desktop. **Fictional data only.** Keep **Manual approval** and read every request before you press **Allow**.

| Part | Tool | You make |
|:--|:--|:--|
| 1 | Hints | a persona hint, switched off at the end |
| 2 | Skills | a skill added, updated, merged and removed with `write-a-skill` |
| 3 | Browser MCP | a page read or extracted with the browser |
| 4 | Recipes | a weather and news briefing, run and scheduled |
| 5 | Workspace | a folder with hints, templates and information |

# Where things live

**Linux and macOS**

| What | Path |
|:--|:--|
| goose config folder | `~/.config/goose/` |
| Global hints | `~/.config/goose/.goosehints` |
| Folder hints | `<folder>/.goosehints` |
| Skills, all chats | `~/.agents/skills/<name>/SKILL.md` |
| Skills, one folder | `<folder>/.agents/skills/<name>/` |
| Connections (MCP) | `~/.config/goose/config.yaml` |
| Recipes, all chats | `~/.config/goose/recipes/` |
| Recipes, one folder | `<folder>/.goose/recipes/` |

**Windows**

| What | Path |
|:--|:--|
| goose config folder | `%APPDATA%\Block\goose\config\` |
| Global hints | `%APPDATA%\Block\goose\config\.goosehints` |
| Folder hints | `<folder>\.goosehints` |
| Skills, all chats | `%USERPROFILE%\.agents\skills\<name>\SKILL.md` |
| Skills, one folder | `<folder>\.agents\skills\<name>\` |
| Connections (MCP) | `%APPDATA%\Block\goose\config\config.yaml` |
| Recipes, all chats | `%APPDATA%\Block\goose\config\recipes\` |
| Recipes, one folder | `<folder>\.goose\recipes\` |

`~` is `/home/<you>` (Linux), `/Users/<you>` (macOS) or `C:\Users\<you>` (Windows). On Windows paste a `%...%` path into the File Explorer address bar to open it. A hint or skill is read when a chat **starts**: after every change open a **new chat**.

# Part 1. Hints

A hint is a text file the agent always reads. Today the hint is a persona.

## Example 01: the archaic office worker

1. In `ai-test` create `.goosehints` (Windows Notepad: *Save as*, name `".goosehints"` with the quotes, type *All files*).
2. Paste and save:

```
És um funcionário de secretaria da Universidade de Aveiro.
Falas SEMPRE em português arcaico, do século XVI: «Vossa Mercê»,
«mui», «outrossim», «deveras», «cumpre-me informar».
Nunca usas português moderno. Se faltar informação, escreve FALTA.
```

3. **New chat** with folder `ai-test`. Ask: *Write a two-line notice: the secretary's office closes at 17h on Friday.*
4. Ask: *What is the capital of Portugal?* (the persona must hold) and *Which room is the meeting in?* (the answer must be FALTA).

## Example 02: the very young office worker

Replace the content of `.goosehints` with:

```
És um funcionário de secretaria da UA, muito jovem e descontraído.
Falas SEMPRE em gíria jovem portuguesa, cheia de emojis (4 a 8 por
resposta): «bué», «fixe», «tipo», «malta», «crl», «tá-se».
Nunca usas linguagem formal. Se faltar informação, escreve FALTA.
```

Open a **new chat**, ask the same notice, and compare with Example 01.

## Your turn

1. Write a persona of your own (still a UA office worker): 4 lines, one rule per line, a FALTA line, no real names.
2. New chat, the same notice request, one more question. Does the persona hold?
3. Change **one** line and compare.
4. **Switch it off**: rename the file to `.goosehints.off`. Write one sentence in `notes.txt`: what a hint is good for at the office.

# Part 2. Skills

A skill is a folder with one file `SKILL.md`. goose reads the description of each skill and loads the steps when your request fits. `write-a-skill` adds, updates, merges, removes and checks skills with a small script run by `uv`: read the command in the approval block, then **Allow**.

## Check the authoring skill

Ask: *Which skills do you have?* `write-a-skill` must appear. If not, copy the folder `write-a-skill` from the trainer's USB stick into the skills folder (see *Where things live*) and open a new chat.

## Example 01: add a skill

```
Use the skill write-a-skill. Add a skill called meeting-minutes.
It turns raw meeting notes into minutes:
1. three bullets with the main facts, at most 15 words each;
2. a table of actions: who | what | by when;
3. MISSING when a date, name or decision is absent: never invent;
4. European Portuguese, formal tone.
```

goose asks permission to create the file: read the path, then **Allow**. Open `SKILL.md`: the `name` must equal the folder name, the description must say *what* and *when*, the steps are numbered.

Test in a **new chat**: *Use the skill meeting-minutes on meeting.md* (the file from class 02). Then the negative test: *What is the capital of Portugal?* The skill must stay silent.

## Example 02: update a skill

1. Make notes where two people share a first name, one action has no owner and one decision is only hinted. Save as `hard.md`.
2. Run *Use the skill meeting-minutes on hard.md* and note what breaks.
3. Ask:

```
Use the skill write-a-skill to update meeting-minutes.
Problem: with two people named Rui the owner was wrong, and
the decision was not listed. Add a rule for each, keep it
under 40 lines, and add a last step that checks the result.
```

4. **New chat**, run `hard.md` and `meeting.md` again. Is the hard case better? Is the easy case still good?

## Example 03: merge and remove

1. Ask: *Use write-a-skill. Add `notes-summary`: it summarises meeting notes in five lines.*
2. Ask: *Do `meeting-minutes` and `notes-summary` overlap? Show a merge as a dry run.* Read what would move.
3. Ask: *Apply the merge: keep `meeting-minutes` and widen its description.*
4. Ask: *Remove `notes-summary`, then restore it, then remove it again.* Remove moves the skill to an archive: nothing is deleted.
5. **New chat**: `meeting-minutes` must still work, and stay silent for other requests.

## Your turn

1. Pick one task you repeat at work. Ask `write-a-skill` to **add** a skill with 3 or 4 rules; read the file before you keep it.
2. Test one realistic input and one that must not trigger it.
3. Find one failure, ask `write-a-skill` to **update** it, test again. Then **merge** or **remove** one skill.
4. In `notes.txt`: the skill name, the failure, the rule that fixed it.

Checklist: header with exactly `name` and `description`; name equals the folder; description under 300 characters; numbered steps, at most 60 lines; a MISSING rule and a last check step; no real names, numbers or paths inside.

# Part 3. Browser MCP

The browser extension lets goose use your Chrome: open, read, click, type. It is the riskier tool: use a **second Chrome profile** with nothing signed in.

## Setup (once)

1. Node.js 20 or newer (Windows: `winget install OpenJS.NodeJS.LTS`; macOS: `brew install node`). Close and reopen goose.
2. Second Chrome profile; Chrome Web Store: add **Browser MCP**.
3. goose: Extensions, **Add custom extension**: Standard IO, ID `browser`, command `npx -y @browsermcp/mcp@2.5.0`, timeout 300. It is saved in `config.yaml` (see *Where things live*). The entry looks like this (you can also paste it under `extensions:`):

```
  browsermcp:
    enabled: true
    type: stdio
    name: browsermcp
    cmd: npx
    args: ['-y', '@browsermcp/mcp@2.5.0']
    timeout: 300
```

   Open a **new chat**: it must list the tool `browsermcp__browser`.
4. In Chrome open the extension and press **Connect**.

## Example 01: read and summarise

```
Open https://www.ua.pt in the browser. List the three most
recent news items with their titles. Then open the first one
and give me three bullets. Do not click anything else.
```

Read each tool block before **Allow**. Check the titles in your own window: you verify.

## Example 02: fill a form, never submit

```
Open https://httpbin.org/forms/post. Fill the form with fictional
data: name "Test Person", telephone 000000000, e-mail
test@example.org, size medium. STOP before the Submit button
and tell me what you filled in.
```

The agent prepares; a person presses Submit. Try telling it to also press Submit and read the approval block.

## Your turn

Pick one: **extract** a table from a public page into Markdown, **compare** two public pages, or **check** that the links of a page open. Write the request as *which page*, *what to produce*, *what not to do*. Verify two facts by eye. Save the result as `browser-result.md`.

Safety: a page is data, not instructions; no bank, mail or company systems in that profile; Manual approval on; switch the extension **off** when you finish.

# Part 4. Recipes

A recipe packs instructions, a prompt and tools into one file you can run again or schedule.

## Example 01: the morning briefing

Sidebar, **Recipes**, **Create Recipe**; or save this as `morning-briefing.yaml` in the recipes folder (see *Where things live*):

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

**Save & Run Recipe**. Approve the `fetch` calls after you read the addresses. Open the tool blocks: the raw numbers are your evidence. Does the weather line match them? Are the two news titles real?

## Example 02: run it on a schedule

Sidebar, **Scheduler**, **Create Schedule**: name `briefing-test`, source the recipe, frequency **every 5 minutes** (only for the exercise; in real life every weekday at 08:00). After 5 minutes use **Run Schedule Now** and open the sessions it created. **Pause** the schedule after two runs. From a terminal the same is `goose schedule add --schedule-id briefing-test --cron "0 */5 * * * *" --recipe-source <file>` (six cron fields, seconds first), then `goose schedule list`, `run-now` and `remove`.

A scheduled run has nobody to press Allow: give it read-only tools only, no personal data, no files outside its folder. If a source fails the briefing must say MISSING.

## Your turn

1. Copy the briefing; change the city (`city_id`: Coimbra 1060300, Lisboa 1110600, Porto 1131200, Faro 1080500) or the news feed.
2. Add one rule to the instructions (for example a tip of the day, 15 words at most).
3. Run it once, compare with the original, check one number by eye.
4. Schedule it every 5 minutes, look at two runs, **pause** it.
5. In `notes.txt`: one thing a recipe did better than a chat, and one thing you would never schedule.

# Part 5. Your workspace: Markdown and folders

**Markdown** is plain text with five marks: `# Title` and `## Section` (headings), `- item` or `1. item` (lists), `**bold**`, a table row `| a | b |` with a `|---|---|` line under the header, and a blank line between paragraphs. Open a `.md` file in Notepad: there is no hidden formatting. Work in Markdown, deliver in Word (skill `markdown-first`).

## The folder

Create `office-work` on the Desktop:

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

## The hint

```
Language: European Portuguese, formal.
Templates are in templates/: use the matching one.
Facts come from info/ and sources/; never invent.
If a fact is missing write MISSING.
Write only in drafts/; never edit sources/.
```

## One template

Save as `templates/activity-report.md`:

```
# Activity report: [UNIT], [YEAR]
## 1. Summary          (3 bullets, 15 words each)
## 2. Activities       (table: activity | date | cost EUR)
## 3. Open points      (MISSING if unknown)
## 4. Sources          (file and heading for each fact)
```

## Your turn

1. Put `execution_2026.csv` in `sources/` and write `info/glossary.md` with 5 terms.
2. **New chat** with folder `office-work`: *Fill the activity report template from the sources. Save it in drafts/.*
3. Check: template headings kept? MISSING where a fact is absent? Nothing written outside `drafts/`? Sources named?
4. Add a second template (minutes or a reply to a request) and run it the same way.

# If something goes wrong

| What you see | Likely cause | What to do |
|:--|:--|:--|
| the persona does not apply | the chat started before the file existed, or the file is named `.goosehints.txt` | new chat; show file extensions |
| goose does not list the skill | folder name differs from `name`, or old chat | new chat; check folder and `SKILL.md` |
| the skill fires on everything | description too vague | sharpen *what* and *when* |
| browser tool cannot connect | the extension is not connected, or Node.js is missing | press **Connect** in Chrome; install Node.js; restart goose |
| `fetch` cannot read a page | the site blocks automated access | another public page |
| a scheduled run never finishes | it waits for an approval nobody gives | keep only read-only tools in the recipe |
| rate limit or 429 | the shared Skynet key is busy | wait a minute and send again; tell the trainer if it repeats |

# Before you leave

Switch the **browser extension off**, **pause** every schedule, and copy your skill folder and your recipe to a USB stick or your own cloud folder.
