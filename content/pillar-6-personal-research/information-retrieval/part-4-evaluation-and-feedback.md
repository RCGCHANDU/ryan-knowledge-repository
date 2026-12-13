# Part 4: Grading a Search Engine — Evaluation Metrics & Relevance Feedback

> **Navigation:** [← Part 3: Ranking the Best Answers](part-3-ranking-classical.md) | [Course Home](README.md) | [Part 5: Web Search & Learning to Rank →](part-5-web-search-and-ltr.md) | [🧪 Try it in the Interactive Lab](ir-playground.html)

---

## What You'll Unlock in This Part

In Part 3, you built four awesome ranking engines: TF-IDF, Cosine Similarity, BM25, and Language Models. Notice something tricky? **They didn't always agree on #1!**

If you tweak a formula and want to know whether your search engine actually got *smarter* or accidentally got *worse*, you need a fair way to grade it. And once you know what users like, you can even teach your search engine to **automatically improve their query**!

In this part, you'll unlock:

1. **The Cranfield Paradigm & Test Collections** — how scientists build a fair "final exam" for search engines (even on billions of web pages!).
2. **Unranked Metrics (Precision, Recall & F1)** — the fishing-net analogy and why a weird average called the *harmonic mean* catches cheaters.
3. **Ranked Binary Metrics (P@K, R@K, R-Precision, AP, MAP & MRR)** — grading an ordered Top-10 list where #1 matters way more than #5.
4. **Graded Relevance & NDCG** — moving beyond Yes/No to a 0–3 star rating scale, worked step-by-step on two rival engines!
5. **Online Evaluation (CTR, Dwell Time, A/B Testing & Interleaving)** — testing search engines live with real humans (including a cool sports-captain team draft trick!).
6. **Relevance Feedback & Query Expansion** — the **Rocchio Algorithm**, **Pseudo-Relevance Feedback**, and synonyms to rescue short or tricky queries.

---

## 1. Why Evaluation Matters: You Can't Improve What You Can't Measure!

Imagine coaching two basketball players and never keeping track of who actually makes their shots. You'd just be guessing! Search engineering is the exact same way.

But grading a search engine is trickier than grading a math test, because **relevance is about humans**:
* If Ryan searches `"cats in space"`, a playful story about space cats is a **home run**.
* An article about everyday cat care is **pretty helpful** (covers cats!).
* An article about rockets to Mars is **slightly helpful** (covers space!).
* An article about a pizza-baking robot is **totally off-topic**.

How do we turn messy human judgment into rock-solid numbers?

---

## 2. The Cranfield Paradigm & Test Collections

Back in the 1960s in Cranfield, England, a librarian named Cyril Cleverdon invented the gold-standard way to test search engines offline—still called **The Cranfield Paradigm**.

Every Cranfield **Test Collection** has **3 ingredients**:

1. **A Document Collection (Corpus):** The library of documents to search (e.g., our 5 Space Cats docs—or millions of news/web pages!).
2. **A Set of Information Needs / Queries (Topics):** A list of real questions users want answered.
3. **Relevance Judgments (`qrels`):** Human judges read documents and label how relevant each document is to each query (either **Binary** `0 / 1`, or **Graded** like `0, 1, 2, 3`).

```mermaid
flowchart LR
    C["1. Document Collection"] --> S["Search Engine Under Test"]
    Q["2. Test Queries (Topics)"] --> S
    S --> R["Ranked Results List"]
    R --> E["Evaluator (Grades the List)"]
    J["3. Human Answer Key (qrels)"] --> E
    E --> M["Scores: P@K, MAP, MRR, NDCG"]
```

### Wait—How Do Humans Judge Millions of Documents?! (**Pooling**)

Real benchmarks like **TREC** (Text REtrieval Conference) and **MS MARCO** contain *millions* of documents. No human could read all of them for every single query!

So TREC invented **Pooling**:
* **Plain English:** Run **10 different search engines** on the same query, grab the **top 100 results** from each engine, toss them into one shared "pool" (removing duplicates), and have human judges grade *only* the few hundred documents in that pool! Anything nobody put in the top 100 is assumed non-relevant.
* It's not 100% perfect, but it's fast, affordable, and remarkably accurate for comparing engines side-by-side!

---

## 3. Unranked Metrics: Precision, Recall & F1 Score

First, suppose a search engine returns an **unranked set** of results (like a Boolean query in Part 2). Imagine you are fishing in a pond that has some **good fish** (relevant docs) and some **old boots** (non-relevant docs).

When you pull up your net, every item in the pond falls into one of **4 boxes**—called a **Confusion Matrix**:

| | **Actually Relevant** (Good Fish) | **Actually Non-Relevant** (Old Boot) |
| :--- | :---: | :---: |
| **Retrieved** (In Your Net) | **TP** — *True Positive* (Caught a good fish! 🎉) | **FP** — *False Positive* (Oops, caught an old boot!) |
| **Not Retrieved** (Left in Pond) | **FN** — *False Negative* (Good fish that got away!) | **TN** — *True Negative* (Correctly ignored an old boot!) |

Now meet the two superstars of evaluation:

### 1. Precision ("How clean is my catch?")
* **Plain English:** Out of all the documents your engine returned, what fraction were actually relevant?
* **Formula:**
  $$\text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP}} = \frac{\text{Relevant docs retrieved}}{\text{Total docs retrieved}}$$

