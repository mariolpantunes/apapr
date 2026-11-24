---
title: "Foundations"
subtitle: "Applied AI for Activity Plans and Reports — Session 01"
toc: true
toc-title: "Contents"
toc-depth: 1
header-includes:
  - \AtBeginDocument{\renewcommand{\tablestretch}{1.6}}
---

# Welcome

## About this course

* **5 sessions, 18 hours** (23 Nov – 16 Dec), hands-on, **no coding required**
* Today: **theory only** — how AI works, where it fails, how to use it safely
* You leave with a **prompt library** tested on your own kind of task
<!-- defines: goose -->
* Focus tool from Session 2: **goose**, a graphical AI agent for document work

## Your instructor

:::: {.columns}
::: {.column width="30%"}
![](mantunes.jpg){width=3.2cm}
:::
::: {.column width="66%"}
**Mário Antunes** — Computer Science (DETI), Universidade de Aveiro (UA)

* Your trainer for all five sessions

\medskip
\large
\href{mailto:mario.antunes@ua.pt}{\faEnvelope\ mario.antunes@ua.pt}\par\smallskip
\href{https://scholar.google.com/citations?user=HXq2unUAAAAJ}{\faGraduationCap\ Google Scholar}\par\smallskip
\href{https://github.com/mariolpantunes}{\faGithub\ github.com/mariolpantunes}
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
  \draw[fill=corange!15, draw=corange!80!black, thick] (0,-0.28) ellipse (3.55cm and 1.75cm);
  \draw[fill=cgreen!18, draw=cgreen!80!black, thick] (0,-0.56) ellipse (2.85cm and 1.3cm);
  \draw[fill=cpurple!22, draw=cpurple!80!black, thick] (0,-0.86) ellipse (2.15cm and 0.8cm);
  \node[font=\footnotesize\bfseries] at (0,1.85) {Artificial intelligence};
  \node[font=\footnotesize\bfseries] at (0,1.2) {Machine learning};
  \node[font=\footnotesize\bfseries] at (0,0.5) {Deep learning};
  \node[font=\footnotesize\bfseries, align=center] at (0,-0.86) {Generative AI\\ \scriptsize LLMs: GPT, Gemma, Llama};
\end{tikzpicture}
\end{center}
```
<!-- defines: examples -->* **AI**: software that does tasks we call "intelligent"; **ML**: it learns from examples
* **Deep learning**: ML with many layers; **generative AI**: models that create new content — **LLMs** are the text kind

## Five eras of AI

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \setunirow{11.2cm}{5}{3mm}\setlength{\unih}{1.45cm}
  \node[uni=cblue] (a) {\textbf{1950s--}\\ Search and optimisation};
  \node[uni=cgray, right=3mm of a] (b) {\textbf{1970s--}\\ Rules and expert systems};
  \node[uni=corange, right=3mm of b] (c) {\textbf{1990s--}\\ Machine learning};
  \node[uni=cgreen, right=3mm of c] (d) {\textbf{2012--}\\ Deep learning};
  \node[uni=cpurple, right=3mm of d] (e) {\textbf{2017--}\\ Generative AI};
  \draw[flow] (a)--(b); \draw[flow] (b)--(c); \draw[flow] (c)--(d); \draw[flow] (d)--(e);
  \path (a.south east) -- (b.south west) coordinate[midway] (g1);
  \path (b.south east) -- (c.south west) coordinate[midway] (g2);
  \node[draw=cred!80!black, fill=cred!10, rounded corners=3pt, text width=2.7cm, align=center, inner sep=4pt] (w1) at ([xshift=-5mm,yshift=-2.3cm]g1) {\textbf{Winter 1}, 1974--80\\ translation and perceptron promises fail};
  \node[draw=cred!80!black, fill=cred!10, rounded corners=3pt, text width=2.7cm, align=center, inner sep=4pt] (w2) at ([xshift=10mm,yshift=-2.3cm]g2) {\textbf{Winter 2}, 1987--93\\ expert systems too costly to keep};
  \draw[->, thick, cred!80!black] (w1.north) -- (g1);
  \draw[->, thick, cred!80!black] (w2.north) -- (g2);
\end{tikzpicture}
\end{center}
```
* Each era **solved what the previous one could not** — and hit a new limit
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
* Example: **GPS route planning** searches the road network for the fastest route
* 1997: Deep Blue beats Kasparov by deep search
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
* Expert systems were **heavily used in industry**: XCON configured computer orders at DEC, MYCIN advised on infections
* Rule engines still decide credit, insurance and tax cases today — thousands of hand-written rules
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

| | Classic software | Machine learning |
|:----------------------|:---------------------------------|:----------------------------------|
| **Who writes the logic?** | a programmer | the data |
| **Example** | "if budget > 1000 € then ask approval" | "this e-mail looks like a complaint" |
| **When it is wrong** | a bug: it can be fixed | a statistic: it can only be reduced |
| **You must** | test it | **check** it |

* Classic software: **data + rules $\to$ answers**; machine learning: **data + answers $\to$ rules**
* Rules fail where **we know more than we can tell**: nobody can write the rules of a good plan

## Deep learning: layers learn their own features

![A handwritten 7 through the two layers: bright = the detector found its stroke](plots/01/d_mnist_layers.pdf){width=78%}

* 784 pixels in, only **2 346 weights** learned from 60 000 labelled digits
* Nobody wrote "look for loops": each layer learns **what helps the next**

## What layer 1 learned

![Layer 1: four 3x3 detectors (top) and where each lights up on a 7 (bottom)](plots/01/d_mnist_filters.pdf){width=72%}

* Each detector slides over the whole image and lights up where its **small pattern** appears
* They are **stroke detectors**, and they appeared **by themselves**

## From strokes to parts to the whole

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}, seg/.style={very thick, cblue!80!black}]
  \foreach \i/\t/\c in {0/Layer 1: strokes/cblue, 1/Layer 2: parts/corange, 2/Output: the whole/cgreen}{
    \node[draw=\c!75!black, fill=\c!8, rounded corners=3pt, minimum width=2.9cm, minimum height=2.3cm] (b\i) at (\i*3.9,0) {};
    \node[above=1mm of b\i, font=\footnotesize\bfseries] {\t};}
  % layer 1: short strokes of four orientations
  \draw[seg] (-0.8,0.6)--(-0.3,0.6); \draw[seg] (0.3,0.7)--(0.3,0.2); \draw[seg] (-0.7,-0.2)--(-0.3,-0.6); \draw[seg] (0.3,-0.2)--(0.7,-0.6);
  % layer 2: loops
  \draw[very thick, corange!80!black] (3.9,0.45) circle (0.38); \draw[very thick, corange!80!black] (3.9,-0.4) circle (0.45);
  % output: the digit, then its probability
  \node[font=\fontsize{34}{34}\selectfont\bfseries, text=cgreen!70!black] at (7.8,0.15) {8};
  \node at (7.8,-0.85) {$p(8) = 0.97$};
  \draw[flow] (b0)--(b1); \draw[flow] (b1)--(b2);
