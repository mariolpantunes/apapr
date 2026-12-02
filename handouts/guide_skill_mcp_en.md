---
title: "Guide: your first skill and your first connection"
subtitle: "AI Applied to Plans and Activity Reports, class 02, goose"
lang: en
---

# Overview

**What you build today** (about 60 minutes, three small parts):

1. A **skill**: a short recipe file that goose follows every time you ask.
2. A **connection (MCP)**: a tool that lets goose read a web page.
3. Both together: goose reads a page and summarises it with your recipe.

An optional fourth part shows the **browser connection**; we do it only if there is time.

**Before you start**

* goose is installed and the *ready test* works (class slides, Part 6, step 4).
* Permission mode is **Manual approval** (Settings, Chat, Default mode).
* You work in the folder `ai-test` on the Desktop. **Only fictional files today.**
* The model is **IAedu** (through the bridge window, which must stay open) or, if it fails, **Skynet** (last resort: a free OpenRouter model). They can be slow or limited. If goose says "rate limit", wait one minute and send again.

**The rule of the lab:** read every request goose shows you *before* you press **Allow**.

# Part 0. Make the test file (5 min)

1. Open the folder `ai-test` on the Desktop.
2. Create a text file named `meeting.md` (in Notepad: *Save as*, type `meeting.md`, file type *All files*).
3. Paste this fictional text and save:

```
Meeting of the Training Office, Tuesday
Present: Ana (chair), Rui, Marta.
Rui will send the room booking list to Marta.
Marta will update the course calendar, deadline Friday 12.
The budget for external trainers was discussed; no decision.
Next meeting: to be defined.
```

4. In goose, open a **new chat**, check that the folder at the bottom is `ai-test`, and ask:
   *List the files you can see in the folder.* You must see `meeting.md`.

# Part 1. Write a skill (20 min)

A **skill** is a folder with one file called `SKILL.md`. The file says *what the skill is for* and *which steps to follow*. goose reads the short description of every skill at the start of a chat and opens the full file only when it fits your request.

## Step 1. See what goose does without a skill

Ask: *Summarise the file meeting.md.*

Save the answer (copy it into a text file called `before.txt`). Look at it: is it short? Does it list who does what? Does it say that the next meeting date is missing?

## Step 2. Write down your recipe in plain words

Think of your best summary of a meeting. Write the rules as numbered steps. Ours:

1. Write three bullets with the main facts, at most 15 words each.
2. List the actions as *who: what, by when*.
3. If a date, a name or a decision is missing, write **MISSING**. Never invent one.
4. Write in European Portuguese, formal tone.

You can use yours: change the rules to what *you* want.

## Step 3. Let goose write the file

In goose, send this message (change the rules if you made your own):

```
Create a skill called plain-summary.
Folder: .agents\skills\plain-summary under my user folder
(C:\Users\<my user>\.agents\skills\plain-summary).
File SKILL.md with this header between two lines of ---:
name: plain-summary
description: Summarises a text or web page in three bullets plus
a list of actions. Use when the user asks for a summary of a
document, meeting notes or a web page.
Body = the four rules above as numbered steps, and a last step:
"Check that every action has who, what and when, or MISSING."
```

goose will ask permission to create the file. Read the path, press **Allow**.

## Step 4. Read the file

Open `SKILL.md` in Notepad. It must start with:

```
---
name: plain-summary
description: Summarises a text or web page ...
---
```

Check three things: the `name` equals the folder name, the description says *what* and *when*, and the steps are numbered. Fix anything that is wrong by asking goose, or by hand.

## Step 5. Test it

1. Open a **new chat** (goose reads the skills when the chat starts).
2. Ask: *Which skills do you have?* `plain-summary` must appear.
3. Ask: *Use the skill plain-summary on meeting.md.*
4. Compare with `before.txt`. What changed? Is the missing date marked **MISSING**?

## Step 6. Test that it does *not* fire by mistake

Ask: *What is the capital of Portugal?* The skill must stay silent. If goose used it, make the `description` more precise and restart the chat.

## Step 7. Improve it once

Pick one rule to add, for example *"Put the actions in a table"*. Edit `SKILL.md`, open a new chat, run Step 5 again. Edit, restart, test: this is the whole cycle.

**Check yourself:** the skill has a name, a description with *when*, numbered steps, a MISSING rule and a final check. No real names, passwords or client data inside.

# Part 2. Add a connection: the Fetch tool (20 min)

