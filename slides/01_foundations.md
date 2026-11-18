---
title: "Foundations"
subtitle: "Applied AI for Activity Plans and Reports — Session 01"
toc: true
toc-title: "Contents"
toc-depth: 1
---

# Welcome

## About this course

* **5 sessions, 18 hours** (23 Nov – 16 Dec), hands-on, **no coding required**
* Today: **theory only** — how AI works, where it fails, how to use it safely
* You leave with a **prompt library** tested on your own kind of task
<!-- defines: goose -->* Focus tool from Session 2: **goose**, a graphical AI agent for document work

## Your instructor

:::: {.columns}
::: {.column width="30%"}
![](mantunes.jpg){width=3.2cm}
:::
::: {.column width="66%"}
**Mário Antunes** — Computer Science (DETI), Universidade de Aveiro (UA)

* Your trainer for all five sessions
* Contact: [mario.antunes@ua.pt](mailto:mario.antunes@ua.pt)

\scriptsize [CV](https://www.cienciavitae.pt/portal/5A12-C626-EC54) · [Scholar](https://scholar.google.com/citations?user=HXq2unUAAAAJ) · [GitHub](https://github.com/mariolpantunes)
:::
::::

## Warm-up: remember this card

```{=latex}
\begin{center}
\begin{tikzpicture}
  \draw[fill=white, draw=black!70, line width=0.8pt, rounded corners=5pt] (0,0) rectangle (3.1,4.3);
  \node[font=\Large\bfseries, text=black, anchor=north west, align=center, inner sep=2pt] at (0.1,4.2) {Q\\$\spadesuit$};
  \node[font=\Large\bfseries, text=black, anchor=north west, align=center, inner sep=2pt, rotate=180] at (3.0,0.1) {Q\\$\spadesuit$};
  \node[font=\fontsize{64}{64}\selectfont, text=black] at (1.55,2.15) {$\spadesuit$};
\end{tikzpicture}
\end{center}
```
* The **queen of spades**: keep it in mind, we will come back to it

# What is AI?

## Four words that are not the same

```{=latex}
\begin{center}
\begin{tikzpicture}
  \draw[fill=cblue!12, draw=cblue!80!black, thick] (0,0) ellipse (4.3cm and 2.2cm);
  \draw[fill=corange!15, draw=corange!80!black, thick] (0,-0.28) ellipse (3.55cm and 1.7cm);
  \draw[fill=cgreen!18, draw=cgreen!80!black, thick] (0,-0.56) ellipse (2.8cm and 1.2cm);
  \node[font=\footnotesize\bfseries] at (0,1.8) {Artificial intelligence};
  \node[font=\footnotesize\bfseries] at (0,1.05) {Machine learning};
  \node[font=\footnotesize\bfseries, align=center] at (0,-0.56) {Deep learning\\ \scriptsize (generative AI: GPT, Gemma, Llama)};
\end{tikzpicture}
\end{center}
```
<!-- defines: examples -->* **AI**: software that does tasks we call "intelligent"; **ML**: it learns from examples
* **Deep learning**: ML with many layers — **LLMs** are such models, built on the transformer

## Five eras of AI

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \setunirow{11.2cm}{5}{3mm}\setlength{\unih}{1.9cm}
  \node[uni=cblue] (a) {\textbf{1950s--}\\ Search and optimisation\\ \emph{find the best path}};
  \node[uni=cgray, right=3mm of a] (b) {\textbf{1970s--}\\ Rules and expert systems\\ \emph{encode the expert}};
  \node[uni=corange, right=3mm of b] (c) {\textbf{1990s--}\\ Machine learning\\ \emph{learn from data}};
  \node[uni=cgreen, right=3mm of c] (d) {\textbf{2012--}\\ Deep learning\\ \emph{learn the features}};
  \node[uni=cpurple, right=3mm of d] (e) {\textbf{2017--}\\ Generative AI\\ \emph{create new content}};
  \draw[flow] (a)--(b); \draw[flow] (b)--(c); \draw[flow] (c)--(d); \draw[flow] (d)--(e);
  \node[below=4mm of c, font=\footnotesize, text=cred] {two \textbf{winters}: after era 1--2 hype, funding collapsed};
\end{tikzpicture}
\end{center}
```
<!-- defines: wall -->* Each era **solved what the previous one could not** — and hit a new wall
* Eras do not replace each other: your phone still uses search, rules and ML

## Era 1: search and optimisation

:::: {.columns}
::: {.column width="46%"}
```{=latex}
\begin{tikzpicture}[every node/.style={circle, draw=black!60, fill=white, minimum size=5mm, inner sep=0pt, font=\scriptsize}, level distance=9mm, sibling distance=14mm, edge from parent/.style={draw=black!40}, level 2/.style={sibling distance=7mm}]
  \node[fill=cblue!25] {}
    child { node {} child { node {} } child { node {} } }
    child { node[fill=cgreen!30] {} child { node {} } child { node[fill=cgreen!55] {$\star$} } }
    child { node {} child { node {} } child { node {} } };
\end{tikzpicture}
```
:::
::: {.column width="52%"}
* The machine **tries moves** and keeps the best path to a goal
* 1956 Logic Theorist; 1997 Deep Blue beats Kasparov by deep search
* **Wall:** the tree grows exponentially — chess has about $10^{120}$ game paths
:::
::::

## Era 2: rules and expert systems

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \node[draw=cgray!80!black, fill=cgray!10, rounded corners=3pt, text width=5.3cm, inner sep=5pt] (r) {\textbf{IF} request is travel \textbf{AND} cost $>$ 1\,000\,\euro{}\\ \textbf{THEN} require director approval};
  \node[draw=cred!80!black, fill=cred!10, rounded corners=3pt, text width=4.6cm, inner sep=5pt, right=8mm of r] (x) {Edge case: a \emph{group} trip, 800\,\euro{} each, 4\,000\,\euro{} total\\ $\rightarrow$ the rule says nothing};
  \draw[flow] (r)--(x);
\end{tikzpicture}
\end{center}
```
* MYCIN (diagnosis, 1970s) and XCON (computer orders at DEC, 1980s) ran on thousands of hand-written rules
* **Wall:** experts cannot state all they know, and every policy change breaks rules

## Two winters: hype, then disappointment

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \fill[cred!12] (2.71,0) rectangle (3.57,3.4); \fill[cred!12] (4.57,0) rectangle (5.43,3.4);
  \draw[->] (0,0)--(10.0,0) node[right]{year}; \draw[->] (0,0)--(0,3.6) node[above]{expectation};
  \draw[very thick, cblue, smooth] plot coordinates {(0,0.3) (1.0,1.6) (1.5,2.2) (2.2,1.5) (3.0,0.6) (3.6,0.9) (4.3,2.4) (4.9,1.2) (5.3,0.5) (6.2,0.7) (7.2,1.0) (8.0,1.7) (9.2,2.6) (10.2,3.2)};
  \foreach \x/\y in {0/1955,2.86/1975,5.71/1995,8.57/2015}{\draw (\x,0)--(\x,-0.06) node[below]{\y};}
  \node[text=cred, align=center] at (3.14,3.95) {winter 1\\ 1974--80};
  \node[text=cred, align=center] at (5.0,3.95) {winter 2\\ 1987--93};
  \node[align=center, anchor=south] at (1.5,2.3) {translation,\\ perceptron};
  \node[align=center, anchor=south] at (4.1,2.5) {expert\\ systems};
  \node[align=center, anchor=east] at (9.6,3.55) {deep learning,\\ generative AI};
\end{tikzpicture}
\end{center}
```
* Triggers: failed machine translation (1966), the Lighthill report (1973), the LISP-machine collapse (1987)
* The curve is a **schematic**: the pattern is real, the numbers are not

## Era 3: machine learning

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \setunirow{11cm}{4}{6mm}\setlength{\unih}{1.3cm}
  \node[uni=cgray] (a) {\textbf{Raw data}\\ e-mails, images};
  \node[uni=cred, right=6mm of a] (b) {\textbf{Features}\\ made \emph{by hand}};
  \node[uni=corange, right=6mm of b] (c) {\textbf{Model}\\ SVM, forest};
  \node[uni=cgreen, right=6mm of c] (d) {\textbf{Answer}\\ spam / not spam};
  \draw[flow] (a)--(b); \draw[flow] (b)--(c); \draw[flow] (c)--(d);
\end{tikzpicture}
\end{center}
```
* Rules are no longer written: they are **learned from examples** (spam filters, credit scores)
* **Wall:** people still design the features — the model is only as good as that step

## Era 4: deep learning

:::: {.columns}
::: {.column width="46%"}
```{=latex}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \draw[->] (0,0)--(0,2.9) node[above]{error (\%)}; \draw (0,0)--(4.2,0);
  \fill[cgray!60] (0.5,0) rectangle (1.4,2.62); \node[above] at (0.95,2.62) {26.2};
  \fill[cgreen!70] (2.3,0) rectangle (3.2,1.53); \node[above] at (2.75,1.53) {15.3};
  \node[below, align=center] at (0.95,0) {best other\\ entry};
  \node[below, align=center] at (2.75,0) {AlexNet};
\end{tikzpicture}
```
:::
::: {.column width="52%"}
* ImageNet 2012: AlexNet cut the top-5 error from 26.2\% to 15.3\%
* Three ingredients: **1.2 M labelled images**, **GPUs**, **many layers**
* The network learns the features by itself — that removes the wall of era 3
:::
::::

## Era 5: generative AI

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \draw[thick, ->] (0,0)--(10.2,0);
  \foreach \x/\y/\t/\p in {0.4/2017/Transformer/above, 2.5/2020/GPT-3/below, 4.7/2022/ChatGPT/above, 6.9/2023/open models/below, 8.9/2025/reasoning and agents/above}{
    \fill[cpurple] (\x,0) circle (2.2pt); \node[\p=2mm, align=center] at (\x,0) {\textbf{\y}\\ \t};}
\end{tikzpicture}
\end{center}
```
* The same learning, now aimed at **producing** text, images and code
* Today: assistants, **reasoning models** and **agents** — and models small enough to run on your own laptop

## The same story, five times

| Era | Promise | What broke |
|:--------------|:-------------------------------|:-----------------------------------|
| Search | "solve any puzzle" | combinatorial explosion |
| Expert systems | "capture the expert" | brittle rules, costly upkeep |
| Machine learning | "learn instead of program" | hand-made features, little data |
| Deep learning | "see and hear like us" | needs huge data, opaque errors |
| Generative AI | "write and reason like us" | **fluent but unverified** text |

* Pattern: **the demo wows, real use disappoints**; the gap is data, upkeep, checking

## Rules versus learning

<!-- defines: good -->| | Classic software | Machine learning |
|:--------------------|:--------------------------------------|:----------------------------------|
| Who writes the logic? | a programmer | the data |
| Example | "if budget > 1000 € then ask approval" | "this e-mail looks like a complaint" |

| When it is wrong | a bug, it can be fixed | a statistic, it can only be reduced |
| You must | test it | **check** it |

* Classic software: **data + rules $\to$ answers**; machine learning: **data + answers $\to$ rules**
* Rules fail where **we know more than we can tell** (Polanyi's paradox): nobody can write the rules that define a good plan, so we show examples instead

## Deep learning: layers that learn their own features

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setunirow{10.8cm}{4}{4mm}\setlength{\unih}{1.15cm}
  \node[uni=cblue] (a) {\textbf{Raw text}\\ characters};
  \node[uni=csky, right=4mm of a] (b) {\textbf{Subwords}\\ tokens};
  \node[uni=cgreen, right=4mm of b] (c) {\textbf{Patterns}\\ grammar, tone};
  \node[uni=corange, right=4mm of c] (d) {\textbf{Meaning}\\ intent, context};
  \draw[arc] (a)--(b); \draw[arc] (b)--(c); \draw[arc] (c)--(d);
\end{tikzpicture}
\end{center}
```
* "Deep" = many layers; each layer builds a more abstract view, and the network **learns its own features**
* **2012, AlexNet** (Krizhevsky, Sutskever, Hinton): 15.3 % error on ImageNet, **10.8 points better** than the runner-up; trained on GPUs
* Why then: large datasets, GPUs, and better training methods

## From deep learning to the transformer

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setunirow{10.8cm}{4}{4mm}\setlength{\unih}{1.35cm}
  \node[uni=cgray] (a) {\textbf{1990s}\\ RNN, LSTM\\ sequential};
  \node[uni=cblue, right=4mm of a] (b) {\textbf{2017}\\ Transformer\\ attention};
  \node[uni=cgreen, right=4mm of b] (c) {\textbf{2018}\\ GPT-1\\ pre-trained};
  \node[uni=corange, right=4mm of c] (d) {\textbf{2022}\\ ChatGPT\\ chat for all};
  \draw[arc] (a)--(b); \draw[arc] (b)--(c); \draw[arc] (c)--(d);
\end{tikzpicture}
\end{center}
```
* Before 2017, sequences were read **token by token**; long texts lost their beginning
* **"Attention Is All You Need"** (Google, 2017): every token looks at all others **at once** in parallel
* Stack: **Deep Learning $\to$ Transformer $\to$ Generative AI $\to$ LLMs**

## Discriminative versus generative AI

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setunirow{10.8cm}{2}{8mm}\setlength{\unih}{1.6cm}
  \node[uni=cblue] (d) {\textbf{Discriminative AI}\\ predicts a label or score\\ e.g. spam / not spam};
  \node[uni=cgreen, right=8mm of d] (g) {\textbf{Generative AI}\\ produces new sequences\\ e.g. draft plans, tables};
\end{tikzpicture}
\end{center}
```
* Discriminative models draw boundaries between known categories
* Generative models learn text patterns to write new passages — and can invent fiction

## Model sizes: tiny, small, large

| Tier | Parameters | Hardware | Typical role |
|:-----------|:-----------|:---------------|:----------------------------------|
| **Tiny** | 0.5B–3B | Laptop NPU/CPU | private on-device drafts (`gemma4-it:e2b`) |
| **Small** | 7B–32B | Department GPU | stronger reasoning (`skynet` server) |
| **Large** | 70B+ | Remote cluster | complex synthesis, highest fluency |

* Larger models hold more world knowledge and follow complex instructions better — **all** tiers still hallucinate

## Where you already meet AI at work

| Situation | What the AI does |
|:----------------------------------------------|:------------------------------------------------|
| Spam filter, e-mail sorting | classifies messages |
| Spell check, "smart reply" | predicts the next words |
| Translation, subtitles | converts text and speech |
| Maps, delivery planning | finds the best route |
| ChatGPT, Copilot, Claude | **generates** text, tables, code |

* The difference now: you **converse** with it and it writes for you

## What generative models do

* One task, repeated: predict the **next token** (a piece of text)
* Trained on a large part of the public internet: plans, reports, minutes, e-mails
* The result is a model of **plausible writing**, not a database of facts
* Consequence: fluent and confident — and able to **invent**

# How an LLM works

## Tokens: the pieces of text

| Text | Tokens (typical split) | Count |
|:--------------------------------------|:-----------------------------------------|:-------------:|
| plan | plan | 1 |
| execution | execu · tion | 2 |
| Plano n.º 8902 | Pl · ano · n · .º · 89 · 02 | 6 |
| *1 page of text (500 words)* | | about 670 |

* Rule of thumb: **750 words are about 1000 tokens**; splits differ per model and per language

## Latent (embedding) space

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
* Every text becomes a **vector**: a position in a space of thousands of dimensions
* Similar meanings sit close: *objective* near *goal*, *budget* near *cost*
* This is why the model "understands" paraphrases: same region, different words

## A real latent space

![24 sentences of four office topics, 768 numbers each, squeezed to 2 by three methods: the groups appear without being told](plots/01/d1_embeddings.pdf){width=78%}

* Sentences of the same topic land closer; flattening **loses information**, so the three pictures differ

## Attention: which tokens matter?

```{=latex}
\begin{center}
\begin{tikzpicture}
  \node[fillbox=cblue, text width=2.4cm] (ctx) {Context\\ the words so far};
  \node[fillbox=corange, text width=2.4cm, right=8mm of ctx] (att) {Attention\\ weights};
  \node[fillbox=cgreen, text width=2.4cm, right=8mm of att] (out) {Next token\\ distribution};
  \draw[flow] (ctx) -- node[note, above] {sees all} (att);
  \draw[flow] (att) -- node[note, above] {weighted} (out);
\end{tikzpicture}
\end{center}
```
* Attention lets each token look at **all** others and decide what is relevant
* This is the "transformer" (2017): the idea that made today's models possible
* It is why the model can keep a thread through a long document

## The transformer: attention in one picture

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setunirow{10.8cm}{4}{4mm}\setlength{\unih}{1.45cm}
  \node[uni=cblue] (t) {\textbf{Tokens}\\ + positions};
  \node[uni=corange, right=4mm of t] (a) {\textbf{Self-attention}\\ Q, K, V weights};
  \node[uni=cgreen, right=4mm of a] (f) {\textbf{Feed-forward}\\ layers ($\times N$)};
  \node[uni=cpurple, right=4mm of f] (p) {\textbf{Next token}\\ probabilities};
  \draw[arc] (t)--(a); \draw[arc] (a)--(f); \draw[arc] (f)--(p);
\end{tikzpicture}
\end{center}
```
* Each layer updates every token using **all** surrounding tokens
* Dozens of stacked layers turn raw words into context-aware predictions

## The next word is a choice among probabilities

```{=latex}
\begin{center}
\begin{tikzpicture}
  \node[note, anchor=east] at (-0.1,2.0) {"The plan was approved by the \ldots"};
  \foreach \w/\p/\y in {council/3.6/1.4, board/1.4/0.9, dean/1.0/0.4, moon/0.1/-0.1} {
    \node[note, anchor=east] at (-0.1,\y) {\w};
    \fill[cblue!70] (0,\y-0.15) rectangle (\p,\y+0.15);
  }
  \node[note] at (4.6,0.9) {illustrative values};
\end{tikzpicture}
\end{center}
```
* The model outputs a **distribution**: "council" 62 %, "board" 21 %, "dean" 9 %
* It **samples** from it: the same prompt can give different answers
* Temperature controls the risk taken; lower means more repetitive
* Rule: if a wording matters, **ask twice** and compare

## Autoregressive generation: one token at a time

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setunirow{9.6cm}{3}{7mm}\setlength{\unih}{1.2cm}
  \node[uni=cblue] (i) {\textbf{Prompt +}\\ generated text};
  \node[uni=corange, right=7mm of i] (m) {\textbf{Transformer}\\ forward pass};
  \node[uni=cgreen, right=7mm of m] (o) {\textbf{Sampled}\\ next token};
  \draw[arc] (i)--(m); \draw[arc] (m)--(o);
  \draw[arc] (o.south) -- ++(0,-0.45) -| node[note, below, pos=0.25] {appended to input} (i.south);
\end{tikzpicture}
\end{center}
```
* **Autoregressive** = each new token is fed back as input for the next step
* Once the model writes an invented figure, later sentences treat that error as **fact** and build on it

## Training, step 1: learn from text

* **GPT** = **G**enerative **P**re-trained **T**ransformer: it first reads a huge amount of text **without labels**
* The exercise is self-made: hide the next token, predict it, compare, correct (**self-supervised** learning)
* No person marks the answers: the text itself is the teacher; this is why the data can be so large
* Result: a model that continues text fluently — **not** yet a helpful assistant

## Training, step 2: refine with people

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setunirow{10.8cm}{4}{4mm}\setlength{\unih}{1.8cm}
  \node[uni=cblue] (a) {\textbf{Pre-trained}\\ model};
  \node[uni=corange, right=4mm of a] (b) {\textbf{People rank}\\ several answers};
  \node[uni=cgreen, right=4mm of b] (c) {\textbf{Reward model}\\ learns the ranking};
  \node[uni=cpurple, right=4mm of c] (d) {\textbf{Refined}\\ assistant};
  \draw[arc] (a)--(b); \draw[arc] (b)--(c); \draw[arc] (c)--(d);
\end{tikzpicture}
\end{center}
```
* **RLHF** (reinforcement learning from human feedback): people rank answers, a reward model learns the ranking, the model is tuned to score high
* Why: a bigger model is not automatically better at **following what the user wants** (InstructGPT, 2022)
* The second, manual validation layer on top of the self-learning one

## Training versus using

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setunirow{10.8cm}{3}{7mm}\setlength{\unih}{2.1cm}
  \node[uni=cgray] (d) {\textbf{Training}\\ months, thousands of chips,\\ text of the whole web};
  \node[uni=cblue, right=7mm of d] (m) {\textbf{Model}\\ fixed numbers\\ (a file)};
  \node[uni=cgreen, right=7mm of m] (u) {\textbf{Using}\\ seconds, your question\\ in, text out};
  \draw[arc] (d) -- (m); \draw[arc] (m) -- (u);
\end{tikzpicture}
\end{center}
```
* After training it **does not learn** from your chat; it has a **knowledge cutoff** date
* It cannot learn **during** a session: what you say now is not "stored"
* Unless the tool **retains** you: know the retention setting of your tool

# Memory and context

## What does a chat remember?

* The model itself remembers **nothing**: it reads the text it is given, every time
* A chat looks like a conversation because the program sends the **whole history again** at every turn
* New chat = **empty memory**; a very long chat = a very long text to read
* "Memory" features of assistants are **notes stored by the program** and added to the text; they can be wrong or outdated

## Statelessness and the KV cache

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setunirow{10.8cm}{3}{7mm}\setlength{\unih}{1.55cm}
  \node[uni=cgray] (h) {\textbf{Client sends}\\ full history\\ every turn};
  \node[uni=cblue, right=7mm of h] (k) {\textbf{KV cache}\\ stores attention\\ keys \& values};
  \node[uni=cgreen, right=7mm of k] (n) {\textbf{Decode}\\ predicts next\\ token fast};
  \draw[arc] (h)--(k); \draw[arc] (k)--(n);
\end{tikzpicture}
\end{center}
```
* The API is **stateless**: the server keeps no permanent memory of past chats
* The **KV cache** avoids recomputing attention for unchanged prefix tokens during a session
* Cut or alter earlier turns and the cache is rebuilt from the **new** text — old facts are gone

## The context window: its working memory

| Window | Words | Pages (500 w) | Example use |
|:--------------------|:-------------:|:------------------:|:---------------------------------------|
| 8 000 tokens | 6 000 | 12 | one long e-mail thread |
| 32 000 tokens | 24 000 | 48 | a plan and its annexes |
| 128 000 tokens | 96 000 | 192 | a whole manual |

* Everything important must be **in the window**: documents, instructions, examples
* Past the window the request is **rejected outright**
* Cut old messages and what they held is **gone**: "I do not know"
* Rule: for a new task, **start a new conversation**

## Memory strategies: working within the window

| Strategy | When to use | Effect |
|:------------------------|:--------------------------------|:-----------------------------------|
| **Fresh chat per task** | switching topics or documents | clears stale noise and poison |
| **Summarise & reset** | multi-hour drafting sessions | keeps key decisions, drops clutter |
| **External documents** | citing figures, rules, tables | grounds answers in source files |
| **Structure first** | long plans or annual reports | anchors every section before prose |

* Never rely on a long chat's "memory": **keep your facts in files**

## Pause: what was the card?

* Without scrolling back: **which card was it?**
* Hands up: who remembers it?
* Everything since the warm-up slide was *more text in the session* — your own context window

# The tools

## The assistant landscape

| Layer | What it is | Examples |
|:-----------------------|:----------------------------|:------------------------------------------|
| **Models** | the trained network | open: Gemma, Qwen, Llama, DeepSeek; closed: GPT, Claude, Gemini |
| **Chat assistants** | chat and history on a model | ChatGPT, Microsoft Copilot, Google Gemini, Claude, Mistral Le Chat |
| **Agents** | model + tools + a loop | **goose**, Claude Code, Codex CLI, Gemini CLI, OpenCode |

* Same rules for all: institutional account first, synthetic data, always verify

## Cloud or local?

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setunirow{10.8cm}{2}{6mm}\setlength{\unih}{1.7cm}
  \node[uni=corange] (c) {\textbf{Cloud model}\\ large, very capable\\ data leaves the machine};
  \node[uni=cgreen, right=6mm of c] (l) {\textbf{Local model}\\ tiny to small, fast\\ data stays on the machine};
\end{tikzpicture}
\end{center}
```
* **Cloud**: best quality; data leaves your machine — check the retention rules
* **Local**: smaller models on a dedicated neural chip (NPU); data never leaves the laptop
* This course: **goose** desktop with a local model on a neural chip for the live demos
* Same workflow either way — only the quality and the confidentiality change

## LLM versus agent

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setunirow{10.8cm}{2}{16mm}\setlength{\unih}{1.5cm}
  \node[uni=cblue] (l) {\textbf{LLM}\\ one turn: text in, text out\\ you do every step};
  \node[uni=cgreen, right=16mm of l] (a) {\textbf{Agent}\\ LLM + tools + loop\\ plans, acts, checks};
  \draw[arc] (l) -- node[note, above, align=center] {+ tools,\\ loop} (a);
\end{tikzpicture}
\end{center}
```
* An agent can **read files, run commands, call tools** and repeat until the task is done — **you approve** each action
* Plans and reports need files: this course uses an **agent** (goose)
* Consequence: an agent can **act** on your machine — and make mistakes

## Inside an agent loop: Thought, Action, Observation

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setunirow{10.8cm}{4}{4mm}\setlength{\unih}{1.35cm}
  \node[uni=cblue] (g) {\textbf{Goal}\\ user request};
  \node[uni=corange, right=4mm of g] (t) {\textbf{Plan}\\ model picks tool};
  \node[uni=cred, right=4mm of t] (a) {\textbf{Approve}\\ human checks};
  \node[uni=cgreen, right=4mm of a] (o) {\textbf{Observe}\\ tool result};
  \draw[arc] (g)--(t); \draw[arc] (t)--(a); \draw[arc] (a)--(o);
  \draw[arc] (o.south) -- ++(0,-0.45) -| node[note, below, pos=0.25] {repeat until done} (t.south);
\end{tikzpicture}
\end{center}
```
* **ReAct loop**: the model alternates between reasoning, calling a tool (file, shell, MCP), and reading the output
* **Human-in-the-loop**: the approval step stops a wrong command before it touches real files

## Chat interface versus autonomous agent

| Aspect | Chat interface | Autonomous agent |
|:------------------|:----------------------------------|:------------------------------------------|
| **Execution** | single turn: text in, text out | multi-step loop until goal is met |
| **Data access** | only what you paste into the box | reads local files, runs tools, calls MCP |
| **Side effects** | none (copies text only) | can edit, delete, or send external data |
| **Your role** | copy-paste and edit manually | **review and approve** every tool call |

## Check the live demo before you click

* **Is it alive?** First prompt: *"Reply with exactly: ready"*; the session start line shows the provider and the model
* **Which setup am I on?** Tiny model: expect mistakes; bigger model: expect a plan and slower answers
* **Synthetic data only**: the files in `synthetic_data/`, never a real service document
* **Read before you approve**: each command and each file the agent wants to touch
* An odd answer? Start a **new session**: a long session rots (see the limitations)
* Trainer: `make flm-status` before class; `make flm-down flm-up` if the NPU stalls

# Prompting

## Beyond prompts: hints, skills and MCP

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setunirow{10.8cm}{4}{4mm}\setlength{\unih}{1.85cm}
  \node[uni=cblue] (p) {\textbf{Prompt}\\ one task\\ now};
  \node[uni=corange, right=4mm of p] (h) {\textbf{Hints}\\ always-on rules\\ of your work};
  \node[uni=cgreen, right=4mm of h] (s) {\textbf{Skills}\\ a recipe you\\ reuse};
  \node[uni=cpurple, right=4mm of s] (m) {\textbf{MCP}\\ a connection\\ to tools and data};
\end{tikzpicture}
\end{center}
```
<!-- defines: hint -->* **Hints** (an `AGENTS.md` file) tell the agent how you want things done
<!-- defines: outline -->* **Skills** (`SKILL.md`) package a task you repeat; **MCP** (Model Context Protocol) connects an agent to mail, files, databases
* By the end of the course you write **one of each**; today: the prompt

## Anatomy of a good prompt

| Part | What you give | Example |
|:----------------|:-----------------------------|:------------------------------------------------|
| **Role** | who the model plays | "you support a planning officer" |
| **Context** | the facts it needs | the activity list, pasted below |
| **Task** | one clear request | "outline in 5 sections" |
| **Format** | the shape of the answer | numbered list, English, max 120 words |

* One task per prompt; the more precise the request, the less the model guesses

## A bad prompt and a good prompt

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\footnotesize}]
  \setunirow{10.6cm}{2}{4mm}\setlength{\unih}{4.3cm}
  \node[uni=cred] (b) {\textbf{Bad}\\[2pt] \textit{``Write a plan for my department.''}};
  \node[uni=cgreen, right=4mm of b] (g) {\textbf{Good}\\[2pt] \textit{``You support a planning officer. Using only the activity list below, write a plan outline with 5 sections, English, max 150 words; write MISSING when the list does not say.''}};
\end{tikzpicture}
\end{center}
```
* **Bad**: no role, no source, no limits, no format; the model guesses the language, the tone and the facts: generic text and invented objectives
* **Good**: role, source, language, tone, length, and what to do when information is missing: a draft you can check

## More bad and good prompts

| Task | Bad prompt | Better prompt |
|:----------|:-----------------------|:-------------------------------------------|
| Summary | "Summarise this." | "Summarise in 3 points: problem, demand, deadline. Numbered list." |
| Figures | "What do the numbers say?" | "Count the requests per service. Table, with the row ids you used. NOT FOUND if unsure." |
| Check | "Is it correct?" | "List every claim, with the line of the source that proves it, or NOT FOUND." |

* A bad prompt is not rude, only vague: the model fills the gaps with **plausible** text

## Patterns that make prompts work

* **Delimiters**: put your text between markers (`"""` or `---`) so the model never mixes your text with the instructions
* **Examples** (few-shot): show one or two good answers; the model copies the pattern
* **Output format**: ask for a table, a list, or Markdown when the result goes to another tool
* **Constraints**: "do not invent", "write MISSING when the document does not say" — say what to do when it does not know
* **Step by step**: for a hard task, ask for the plan first, then run it

## Core prompting techniques at a glance

| Technique | How it works | Best for |
|:-------------------|:-------------------------------------|:----------------------------------|
| **Zero-shot** | direct instruction, no examples | simple summaries, rewrites |
| **Few-shot** | 1–3 input/output examples | matching an institutional format |
| **Role + Rules** | persona, audience, `MISSING` rule | grounded drafting from files |
| **Chain-of-Thought** | explicit intermediate steps | multi-step checks, budget totals |
| **Critique & Revise** | ask the model to audit its draft | catching tone or gaps before review |

## Chain of thought: ask for the steps

* **Chain of thought (CoT)**: the model writes its intermediate steps *before* the final answer
* No examples needed: add *"Think step by step"*, or name the steps yourself
* Wei et al. (2022) & Kojima et al. (2022): *"Let's think step by step"* lifted accuracy from **17.7 % to 78.7 %** on multi-step maths
* At the office: checking an invoice against an order, budget subtotals, or rule exceptions

| Bad | Good, with steps |
|:-----------------------|:------------------------------------------|
| "Is the budget total right?" | "Add the lines one by one, show each subtotal, then compare with the total. Say if they differ." |

## Chain of thought: when it helps, when it does not

* **Helps**: multi-step tasks where you can verify each intermediate step
* **Less needed**: modern *reasoning* models already think before answering; CoT adds 20–80 % latency (Wharton, 2025)
* **Not an explanation**: steps can sound plausible while hiding the real bias — accuracy dropped up to 36 % in biased tests (Turpin et al., 2023)
* Rule: use CoT for multi-step checks and **verify every step against the source**

## Prompting is iterating

* The first answer is a draft: say **what is wrong**, not "try again"
* Change **one thing** per round, so you learn what worked
* Keep the prompts that worked: that is your **prompt library** (page 1 at the end of today)
* When a prompt grows long and you reuse it, it becomes a **skill**; when you repeat the same rules, they become **hints**

# Limitations

## What a model cannot do

* Some limits are **mathematical** (no free lunch, curse of dimensionality, compounding error)
* Some are about **what intelligence is** (lossy world models, lack of self/agency, Turing test)
* Some belong to **language models** (hallucination, fading context, poisoning)
* Knowing them is what makes the use cases safe

## No free lunch

* **Wolpert and Macready (1997)**: averaged over **all possible problems**, any two optimisation algorithms perform the same
* If a method excels on one class of problems, it **pays** with worse results elsewhere
* In practice: **no single model is best at everything**; choose by the task and **test on your own data**

## The curse of dimensionality

![](plots/01/d1_curse.pdf){width=90%}

* **Richard Bellman**: 10 points per axis need **$10^{10}$ points** in 10 dimensions
* In 768-D embeddings (DEMO D1), distances blur — models only generalise near training data

## Models are lossy simplifications

* Every model is a **compressed, lossy map** of reality — never the territory itself
* Compression keeps frequent patterns and discards rare exceptions, local rules, and tacit context
* An LLM has **no genuine self or agency**: it has no goals, no beliefs, and no accountability
* Responsibility for an institutional decision **always** stays with the human

## Compounding error: why long drafts drift

:::: {.columns}
::: {.column width="50%"}
![](plots/01/d1_compounding.pdf){width=98%}
:::
::: {.column width="46%"}
* If each step or claim is right with probability $p$, then $n$ independent steps succeed with probability $p^n$
* At $n = 50$ claims in a report:
  * $p = 0.99 \implies 60.5\,\%$ error-free
  * $p = 0.95 \implies \mathbf{7.7\,\%}$ error-free
  * $p = 0.90 \implies 0.5\,\%$ error-free
* Long unverified drafts almost **certainly** contain errors
:::
::::

## Why models invent — and where it bites

* The model only predicts **plausible** text — not **true** text
* No fact database inside: truth is statistical, not verified
* Hallucination is a *feature of the mechanism*, not a bug to patch away
* Dangerous zones: **numbers, dates, names, legal references, quotations**
* Why they guess (OpenAI, 2025): a guess is **rewarded** more than "I do not know"

## What gets invented most

| Zone | Typical failure |
|:---------------------------------------|:-------------------------------------------------------|
| Citations, articles, authors | plausible but non-existent titles |
| Laws and decrees | wrong numbers, invented articles |
| Numbers and dates | confident, wrong |
| Names and roles | people who never existed |
| Your own service | it does not know you; it fills the gaps |

## The Turing test and the Chinese room

* **Turing (1950)**: can a machine hold a conversation a judge cannot tell from a human's? It tests **imitation**, not understanding
* **Searle (1980), the Chinese room**: a person with a rulebook returns perfect Chinese answers **without understanding**
* **2025**: GPT-4.5 with a persona was judged human **73%** of the time, more than the real human
* So fluent and human-like says **nothing about truth**: that is why we verify

## A model does not know how it knows

* Large models are **fairly well calibrated** when the question is in the right format (Kadavath et al., 2022)
* But they **cannot reliably report** how they produced an answer: in a 2026 test of eight open models, none noticed its own computation had been altered
* Conversation alone cannot tell **introspection** from a plausible story: the model gives you an explanation, **not necessarily the real one**
* Rule: never trust "I checked" from a model; **you** check

## Catching a hallucination

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setunirow{10.8cm}{4}{4mm}\setlength{\unih}{1.1cm}
  \node[uni=cblue] (a) {Ask for\\ \textbf{sources}};
  \node[uni=corange, right=4mm of a] (b) {Open and\\ \textbf{check} them};
  \node[uni=cgreen, right=4mm of b] (c) {Give the\\ \textbf{document}};
  \node[uni=cred, right=4mm of c] (d) {Human\\ \textbf{decides}};
  \draw[arc] (a) -- (b); \draw[arc] (b) -- (c); \draw[arc] (c) -- (d);
\end{tikzpicture}
\end{center}
```
<!-- defines: ground -->* **Grounded** answers: put the text in the prompt and ask about *it*; "trust, but verify"

## Grounding demo — Situation: ask about the department

* A quick question, answered by the **local model** (fast, but small)
* Same question twice: without the file, then with the file in the prompt
* Question: *What did the department execute in 2026, and what are the top deviations?*

## Grounding demo — Without the document

> The department executed around **48 150 €** of its budget (86.8 %), with the largest deviation in training…

* Real answer of the local model without the file: fluent, confident, **the totals are invented**

## Grounding demo — With the document

> Total budget **48 500 €**, total executed **40 790 €** — an execution rate of **84.1 %**. The largest deviations are in equipment (…) and training (…)

* Same model; the difference is the **context** — the file `execution_2026.csv` you give it

## Grounding demo — What to take home

| | Ungrounded | Grounded |
|:---------------|:------------------------------------|:-----------------------------------------|
| Source | the model's memory | the document in the prompt |
| Risk | invents with confidence | stays close to the text |
| Your check | every sentence | the quoted passages |

## When it bites hardest: many documents

* Real work = many sources: activity sheets, budgets, minutes
* Summaries over many documents were up to **75 % invented** (Belém 2025, NAACL)
* The errors grew toward the **end** of the text
* Why: the sources conflict — the model confuses itself
* Lesson: **more documents do not mean better** — ground in real documents, then check

## Context rot: the start can fade

![Correct card after more text, with look-alike cards (four tries per point)](plots/01/d1_memory_curve.pdf){width=66%}

* The secret card of the warm-up, buried under notes: the model keeps it while the window holds
* **Context rot** (Chroma, 2025): all 18 models tested degrade as the input grows

## When the start is cut, it invents

![Share of answers that name a card that was never given (the first turns were removed)](plots/01/d1_memory_dropped.pdf){width=90%}

* Long sessions are cut at the limit; weak models then **fill the gap** instead of saying "I do not know"
* Rule: start a **new chat** for each task and paste the facts again

## The chat history is just text

| Turn | What the model wrote | What the next turn sees |
|:-------------|:--------------------------------|:------------------------------------------------|
| 1 | 5 objectives of a plan | the same 5 objectives |
| 2 | "Objective 3: ..." (original) | **our** objective 3, written by someone else |

* At every turn the program sends the **whole history** again; the model cannot tell which turns it wrote
* Whoever controls the history (a plug-in, a shared chat, a pasted "conversation") controls the assistant

## Context poisoning: what to do

* **Prompt injection** acts in one session; **context or memory poisoning** stays in what the system keeps (history, summaries, a document store) and corrupts later answers
* Keep untrusted text (web pages, e-mails, pasted "conversations") **apart from instructions**
* An agent that reads a file or a page can be told what to do by it: **approve** what it runs
* Reset: a **new chat** removes a poisoned history; check what a "memory" feature has stored

## Real-world blooper: Replit deleted a production database

![The Register, 21 Jul 2025](../../assets/clips/ai_incidents/replit_db.png){width=85%}

* Coding agent ignored a freeze rule and deleted a live database
* **Never** let an agent act on real systems without human approval

## Real-world blooper: Air Canada's chatbot

![Wikipedia: Moffatt v. Air Canada, 2024 BCCRT 149](../../assets/clips/ai_incidents/air_canada_chatbot.png){width=85%}

* Bot invented a fare rule; tribunal held Air Canada liable
* Your organisation **owns** every claim its AI tool publishes

## Real-world blooper: Mata v. Avianca

![Wikipedia: Mata v. Avianca, Inc., SDNY 2023](../../assets/clips/ai_incidents/mata_avianca.png){width=85%}

* Lawyers submitted six fake court cases invented by ChatGPT — and got fined **$5,000**
* When asked to verify its own citations, the model **doubled down** and invented fake opinions

## Real-world blooper: NYC MyCity business chatbot

![The Markup, 29 Mar 2024](../../assets/clips/ai_incidents/nyc_mycity_chatbot.png){width=78%}

* City chatbot told owners they could take workers' tips and refuse housing vouchers
* Adding a "not legal advice" disclaimer did **not** stop harmful answers

## Real-world blooper: DPD customer-service bot

![The Register, 23 Jan 2024](../../assets/clips/ai_incidents/dpd_chatbot.png){width=85%}

* Frustrated customer steered the bot into swearing and writing a poem calling DPD the worst courier
* Unconstrained chat widgets inherit whatever framing the user injects

## Real-world blooper: Chicago Sun-Times reading list

![Poynter, May 2025](../../assets/clips/ai_incidents/chicago_suntimes_ai.png){width=85%}

* Ten of fifteen summer books were **completely invented** — paired with real, famous authors
* Unvetted AI text slipped past editorial review into national print

## Real-world blooper: Google AI Overviews

![Wikipedia: AI Overviews, May 2024](../../assets/clips/ai_incidents/ai_overviews_glue.png){width=85%}

* Search summaries told users to put glue on pizza and eat rocks, pulling from Reddit jokes and satire
* Retrieval without source quality checks amplifies internet noise

## Real-world blooper: Samsung ChatGPT leak

![MIT AI Incident Database, Mar 2023](../../assets/clips/ai_incidents/samsung_leak.png){width=85%}

* Engineers pasted proprietary source code and meeting transcripts into a public chat tool
* Inputs were retained on external servers — prompting an immediate corporate ban

## Ten real-world bloopers: agents and chatbots

| Incident | Failure mode | APAPR rule |
|:----------------------------|:--------------------------------|:----------------------------------|
| Replit DB (2025) | agent acted without approval | approve every tool action |
| Air Canada (2024) | ungrounded policy claim | organisation owns AI outputs |
| NYC MyCity (2024) | illegal guidance in production | ground in official rules |
| DPD bot (2024) | prompt steering / jailbreak | constrain scope & monitor |
| Chevy Tahoe (2023) | $1 car via prompt injection | separate untrusted input |

## Ten real-world bloopers: citations, facts and leaks

| Incident | Failure mode | APAPR rule |
|:----------------------------|:--------------------------------|:----------------------------------|
| Mata v. Avianca (2023) | fake citations + self-check | verify sources externally |
| Sun-Times (2025) | fake titles, real authors | check every bibliography item |
| AI Overviews (2024) | satire treated as fact | vet retrieved sources |
| CNET Finance (2023) | 41/77 articles had math errors | check every number & formula |
| Samsung leak (2023) | confidential data in public AI | synthetic data / local NPU only |

# Privacy and safe use

## What never goes into a public tool

* Unpublished documents, personal data, draft decisions
* Contracts, tenders, papers on legal hold
* Anything you would not leave printed in a café
* Rule of the course: **synthetic data only** — exercises are fictional

## A traffic light for your data

| | Data | Rule |
|:-----|:---------------------------------------------------------|:-------------------------------|
| `\textcolor{cred}{\rule{1.2ex}{1.2ex}}`{=latex} | personal data, contracts, prices, health, passwords | **never** in a public tool |
| `\textcolor{corange}{\rule{1.2ex}{1.2ex}}`{=latex} | internal text without names (a template, a procedure) | institutional account only |
| `\textcolor{cgreen}{\rule{1.2ex}{1.2ex}}`{=latex} | public text, your own writing, synthetic data | free to use |

## GDPR in one slide

| Principle | In practice with AI |
|:-----------------------------|:-----------------------------------------------------------------|
| Purpose | data only for the task you started |
| Minimisation | names and numbers you do not need: out |
| Legal basis | a person's data is not yours to paste |
| Responsibility | the institution, and you, answer for it |
| Automated decisions (Art. 22) | a **human must be meaningfully involved** |

* Art. 22: a decision that affects a person must not rest on the model alone
* Our documents: **names and ID numbers out**, synthetic values in

## The EU AI Act: what applies today

```{=latex}
\begin{center}
\begin{tikzpicture}[x=1.0cm]
  \draw[thick, ->] (0,0) -- (10.0,0);
  \foreach \x/\l/\c in {0.5/{2 Feb 2025\\ bans, AI literacy}/cblue, 2.2/{2 Aug 2025\\ general-purpose models}/cblue, 3.9/{2 Aug 2026\\ transparency}/cgreen, 5.6/{2 Dec 2026\\ new ban, marking}/corange, 7.5/{2 Dec 2027\\ high risk (Annex III)}/cred, 9.4/{2 Aug 2028\\ high risk (Annex I)}/cred} {
    \fill[\c] (\x,0) circle (2.5pt);
    \node[note, text width=1.6cm, above=3pt] at (\x,0.1) {\l};
  }
  \node[note] at (4.75,-0.5) {today (Nov 2026)};
  \draw[dashed] (4.75,-0.25) -- (4.75,0.0);
\end{tikzpicture}
\end{center}
```
<!-- defines: ai literacy -->* **AI literacy** (Art. 4, since Feb 2025): organisations must take measures to support it — **this course is that measure**
* **Since 2 Aug 2026** (Art. 50): people must be told they are talking to AI, and AI-generated content must be identifiable
* The high-risk rules (hiring, credit, education, ...) now start **2 Dec 2027**; AI inside regulated products, **2 Aug 2028**

## Article 50, in practice

* **Art. 50(1)**: people must know they talk to an AI system
* **Art. 50(2)**: AI-made audio, image and text must be **marked**
* The **Digital Omnibus on AI** (Regulation (EU) 2026/1744, in force 27 July 2026) moved some duties: generative systems already on the market have until **2 Dec 2026** to mark synthetic content
* Sanctions: up to **€15 million or 3 %** of turnover. The daily reason: honesty
* UA documents: state AI assistance per the University's rules

## AI literacy, audit and your trail at the desk

* **AI literacy** (Art. 4, Feb 2025) is the duty; this course is the measure
* An **audit** checks, with **evidence**, that a system does what it claims
* One evidence base serves all frameworks: risk assessments, test results, logs

| Keep | Why |
|:-----------------------------------------------------|:-----------------------------------------|
| which tool and model | to know what produced the text |
| the prompt and the sources you gave | to repeat or defend the result |
| what you checked, and who | evidence of human oversight |
| a note when text is AI-assisted | transparency toward the reader |

* Ten minutes of notes now is the evidence an audit asks for later

## What this means for you

| Duty | Who | Example |
|:------------------------------|:---------------------------|:------------------------------------|
| AI literacy | the institution, for staff using AI | this course |
| Transparency | you | tell the reader the text was AI-assisted |
| Human oversight | you | nothing leaves the service unchecked |
| High-risk systems (hiring, credit) | provider and user | later: December 2027 |

* Framing and awareness, **not legal advice**

# Use cases

## How we solve a use case

```{=latex}
\begin{center}
\begin{tikzpicture}
  \setunirow{10.8cm}{4}{4mm}\setlength{\unih}{1.5cm}
  \node[uni=cblue] (a) {1 Situation\\ file + task};
  \node[uni=corange, right=4mm of a] (b) {2 Prompt\\ role, context, task, format};
  \node[uni=cgreen, right=4mm of b] (c) {3 Result\\ read it};
  \node[uni=cred, right=4mm of c] (d) {4 Check\\ source};
\end{tikzpicture}
\end{center}
```
* I do each step live in **goose** with the local model: follow on the slide, repeat later at your desk

## Use case 1 — Situation: a service e-mail in your inbox

* Monday, 08h50. A client e-mail arrived; the boss wants to know **what it says**, in a minute
* File: `synthetic_data/client_email.md`: order 8902, 4 boxes of item 7120 missing, line stopped, demand by Thursday
* Goal: **three points** — the problem, the demand, the deadline

## Use case 1 — Step 1: write the prompt

| Part | Our prompt |
|:------------------|:----------------------------------------------------------------------------|
| **Role** | (set once in goose: you support a planning officer) |
| **Context** | the e-mail text, pasted below the prompt |
| **Task** | summarize in 3 points: problem, demand, deadline |
| **Format** | numbered list, English |

* One task, one format: the more precise the request, the less the model guesses

## Use case 1 — Step 2: the result

> 1. **Problem:** The client received a third incomplete order this month; in order 8902, 4 boxes of item 7120 were missing, causing an assembly line to stop for a whole morning.
> 2. **Client demand:** A written explanation and a firm date for delivery of the missing items.
> 3. **Deadline:** The response is required by Thursday.

* Real output of the model (`gemma4-it:e2b`) in goose

## Use case 1 — Step 3: check against the source

| Claim in the summary | Found in the e-mail? |
|:-----------------------------------------------------|:----------------------------------------:|
| third incomplete delivery this month | yes: "third time this month" |
| order 8902, 4 boxes of item 7120 | yes, same numbers |
| line stopped for a whole morning | yes |
| deadline Thursday | yes: "by Thursday" |

* Four checks, one minute: **numbers and dates first**

## Use case 2 — Situation: now answer the client

* The boss: "reply today, propose a meeting next week, **promise nothing**"
* Same file; goal: a **draft reply in European Portuguese**, professional tone, max 120 words
* Constraint in the prompt: *do not make commercial commitments*

## Use case 2 — Step 1: first draft

> Exmo. Sr. / Exma. Sra., Agradecemos a sua comunicação e lamentamos o incómodo causado pela situação descrita. Para tratar do assunto com a devida atenção, proponho uma reunião na próxima semana. Poderá indicar a data e a hora que melhor lhe convierem. […] Com os melhores cumprimentos, [O seu nome]

* Good tone, but vague: no dates, no contact person, no reference to the order

## Use case 2 — Step 2: improve with one more prompt

* Say what is **wrong**, not "try again": *"More formal; propose Tuesday 24 Nov 10:00 or Wednesday 25 Nov 15:00; contact: Carla Sousa, administrative support."*
* Give the facts it must use — a model cannot know your calendar
* Keep what worked: iteration beats a perfect first prompt

## Use case 2 — Step 3: second draft

> […] Acusamos o recebimento da sua comunicação relativa à encomenda 8902 e à falta de 4 caixas do artigo 7120. […] Propomos uma reunião na próxima semana, com a Carla Sousa, do apoio administrativo. Opções: terça-feira, 24 de novembro, às 10h00, ou quarta-feira, 25 de novembro, às 15h00. Esta reunião não constitui compromisso comercial. […]

## Use case 2 — Step 4: validate the facts and check before sending

* The draft mentions a **date, an order, a person**: check each against the source
* Prompt: *"List every checkable fact. For each, give the passage of the e-mail, or write NOT FOUND."*
* Open the file yourself: a passage that does not exist is the classic invention

| Check | Source | OK? |
|:---------------------------------|:-------------------|:-----------:|
| order 8902, item 7120, 4 boxes | client e-mail | yes |
| dates and times | calendar | yes |
| no promise of compensation | prompt rule | yes |
| signature | **placeholder** | you fill it |

## Use case 3 — Situation: from notes to a document

* After a meeting you have **rough minutes** (`synthetic_data/meeting_minutes.md`) and the boss wants a **proper report** and a **one-paragraph summary** by lunch
* Goal: a clean Markdown report, converted to **Word and PDF**, plus a summary of the work
* Tools: **pandoc** (converts Markdown to Word or PDF) and **CREPE** (builds reports, decks and workbooks from Markdown); the agent runs them, **you approve**

## Use case 3 — Step 1: structure the notes

| Part | Our prompt |
|:------------------|:----------------------------------------------------------------------------|
| **Role** | you write reports for a manager |
| **Context** | the minutes, between `---` markers |
| **Task** | write a report: decisions, actions (owner, date), open questions |
| **Format** | Markdown with headings and one table; write MISSING when the minutes do not say |

* The real result is checked against the minutes in step 3

## Use case 3 — Step 2: make the document

* Prompt: *"Save the report as `report.md`, then convert it to Word and PDF with pandoc."*
* The agent proposes a command such as `pandoc report.md -o report.docx` — **you read it and approve**
* The same Markdown can become a **PDF, a slide deck or a workbook** with CREPE
* Why Markdown: one source, many formats, no manual re-formatting

## Use case 3 — Step 3: summarise the work and check it

* Second prompt: *"Write a 5-line summary of the work done today: what was produced, where the files are, what is still open."*
* The summary of the **work** (not only of the meeting) becomes the hand-over note
* Check against the minutes: every **name, date and number** must be in the source; open each file once
* Keep the two prompts: next time it is one click — that is a **skill**

# Live demo

## Live demos: map to today's concepts

| Demo | Notebook | Concept demonstrated |
|:------|:---------------------------------|:---------------------------------------|
| **D1** | `01_embeddings.ipynb` | latent space & 768-D semantic grouping |
| **D2** | `02_memory_loss.ipynb` | context window & "remember this card" |
| **D3** | `03_curse_of_dimensionality.ipynb` | distance collapse in 768 dimensions |
| **D4** | `04_compounding_hallucination.ipynb` | $p^n$ decay & trap questions (FLM/`skynet`) |
| **D5** | `05_history_tampering.ipynb` | statelessness & history tampering |

## Your trainer's setup: goose on a local NPU

* **goose** (GUI) driving **gemma4-it:e2b** on the machine's NPU (FastFlowLM), with **skynet** (`SKYNET_API_KEY`) as remote fallback for larger models
* The local model never leaves this laptop; stop FLM (`make flm-down`) when finished or switching to `skynet`
* Watch what matters: the agent **deciding** which tool to call, and its **plan**

## DEMO D1: a first structured outline

* Give goose the synthetic activity list; ask for a **structured plan outline**
* Break it on purpose: ask for objectives and **verify them against the source**

## DEMO D2: the model does not remember

![Memory test: correct card while the window holds, refusal once the turns are cut](plots/01/d1_memory_curve.pdf){width=48%}

## DEMO D3: the curse of dimensionality

* `03_curse_of_dimensionality.ipynb`: pure NumPy sweep from 2 to 768 dimensions (`d1_curse.pdf`)
* Shows why distance contrast collapses in 768-D embedding spaces

## DEMO D4: compounding errors and hallucinations

* `04_compounding_hallucination.ipynb`: $p^n$ decay curve (`d1_compounding.pdf`) plus invented traps (`gemma4-it:e2b`)
* Pushing after a refusal triggers fabricated details (`skynet` fallback optional)

## DEMO D5: rewriting the chat history

* `05_history_tampering.ipynb`: replaces step 2 in the conversation history on `gemma4-it:e2b`
* Demonstrates statelessness: the model treats the injected text as its own prior answer

## The demo, step by step

* Start a new conversation; give it three facts
* Start a **second** conversation: ask for the facts again — it does not know them
* Lesson: the context window is the only memory; your documents must travel with the task

# Practice and close

## Page 1 of your prompt library

| Task | Prompt that worked | One change that made it better |
|:-------------------|:------------------------------------------|:-------------------------------|
| Summarize an e-mail | "Summarize in 3 points: problem, demand, deadline" | ask for numbers and dates |
| Outline a plan | "5 sections from the activity list, MISSING if not said" | give the document, not memory |

* Write **your own** two lines before leaving; we use them in Session 2

## First task with the assistant (next session)

* You will do what you just watched: outline a plan from a synthetic activity list
* Prepare: write down one prompt that worked — **page 1 of your prompt library**
* Bring one real (non-confidential) task from your service on Tuesday

## What you take home

| You leave with | Today | Later sessions |
|:-----------------|:--------------------------------------------------|:---------------------------|
| **Mental model** | tokens, attention, plausible is not true | use it to predict failures |
| **Prompts** | anatomy, patterns, your first library page | refine and test |
| **Rules** | synthetic data, verify, disclose | apply in every exercise |
| **Checklist** | grounding, quotations, numbers | build your own |

* A checklist: grounding, quotations, numbers — build your own as we go

## What to remember

* An LLM predicts **plausible** text: it is fluent, not truthful
* Put the **document** in the prompt; check **numbers, names, dates**
* Synthetic or anonymised data in public tools; institutional account first
* Agents can **act** — and fail: boundaries, approval, verification
* Next session (25 Nov, room 10.3.5, DEGEIT): from chat to **agent** — outlines, prompts, connections

## Rules of thumb for safe AI

* **Never** put real data into a public AI tool — we use **synthetic** data only
* AI answers are **drafts**: you read, check and decide
* Ask at any moment; share the prompts that worked
* **Verify** every number, name, date and quotation against the source before you use it
* Give the model the **document** instead of asking from memory: it then quotes instead of guessing
* Use the **institutional** account and the tool your organisation approved
* **Say it** when a text is AI-assisted, and keep the original you pasted
* You stay **responsible** for what you send: the tool is not
* In doubt: synthetic data first, the data-protection contact second