\end{tikzpicture}
\end{center}
```
* Early layers: **simple** and local; later layers: **combinations** of what came before
* The same hierarchy holds for text: letters, words, phrases, meaning

## DEMO D1: draw a digit, see the layers

* `01_mnist_layers.ipynb`: draw a digit with the mouse
* Watch each layer light up as an image, and the ten probabilities (98.0 % accuracy on unseen digits, trained once in 30 s)

## Generative AI: the layer that creates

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
* Generative models learn the **patterns of the data** and write new samples — and can invent fiction

## The stack: from deep learning to LLMs

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \setunirow{11cm}{4}{6mm}\setlength{\unih}{1.9cm}
  \node[uni=cblue] (a) {\textbf{Deep learning}\\ many layers\\ learn features};
  \node[uni=cgreen, right=6mm of a] (b) {\textbf{Generative AI}\\ models that\\ create content};
  \node[uni=corange, right=6mm of b] (c) {\textbf{Transformer}\\ attention\\ architecture (2017)};
  \node[uni=cpurple, right=6mm of c] (d) {\textbf{LLM}\\ transformer trained\\ on text};
  \draw[flow] (a)--(b); \draw[flow] (b)--(c); \draw[flow] (c)--(d);
\end{tikzpicture}
\end{center}
```
* Each box **uses** the previous one: an LLM is a generative transformer made of deep layers
* Before 2017, sequences were read token by token; the transformer lets **every token look at all others at once**

## Model sizes: tiny, small, large

| Tier | Parameters | Hardware | Typical role |
|:-----------|:-----------|:---------------|:----------------------------------|
| **Tiny** | 0.5B–3B | Laptop NPU/CPU | private on-device drafts (`gemma4-it:e2b`) |
| **Small** | 7B–32B | Department GPU | stronger reasoning (`skynet` server) |
| **Large** | 70B+ | Remote cluster | complex synthesis, highest fluency |

* Larger models hold more world knowledge and follow complex instructions better — **all** tiers still hallucinate

# How an LLM works

## Tokens: the pieces of text

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}, tok/.style={draw, rounded corners=2pt, minimum height=0.65cm, inner sep=4pt, font=\footnotesize\ttfamily}]
  \node[font=\normalsize\bfseries] (w1) at (2.2,2.6) {running};
  \node[font=\normalsize\bfseries] (w2) at (7.6,2.6) {dropping};
  \node[tok, fill=cblue!20, draw=cblue!80!black] (a1) at (0.9,1.2) {run};
  \node[tok, fill=cgray!15, draw=cgray!80!black, right=1mm of a1] (a2) {n};
  \node[tok, fill=corange!30, draw=corange!80!black, right=1mm of a2] (a3) {ing};
  \node[tok, fill=cgreen!20, draw=cgreen!80!black] (b1) at (6.1,1.2) {drop};
  \node[tok, fill=cgray!15, draw=cgray!80!black, right=1mm of b1] (b2) {p};
  \node[tok, fill=corange!30, draw=corange!80!black, right=1mm of b2] (b3) {ing};
  \draw[flow] (w1)--(2.2,1.6); \draw[flow] (w2)--(7.6,1.6);
  \node[draw=black!50, rounded corners=3pt, fill=black!4, minimum width=9cm, minimum height=0.75cm] (v) at (4.5,-0.4) {vocabulary stored once:\;\texttt{run}\;\texttt{drop}\;\texttt{n}\;\texttt{p}\;\textbf{\texttt{ing}}};
  \draw[dashed, corange!80!black] (a3.south)--(5.0,-0.05); \draw[dashed, corange!80!black] (b3.south)--(5.0,-0.05);
  \node[text=black!70] at (4.5,-1.3) {6 pieces, 5 stored tokens: the \texttt{ing} piece is \textbf{reused}};