### 2. Recall ("Did I catch ALL the good fish?")
* **Plain English:** Out of all the relevant documents hiding in the whole library, what fraction did your engine manage to find?
* **Formula:**
  $$\text{Recall} = \frac{\text{TP}}{\text{TP} + \text{FN}} = \frac{\text{Relevant docs retrieved}}{\text{Total relevant docs in library}}$$

### The Precision–Recall Tradeoff (Worked on Our Space Cats Library!)

For the query **`"cats in space"`**, suppose our human answer key says **2 documents are relevant**: **`{Doc 1, Doc 3}`** (out of 5 docs total). Compare two Boolean queries:

* **Strict Query (`cat AND space`)** → returns `{Doc 1}` only:
  * $\text{TP} = 1$, $\text{FP} = 0$, $\text{FN} = 1$ (missed Doc 3!), $\text{TN} = 3$.
  * $\text{Precision} = \frac{1}{1} = \mathbf{1.00}$ (100% pure!), $\text{Recall} = \frac{1}{2} = \mathbf{0.50}$ (missed half the good docs!).
* **Wide-Net Query (`cat OR space`)** → returns `{Doc 1, Doc 3, Doc 4, Doc 5}`:
  * $\text{TP} = 2$, $\text{FP} = 2$ (grabbed Docs 4 & 5), $\text{FN} = 0$, $\text{TN} = 1$ (Doc 2).
  * $\text{Precision} = \frac{2}{4} = \mathbf{0.50}$ (half junk!), $\text{Recall} = \frac{2}{2} = \mathbf{1.00}$ (caught every single relevant doc!).

**See the tug-of-war?**
* A **web shopper** or casual googler usually cares most about **Precision** (just give me 3 great links right now!).
* A **patent lawyer** or **medical researcher** cares deeply about **Recall** (missing *even one* important document could be a huge mistake!).

### 3. F1 Score: Why We Use the *Harmonic Mean* (Not Ordinary Average!)

What if you want **one combined grade** that balances Precision and Recall? Watch what happens if you try an *ordinary average* on a **lazy cheating engine** that simply dumps **all 100 documents** in a library (where only 2 are relevant) onto your screen:
* $\text{Recall} = \frac{2}{2} = \mathbf{1.00}$ (100%!)
* $\text{Precision} = \frac{2}{100} = \mathbf{0.02}$ (2% — awful!)
* *Ordinary average:* $\frac{1.00 + 0.02}{2} = \mathbf{0.51}$ (51%! Way too generous for dumping 98 junk pages on you!)

To catch that cheater, IR uses the **F1 Score**, which is the **harmonic mean** of Precision ($P$) and Recall ($R$):
* **Plain English:** Multiply $2 \times P \times R$ and divide by $(P + R)$. A harmonic mean gets dragged *hard* toward whichever number is smaller—so you can ONLY get a high F1 if **BOTH** Precision and Recall are high!
* **Formula:**
  $$F_1 = \frac{2 \cdot P \cdot R}{P + R}$$

Let's test F1 on our examples:
* **Lazy 100-doc dumper** ($P=0.02, R=1.00$): $F_1 = \dfrac{2 \times 0.02 \times 1.00}{0.02 + 1.00} = \dfrac{0.04}{1.02} = \mathbf{0.0392}$ (3.9%! Cheater busted!)
* **Both `cat AND space` ($P=1.0, R=0.5$) and `cat OR space` ($P=0.5, R=1.0$):**
  $$F_1 = \frac{2 \times 1.0 \times 0.5}{1.0 + 0.5} = \frac{1.0}{1.5} = \mathbf{0.6667}$$

> ### Pause & Breathe: Big Idea Recap #1
> * The **Cranfield Paradigm** grades search engines offline using **Documents + Queries + Human Judgments (`qrels`)**, using **Pooling** when corpora are huge.
> * **Precision** = purity of what you retrieved; **Recall** = completeness of what you found.
> * **F1 Score** uses the harmonic mean so an engine can't fake a good grade by returning everything!

---

### 🧩 Try It Yourself! #1: Grade the Rescue Bot

A mini-library has **10 documents**, and **4** of them are truly relevant to Ryan's query. A search engine returns **5 documents**, and **3** of those 5 are relevant.

Compute **Precision**, **Recall**, and **F1 Score**!

<details>
<summary>Check your answer</summary>

* $\text{TP} = 3$, $\text{FP} = 5 - 3 = 2$, $\text{FN} = 4 - 3 = 1$, $\text{TN} = 4$.
* **Precision:** $P = \dfrac{3}{5} = \mathbf{0.6000}$ (60%).
* **Recall:** $R = \dfrac{3}{4} = \mathbf{0.7500}$ (75%).
* **F1 Score:** $F_1 = \dfrac{2 \times 0.60 \times 0.75}{0.60 + 0.75} = \dfrac{0.90}{1.35} = \mathbf{0.6667}$ (66.7%).

</details>

---

## 4. Ranked Binary Metrics: Order Matters!

Real search engines don't return a jumbled pile—they return a **ranked list** (#1, #2, #3, ...). Putting the best answer at **#1** is way better than burying it at **#3**!

### Our Head-to-Head Evaluation Arena (Used for the Rest of Part 4!)

* **Query:** **`"cats in space"`**
* **Binary Relevant Answer Key:** **`{Doc 1, Doc 3}`** ($R = 2$ relevant docs total)
* **Graded Relevance Answer Key (0–3 stars):**
  * `Doc 1` (Space Cats) = **3** *(Perfect match!)*
  * `Doc 3` (Cat Care) = **2** *(Great partial match — all about cats!)*
  * `Doc 4` (Space Mission) = **1** *(Okay partial match — space, no cats)*
  * `Doc 5` (Laser Tag) = **1** *(Okay partial match — mentions space station)*
  * `Doc 2` (Pizza Robot) = **0** *(Not relevant)*