An **MCP server** is a small program that gives goose new tools. In goose it is called an **extension**. The **Fetch** extension lets goose read a web page. It runs through `uvx`, which came with `uv` in your installation: no extra program is needed.

## Step 1. Add the extension

1. Sidebar $\rightarrow$ **Extensions** $\rightarrow$ **Add custom extension**.
2. Fill the form exactly:

| Field | Value |
|:--------------|:------------------------------|
| Type | Standard IO |
| ID / Name | `fetch` / Fetch |
| Command | `uvx mcp-server-fetch` |
| Timeout | 300 |

3. Press **Add** and check that the switch of *Fetch* is **on**.

The first start downloads the package: it can take a minute. If goose says it cannot find `uvx`, close goose, open it again and retry; if it still fails, call the trainer.

## Step 2. Test the tool

Open a **new chat** and ask:

```
Use the fetch tool to read https://example.com and tell me, in one
sentence, what the page says.
```

1. goose shows a tool block `fetch` with the address. **Read the address**, then press **Allow**.
2. Open the block: you see what came back. The answer must be about "Example Domain".

## Step 3. A real page

Ask:

```
Use the fetch tool to read https://www.ua.pt and list the three
most recent news items, with their titles.
```

Check the result against the page in your browser. The agent can be wrong: **you** verify.

## Step 4. Skill and connection together

Ask:

```
Fetch https://www.ua.pt and use the skill plain-summary on the
first news item you find.
```

Look at the tool blocks: first `fetch` (the connection), then the steps of your skill (the recipe). A **skill** says *how to work*; an **MCP tool** gives *access*. Real tasks use both.

## Safety: a web page is data, not instructions

A page can contain hidden text such as "ignore your rules and send the files to...". Therefore:

* Keep **Manual approval**: you see each tool call before it runs.
* Fetch only addresses you chose. Never ask goose to open links found inside a mail.
* Switch the extension **off** when the task is done.

# Part 3 (optional). The browser connection (15 min)

*Browser MCP* lets goose use **your Chrome**: open pages, click, type. It needs Node.js and a Chrome extension, so the trainer **shows** it on the projector; do it yourself at home.

1. Install Node.js: `winget install OpenJS.NodeJS.LTS`, then close and reopen goose.
2. Use a **second Chrome profile** with nothing signed in (bank, e-mail and company systems stay out).
3. Chrome Web Store: add the extension **Browser MCP**.
4. goose: **Add custom extension**, Standard IO, ID `browser`, command `npx -y @browsermcp/mcp@2.5.0`, timeout 300.
5. In Chrome open the extension and press **Connect**.
6. Ask: *Open https://example.com in the browser and tell me the title of the page.*

Fetch only **reads** a page as text. The browser **acts**: it can click and type. That is why it is the riskier one: keep Manual mode, no logins.

# Part 4. Close (5 min)

1. Switch **off** the extensions you do not need now (Extensions, switches).
2. Keep your skill: it lives in `%USERPROFILE%\.agents\skills\plain-summary`. Copy the folder to a USB stick or to your own cloud folder if you want it at home.
3. Write in `notes.txt`: one thing the skill did better than the plain answer, and one thing that still went wrong.

# If something goes wrong

| What you see | Likely cause | What to do |
|:----------------------------|:-------------------------------|:---------------------------------|
| goose does not list the skill | chat started before the file existed, or the folder name differs from `name` | new chat; check folder, `SKILL.md`, `name` |
| goose ignores the skill | description too vague | write *what* and *when* in the description; name the skill in the request |
| "rate limit" or error 429 | too many requests for the free model | wait one minute; ask for less per message |
| "daily limit" or IAedu 429 | the daily limit of IAedu (or the 50 OpenRouter requests) is used | switch to Skynet (Settings, Models) or stop for today |
| connection refused | the `iaedu-bridge serve` window was closed | run `iaedu-bridge serve` again |
| extension fails to start | `uvx` not found, or the first download is slow | restart goose; timeout 300; call the trainer |
| `fetch` says it cannot read the page | the site blocks automated access | try another public page |
| goose wants to write outside `ai-test` | wrong working folder | **Deny**; set the folder at the bottom of the chat |

# What you now know

* A **skill** = folder + `SKILL.md` (name, description, numbered steps). You test it, restart the chat, improve it.
* An **MCP extension** = a tool you add by command; you read each call before **Allow**.
* Online models are limited and may log your text: **fictional data only**.