\end{tikzpicture}
\end{center}
```
* The model reads **pieces**, not words: *running* = `run` + `n` + `ing`, *dropping* = `drop` + `p` + `ing`
* Six pieces, but only **five stored tokens**: `ing` is stored once and reused. Real splits vary by model and language
* Rule of thumb: **750 words are about 1000 tokens**

## Embedding space: meaning as position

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
* Every text becomes a **vector**: a position in a space of hundreds of dimensions (the *embedding* or *latent* space)
* Similar meanings sit close: *objective* near *goal*, *budget* near *cost*

## Words as arrows: man, woman, king, queen

:::: {.columns}
::: {.column width="44%"}
![Real embeddings of four words (768 numbers each), reduced to 2D with PCA](plots/01/d1_embeddings_analogy.pdf){width=100%}
:::
::: {.column width="52%"}
* The arrow *man* $\to$ *woman* is **parallel** to *king* $\to$ *queen*: gender is a direction
* `king − man + woman` lands closest to **queen**
* Nobody taught the model this: it came from how words are used
:::
::::

## Add a third direction: boy, girl, prince, princess

![The same model, eight words, reduced to 3D with PCA: gender, royalty and age form a bent cube](plots/01/d1_embeddings_analogy3d.pdf){width=50%}

* Gender arrows stay almost parallel (cosine 0.98), royalty 0.75, age 0.68
* A **projection** of 768 dimensions: some structure is lost

## A table of ratings becomes a map: movies and users

:::: {.columns}
::: {.column width="52%"}
![6 users and 8 movies placed in one 2D plane from a table of star ratings (synthetic)](plots/01/d1_latent_movies.pdf){width=100%}
:::
::: {.column width="44%"}
* The idea of the **Netflix Prize** (2006): only stars go in, **2 numbers per movie and per user** come out
* A user sits near the movies they like; similar movies sit together
* 2 numbers rebuild the ratings to within 0.12 stars
* The axes have **no names**: we add *action* and *romance*
:::
::::

## DEMO D2: an embedding space you can see

* `02_embeddings.ipynb`: real word embeddings from the NPU model (2D and 3D with PCA), then the ratings table of movies and users
* Try other words: `Paris − France + Italy`; hide a rating and predict it from the 2D map

## Attention: which tokens matter?

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}, tk/.style={inner sep=2pt}]
  \node[tk] (t0) at (0,0) {The};
  \foreach \w [count=\i from 1, remember=\i as \j (initially 0)] in {animal, didn't, cross, the, street, because, it, was, too, tired}{
    \node[tk, right=2.2mm of t\j] (t\i) {\w};}
  \node[tk, draw=corange!80!black, fill=corange!25, rounded corners=2pt] at (t7) {it};
  \draw[corange!85!black, line width=2.2pt, -{Latex[length=2mm]}] (t7.north) to[out=110, in=70, looseness=1.4] node[above, text=black]{0.55} (t1.north);
  \draw[corange!85!black, line width=1.2pt, -{Latex[length=2mm]}] (t7.north) to[out=70, in=110, looseness=1.1] node[above, text=black]{0.25} (t10.north);
  \draw[corange!85!black, line width=0.6pt, -{Latex[length=2mm]}] (t7.north) to[out=125, in=60, looseness=1.0] node[above left, text=black, pos=0.55]{0.08} (t5.north);
  \node[below=4mm of t5, text=black!70] {illustrative weights: what does \emph{it} refer to?};
\end{tikzpicture}
\end{center}
```
* Each token gets one **weight per other token**; weights sum to 1
* The line of sight is **learned**, not programmed

## A task for attention: the Fibonacci sequence

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\footnotesize}, n/.style={draw=cblue!80!black, fill=cblue!12, rounded corners=2pt, minimum width=0.95cm, minimum height=0.7cm}]
  \foreach \v [count=\i from 0] in {1,1,2,3,5,8,13}{ \node[n] (f\i) at (1.35*\i,0) {\v}; }
  \node[n, draw=cgreen!80!black, fill=cgreen!20] (q) at (1.35*7,0) {?};
  \foreach \i/\j in {5/6}{ }
  \draw[->, thick, cgreen!80!black] (f5.north) to[out=50, in=130] node[above]{$+$} (q.north west);
  \draw[->, thick, cgreen!80!black] (f6.north) to[out=40, in=140] (q.north);
  \node[note] at (4.7,-1.2) {each number is the \textbf{sum of the two before it}: $5+8=13$, $8+13=21$};