* **Two Rival Search Engines:**
  * **System A** ranks: **`[Doc 1, Doc 5, Doc 3, Doc 4, Doc 2]`** *(Notice: slipped Doc 5 ahead of Doc 3!)*
  * **System B** ranks: **`[Doc 1, Doc 3, Doc 4, Doc 5, Doc 2]`** *(Notice: nailed the top 2!)*

Let's grade **System A vs. System B** with every major ranked binary metric!

### 1. Precision@K, Recall@K & F1@K ("Draw a Line After Rank $K$")
* **Plain English:** Chop the ranked list after the top $K$ results (say, top 3 results) and compute Precision, Recall, and F1 on just those top $K$ items!

Let's walk through ranks $K = 1, 2, 3, 5$ for both engines (remembering binary relevant = `{Doc 1, Doc 3}`, total relevant $R = 2$):

| Cutoff ($K$) | System A Top-$K$ (`[1, 5, 3, 4, 2]`) | System A **P@K** | System A **R@K** | System B Top-$K$ (`[1, 3, 4, 5, 2]`) | System B **P@K** | System B **R@K** |
| :---: | :--- | :---: | :---: | :--- | :---: | :---: |
| **$K = 1$** | `[1✅]` | $1/1 = \mathbf{1.0000}$ | $1/2 = \mathbf{0.5000}$ | `[1✅]` | $1/1 = \mathbf{1.0000}$ | $1/2 = \mathbf{0.5000}$ |
| **$K = 2$** | `[1✅, 5❌]` | $1/2 = \mathbf{0.5000}$ | $1/2 = \mathbf{0.5000}$ | `[1✅, 3✅]` | $2/2 = \mathbf{1.0000}$ | $2/2 = \mathbf{1.0000}$ |
| **$K = 3$** | `[1✅, 5❌, 3✅]` | $2/3 = \mathbf{0.6667}$ | $2/2 = \mathbf{1.0000}$ | `[1✅, 3✅, 4❌]` | $2/3 = \mathbf{0.6667}$ | $2/2 = \mathbf{1.0000}$ |
| **$K = 5$** | `[1✅, 5❌, 3✅, 4❌, 2❌]` | $2/5 = \mathbf{0.4000}$ | $2/2 = \mathbf{1.0000}$ | `[1✅, 3✅, 4❌, 5❌, 2❌]` | $2/5 = \mathbf{0.4000}$ | $2/2 = \mathbf{1.0000}$ |

And at $K = 3$, let's compute **F1@3** for BOTH systems:
$$F_1@3 = \frac{2 \times P@3 \times R@3}{P@3 + R@3} = \frac{2 \times (2/3) \times 1}{(2/3) + 1} = \frac{4/3}{5/3} = \frac{4}{5} = \mathbf{0.8000}$$

**WAIT A SECOND!** Look at $K = 3$: **System A and System B TIE** on `P@3` (`0.6667`), `R@3` (`1.0000`), and `F1@3` (`0.8000`)! Why? Because `P@3` doesn't care *where* inside the top 3 the hits sit! We need metrics that **notice System B's better ordering**!

### 2. R-Precision ("Check at Exactly $R$, the Number of Relevant Docs")
* **Plain English:** If a query has $R$ relevant documents in total, just check **Precision@R**! (Bonus: at rank $R$, Precision and Recall are mathematically equal!)
* Here $R = 2$, so **R-Precision = P@2**:
  * **System A:** $P@2 = \mathbf{0.5000}$
  * **System B:** $P@2 = \mathbf{1.0000}$ (Finally spots that System B is better!)

### 3. Average Precision (AP) & Mean Average Precision (MAP)
**Average Precision (AP)** is a superstar binary metric because it cares about the exact rank of **every single relevant document**!
* **Plain English:** Walk down the ranked list. Every time you hit a **relevant** document, write down the current `Precision@rank`. At the end, average those numbers across all $R$ relevant documents! (If a relevant doc is never retrieved, it contributes $0$.)
* **Formula:**
  $$\text{AP} = \frac{1}{R} \sum_{k=1}^{n} P@k \cdot \text{rel}(k)$$
  where $\text{rel}(k) = 1$ if the doc at rank $k$ is relevant, and $0$ otherwise.

Watch AP separate System A from System B on `"cats in space"` ($R = 2$):
* **System A (`[1✅, 5❌, 3✅, 4❌, 2❌]`):**
  * Relevant hit #1 (`Doc 1`) at rank **1** → $P@1 = \frac{1}{1} = 1.0000$
  * Relevant hit #2 (`Doc 3`) at rank **3** → $P@3 = \frac{2}{3} = 0.6667$
  * $$\text{AP}_A = \frac{1.0000 + 0.6667}{2} = \frac{5}{6} = \mathbf{0.8333}$$
* **System B (`[1✅, 3✅, 4❌, 5❌, 2❌]`):**
  * Relevant hit #1 (`Doc 1`) at rank **1** → $P@1 = \frac{1}{1} = 1.0000$
  * Relevant hit #2 (`Doc 3`) at rank **2** → $P@2 = \frac{2}{2} = 1.0000$
  * $$\text{AP}_B = \frac{1.0000 + 1.0000}{2} = \mathbf{1.0000}$$