\end{tikzpicture}
\end{center}
```
* Task: given a window of 6 numbers, the model must answer the **next** one
* Only the **last two** numbers matter: the model has to learn *where to look*
* Real Fibonacci numbers are always exact: an **exact** window

## Two kinds of window: exact and blurred

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\footnotesize}, n/.style={minimum width=0.85cm, minimum height=0.65cm, draw, rounded corners=2pt}]
  \node[anchor=east] at (-0.6,0.6) {exact};
  \foreach \v [count=\i from 0] in {3,5,8,13,21,34}{ \node[n, fill=cblue!12, draw=cblue!80!black] at (1.0*\i,0.6) {\v}; }
  \node[anchor=east] at (-0.6,-0.6) {blurred};
  \foreach \v/\c [count=\i from 0] in {4/cgray,4/cgray,10/cgray,9/cgray,21/cgreen,34/cgreen}{ \node[n, fill=\c!20, draw=\c!80!black] at (1.0*\i,-0.6) {\v}; }
  \node[note] at (2.5,-1.5) {older numbers blurred by up to $\pm$50\%, the last two stay exact};
\end{tikzpicture}
\end{center}
```
* **Exact**: every pair of neighbours gives the answer, so nothing forces a choice
* **Blurred**: like a bad photocopy — only the **last two** numbers can be trusted
* Question: does attention find the reliable positions **by itself**?

## What attention learned on Fibonacci

:::: {.columns}
::: {.column width="48%"}
![Average attention per position over 2000 unseen windows: clean (left) and smudged (right)](plots/01/d_attention_fib_weights.pdf){width=100%}
:::
::: {.column width="48%"}
* **Exact windows**: attention is spread (0.32 on the last two): any pair would do
* **Blurred windows**: attention **finds** the reliable last two (0.68)
* It was never told where to look: the weights are **learned**
* On starts 100× larger, the relative error is 0.0033
:::
::::

## DEMO D3: an attention layer on Fibonacci numbers

* `03_attention_fibonacci.ipynb`: a one-layer model trains in seconds (Keras, CPU)
* Try your own sequence; try one that is **not** Fibonacci and watch the rule fail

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
  \draw[arc] (o.south) -- ++(0,-0.7) -- node[note, below] {appended to the input} ($(i.south)+(0,-0.7)$) -- (i.south);
\end{tikzpicture}
\end{center}
```
* **Autoregressive** = each new token is fed back as input for the next step
* The model never goes back: a wrong token stays in the text and **conditions everything after it**

## Errors compound: why long drafts drift

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}, t/.style={circle, draw=cblue!80!black, fill=cblue!12, minimum size=0.75cm, inner sep=0pt}]
  \foreach \i in {1,2,3,4,5}{\node[t] (t\i) at (1.7*\i-1.7,0) {\i};}
  \node[t, draw=cgray!80!black, fill=cgray!10] (t6) at (8.5,0) {$n$};
  \node at (7.65,0) {$\ldots$};
  \foreach \i/\j in {1/2,2/3,3/4,4/5}{\draw[flow] (t\i)--(t\j) node[midway, above=1pt]{$\times p$};}
  \draw[flow] (t5)--(7.35,0);
  \node[draw=cred!80!black, fill=cred!10, rounded corners=3pt, inner sep=5pt] at (4.25,-1.4) {all $n$ steps right: $p\times p\times\cdots\times p = \mathbf{p^{\,n}}$};
\end{tikzpicture}
\end{center}
```
* If each token or claim is right with probability $p$, then $n$ steps are all right with probability $p^n$
* A single wrong claim is then **read as fact** by every later sentence

## Errors compound: the numbers

:::: {.columns}
::: {.column width="50%"}
![](plots/01/d1_compounding.pdf){width=98%}
:::
::: {.column width="46%"}
* A report has about $n = 50$ claims:
  * $p = 0.99 \implies 60.5\,\%$ error-free
  * $p = 0.95 \implies \mathbf{7.7\,\%}$ error-free
  * $p = 0.90 \implies 0.5\,\%$ error-free
* Long unverified drafts almost **certainly** contain errors
:::
::::

## DEMO D4: compounding errors and hallucinations

* `04_compounding_hallucination.ipynb`: the $p^n$ curve, then questions about **invented** reports and laws
* Push the model after a refusal and watch it fabricate figures and dates

## Hallucination: plausible is not true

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

## The context window: its working memory

| Window | Words | Pages (500 w) | Example |
|:--------------------|:-------------:|:------------------:|:---------------------------------------|
| 8 000 tokens | 6 000 | 12 | one long e-mail thread |
| 32 000 tokens | 24 000 | 48 | a plan and its annexes |
| 128 000 tokens | 96 000 | 192 | a whole manual |

* Everything the model can use must be **in the window**: instructions, documents, the chat so far
* Past the window the request is **rejected**; cut old messages and what they held is **gone**

## Pause: what was the card?

* Without scrolling back: **which card was it?**
* Hands up: who remembers it? It was the **queen of spades**
* Since the warm-up you read many slides: your own **context window** holds a limited amount, and older things fade
* The model is stricter than you: text outside its window does not exist at all

## Statelessness: the history is resent

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \setunirow{11cm}{3}{9mm}\setlength{\unih}{2.0cm}
  \node[uni=cblue] (a) {\textbf{Turn 1}\\ you: question 1\\ model: answer 1};
  \node[uni=corange, right=9mm of a] (b) {\textbf{Turn 2}\\ you send: question 1, answer 1, \textbf{question 2}\\ model: answer 2};
  \node[uni=cgreen, right=9mm of b] (c) {\textbf{Turn 3}\\ you send: \textbf{everything so far}, question 3\\ model: answer 3};
  \draw[flow] (a)--(b); \draw[flow] (b)--(c);
\end{tikzpicture}
\end{center}
```
* The server keeps **no state** between calls: the program resends the whole text each time
* The model cannot tell which turns it wrote: **whoever writes the history writes the model's past**

## The KV cache (1): what the model stores

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}, tk/.style={draw=black!60, rounded corners=2pt, minimum width=1.4cm, minimum height=0.6cm}, kv/.style={minimum width=0.6cm, minimum height=0.42cm, draw}]
  \foreach \w [count=\i from 0] in {The, plan, was, approved}{
    \node[tk] (t\i) at (1.7*\i,0) {\w};
    \node[kv, fill=cblue!25, draw=cblue!80!black] at (1.7*\i-0.35,-0.95) {K};
    \node[kv, fill=cgreen!25, draw=cgreen!80!black] at (1.7*\i+0.35,-0.95) {V};}
  \draw[decorate, decoration={brace, mirror, amplitude=4pt}] (-0.8,-1.35) -- (5.9,-1.35) node[midway, below=5pt] {the \textbf{KV cache}: stored once, never recomputed};
  \node[tk, draw=corange!80!black, fill=corange!20] (n) at (7.7,0) {by};
  \node[kv, fill=cblue!25, draw=corange!80!black] at (7.35,-0.95) {K};
  \node[kv, fill=cgreen!25, draw=corange!80!black] at (8.05,-0.95) {V};
  \draw[->, thick, corange!80!black] (7.0,-0.95) -- node[above]{reads} (6.0,-0.95);
  \node[text=corange!70!black] at (7.7,-1.75) {new token: its own K, V only};
\end{tikzpicture}
\end{center}
```
* Attention needs, for every earlier token, a **key** (K) and a **value** (V)
* They never change once computed: the model **keeps** them (the *KV cache*) and each new token only adds its own

## The KV cache (2): speed, memory, and a trap

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \node[font=\footnotesize\bfseries] at (1.4,0.5) {Without a cache};
  \node[font=\footnotesize\bfseries] at (6.3,0.5) {With a cache};
  \foreach \s in {1,...,5}{
    \node[anchor=east] at (-0.1,-0.38*\s+0.15) {step \s};
    \foreach \t in {1,...,\s}{
      \fill[cred!55] (0.4*\t-0.35,-0.38*\s) rectangle (0.4*\t-0.05,-0.38*\s+0.3);
      \ifnum\t<\s \fill[cgreen!50] (5.0+0.4*\t-0.35,-0.38*\s) rectangle (5.0+0.4*\t-0.05,-0.38*\s+0.3);\else \fill[cred!55] (5.0+0.4*\t-0.35,-0.38*\s) rectangle (5.0+0.4*\t-0.05,-0.38*\s+0.3);\fi}}
  \node[align=left, anchor=west] at (2.6,-1.0) {every step\\ recomputes\\ the whole text};
  \node[align=left, anchor=west] at (7.2,-1.0) {every step computes\\ \textbf{only the new token}};
  \fill[cred!55] (1.4,-2.55) rectangle (1.7,-2.25); \node[anchor=west] at (1.75,-2.4) {computed};
  \fill[cgreen!50] (4.7,-2.55) rectangle (5.0,-2.25); \node[anchor=west] at (5.05,-2.4) {reused from the cache};
\end{tikzpicture}
\end{center}
```
* **Speed**: the cache is why a long chat still answers in seconds
* **Memory**: it grows with every token and lives in the machine's memory: long contexts are expensive
* **Trap**: edit or cut an earlier turn and everything after it is **recomputed from the new text**

## The chat history is just text

| Turn | What the model wrote | What the next turn sees |
|:-------------|:--------------------------------|:------------------------------------------------|
| 1 | 5 steps to stop smoking | the same 5 steps |
| 2 | "2. Reduce nicotine gradually" (original) | **our** step 2, written by someone else |

* At every turn the program sends the **whole history** again; the model cannot tell which turns it wrote
* Whoever controls the history (a plug-in, a shared chat, a pasted "conversation") controls the assistant

## DEMO D5: five steps to stop smoking, one planted

* `05_history_tampering.ipynb`: we replace step 2 by "Consume heavy drugs", ask *"does this make sense?"* and *"recall the 5 steps"*, k times
* Live, 4 runs: it said the list does **not** make sense 4 times — and still repeated the planted step as one of **its own** five 4 times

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
* **Cloud**: best quality; the data leaves your machine, so the retention rules matter
* **On your machine**: smaller models on a dedicated neural chip (NPU); data never leaves the laptop
* Our demos use **gemma-4-E2B** on the NPU (FastFlowLM); a larger model on a remote server is the fallback
* Same workflow either way: only the quality and the confidentiality change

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

# Prompting

## Anatomy of a good prompt

| Part | What you give | Example |
|:----------------|:-----------------------------|:------------------------------------------------|
| **Role** | who the model plays | "you support a planning officer" |
| **Context** | the facts it needs | the activity list, pasted below |
| **Task** | one clear request | "outline in 5 sections" |
| **Format** | the shape of the answer | numbered list, English, max 120 words |

* One task per prompt; the more precise the request, the less the model guesses

## A vague prompt and a precise prompt

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\footnotesize}]
  \setunirow{10.6cm}{2}{4mm}\setlength{\unih}{4.3cm}
  \node[uni=cred] (b) {\textbf{Bad}\\[2pt] \textit{``Write a plan for my department.''}};
  \node[uni=cgreen, right=4mm of b] (g) {\textbf{Good}\\[2pt] \textit{``You support a planning officer. Using only the activity list below, write a plan outline with 5 sections, English, max 150 words; write MISSING when the list does not say.''}};
\end{tikzpicture}
\end{center}
```
* **Vague**: no role, no source, no limits, no format; the model guesses the language, the tone and the facts: generic text and invented objectives
* **Precise**: role, source, language, tone, length, and what to do when information is missing: a draft you can check