**What about MAP (Mean Average Precision)?** Never judge a search engine from a single query! **MAP** simply averages the AP scores across a whole test suite of $Q$ queries:
$$\text{MAP} = \frac{1}{|Q|} \sum_{q=1}^{|Q|} \text{AP}(q)$$

### 4. Reciprocal Rank (RR) & Mean Reciprocal Rank (MRR)
Sometimes you don't want 10 relevant pages—you just want **ONE right answer as fast as possible** (like searching `"NASA official website"` or `"capital of Peru"`). That's what **MRR** measures!
* **Plain English:** Find the rank of the **very first** relevant document ($\text{rank}_1$) and flip it into a fraction: $\dfrac{1}{\text{rank}_1}$.
  * First hit at **#1** → $\text{RR} = 1/1 = \mathbf{1.0000}$
  * First hit at **#2** → $\text{RR} = 1/2 = \mathbf{0.5000}$
  * First hit at **#3** → $\text{RR} = 1/3 = \mathbf{0.3333}$
* **Mean Reciprocal Rank (MRR)** averages $\text{RR}$ across all $Q$ queries:
  $$\text{MRR} = \frac{1}{|Q|} \sum_{q=1}^{|Q|} \frac{1}{\text{rank}_{1}(q)}$$

On `"cats in space"` alone, both System A and System B put `Doc 1` at Rank #1, so **both get $\text{RR} = 1/1 = 1.0000$**! Now watch what happens when we run a **3-query mini-benchmark**:

| Test Query | System A (AP / RR) | System B (AP / RR) |
| :--- | :---: | :---: |
| **Q1: `"cats in space"`** (`rel = {1, 3}`) | AP = `0.8333` / RR = `1.0000` (1st hit #1) | AP = `1.0000` / RR = `1.0000` (1st hit #1) |
| **Q2: `"robot pizza"`** (`rel = {2}`) | AP = `0.5000` / RR = `0.5000` (1st hit #2) | AP = `1.0000` / RR = `1.0000` (1st hit #1) |
| **Q3: `"mars rocket"`** (`rel = {4}`) | AP = `0.3333` / RR = `0.3333` (1st hit #3) | AP = `1.0000` / RR = `1.0000` (1st hit #1) |
| **3-Query Average** | **MAP = `0.5556`** / **MRR = `0.6111`** | **MAP = `1.0000`** / **MRR = `1.0000`** |

*(Check: System A $\text{MAP} = (5/6 + 1/2 + 1/3)/3 = (10/6)/3 = 10/18 \approx 0.5556$; $\text{MRR} = (1 + 1/2 + 1/3)/3 = (11/6)/3 = 11/18 \approx 0.6111$.)*

---

## 5. Graded Relevance & NDCG: Beyond Yes/No!

Wait—binary metrics forced `Doc 1` (exact space cats!), `Doc 3` (cat care), and `Doc 4` (space mission) into crude `Yes` or `No` boxes. In real life, relevance has **shades of awesome** (0 = irrelevant, 1 = okay, 2 = good, 3 = perfect!).

To grade ranked lists with **0–3 star ratings**, modern search engines use the reigning king of ranking metrics: **NDCG** (**Normalized Discounted Cumulative Gain**). Don't let the 4-word name intimidate you—let's build it **one letter at a time**!

### Letter 1: CG (Cumulative Gain) — "Add Up the Stars"
Simply add the relevance grades of the top $K$ results:
* System A grades (`[3, 1, 2, 1, 0]`): $\text{CG}@5 = 3 + 1 + 2 + 1 + 0 = \mathbf{7}$.
* System B grades (`[3, 2, 1, 1, 0]`): $\text{CG}@5 = 3 + 2 + 1 + 1 + 0 = \mathbf{7}$.
* *Problem:* CG ignores order! Both tie at 7!

### Letter 2: DCG (Discounted Cumulative Gain) — "Shrink Lower Ranks!"
Users look at #1 way more than #4. So we **discount** (divide) each position $i$ by $\log_2(i + 1)$—and in the **standard exponential gain** version, we also boost top-star matches using $2^{\text{rel}_i} - 1$ (so a 3-star match gets $2^3 - 1 = \mathbf{7}$ points, a 2-star match gets $2^2 - 1 = \mathbf{3}$ points, a 1-star gets $\mathbf{1}$, and 0-star gets $\mathbf{0}$!).

> ### Gentle Math: What Is $\log_2(i + 1)$?
> Just like $\log_{10}$ counts powers of $10$, **$\log_2(x)$ counts powers of $2$** ("how many times do you double $1$ to reach $x$?"):
> * Rank $i = 1$: $\log_2(1 + 1) = \log_2(2) = \mathbf{1.0000}$ *(No discount at #1!)*
> * Rank $i = 2$: $\log_2(2 + 1) = \log_2(3) \approx \mathbf{1.5850}$
> * Rank $i = 3$: $\log_2(3 + 1) = \log_2(4) = \mathbf{2.0000}$ *(Half credit at #3!)*
> * Rank $i = 4$: $\log_2(4 + 1) = \log_2(5) \approx \mathbf{2.3219}$
> * Rank $i = 5$: $\log_2(5 + 1) = \log_2(6) \approx \mathbf{2.5850}$

* **Standard (Exponential Gain) DCG@K Formula:**
  $$\text{DCG}@K = \sum_{i=1}^{K} \frac{2^{\text{rel}_i} - 1}{\log_2(i + 1)}$$

*(Good to know! Some textbooks and libraries also use the **Linear Gain** variant, $\text{DCG}_{\text{lin}}@K = \sum_{i=1}^{K} \dfrac{\text{rel}_i}{\log_2(i + 1)}$, which skips the $2^{\text{rel}_i} - 1$ power boost. We'll show both below so you recognize either one in the wild!)*

### Letter 3 & 4: IDCG & NDCG — "Divide by a Perfect Score (0 to 1)!"
Is a DCG of `9.56` good or bad? You can't tell unless you know the **maximum possible score** for this query!
* **IDCG@K (Ideal DCG):** Sort all documents from highest grade to lowest (`[3, 2, 1, 1, 0]`) and compute its DCG!
* **NDCG@K (Normalized DCG):** Divide your engine's DCG by the Ideal DCG!
  $$\text{NDCG}@K = \frac{\text{DCG}@K}{\text{IDCG}@K}$$
  Now **every query sits on a clean 0.0 to 1.0 (0% to 100%) scale**, so you can average NDCG across hundreds of queries!

### Step-by-Step NDCG@5 Showdown: System A vs. System B (`"cats in space"`)

Notice that the **Ideal ordering** is `[3, 2, 1, 1, 0]`—which is **System B** (`[Doc 1, Doc 3, Doc 4, Doc 5, Doc 2]`)!

| Rank ($i$) | Discount $\log_2(i+1)$ | **System A** (`[1, 5, 3, 4, 2]`) Grade $\to 2^{\text{rel}}-1$ | System A Term $\dfrac{2^{\text{rel}}-1}{\log_2(i+1)}$ | **System B / Ideal** (`[1, 3, 4, 5, 2]`) Grade $\to 2^{\text{rel}}-1$ | System B / Ideal Term $\dfrac{2^{\text{rel}}-1}{\log_2(i+1)}$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | $1.0000$ | Doc 1: `3` $\to 7$ | $7 / 1.0000 = \mathbf{7.0000}$ | Doc 1: `3` $\to 7$ | $7 / 1.0000 = \mathbf{7.0000}$ |
| **2** | $1.5850$ | Doc 5: `1` $\to 1$ | $1 / 1.5850 = \mathbf{0.6309}$ | Doc 3: `2` $\to 3$ | $3 / 1.5850 = \mathbf{1.8928}$ |
| **3** | $2.0000$ | Doc 3: `2` $\to 3$ | $3 / 2.0000 = \mathbf{1.5000}$ | Doc 4: `1` $\to 1$ | $1 / 2.0000 = \mathbf{0.5000}$ |
| **4** | $2.3219$ | Doc 4: `1` $\to 1$ | $1 / 2.3219 = \mathbf{0.4307}$ | Doc 5: `1` $\to 1$ | $1 / 2.3219 = \mathbf{0.4307}$ |
| **5** | $2.5850$ | Doc 2: `0` $\to 0$ | $0 / 2.5850 = \mathbf{0.0000}$ | Doc 2: `0` $\to 0$ | $0 / 2.5850 = \mathbf{0.0000}$ |
| **Total** | — | **DCG@5** = | **9.5616** | **IDCG@5 (and Sys B)** = | **9.8235** |

Now divide by $\text{IDCG}@5 = 9.8235$:
* **System A $\text{NDCG}@5$:** $\dfrac{9.5616}{9.8235} = \mathbf{0.9733}$ (97.3%)
* **System B $\text{NDCG}@5$:** $\dfrac{9.8235}{9.8235} = \mathbf{1.0000}$ (100% — perfect!)

*(Quick check with the **Linear Gain** variant $\sum \text{rel}_i / \log_2(i+1)$: System A gets $3.0000 + 0.6309 + 1.0000 + 0.4307 + 0 = \mathbf{5.0616}$, Ideal / System B gets $3.0000 + 1.26186 + 0.5000 + 0.43068 + 0 = \mathbf{5.1925}$ using exact unrounded terms, so $\text{NDCG}_{\text{lin}}@5$ is $\mathbf{0.9748}$ for System A and $\mathbf{1.0000}$ for System B! Both variants agree: System B wins, while exponential gain penalizes putting the 2-star doc behind the 1-star doc slightly more sharply!)*

### Complete Scorecard Summary: System A vs. System B (`"cats in space"`)

| Metric | System A `[1, 5, 3, 4, 2]` | System B `[1, 3, 4, 5, 2]` | Did It Spot That System B Is Better? |
| :--- | :---: | :---: | :---: |
| **Precision@3** | `0.6667` | `0.6667` | No (tie!) |
| **Recall@3** | `1.0000` | `1.0000` | No (tie!) |
| **F1@3** | `0.8000` | `0.8000` | No (tie!) |
| **Reciprocal Rank (this query)** | `1.0000` | `1.0000` | No (both got #1 right!) |
| **R-Precision (`P@2`)** | `0.5000` | **1.0000** | **Yes!** |
| **Average Precision (AP)** | `0.8333` | **1.0000** | **Yes!** |
| **NDCG@5 (standard exp gain)** | `0.9733` | **1.0000** | **Yes — and uses 0–3 grades!** |
| **NDCG@5 (linear gain variant)** | `0.9748` | **1.0000** | **Yes!** |

> ### Pause & Breathe: Big Idea Recap #2
> * **P@K**, **R@K**, and **F1@K** evaluate a Top-$K$ slice, ignoring internal order.
> * **AP / MAP** reward putting *every* relevant document high; **MRR** focuses purely on finding the *first* right answer fast.
> * **NDCG@K** handles **graded star ratings (0–3)**, discounts lower ranks with $\log_2(i+1)$, and normalizes to a clean `0.0–1.0` score!

---

### 🧩 Try It Yourself! #2: Grade a Third Challenger ("System C")!

Suppose **System C** enters the `"cats in space"` arena and returns **`[Doc 2, Doc 1, Doc 4, Doc 3, Doc 5]`** (so it accidentally put `Pizza Robot` at #1!).
Remember: Binary relevant = `{Doc 1, Doc 3}` ($R = 2$); grades = `Doc 1: 3, Doc 3: 2, Doc 4: 1, Doc 5: 1, Doc 2: 0`; $\text{IDCG}@5 = 9.8235$.

Compute System C's:
1. **Precision@3** and **Recall@3**
2. **Reciprocal Rank (RR)** and **Average Precision (AP)**
3. *(Challenge!)* **NDCG@5** using standard exponential gain!

<details>
<summary>Check your answer</summary>

System C's list is `[Doc 2❌(0), Doc 1✅(3), Doc 4❌(1), Doc 3✅(2), Doc 5❌(1)]`.

1. **Top 3** = `[Doc 2❌, Doc 1✅, Doc 4❌]` (only 1 relevant doc in top 3):
   * **P@3** = $1 / 3 = \mathbf{0.3333}$
   * **R@3** = $1 / 2 = \mathbf{0.5000}$
2. **RR & AP:**
   * First relevant doc (`Doc 1`) is at **Rank 2** → **RR** = $1 / 2 = \mathbf{0.5000}$.
   * Relevant docs appear at **Rank 2** ($P@2 = 1/2 = 0.50$) and **Rank 4** ($P@4 = 2/4 = 0.50$):
     $$\text{AP} = \frac{0.50 + 0.50}{2} = \mathbf{0.5000}$$
3. **Standard Exponential NDCG@5:**
   * Rank 1 (`Doc 2`, grade 0): $0 / 1.0000 = 0.0000$
   * Rank 2 (`Doc 1`, grade 3 → $2^3-1=7$): $7 / 1.5850 = 4.4165$
   * Rank 3 (`Doc 4`, grade 1 → $2^1-1=1$): $1 / 2.0000 = 0.5000$
   * Rank 4 (`Doc 3`, grade 2 → $2^2-1=3$): $3 / 2.3219 = 1.2920$
   * Rank 5 (`Doc 5`, grade 1 → $2^1-1=1$): $1 / 2.5850 = 0.3869$
   * $\text{DCG}@5 = 0 + 4.4165 + 0.5000 + 1.2920 + 0.3869 = \mathbf{6.5954}$
   * $\text{NDCG}@5 = \dfrac{6.5954}{9.8235} = \mathbf{0.6714}$ (67.1% — putting junk at #1 hurts badly!)

</details>

---

## 6. Online / User-Centered Evaluation: Testing With Real Humans!

Offline Cranfield tests are awesome, but human judges sitting in a lab aren't always the same as *real users* searching at midnight! Once a new ranking idea passes offline tests, search companies test it **online** with real users.

### Four Key Real-User Signals (and Traps!)

1. **Click-Through Rate (CTR):** What percentage of searches result in a click on result #1 (or any result)?
   * *Example:* If 420 out of 1,000 searchers click result #1, $\text{CTR}@1 = 42.0\%$.
   * *Watch out for Clickbait!* A sensational headline (`"YOU WON'T BELIEVE THIS SPACE CAT SECRET!!"`) gets tons of clicks even if the page is total trash!
2. **Dwell Time:** How long the user stays on the clicked page before hitting the Back button.
   * **Long dwell time** (e.g., 3 minutes reading) → Happy user!
   * **Short dwell time / Bounce / "Pogo-sticking"** (click result #1 → bounce back in 4 seconds → click #2 → bounce back in 3 seconds!) → Unhappy user!
3. **Position Bias:** Here's a funny quirk of human brains—**people trust Rank #1 so much that they click it way more often than Rank #5, even when Rank #5 is actually better!** Engineers must never treat raw clicks as pure truth without accounting for position bias.

### A/B Testing (The Classic Split Experiment)
* **Plain English:** Secretly split live searchers randomly into two groups:
  * **Group A (Control, 50%):** Sees the current search engine (System A).
  * **Group B (Treatment, 50%):** Sees the new upgraded engine (System B).
* Run for a week and compare real metrics (like long-dwell clicks and low bounce rate). If Group B wins by a statistically reliable margin, ship System B to everyone!

### Team Draft Interleaving (The Playground-Captains Superpower!)
A/B testing is great, but it has a catch: different users search different things, so you often need **hundreds of thousands** of users to be sure who won.

Enter **Team Draft Interleaving**—a wildly clever trick that acts like **two gym-class captains taking turns drafting players**!

```mermaid
flowchart TD
    A["Ranker A List: [Doc 1, Doc 5, Doc 3, Doc 4]"] --> D["Coin Flip: Who Picks First? (Say B!)"]
    B["Ranker B List: [Doc 1, Doc 3, Doc 4, Doc 5]"] --> D
    D --> M["Interleaved List: #1 Doc 1 (B), #2 Doc 5 (A), #3 Doc 3 (B), #4 Doc 4 (A)"]
    M --> C["User Clicks #1 (Doc 1) and #3 (Doc 3)"]
    C --> W["Scoreboard: B gets 2 clicks, A gets 0 -> Ranker B Wins!"]
```

Let's walk through **Team Draft Interleaving** step-by-step on `"cats in space"`:
1. **System A's wishlist:** `[Doc 1, Doc 5, Doc 3, Doc 4]`
2. **System B's wishlist:** `[Doc 1, Doc 3, Doc 4, Doc 5]`
3. **Flip a coin** to be totally fair about Position Bias! Suppose **B** wins the coin flip for Round 1:
   * **B picks first:** grabs its top untaken doc → **`Doc 1`** (placed at #1, tagged **Team B**).
   * **A picks next:** `Doc 1` is already taken, so A skips to its next untaken doc → **`Doc 5`** (placed at #2, tagged **Team A**).
4. **Round 2** (flip again, say **B** goes first):
   * **B picks:** top untaken doc → **`Doc 3`** (placed at #3, tagged **Team B**).
   * **A picks:** `Doc 1, Doc 5, Doc 3` are taken, so A grabs **`Doc 4`** (placed at #4, tagged **Team A**).
5. The single user sees one normal list: **`[Doc 1, Doc 5, Doc 3, Doc 4]`**. If the user clicks `Doc 1` and `Doc 3`, **Team B wins 2–0**!

Because both engines compete on the **exact same user and exact same query**, Team Draft Interleaving is **10× to 100× more sensitive** than A/B testing—you find the winner with far fewer users!

---

## 7. Improving Queries: Relevance Feedback & Query Expansion

Everything so far tried to make the *ranking math* smarter. Now flip the question around:

> *"What if the user's **query** itself is too short, vague, or uses different words than the best documents?"*

Suppose Ryan simply types **`"space"`** (just 1 word!), even though in his head he really wants **cute space cats**, NOT Mars rockets! That's the **vocabulary mismatch** problem. Here are **four ways** search engines help fix the query!

### 1. Explicit Relevance Feedback & the Rocchio Algorithm

**Explicit Relevance Feedback** means literally asking the user: *"Check the boxes next to the results you liked (and the ones you hated), and I'll search again!"*

How does the engine update the query vector? With the famous **Rocchio Algorithm**!
* **Plain English:** Start with your original query arrow ($\vec{q}_0$). **Pull it closer** to the average (center) of the documents you **liked**, and **push it away** from the average of the documents you **hated**!

```text
   space (y-axis)
     ^
 1.2 |              * q_new (0.75, 1.125)  <-- Moved TOWARD cats, kept space!
 1.0 | * q0 (0, 1)  &  Doc 4 (hated!)    * Doc 1 (liked: 1, 1)
     |     \                           /
 0.5 |       \     [Liked Center: (1, 0.5)]
     |         \
 0.0 +---------------------------------------* Doc 3 (liked: 1, 0) --> cat (x-axis)
       0.0          0.5          0.75        1.0
```

* **Rocchio Formula:**
  $$\vec{q}_{\text{new}} = \alpha \cdot \vec{q}_0 + \beta \cdot \left(\frac{1}{|D_r|} \sum_{\vec{d} \in D_r} \vec{d}\right) - \gamma \cdot \left(\frac{1}{|D_{nr}|} \sum_{\vec{d} \in D_{nr}} \vec{d}\right)$$
  Let's unpack every symbol:
  * $\vec{q}_0$: original query vector.
  * $D_r$: set of **relevant (liked)** documents; $\frac{1}{|D_r|}\sum \vec{d}$ is their average vector (**centroid**).
  * $D_{nr}$: set of **non-relevant (disliked)** documents; $\frac{1}{|D_{nr}|}\sum \vec{d}$ is their centroid.
  * **Three dials** (classic defaults: $\alpha = 1.0$, $\beta = 0.75$, $\gamma = 0.25$):
    * $\alpha$ ("alpha"): how much to remember your original query.
    * $\beta$ ("beta"): how strongly to pull toward liked docs (usually bigger than $\gamma$, because knowing what you *want* is more focused than all the millions of things you *don't* want!).
    * $\gamma$ ("gamma"): how strongly to push away from disliked docs. *(Any coordinate that dips below $0$ is clipped to $0$, since negative word weights make no sense in TF-IDF!)*

#### Worked 2D Rocchio Example (`(cat, space)` Axes!)
* Ryan searches `"space"` → $\vec{q}_0 = (0.0,\; 1.0)$.
* Ryan marks **Doc 1** $(1.0, 1.0)$ and **Doc 3** $(1.0, 0.0)$ as **Relevant ($D_r$)**:
  * Relevant centroid = $\left(\frac{1.0 + 1.0}{2},\; \frac{1.0 + 0.0}{2}\right) = \mathbf{(1.0,\; 0.5)}$.
* Ryan marks **Doc 4** $(0.0, 1.0)$ (Mars rockets—no cats!) as **Non-Relevant ($D_{nr}$)**:
  * Non-relevant centroid = $\mathbf{(0.0,\; 1.0)}$.
* Plug into Rocchio ($\alpha = 1.0$, $\beta = 0.75$, $\gamma = 0.25$):
  * `cat` coordinate: $1.0(0.0) + 0.75(1.0) - 0.25(0.0) = \mathbf{0.750}$
  * `space` coordinate: $1.0(1.0) + 0.75(0.5) - 0.25(1.0) = 1.0 + 0.375 - 0.25 = \mathbf{1.125}$
* **Result:** $\vec{q}_{\text{new}} = \mathbf{(0.750,\; 1.125)}$! Even though Ryan never typed `"cat"`, Rocchio automatically learned to add `"cat"` (`0.750`) to his search!

### 2. Implicit Feedback (No Annoying Checkboxes!)
Most real users are too impatient to click "Relevant / Not Relevant" buttons! **Implicit Feedback** quietly watches user behavior instead:
* Clicked a link and stayed 2 minutes? Treat it as a soft *relevant* signal!
* Skipped #1 and clicked #3? Soft signal that #3 beat #1!

### 3. Pseudo-Relevance Feedback (PRF / Blind Feedback)
What if you want Rocchio's superpower **automatically on the very first search**, before the user clicks *anything*?

That's **Pseudo-Relevance Feedback (PRF)**—also called **Blind Feedback**:
1. Run the user's original query (e.g., with BM25).
2. **Assume** (blindly!) that the **top $K$ results** (say top 3–5 docs) are relevant!
3. Pull the highest-scoring extra terms out of those top $K$ documents, add them to the query, and run a **second search**!

```mermaid
flowchart LR
    Q0["Original Query"] --> S1["1st Search (BM25)"]
    S1 --> TopK["Grab Top-K Docs (Assume Relevant!)"]
    TopK --> Ext["Extract Best Expansion Terms"]
    Ext --> Q1["Expanded Query"]
    Q1 --> S2["2nd Search -> Final Ranked Results"]
```

* **Why it's awesome:** Usually boosts Recall *and* MAP—if you search `"Mars mission"`, the top docs naturally contain `"rocket"`, `"astronaut"`, and `"spacecraft"`, helping find even more great pages!
* **The Big Risk — Query Drift:** What if the initial top-$K$ results were **off-topic**? Suppose you search `"apple"` wanting the *fruit*, and the top 3 results are all about *iPhones*. Blind feedback grabs `"iPhone"`, `"MacBook"`, and `"iOS"`—and drags your second search *completely away* from fruit! That hijacking is called **Query Drift**.

### 4. Query Expansion (Synonyms & Word Buddies)
Instead of waiting for feedback, a search engine can also expand your query upfront using **global language knowledge**:
* **Hand-Built Thesauri & Lexical Databases (like WordNet):** A curated map of synonyms (`"cat"` $\to$ `"feline"`, `"kitten"`; `"car"` $\to$ `"automobile"`). Great for catching vocabulary mismatch—as long as you don't expand ambiguous words the wrong way (expanding `"bat"` to `"baseball"` when the user meant the flying mammal!).
* **Automatic Co-Occurrence:** Scan the whole library to see which words frequently hang out together in the same sentences (for example, `"mars"` hangs out with `"rocket"` and `"astronaut"`).
* **The Tradeoff:** Query expansion almost always boosts **Recall** (finds pages using different words), but if it gets over-eager, it can hurt **Precision** by pulling in loosely related pages!

> ### Pause & Breathe: Big Idea Recap #3
> * **Online evaluation** uses real user signals (**CTR**, **Dwell Time**, watching out for **Position Bias**) via **A/B Testing** or super-efficient **Team Draft Interleaving**.
> * **Relevance Feedback** improves the query itself: **Rocchio** moves the query vector toward liked docs and away from disliked ones; **Implicit Feedback** learns from clicks; **PRF** expands blindly from the top-$K$ (watch out for **Query Drift**!).
> * **Query Expansion** adds synonyms (like **WordNet**) or co-occurring words to bridge vocabulary mismatch.

---

### 🧩 Try It Yourself! #3: Move the Rocchio Vector!

Suppose Ryan searches `"space"` again ($\vec{q}_0 = (0.0,\; 1.0)$ on axes `(cat, space)`), marks **Doc 1** $(1.0, 1.0)$ as his *only* liked doc, and **Doc 4** $(0.0, 1.0)$ as his *only* disliked doc.

Compute $\vec{q}_{\text{new}}$ using Rocchio with **$\alpha = 1.0$, $\beta = 0.5$, $\gamma = 0.5$**!

<details>
<summary>Check your answer</summary>

* Relevant centroid = $(1.0,\; 1.0)$; Non-relevant centroid = $(0.0,\; 1.0)$.
* **`cat` coordinate:** $1.0(0.0) + 0.5(1.0) - 0.5(0.0) = \mathbf{0.5}$
* **`space` coordinate:** $1.0(1.0) + 0.5(1.0) - 0.5(1.0) = 1.0 + 0.5 - 0.5 = \mathbf{1.0}$
* **New query vector:** $\vec{q}_{\text{new}} = \mathbf{(0.5,\; 1.0)}$! Notice how the disliked `space`-only doc canceled out the extra `space` pull while leaving the new `cat` direction intact!

</details>

---

## What's Next?

You now know how to build classical search engines **and** grade them like a scientist! Up to this point, though, our documents lived quietly inside a small, friendly library where nobody was trying to cheat.

What happens when your library is the **entire World Wide Web**—billions of messy pages connected by hyperlinks, packed with sneaky spam sites, where you want Machine Learning itself to combine *hundreds* of ranking signals?

👉 **Continue to [Part 5: Search at Web Scale — Crawling, PageRank & Learning to Rank](part-5-web-search-and-ltr.md)**

🧪 *Want to reorder System A and System B yourself and watch P@3, AP, MRR, and NDCG@5 recalculate live? Jump into the **[Interactive IR Discovery Lab](ir-playground.html)**!*