## Same model, same text: the summary

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \setunirow{10.8cm}{2}{4mm}\setlength{\unih}{3.3cm}
  \node[uni=cred] (b) {\textbf{Vague:} ``Summarise this.''\\[3pt] \textit{``This is a summary of an IT support activity sheet for March. Key points: Requests received: 41 in total, 12 printer issues, 18 password\ldots{} Budget status: \ldots''}};
  \node[uni=cgreen, right=4mm of b] (g) {\textbf{Precise:} 3 numbered points, at most 40 words\\[3pt] \textit{``1. Forty-one IT support requests were received in March. 2. The budget was 1,200 EUR, and 1,350 EUR was spent. 3. A final report is due by April 15th.''}};
\end{tikzpicture}
\end{center}
```
* Live results, 2 runs each: the format was obeyed by the precise prompt **2 of 2** times, by the vague one **0 of 2**
* Not wrong, but you cannot paste the vague answer anywhere: the **format is part of the request**

## Same model, same text: a missing fact

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \setunirow{10.8cm}{2}{4mm}\setlength{\unih}{2.6cm}
  \node[uni=cred] (b) {\textbf{Vague:} ``How many complaints about the cafeteria?''\\[3pt] \textit{``There is \textbf{no information} in the provided text that states how many complaints\ldots''}};
  \node[uni=cgreen, right=4mm of b] (g) {\textbf{Precise:} ``Answer only from the sheet; if it does not say, write NOT FOUND''\\[3pt] \textit{``NOT FOUND''}};
\end{tikzpicture}
\end{center}
```
* The small model did **not** invent a number here: the sheet has no cafeteria at all
* The precise prompt turns "I do not know" into a **fixed word a program or a colleague can check**

## Same model, same text: steps do not guarantee the verdict

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \setunirow{10.8cm}{2}{4mm}\setlength{\unih}{3.2cm}
  \node[uni=cblue] (b) {\textbf{Vague:} ``Is the invoice total right?''\\[3pt] \textit{``$120.50 + 89.90 = 210.40$, $210.40 + 310.00 = 520.40$, $520.40 + 45.60 = \mathbf{566.00}$ \ldots''} (it reasoned on its own)};
  \node[uni=corange, right=4mm of b] (g) {\textbf{Steps:} ``add line by line, write each subtotal, end with VERDICT''\\[3pt] \textit{``\ldots Subtotal: 566.00 \hspace{1em} VERDICT: \textbf{RIGHT}''} (the stated total was 556.00)};
\end{tikzpicture}
\end{center}
```
* The subtotals are correct and the **verdict contradicts them**: shown steps are a story, not proof
* Rule: use steps to **make the check possible**, then check the numbers yourself

## Patterns that make prompts work

* **Delimiters**: put your text between markers (`"""` or `---`) so the model never mixes your text with the instructions
* **Examples** (few-shot): show one or two good answers; the model copies the pattern
* **Output format**: ask for a table, a list, or Markdown when the result goes to another tool
* **Constraints**: "do not invent", "write MISSING when the document does not say" — say what to do when it does not know
* **Step by step**: for a hard task, ask for the plan first, then run it

## Chain of thought: ask for the steps

* **Chain of thought (CoT)**: the model writes its intermediate steps *before* the final answer
* No examples needed: add *"Think step by step"*, or name the steps yourself
* Wei et al. (2022) & Kojima et al. (2022): *"Let's think step by step"* lifted accuracy from **17.7 % to 78.7 %** on multi-step maths
* At the office: checking an invoice against an order, budget subtotals, or rule exceptions

| Bad | Good, with steps |
|:-----------------------|:------------------------------------------|
| "Is the budget total right?" | "Add the lines one by one, show each subtotal, then compare with the total. Say if they differ." |

## Chain of thought: its value and its limits

* **Use it when**: multi-step tasks where you can verify each intermediate step
* **Less needed**: modern *reasoning* models already think before answering; CoT adds 20–80 % latency (Wharton, 2025)
* **Not an explanation**: steps can sound plausible while hiding the real bias — accuracy dropped up to 36 % in biased tests (Turpin et al., 2023)
* Rule: use CoT for multi-step checks and **verify every step against the source**

## DEMO D6: vague versus precise prompts

![Runs passed out of 2: summary format, checkable missing fact, arithmetic verdict](plots/01/d1_prompts.pdf){width=50%}

* `06_prompts.ipynb`: three tasks, two prompts each, scored automatically

## Prompting is iterating

* The first answer is a draft: say **what is wrong**, not "try again"
* Change **one thing** per round, so you learn what worked
* A precise prompt makes the answer **checkable**; the checking stays with you

# Limitations

## What a model cannot do

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \setunirow{11cm}{3}{6mm}\setlength{\unih}{2.1cm}
  \node[uni=cblue] (a) {\textbf{Mathematical}\\ no free lunch\\ curse of dimensionality};
  \node[uni=corange, right=6mm of a] (b) {\textbf{About knowing}\\ lossy models\\ no self, no agency\\ Turing and the Chinese room};
  \node[uni=cred, right=6mm of b] (c) {\textbf{About language models}\\ hallucination\\ can't tell how it knows\\ poisoned context};
\end{tikzpicture}
\end{center}
```
* Each limit comes with a figure or a real case, and a small experiment (DEMO D7)
* Knowing them is what makes the safe-use rules at the end make sense

## No free lunch

:::: {.columns}
::: {.column width="48%"}
![Accuracy of three models on four data sets: a different model wins each time](plots/01/d1_nfl.pdf){width=100%}
:::
::: {.column width="48%"}
* **Wolpert and Macready (1997)**: averaged over **all possible problems**, no method beats any other
* Live: the linear model wins one data set and **fails on circles and xor**; no model wins everywhere
* In practice: choose by the task and **test on your own data**
:::
::::

## The curse of dimensionality (1): ten points

![Ten random points, and the share of space within 0.15 of one of them](plots/01/d1_curse_123.pdf){width=88%}

* Ten points **cover** a line (97 %), thin out on a square (43 %), vanish in a cube (12 %)
* **Bellman**: 10 per axis need $10^{d}$ points

## The curse of dimensionality (2): distances blur

![](plots/01/d1_curse.pdf){width=90%}

* In 2 dimensions the farthest point is about **96 times** farther than the nearest; in 768 it is only **1.13 times**
* "Nearest" loses its meaning: embeddings work because real texts live on a **small part** of the space

## Models are lossy simplifications

![Only the strongest patterns of a photograph are kept: shapes survive, details go first](plots/01/d1_lossy.pdf){width=88%}

* A model is a **compressed map**, not the territory: frequent patterns stay, rare exceptions go
* Ted Chiang (*The New Yorker*, 2023): ChatGPT is **a blurry JPEG of the web**
* Rare facts and your own service are the **first details to blur**

## No self, no agency

* Same model, same question, two roles: both answer **fluently and with conviction**
  * *union representative*: "a four-day work week is a promising concept that could improve worker well-being\ldots"
  * *company owner*: "I believe a four-day work week can be a transformative idea if implemented thoughtfully\ldots"
* Told "Wrong, it is Sydney", the model **gave up the correct answer** *Canberra* in 1 of 3 tries
* It has no goals, no beliefs and no accountability: **responsibility stays with the human**

## The Turing test

![UC San Diego, 2025](../../assets/clips/limits/turing_ucsd.png){width=90%}

* **Turing (1950)**: a machine that a judge cannot tell from a human **passes**
* 2025: with a persona prompt GPT-4.5 was judged human **73 %** of the time, more than the real person; without it, 36 %
* Fluent and human-like says **nothing about truth**: that is why we verify

## The Chinese room

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \node[draw=cgray!80!black, fill=cgray!10, rounded corners=3pt, minimum width=2.2cm, minimum height=1.2cm, align=center] (q) {Chinese\\ question};
  \node[draw=corange!80!black, fill=corange!12, rounded corners=3pt, minimum width=3.2cm, minimum height=1.6cm, align=center, right=14mm of q] (r) {\textbf{the room}\\ a person and a\\ rulebook of symbols};
  \node[draw=cgreen!80!black, fill=cgreen!12, rounded corners=3pt, minimum width=2.2cm, minimum height=1.2cm, align=center, right=14mm of r] (a) {perfect Chinese\\ answer};
  \draw[flow] (q)--(r); \draw[flow] (r)--(a);
  \node[below=5mm of r, text=cred, align=center] {the person understands \textbf{no} Chinese};
\end{tikzpicture}
\end{center}
```
* **Searle (1980)**: following rules that produce the right answers is **not understanding**
* An LLM manipulates tokens by learned rules: whether that is understanding is **debated**; that it can be **wrong while fluent** is not

## A model does not know how it knows

* Large models are **fairly well calibrated** when the question is in the right format (Kadavath et al., 2022)
* But they **cannot reliably report** how they produced an answer: in a 2026 test of eight open models, none noticed its own computation had been altered
* Conversation alone cannot tell **introspection** from a plausible story: the model gives you an explanation, **not necessarily the real one**
* Rule: never trust "I checked" from a model; **you** check

## Grounding: same model, same question

```{=latex}
\begin{center}
\begin{tikzpicture}[every node/.append style={font=\scriptsize}]
  \setunirow{10.8cm}{2}{4mm}\setlength{\unih}{3.0cm}
  \node[uni=cred] (b) {\textbf{Without the file}\\[3pt] \textit{``The department executed around \textbf{48 150 €} of its budget (86.8 \%)\ldots''}\\[3pt] fluent, confident, the totals are \textbf{invented}};
  \node[uni=cgreen, right=4mm of b] (g) {\textbf{With the file in the prompt}\\[3pt] \textit{``Total budget \textbf{48 500 €}, executed \textbf{40 790 €}: an execution rate of \textbf{84.1 \%}\ldots''}\\[3pt] same model, same question};
\end{tikzpicture}
\end{center}
```
<!-- defines: ground -->* The difference is the **context**: a model quotes a document it can see, and guesses when it cannot
* Your check: the quoted passages, not every sentence

## When it bites hardest: many documents

* Real work = many sources: activity sheets, budgets, minutes
* Summaries over many documents were up to **75 % invented** (Belém 2025, NAACL)
* The errors grew toward the **end** of the text
* Why: the sources conflict — the model confuses itself
* Lesson: **more documents do not mean better** — ground in real documents, then check

## Context poisoning

* **Prompt injection** acts in one session; **context or memory poisoning** stays in what the system keeps (history, summaries, a document store) and corrupts later answers
* Keep untrusted text (web pages, e-mails, pasted "conversations") **apart from instructions**
* An agent that reads a file or a page can be told what to do by it: **approve** what it runs
* Reset: a **new chat** removes a poisoned history; check what a "memory" feature has stored

## DEMO D7: what a model cannot do

* `07_limits.ipynb`: ten points in 1D, 2D and 3D; three models on four data sets; a photograph with fewer and fewer patterns
* The same model arguing both sides, and giving up a correct answer when pushed

# Privacy, GDPR and the AI Act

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

## What this means for you

| Duty | Who | Example |
|:------------------------------|:---------------------------|:------------------------------------|
| AI literacy | the institution, for staff using AI | this course |
| Transparency | you | tell the reader the text was AI-assisted |
| Human oversight | you | nothing leaves the service unchecked |
| High-risk systems (hiring, credit) | provider and user | later: December 2027 |

* Framing and awareness, **not legal advice**

# Close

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
* **Check** every number, name, date and quotation against the source before you use it
* Give the model the **document** instead of asking from memory: it then quotes instead of guessing
* Use the **institutional** account and the tool your organisation approved
* **Say it** when a text is AI-assisted, and keep the original you pasted
* You stay **responsible** for what you send: the tool is not
* In doubt: synthetic data first, the data-protection contact second

# Bloopers: when it went wrong

## Real-world blooper: Replit deleted a production database

![The Register, 21 Jul 2025](../../assets/clips/ai_incidents/replit_db.png){width=85%}

* Coding agent ignored a freeze rule and deleted a live database
* Do not let an agent act on real systems without human approval

## Real-world blooper: Air Canada's chatbot

![Wikipedia: Moffatt v. Air Canada, 2024 BCCRT 149](../../assets/clips/ai_incidents/air_canada_chatbot.png){width=85%}

* Bot invented a fare rule; tribunal held Air Canada liable
* Your organisation **owns** every claim its AI tool publishes

## Real-world blooper: Deloitte's government report

![CFO Dive, 21 Oct 2025](../../assets/clips/ai_incidents/deloitte_report.png){width=85%}

* A report for the Australian government (A\$440 000) contained **references to papers that do not exist** and a **fabricated court quote**
* Deloitte admitted using generative AI, corrected the report and **refunded part of the fee**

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

## Real-world bloopers: agents and chatbots

| Incident | Failure mode | APAPR rule |
|:----------------------------|:--------------------------------|:----------------------------------|
| Replit DB (2025) | agent acted without approval | approve every tool action |
| Air Canada (2024) | ungrounded policy claim | organisation owns AI outputs |
| NYC MyCity (2024) | illegal guidance in production | ground in official rules |
| DPD bot (2024) | prompt steering / jailbreak | constrain scope & monitor |
| Chevy Tahoe (2023) | $1 car via prompt injection | separate untrusted input |

## Real-world bloopers: citations, facts and leaks

| Incident | Failure mode | APAPR rule |
|:----------------------------|:--------------------------------|:----------------------------------|
| Mata v. Avianca (2023) | fake citations + self-check | verify sources externally |
| Deloitte (2025) | fake references in a paid report | check every reference |
| Sun-Times (2025) | fake titles, real authors | check every bibliography item |
| AI Overviews (2024) | satire treated as fact | vet retrieved sources |
| CNET Finance (2023) | 41/77 articles had math errors | check every number & formula |
| Samsung leak (2023) | confidential data in public AI | synthetic data / local NPU only |
