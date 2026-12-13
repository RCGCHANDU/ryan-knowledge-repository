# Part 3: Ranking the Best Answers — TF-IDF, Vectors, BM25 & Language Models

> **Navigation:** [← Part 2: Inverted Indexes & Boolean Search](part-2-indexes-and-boolean.md) | [Course Home](README.md) | [Part 4: Evaluation & Feedback →](part-4-evaluation-and-feedback.md) | [🧪 Try it in the Interactive Lab](ir-playground.html)

---

## What You'll Unlock in This Part

In Parts 1 and 2, you built a super-fast **inverted index** that finds matching documents in milliseconds using `AND`, `OR`, and `NOT`. That's awesome—until a search matches **10,000 web pages** and you have no idea which one to put at **#1**!

In this part, you'll unlock the classic ranking superpowers that put the *best* answer on top:

1. **Why Yes/No Search Isn't Enough** — the "feast or famine" problem and **Zone Scoring** (why a word in the title counts extra).
2. **Bag-of-Words & TF-IDF** — counting word clues (**Term Frequency**) and giving bonus points to rare detective words (**Inverse Document Frequency**).
3. **The Vector Space Model & Cosine Similarity** — turning documents into arrows in space and ranking them by the *angle* between arrows!
4. **Probabilistic Search & Okapi BM25** — the legendary formula that handles word-spam saturation and document length so well that modern search engines *still* use it every day.
5. **Statistical Language Models & Smoothing** — imagining every document as a "jar of words" and blending small jars with the whole library so one missing word never breaks your score.

Take your time! Every formula starts in plain English, every symbol gets unpacked, and we'll test every single method on the exact same 5-document library.

---

### Quick Refresher: Our "Space Cats Mini-Library" ($N = 5$ Documents)

Here are the 5 short documents we're using across the entire course:

| Doc ID | Title | Full Text | Word Count ($\|D\|$) | Cleaned & Stemmed Terms (after removing stopwords) |
| :--- | :--- | :--- | :---: | :--- |
| **Doc 1** | Space Cats | "Cats love chasing shiny red laser dots in space." | **9** | `cat`, `love`, `chase`, `shiny`, `red`, `laser`, `dot`, `space` (8 terms) |
| **Doc 2** | Pizza Robot | "A clever robot baked hot cheese pizza for hungry astronauts." | **10** | `clever`, `robot`, `bake`, `hot`, `cheese`, `pizza`, `hungry`, `astronaut` (8 terms) |
| **Doc 3** | Cat Care | "Cats sleep all day and love eating fresh tuna fish." | **10** | `cat`, `sleep`, `day`, `love`, `eat`, `fresh`, `tuna`, `fish` (8 terms) |
| **Doc 4** | Space Mission | "Astronauts fly fast rockets to Mars and explore deep space." | **10** | `astronaut`, `fly`, `fast`, `rocket`, `mars`, `explore`, `deep`, `space` (8 terms) |
| **Doc 5** | Laser Tag | "Red laser beams bounce off mirrors during space station laser tag games with robots." | **14** | `red`, `laser`, `beam`, `bounce`, `mirror`, `space`, `station`, `laser`, `tag`, `game`, `robot` (11 tokens; `laser` appears **2×**) |

* **Shared stopwords removed:** `a`, `all`, `and`, `during`, `for`, `in`, `off`, `to`, `with`.
* **Shared stems used:** `cats→cat`, `chasing→chase`, `dots→dot`, `baked→bake`, `astronauts→astronaut`, `eating→eat`, `rockets→rocket`, `beams→beam`, `mirrors→mirror`, `games→game`, `robots→robot`.
* **Total raw words:** $9 + 10 + 10 + 10 + 14 = 53$, so the average document length is $\text{avgdl} = 53 / 5 = \mathbf{10.6}$ words.
* **Our main test query in Part 3:** **`"red laser space"`**.

---

## 1. Why Boolean Search Breaks Down: "Feast or Famine"

Boolean search (using `AND`, `OR`, `NOT`) treats every document like a light switch: either **ON** (matches) or **OFF** (doesn't match). On a real library of millions of web pages, that light switch creates the **feast-or-famine problem**:

* **Famine (0 results):** You type `red AND laser AND space AND cats AND shiny`. One tiny typo or one missing synonym—like a great article that says `"feline"` instead of `"cats"`—and you get **zero results**.
* **Feast (10,000 unranked results):** You loosen it to `red OR laser OR space`. Now 10,000 pages light up! A page that mentions `"space"` once in a footer comment looks *just as good* as a whole book about red space lasers.

Nobody wants to read 10,000 unsorted pages. We need **Ranked Retrieval** (giving every document a numeric **relevance score** and sorting from highest to lowest—like a leaderboard!).

```mermaid
flowchart LR
    Q["User Query: 'red laser space'"] --> B["Boolean Search (Yes/No)"]
    Q --> R["Ranked Retrieval (Score & Sort)"]
    B --> BOut["Unordered Bag: {Doc 1, Doc 5} or {Doc 1, 4, 5}"]
    R --> ROut["Sorted Leaderboard: #1 Doc 1, #2 Doc 5, #3 Doc 4"]
```

### Bonus Clues: Parametric & Zone Scoring

Before we even count words in the main paragraph, notice that **where** a word appears matters!

* **Fields / Parametric Indexes** hold structured facts like *Author*, *Date Published*, or *Language* (great for filtering, like "published after 2023").
* **Zones** hold free-text regions of a document—most famously the **Title** vs. the **Body**.

Think about browsing a bookstore: if `"Space"` is printed in giant letters on the cover (Title), that book is probably *about* space. If `"space"` appears once on page 247 (Body), it might just be a passing mention.

In **Weighted Zone Scoring**, we give each zone a weight that adds up to $1.0$:
* Plain English: **Score = (Title weight × Title match) + (Body weight × Body match).**
* Formula:
  $$\text{Score}(D, Q) = \sum_{z} g_z \cdot s_z(D, Q)$$
  where $g_z$ is the importance weight of zone $z$ (e.g., $g_{\text{title}} = 0.6$, $g_{\text{body}} = 0.4$), and $s_z(D, Q)$ is $1$ if the query term matches in zone $z$ and $0$ otherwise.

Let's score our 5 docs for the query **`"space"`** with $g_{\text{title}} = 0.6$ and $g_{\text{body}} = 0.4$:

| Doc | Title | `"space"` in Title? | `"space"` in Body? | Zone Score ($0.6 \times \text{Title} + 0.4 \times \text{Body}$) |
| :--- | :--- | :---: | :---: | :---: |
| **Doc 1** | **Space** Cats | Yes ($1$) | Yes ($1$) | $0.6(1) + 0.4(1) = \mathbf{1.00}$ |
| **Doc 4** | **Space** Mission | Yes ($1$) | Yes ($1$) | $0.6(1) + 0.4(1) = \mathbf{1.00}$ |
| **Doc 5** | Laser Tag | No ($0$) | Yes ($1$) | $0.6(0) + 0.4(1) = \mathbf{0.40}$ |
| **Doc 2** | Pizza Robot | No ($0$) | No ($0$) | $0.6(0) + 0.4(0) = \mathbf{0.00}$ |
| **Doc 3** | Cat Care | No ($0$) | No ($0$) | $0.6(0) + 0.4(0) = \mathbf{0.00}$ |

Just like that, Docs 1 and 4 jump ahead of Doc 5 because `"space"` is right in their titles!

---

## 2. The Bag-of-Words Model

Now let's score the words inside the body text. Most classical ranking algorithms start with a delightfully simple trick called the **Bag-of-Words (BoW)** model.

* **Plain English:** Imagine cutting every word out of a document with scissors, tossing them into a paper lunch bag, and shaking it up.
* **What it keeps:** *Which* words appeared and *how many times* each word appeared.
* **What it throws away:** **Word order and grammar!**

Because it shakes up the bag, a Bag-of-Words model sees these two totally different sentences as **100% identical**:
> Sentence A: `"Cats chase red laser dots."` → `{cat: 1, chase: 1, dot: 1, laser: 1, red: 1}`
> Sentence B: `"Red laser dots chase cats."` → `{cat: 1, chase: 1, dot: 1, laser: 1, red: 1}`

Wait—isn't throwing away word order a weakness? **Yes!** (We'll fix that with neural networks in Part 6, and positional indexes in Part 2 already handle exact phrases!) Still, Bag-of-Words is shockingly effective and blazingly fast for figuring out *what topic* a document is about.

> ### Pause & Breathe: Big Idea Recap #1
> * Boolean search gives an unsorted Yes/No pile (**feast or famine**). Ranked retrieval scores every document so the best rises to #1.
> * **Zone Scoring** rewards matches in important spots like the Title over the Body.
> * **Bag-of-Words** treats a document as an unordered pile of word counts—simple, fast, and surprisingly strong for topic matching!

---

## 3. Term Frequency (TF) & Sublinear Scaling

Let's build our first real word-counting ranker! Suppose you search for **`"laser"`**:
* Doc 1 mentions `"laser"` **1 time**.
* Doc 5 mentions `"laser"` **2 times**.

Our first clue is **Term Frequency ($\text{tf}_{t,d}$)**: simply how many times term $t$ appears in document $d$.

### The "Spam Trap": Why 100 Mentions Isn't 100× Better Than 10

Here's a classic trap. Imagine a sneaky webpage that hides the word `"pizza"` **100 times** in tiny white text at the bottom of the page, while a genuinely awesome recipe page mentions `"pizza"` **10 times**. Is the sneaky page really **10 times** more relevant? Of course not!

Once a document mentions a word a few times, we already know it's about that topic. Extra repetitions should still help *a little*, not explode the score!

To tame big counts, computer scientists use **Sublinear TF Scaling**—and the secret tool is the **base-10 logarithm ($\log_{10}$)**.

> ### Gentle Math: What on Earth Is $\log_{10}(x)$?
> Don't let the word "logarithm" scare you! Think of $\log_{10}(x)$ as **"the power-of-10 counter"** (or roughly, *"how many zeros are in $x$?"*):
> * $1 = 10^{\mathbf{0}} \implies \log_{10}(1) = \mathbf{0}$
> * $10 = 10^{\mathbf{1}} \implies \log_{10}(10) = \mathbf{1}$
> * $100 = 10^{\mathbf{2}} \implies \log_{10}(100) = \mathbf{2}$
> * $1{,}000 = 10^{\mathbf{3}} \implies \log_{10}(1{,}000) = \mathbf{3}$
>
> Numbers in between give friendly decimals—for example, $\log_{10}(2) \approx 0.3010$. Each time you multiply $x$ by 10, $\log_{10}(x)$ only goes up by **+1**!

Now read **Sublinear TF** in plain English first:
* **Plain English:** If a word never appears, its score is $0$. If it appears at least once, start at $1$ and add only $\log_{10}(\text{count})$ so huge word counts grow super slowly.
* **Formula:**
  $$\text{wf}_{t,d} = \begin{cases} 1 + \log_{10}(\text{tf}_{t,d}) & \text{if } \text{tf}_{t,d} > 0 \\ 0 & \text{if } \text{tf}_{t,d} = 0 \end{cases}$$

Look how dramatically this calms down repetition:

| Raw Count ($\text{tf}$) | Sublinear TF ($1 + \log_{10}(\text{tf})$) | Takeaway |
| :---: | :---: | :--- |
| $0$ | $0.0000$ | Word is absent |
| $1$ | $1 + 0 = \mathbf{1.0000}$ | First appearance counts fully! |
| $2$ | $1 + 0.3010 = \mathbf{1.3010}$ | Doubling (`laser` in Doc 5) gives a **+30% boost**, not +100%! |
| $10$ | $1 + 1 = \mathbf{2.0000}$ | 10× the mentions → only 2× the weight |
| $100$ | $1 + 2 = \mathbf{3.0000}$ | 100× the mentions → only 3× the weight! Spam tamed! |

---

## 4. Inverse Document Frequency (IDF): Rare Words Are Gold Clues!

Counting *how often* a word appears inside one document is only half the story. Imagine searching a library of space books for **`"shiny space"`**:
* Almost *every* book in a space library contains the word `"space"`. It barely narrows anything down.
* Only a tiny handful of books contain `"shiny"`. Finding `"shiny"` is a **gold detective clue**!

To measure how rare (and valuable!) a word is across a collection of $N$ documents:
1. **Document Frequency ($\text{df}_t$):** How many *documents* contain term $t$ at least once. (Careful! Even though Doc 5 says `"laser"` twice, Doc 5 only counts as **1 document** toward $\text{df}_{\text{laser}}$!)
2. **Inverse Document Frequency ($\text{IDF}_t$):** Flip the fraction upside down ($N / \text{df}_t$) so *rare* words get *big* numbers, then take $\log_{10}$ to keep the numbers gentle and well-behaved!

* **Plain English:** Divide the total number of documents by how many documents contain the word, then take $\log_{10}$. Rare word = big IDF; super-common word = tiny IDF (and a word in *every* document gets $0$!).
* **Formula:**
  $$\text{IDF}(t) = \log_{10}\!\left(\frac{N}{\text{df}_t}\right)$$
  where $N$ is the total number of documents in the collection ($N = 5$ in our Space Cats library) and $\text{df}_t$ is how many documents contain term $t$.

Let's compute the exact IDF values for our Space Cats library ($N = 5$):

| Term ($t$) | Appears In | $\text{df}_t$ | $N / \text{df}_t$ | $\text{IDF}(t) = \log_{10}(N / \text{df}_t)$ | Detective Value |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`pizza`** | Doc 2 only | $1$ | $5 / 1 = 5.0000$ | $\mathbf{0.6990}$ | Super rare — huge clue! |
| **`red`** | Doc 1, Doc 5 | $2$ | $5 / 2 = 2.5000$ | $\mathbf{0.3979}$ | Pretty rare — strong clue |
| **`laser`** | Doc 1, Doc 5 | $2$ | $5 / 2 = 2.5000$ | $\mathbf{0.3979}$ | Pretty rare — strong clue |
| **`space`** | Doc 1, Doc 4, Doc 5 | $3$ | $5 / 3 = 1.6667$ | $\mathbf{0.2218}$ | Common in this library — smaller clue |
| *(hypothetical word in all 5 docs)* | Docs 1–5 | $5$ | $5 / 5 = 1.0000$ | $\mathbf{0.0000}$ | Zero discriminating power! |

---

## 5. Putting Them Together: TF-IDF Worked Completely by Hand!

Now multiply the two clues together! You get one of the most famous inventions in all of Computer Science: **TF-IDF** (**Term Frequency – Inverse Document Frequency**).

* **Plain English:** A word gets a **high TF-IDF score** in a document if it shows up **often in THAT document** (high TF) **AND rarely across the rest of the library** (high IDF).
* **Formulas:**
  * **Raw TF-IDF:** $w_{t,d} = \text{tf}_{t,d} \times \text{IDF}(t)$
  * **Sublinear TF-IDF:** $w_{t,d} = \text{wf}_{t,d} \times \text{IDF}(t)$

Let's run our test query **`"red laser space"`** across all 5 documents!

### Step 1: Raw Term Counts ($\text{tf}$) in Docs 1–5

| Doc | `red` ($\text{IDF} = 0.3979$) | `laser` ($\text{IDF} = 0.3979$) | `space` ($\text{IDF} = 0.2218$) |
| :--- | :---: | :---: | :---: |
| **Doc 1 (Space Cats)** | $1$ | $1$ | $1$ |
| **Doc 2 (Pizza Robot)** | $0$ | $0$ | $0$ |
| **Doc 3 (Cat Care)** | $0$ | $0$ | $0$ |
| **Doc 4 (Space Mission)** | $0$ | $0$ | $1$ |
| **Doc 5 (Laser Tag)** | $1$ | **$2$** | $1$ |

### Step 2: Multiply by IDF (Comparing Raw TF-IDF vs. Sublinear TF-IDF)

Watch **Doc 5** on the word `laser` ($\text{tf} = 2$):
* With **Raw TF**: $2 \times 0.397940 = \mathbf{0.7959}$
* With **Sublinear TF**: $(1 + \log_{10} 2) \times 0.397940 = 1.301030 \times 0.397940 = \mathbf{0.5177}$

Let's sum each document's TF-IDF weights across the 3 query words:

| Doc | Raw TF-IDF (`[red, laser, space]`) | **Raw TF-IDF Sum** | Sublinear TF-IDF (`[red, laser, space]`) | **Sublinear TF-IDF Sum** |
| :--- | :--- | :---: | :--- | :---: |
| **Doc 5 (Laser Tag)** | `[0.3979, 0.7959, 0.2218]` | **1.4157** (#1) | `[0.3979, 0.5177, 0.2218]` | **1.1375** (#1) |
| **Doc 1 (Space Cats)** | `[0.3979, 0.3979, 0.2218]` | **1.0177** (#2) | `[0.3979, 0.3979, 0.2218]` | **1.0177** (#2) |
| **Doc 4 (Space Mission)** | `[0.0000, 0.0000, 0.2218]` | **0.2218** (#3) | `[0.0000, 0.0000, 0.2218]` | **0.2218** (#3) |
| **Doc 2 (Pizza Robot)** | `[0.0000, 0.0000, 0.0000]` | **0.0000** (tie) | `[0.0000, 0.0000, 0.0000]` | **0.0000** (tie) |
| **Doc 3 (Cat Care)** | `[0.0000, 0.0000, 0.0000]` | **0.0000** (tie) | `[0.0000, 0.0000, 0.0000]` | **0.0000** (tie) |

*(Small note on rounding: summing unrounded values for Doc 1 gives $0.397940 + 0.397940 + 0.221849 = 1.017729 \approx 1.0177$, and for Doc 5 raw gives $1.415669 \approx 1.4157$, sublinear gives $1.137521 \approx 1.1375$.)*

Wait a second! Simply adding TF-IDF weights has one sneaky flaw: **longer documents naturally accumulate more matching words**, even if they're rambling about 10 other topics! Doc 5 is 14 words long (with mirrors, stations, tag games, robots), while Doc 1 is only 9 words long and laser-focused. How do we compare documents *fairly* regardless of length? Enter **arrows in space**!

---

### 🧩 Try It Yourself! #1: Quick TF-IDF Detective

Using our Space Cats library ($N = 5$), suppose Ryan searches **`"robot pizza"`**.
Remember:
* `robot` appears in Doc 2 and Doc 5 ($\text{df} = 2$).
* `pizza` appears ONLY in Doc 2 ($\text{df} = 1$).

1. Which word has the higher IDF: `robot` or `pizza`?
2. Compute the **Raw TF-IDF Sum** for **Doc 2** and **Doc 5**. *(Hint: $\log_{10}(5/2) \approx 0.3979$ and $\log_{10}(5/1) \approx 0.6990$.)*

<details>
<summary>Check your answer</summary>

1. **`pizza`** has the higher IDF ($\mathbf{0.6990}$ vs. $\mathbf{0.3979}$) because it appears in only **1** document instead of 2—it's rarer!
2. **Raw TF-IDF Sums:**
   * **Doc 2 (Pizza Robot)** contains `robot` (1×) and `pizza` (1×):
     $$\text{Score} = 1 \times 0.3979 + 1 \times 0.6990 = \mathbf{1.0969}$$
   * **Doc 5 (Laser Tag)** contains `robot` (1×) and `pizza` (0×):
     $$\text{Score} = 1 \times 0.3979 + 0 \times 0.6990 = \mathbf{0.3979}$$
   * **Result:** Doc 2 easily wins #1!

</details>

---

## 6. The Vector Space Model & Cosine Similarity

Here is one of the coolest ideas in math and search: **turn every document—and your query—into an arrow (a vector) pointing in space!**

### How Can a Document Be an Arrow?

Imagine a tiny world with only **2 words**: `cat` (the horizontal $x$-axis) and `space` (the vertical $y$-axis).
* A document with 1 `cat` and 1 `space` becomes the arrow **$(1, 1)$** pointing diagonally at $45^\circ$.
* Your query `"cat space"` ALSO becomes the arrow **$(1, 1)$**!
* Now imagine a giant encyclopedia entry that copies that exact same document 5 times: 5 `cat`s and 5 `space`s → arrow **$(5, 5)$**.
* And imagine a doc about Mars only: 0 `cat`s and 2 `space`s → arrow **$(0, 2)$** pointing straight up.

```text
  space (y-axis)
    ^
  5 |                   * Doc B (5, 5)  <-- Exact same topic! (0° angle from Q!)
    |                 /
  4 |               /
    |             /
  3 |           /
    |         /
  2 | * Doc C (0, 2)   <-- Closer in straight-line distance to Q,
    | |     /              but pointing in a DIFFERENT direction (45°)!
  1 | |   * Q (1, 1) & Doc A (1, 1)
    | | /
  0 +-------------------------> cat (x-axis)
      0   1   2   3   4   5
```

### Why Straight-Line (Euclidean) Distance Fails!

Look closely at the picture above!
* Straight-line distance from Query $Q(1, 1)$ to **Doc C $(0, 2)$** (which has ZERO cats!) is $\sqrt{(1-0)^2 + (1-2)^2} = \sqrt{2} \approx \mathbf{1.4142}$.
* Straight-line distance from Query $Q(1, 1)$ to **Doc B $(5, 5)$** (which is 5 copies of the *exact* right topic!) is $\sqrt{(1-5)^2 + (1-5)^2} = \sqrt{32} \approx \mathbf{5.6569}$!

Euclidean distance thinks the off-topic doc $(0, 2)$ is **4 times closer** than the exact-match long doc $(5, 5)$! That's completely backwards!

### The Fix: Measure the *Angle*, Not the Length! (**Cosine Similarity**)

Look at the **angle** between the arrows:
* Angle between $Q(1, 1)$ and **Doc B $(5, 5)$** = **$0^\circ$** → $\cos(0^\circ) = \mathbf{1.0000}$ (perfect topic match!).
* Angle between $Q(1, 1)$ and **Doc C $(0, 2)$** = **$45^\circ$** → $\cos(45^\circ) \approx \mathbf{0.7071}$.
* Angle between $Q(1, 1)$ and an arrow sharing *zero* words = **$90^\circ$** → $\cos(90^\circ) = \mathbf{0.0000}$ (no match at all!).

Because every TF-IDF weight is $\ge 0$, two document arrows can only sit between $0^\circ$ and $90^\circ$, so **Cosine Similarity always lives neatly between $0$ (zero overlap) and $1$ (identical word proportions)!**

### Gentle Math: Computing Cosine Similarity Step-by-Step

You don't need a protractor to find $\cos(\theta)$! We use two simple building blocks:

1. **Dot Product ($\vec{q} \cdot \vec{d}$):** Multiply matching coordinates together, then add them up!
   * *Plain English:* "How strongly do the query and document agree on the same words?"
2. **Vector Length / Norm ($\|\vec{v}\|$):** Square each coordinate, add them up, and take the square root (the Pythagorean theorem in as many dimensions as you have words!).
   * *Plain English:* "How long is this arrow?" Dividing by the arrow lengths shrinks every arrow down to length $1$ (**length normalization**), so long documents can't bully short ones!

* **Formula:**
  $$\text{CosineSim}(\vec{q}, \vec{d}) = \frac{\vec{q} \cdot \vec{d}}{\|\vec{q}\| \times \|\vec{d}\|} = \frac{\sum_{i} q_i d_i}{\sqrt{\sum_{i} q_i^2} \times \sqrt{\sum_{i} d_i^2}}$$

### Worked Example on Docs 1–5 (`"red laser space"`)

When people compute Cosine Similarity on a library, there are **two ways** to set up the coordinate axes—let's see BOTH clearly so you never get confused!

#### View A: 3D Query-Term Subspace (Axes = `[red, laser, space]` only)

Let's first zoom into just the 3 query words so we can picture it in 3D space!
* The query `"red laser space"` has $\text{tf} = 1$ for each word, so its TF-IDF vector is:
  $$\vec{q} = [0.3979,\; 0.3979,\; 0.2218]$$
* Query length:
  $$\|\vec{q}\| = \sqrt{0.397940^2 + 0.397940^2 + 0.221849^2} = \sqrt{0.158356 + 0.158356 + 0.049217} = \sqrt{0.365929} = \mathbf{0.6049}$$

Now let's compute the dot product and Cosine Similarity in this 3D subspace (using **Raw TF-IDF**):
* **Doc 1** $\vec{d}_1 = [0.3979, 0.3979, 0.2218]$:
  * Dot product = $0.3979^2 + 0.3979^2 + 0.2218^2 = 0.3659$
  * $\|\vec{d}_{1,\text{sub}}\| = 0.6049$
  * $\text{CosineSim}_{\text{sub}} = \dfrac{0.3659}{0.6049 \times 0.6049} = \mathbf{1.0000}$ (Exact same direction as the query!)
* **Doc 5** $\vec{d}_5 = [0.3979, 0.7959, 0.2218]$:
  * Dot product = $(0.3979)(0.3979) + (0.3979)(0.7959) + (0.2218)(0.2218) = 0.1584 + 0.3167 + 0.0492 = 0.5243$
  * $\|\vec{d}_{5,\text{sub}}\| = \sqrt{0.3979^2 + 0.7959^2 + 0.2218^2} = \sqrt{0.8410} = 0.9171$
  * $\text{CosineSim}_{\text{sub}} = \dfrac{0.5243}{0.6049 \times 0.9171} = \mathbf{0.9451}$ (Slightly tilted toward `laser`!)
* **Doc 4** $\vec{d}_4 = [0, 0, 0.2218]$:
  * Dot product = $0.2218^2 = 0.0492$, $\|\vec{d}_{4,\text{sub}}\| = 0.2218$
  * $\text{CosineSim}_{\text{sub}} = \dfrac{0.0492}{0.6049 \times 0.2218} = \mathbf{0.3667}$
* **Docs 2 & 3:** Dot product = $0$, so $\text{CosineSim}_{\text{sub}} = \mathbf{0.0000}$.

*(With **Sublinear TF-IDF** in this 3D subspace, Doc 5's `laser` weight drops to $0.5177$, so its dot product is $0.4136$, $\|\vec{d}_{5,\text{sub}}\| = 0.6897$, and $\text{CosineSim}_{\text{sub}}$ rises to $\mathbf{0.9914}$—still just behind Doc 1's $\mathbf{1.0000}$!)*

#### View B: Full-Vocabulary Vector Normalization (All 34 Cleaned Terms!)

Wait—real search engines don't ignore the *other* words in a document! In the **full Vector Space Model**, every unique cleaned term in the library gets its own axis (here, all **34 unique stemmed terms** across Docs 1–5!).

Why does that matter? Because every *extra* non-query word in a document—like `beam`, `bounce`, `mirror`, `station`, `tag`, `game`, `robot` in Doc 5—adds to the document's **full vector length $\|\vec{d}_{\text{full}}\|$**!
* **Doc 1** has 8 cleaned terms (`cat`, `love`, `chase`, `shiny`, `red`, `laser`, `dot`, `space`):
  * 3 unique words (`chase`, `dot`, `shiny`, $\text{IDF}=0.6990$), 4 words with $\text{df}=2$ (`cat`, `love`, `red`, `laser`, $\text{IDF}=0.3979$), and 1 word with $\text{df}=3$ (`space`, $\text{IDF}=0.2218$).
  * $\|\vec{d}_{1,\text{full}}\| = \sqrt{3(0.6990^2) + 4(0.3979^2) + 1(0.2218^2)} = \sqrt{2.1483} = \mathbf{1.4657}$ (same for raw & sublinear since all $\text{tf}=1$!).
* **Doc 4** has 8 cleaned terms (`astronaut`, `deep`, `explore`, `fast`, `fly`, `mars`, `rocket`, `space`):
  * $\|\vec{d}_{4,\text{full}}\| = \sqrt{3.1389} = \mathbf{1.7717}$.
* **Doc 5** has 10 unique cleaned terms (`beam`, `bounce`, `game`, `laser`×2, `mirror`, `red`, `robot`, `space`, `station`, `tag`):
  * **Raw TF:** $\|\vec{d}_{5,\text{full}}\| = \sqrt{3.9307} = \mathbf{1.9826}$.
  * **Sublinear TF:** $\|\vec{d}_{5,\text{full}}\| = \sqrt{3.5653} = \mathbf{1.8882}$.

Notice that the dot product $\vec{q} \cdot \vec{d}$ stays **exactly the same** (since non-query words have weight $0$ in $\vec{q}$!), while dividing by $\|\vec{d}_{\text{full}}\|$ penalizes documents stuffed with unrelated words! Look at the full leaderboard:

| Doc | 3D Subspace Cosine (Raw) | 3D Subspace Cosine (Sublinear) | **Full-Vocab Cosine (Raw)** | **Full-Vocab Cosine (Sublinear)** |
| :--- | :---: | :---: | :---: | :---: |
| **Doc 1 (Space Cats)** | **1.0000** (#1) | **1.0000** (#1) | 0.4127 (#2) | **0.4127** (#1) |
| **Doc 5 (Laser Tag)** | 0.9451 (#2) | 0.9914 (#2) | **0.4372** (#1) | 0.3621 (#2) |
| **Doc 4 (Space Mission)** | 0.3667 (#3) | 0.3667 (#3) | 0.0459 (#3) | 0.0459 (#3) |
| **Doc 2 & Doc 3** | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

**Whoa—look at the last two columns!**
* Under **Full-Vocab Raw TF-IDF**, Doc 5 (`0.4372`) narrowly beats Doc 1 (`0.4127`) because saying `"laser"` twice gave it a big raw boost.
* Under **Full-Vocab Sublinear TF-IDF**, once `"laser"`×2 is tamed from `2.0` down to `1.3010`, Doc 1 (`0.4127`) **beats** Doc 5 (`0.3621`) because Doc 1 is tighter and more focused on the query!

> ### Pause & Breathe: Big Idea Recap #2
> * **TF-IDF** multiplies how much a word appears *here* (TF, ideally sublinear) by how rare it is *everywhere* (IDF = $\log_{10}(N/\text{df})$).
> * The **Vector Space Model** turns every document into an arrow in multi-dimensional space.
> * **Cosine Similarity** measures the *angle* between arrows ($\frac{\vec{q}\cdot\vec{d}}{\|\vec{q}\|\|\vec{d}\|}$), fixing the length trap of Euclidean distance!

---

### 🧩 Try It Yourself! #2: Spot the Angle!

Imagine a 2D word space with axes `(cat, space)`. Your query arrow is $\vec{q} = (0, 3)$.
Without even needing a calculator, what is the **Cosine Similarity** between $\vec{q} = (0, 3)$ and:
1. Document X: $\vec{d}_X = (0, 10)$
2. Document Y: $\vec{d}_Y = (3, 0)$

<details>
<summary>Check your answer</summary>

1. **$\text{CosineSim}(\vec{q}, \vec{d}_X) = \mathbf{1.0000}$!** Both arrows point straight up along the `space` axis, so the angle between them is $0^\circ$! (Check with the formula: $\frac{0(0) + 3(10)}{3 \times 10} = \frac{30}{30} = 1.0$.)
2. **$\text{CosineSim}(\vec{q}, \vec{d}_Y) = \mathbf{0.0000}$!** One points straight up and one points straight right—a $90^\circ$ corner, sharing zero words! (Check: $\frac{0(3) + 3(0)}{3 \times 3} = 0$.)

</details>

---

## 7. Probabilistic IR & the Superstar Formula: Okapi BM25

Cosine TF-IDF was invented from *geometry* (arrows and angles). Around the same time, another team of IR pioneers asked a completely different question from *probability*:

> *"Instead of geometry, what if we simply estimate the **probability** that a document is relevant to the user's question?"*

### Step 1: The Probability Ranking Principle (PRP)

This common-sense rule is the foundation of Probabilistic IR:
* **Plain English:** If you sort documents from **highest probability of being relevant** to **lowest probability of being relevant**, you give users the best possible ranking!

### Step 2: The Binary Independence Model (BIM) Intuition

To estimate that probability, researchers first built a simple model called the **Binary Independence Model (BIM)**. It makes two simplifying assumptions:
1. **Binary:** Each word is either *present* or *absent* (no counts yet!).
2. **Independence:** Pretend each word appears independently, like flipping separate weighted coins.

For every query word, BIM asks: *"How much more likely is this word to show up in a **relevant** document than in a **non-relevant** document?"* When you do the math on that odds ratio (assuming rare words are rare in non-relevant docs), something magical pops out: a formula that looks almost identical to **IDF**!

### Step 3: Enter Okapi BM25 (The Champion!)

BIM ignored two huge things: **word frequency** (how many times a word appears) and **document length**. In the 1990s, Stephen Robertson and colleagues upgraded BIM into **Okapi BM25** (*"Best Matching 25"*—yes, they literally iterated through 24 earlier versions to get it just right!).

Even today—in the age of AI and chatbots—**BM25 is STILL the default text-search engine inside Elasticsearch, OpenSearch, Apache Lucene, and Wikipedia**, and it's the #1 baseline every new AI ranker gets compared against!

Why is BM25 so good? Because it combines **three smart dials**:

1. **Smart Rare-Word Weight ($\text{IDF}_{\text{BM25}}$)** — using the natural log ($\ln$).
2. **Term-Frequency Saturation (knob $k_1$)** — extra mentions hit a smooth ceiling!
3. **Smart Length Normalization (knob $b$)** — long documents get a *tunable* fair adjustment, not a harsh blanket penalty!

> ### Gentle Math: What Is $\ln(x)$?
> Earlier we met $\log_{10}(x)$ ("powers of $10$"). The **natural logarithm $\ln(x)$** works the *exact same way*, except instead of powers of $10$, it counts powers of a famous math number called $e \approx 2.7183$!
> * $\ln(1) = 0$
> * $\ln(2.7183) \approx 1$
> * $\ln(2.4) \approx 0.8755$
> * Notice: if $x < 1$, $\ln(x)$ is **negative**! Keep that in mind for the `+ 1` trick right below!

### Unpacking the BM25 Formula Piece by Piece

#### Piece A: The Non-Negative (Lucene) BM25 IDF
* **Plain English:** Compare how many documents *don't* have the word against how many *do* have it. We add **`+ 1`** inside the $\ln(\dots)$ so the score can **never drop below zero**, even in a tiny 5-document library!
* **Formula:**
  $$\text{IDF}_{\text{BM25}}(t) = \ln\!\left(\frac{N - \text{df}_t + 0.5}{\text{df}_t + 0.5} + 1\right)$$

**Why does that `+ 1` matter so much?** Look at `"space"` in our 5-doc library ($N = 5$, $\text{df}_{\text{space}} = 3$):
* *Without* `+ 1`: $\frac{5 - 3 + 0.5}{3 + 0.5} = \frac{2.5}{3.5} \approx 0.7143$, and $\ln(0.7143) = \mathbf{-0.3365}$ (NEGATIVE! That would actually *punish* a document for matching `"space"`!).
* *With* `+ 1` (the Lucene standard): $\ln(0.7143 + 1) = \ln(1.7143) = \mathbf{+0.5390}$! Still smaller than rare words, and always safely positive!

#### Piece B: Saturation ($k_1$) + Length Normalization ($b$)
* **Plain English:** Give a document points for each matching query word, but (1) cap how much repeating the same word can help using **$k_1$**, and (2) gently adjust the bar up for extra-long documents and down for short, punchy documents using **$b$**.
* **Full BM25 Formula:**
  $$\text{Score}_{\text{BM25}}(D, Q) = \sum_{t \in Q} \text{IDF}_{\text{BM25}}(t) \cdot \frac{\text{tf}_{t,D} \cdot (k_1 + 1)}{\text{tf}_{t,D} + k_1 \cdot \left(1 - b + b \cdot \dfrac{|D|}{\text{avgdl}}\right)}$$

Let's unpack every single symbol—zero mystery!
* $N = 5$: total documents.
* $|D|$: length (total word count) of document $D$.
* $\text{avgdl} = 10.6$: average document length across the whole library.
* $\text{tf}_{t,D}$: count of term $t$ in document $D$.
* **$k_1$ (usually $1.2$):** Controls **TF saturation**. Imagine filling a cup of water: the first mention fills it fast, the second adds a nice splash, and by 10 mentions it's nearly full! No matter how many times you spam a word, the TF fraction can **never exceed $k_1 + 1 = 2.2$**!
* **$b$ (usually $0.75$):** Controls **length normalization** (from $0$ to $1$).
  * If $b = 0$: completely ignores document length.
  * If $b = 1$: full length scaling by $|D|/\text{avgdl}$.
  * At $b = 0.75$: the sweet spot! Shorter-than-average docs get a small boost; longer-than-average docs have to work a little harder to earn the same score.

Look at **saturation in action** (for an average-length document where $|D| = \text{avgdl}$ and $k_1 = 1.2$):

| Mentions ($\text{tf}$) | $0$ | $1$ | $2$ | $3$ | $5$ | $10$ | $50$ | $100$ | Ceiling ($k_1+1$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **BM25 TF Factor** | $0.00$ | **1.00** | **1.38** | **1.57** | **1.77** | **1.96** | **2.15** | **2.17** | **2.20** |

Going from $10$ mentions to $100$ mentions barely nudges the score from $1.96$ to $2.17$!

```mermaid
flowchart TD
    Q["Query Term t in Document D"] --> IDF["Rare-Word Score: IDF_BM25(t)"]
    Q --> TF["Word Count tf_t,D"]
    L["Doc Length Ratio: |D| / avgdl"] --> B["Length Knob b = 0.75"]
    B --> DEN["Effective K = k1 * (1 - b + b * |D|/avgdl)"]
    TF --> SAT["Saturated TF Factor = tf * (k1 + 1) / (tf + Effective K)"]
    DEN --> SAT
    IDF --> MUL["Multiply: IDF * Saturated TF"]
    SAT --> MUL
    MUL --> SUM["Add Across All Query Terms = Final BM25 Score!"]
```

### Complete BM25 Worked Example: `"red laser space"` on Docs 1–5

**Settings:** $N = 5$, $|D| = [9, 10, 10, 10, 14]$, $\text{avgdl} = 10.6$, $k_1 = 1.2$, $b = 0.75$.

**Step 1: Compute $\text{IDF}_{\text{BM25}}$ for each query word**
* `red` ($\text{df}=2$): $\ln\!\left(\frac{5 - 2 + 0.5}{2 + 0.5} + 1\right) = \ln(1.4 + 1) = \ln(2.4) = \mathbf{0.8755}$
* `laser` ($\text{df}=2$): $\ln(2.4) = \mathbf{0.8755}$
* `space` ($\text{df}=3$): $\ln\!\left(\frac{5 - 3 + 0.5}{3 + 0.5} + 1\right) = \ln(0.7143 + 1) = \ln(1.7143) = \mathbf{0.5390}$

**Step 2: Watch the Head-to-Head Showdown — Doc 1 vs. Doc 5!**

* **Doc 1 (Space Cats)** — $|D| = 9$ words (*shorter than average!*), `red`×1, `laser`×1, `space`×1:
  1. Length normalization: $1 - 0.75 + 0.75 \times \frac{9}{10.6} = 0.25 + 0.6368 = \mathbf{0.8868}$
  2. Effective denominator piece: $k_{\text{eff}} = 1.2 \times 0.8868 = \mathbf{1.0642}$
  3. TF factor for each word ($\text{tf}=1$): $\dfrac{1 \times 2.2}{1 + 1.0642} = \dfrac{2.2}{2.0642} = \mathbf{1.0658}$ *(Bonus > 1.0 because Doc 1 is short and punchy!)*
  4. Term scores:
     * `red`: $0.8755 \times 1.0658 = \mathbf{0.9331}$
     * `laser`: $0.8755 \times 1.0658 = \mathbf{0.9331}$
     * `space`: $0.5390 \times 1.0658 = \mathbf{0.5745}$
  5. **Total BM25 (Doc 1)** = $0.9331 + 0.9331 + 0.5745 = \mathbf{2.4406}$ *(using exact unrounded decimals: $0.933086 + 0.933086 + 0.574470 = 2.440643$)*

* **Doc 5 (Laser Tag)** — $|D| = 14$ words (*longer than average!*), `red`×1, **`laser`×2**, `space`×1:
  1. Length normalization: $1 - 0.75 + 0.75 \times \frac{14}{10.6} = 0.25 + 0.9906 = \mathbf{1.2406}$
  2. Effective denominator piece: $k_{\text{eff}} = 1.2 \times 1.2406 = \mathbf{1.4887}$
  3. TF factor for `red` & `space` ($\text{tf}=1$): $\dfrac{1 \times 2.2}{1 + 1.4887} = \mathbf{0.8840}$
  4. TF factor for `laser` ($\text{tf}=2$): $\dfrac{2 \times 2.2}{2 + 1.4887} = \dfrac{4.4}{3.4887} = \mathbf{1.2612}$ *(Look! Doubling `laser` only lifted the factor from $0.8840$ to $1.2612$—NOT double!)*
  5. Term scores:
     * `red`: $0.8755 \times 0.8840 = \mathbf{0.7739}$
     * `laser`: $0.8755 \times 1.2612 = \mathbf{1.1042}$
     * `space`: $0.5390 \times 0.8840 = \mathbf{0.4765}$
  6. **Total BM25 (Doc 5)** = $0.7739 + 1.1042 + 0.4765 = \mathbf{2.3546}$

* **Doc 4 (Space Mission)** — $|D| = 10$ words, `space`×1 only:
  * Length norm $= 0.25 + 0.75 \times \frac{10}{10.6} = 0.9575$, $k_{\text{eff}} = 1.1491$, TF factor $= \frac{2.2}{2.1491} = 1.0237$.
  * **Total BM25 (Doc 4)** = $0.5390 \times 1.0237 = \mathbf{0.5518}$.

* **Docs 2 & 3:** No matching terms → **Total BM25 = `0.0000`**.

#### Final BM25 Leaderboard (`"red laser space"`)

| Rank | Doc | Length ($\|D\|$) | `red` Score | `laser` Score | `space` Score | **Total BM25 Score** |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **#1** | **Doc 1 (Space Cats)** | 9 | 0.9331 | 0.9331 | 0.5745 | **2.4406** |
| **#2** | **Doc 5 (Laser Tag)** | 14 | 0.7739 | 1.1042 | 0.4765 | **2.3546** |
| **#3** | **Doc 4 (Space Mission)** | 10 | 0.0000 | 0.0000 | 0.5518 | **0.5518** |
| — | **Doc 2 & Doc 3** | 10 | 0.0000 | 0.0000 | 0.0000 | **0.0000** |

**What a twist!** Even though Doc 5 says `"laser"` **twice**, **Doc 1 WINS** under BM25 (`2.4406` vs. `2.3546`)! Why? Two forces teamed up:
1. **$k_1$ saturation** kept Doc 5's second `"laser"` from doubling its score.
2. **$b$ length normalization** noticed Doc 1 is short and packed with query terms (9 words), while Doc 5 is about 56% longer (14 words) with lots of extra off-topic words.

*(Curious what happens if you turn length normalization OFF by setting $b = 0$? We'll test that in Puzzle #3 below!)*

> ### Pause & Breathe: Big Idea Recap #3
> * **Okapi BM25** is the heavyweight champion of classical text ranking—still powering major search engines decades after its invention!
> * It solves the two biggest headaches of plain TF-IDF: **$k_1$ stops word-spamming** (saturation ceiling), and **$b$ makes short vs. long documents compete fairly**!

---

### 🧩 Try It Yourself! #3: What Happens If You Turn Off BM25's Length Knob ($b = 0$)?

Imagine we keep $k_1 = 1.2$ and our exact Lucene IDFs (`red = 0.8755`, `laser = 0.8755`, `space = 0.5390`), **but we set $b = 0$** (completely ignoring document length!).

1. Without length normalization, who do you predict will win between **Doc 1** and **Doc 5** on `"red laser space"`?
2. Check your intuition by computing the BM25 score of **Doc 1** when $b = 0$! *(Hint: when $b = 0$, $1 - b + b \cdot |D|/\text{avgdl} = 1$, so for $\text{tf}=1$, the TF factor is $\frac{1 \times 2.2}{1 + 1.2} = \mathbf{1.0000}$!)*

<details>
<summary>Check your answer</summary>

1. **Doc 5 wins!** Without length normalization, Doc 5 isn't penalized for being 14 words long, so its extra `"laser"` pushes it ahead!
2. Let's check the numbers when $b = 0$:
   * **Doc 1** (`red`×1, `laser`×1, `space`×1 — every TF factor = $1.0000$):
     $$\text{Score}(\text{Doc 1}) = 0.8755 + 0.8755 + 0.5390 = \mathbf{2.2899}$$
     *(Using exact unrounded IDFs: $0.875469 + 0.875469 + 0.538997 = 2.289935$.)*
   * **Doc 5** (`red`×1 → factor $1.0000$; `space`×1 → factor $1.0000$; **`laser`×2** → factor $\frac{2 \times 2.2}{2 + 1.2} = \frac{4.4}{3.2} = 1.3750$):
     $$\text{Score}(\text{Doc 5}) = 0.8755(1) + 0.8755(1.3750) + 0.5390(1) = \mathbf{2.6182}$$
     *(Using exact unrounded IDFs: $0.875469 + 1.203770 + 0.538997 = 2.618235$.)*
   * **Takeaway:** Flipping $b$ from $0$ to $0.75$ literally flips the #1 winner from Doc 5 (`2.6182`) to Doc 1 (`2.4406`)! That's why tuning $b$ matters so much!

</details>

---

## 8. Statistical Language Models for IR: The "Jar of Words" Trick!

We've seen geometry (Vector Space) and relevance odds (BM25). Now meet a third, totally brilliant way to think about search: **Statistical Language Models**—specifically the **Query Likelihood Model**.

### The Jar of Words Analogy

Imagine every document in our library is a **glass jar filled with word tiles** (one tile per word in the cleaned document).
* **Doc 1's jar (8 tiles):** `cat`, `love`, `chase`, `shiny`, `red`, `laser`, `dot`, `space`
* **Doc 3's jar (8 tiles):** `cat`, `sleep`, `day`, `love`, `eat`, `fresh`, `tuna`, `fish`
* **Doc 4's jar (8 tiles):** `astronaut`, `fly`, `fast`, `rocket`, `mars`, `explore`, `deep`, `space`

Now someone types the query **`"cat space"`**. We ask a playful question:

> *"If I reach blindly into Document $D$'s jar, pull a tile, write it down, put it back, and pull a second tile—**how likely is this jar to draw `'cat'` and then `'space'`?**"*

The document jar most likely to generate your query wins **#1**! That's the **Query Likelihood Model** ($P(Q \mid M_D)$, read as *"probability of query $Q$ given document $D$'s word-model $M_D$"*).

### The Zero-Probability Problem (Uh-Oh!)

Let's test raw tile-drawing (**Maximum Likelihood Estimation / MLE**: just $\frac{\text{count in doc}}{\text{doc size}}$) for **`"cat space"`** on our cleaned documents:

* **Doc 1** (`cat`×1, `space`×1 out of 8 tiles):
  $$P(\text{cat} \mid D_1) \times P(\text{space} \mid D_1) = \frac{1}{8} \times \frac{1}{8} = \frac{1}{64} = \mathbf{0.015625}$$
* **Doc 3** (`cat`×1, **`space`×0** out of 8 tiles):
  $$P(\text{cat} \mid D_3) \times P(\text{space} \mid D_3) = \frac{1}{8} \times \mathbf{0} = \mathbf{0.000000}$$
* **Doc 4** (**`cat`×0**, `space`×1 out of 8 tiles):
  $$P(\text{cat} \mid D_4) \times P(\text{space} \mid D_4) = \mathbf{0} \times \frac{1}{8} = \mathbf{0.000000}$$
* **Doc 2 (Pizza Robot)** (neither word!):
  $$0 \times 0 = \mathbf{0.000000}$$

**WHOA—DISASTER!** Because anything multiplied by **zero** becomes **zero**, Doc 3 (all about cats!) and Doc 4 (all about space!) get wiped out to `0.000000`—tied dead last with `Pizza Robot`! A single missing query word acts like an instant trapdoor.

### The Rescue: Smoothing ("Mixing With the Whole-Library Jar")

How do we fix zero probability? **Smoothing!**
* **Plain English:** Never judge a document from its tiny jar *alone*. Mix every document's tiny jar with a giant **whole-library jar** containing all **43 cleaned tokens** from Docs 1–5! That way, every word in the library has at least a *tiny non-zero chance* of being drawn—AND notice a hidden bonus: rare library words get smaller background chances, which automatically creates an **IDF-like effect**!

In our whole-library jar ($|C| = 43$ total cleaned tokens):
* `cat` appears $2$ times across the library → $P_{\text{coll}}(\text{cat}) = \frac{2}{43} \approx \mathbf{0.04651}$
* `space` appears $3$ times across the library → $P_{\text{coll}}(\text{space}) = \frac{3}{43} \approx \mathbf{0.06977}$

There are **two famous recipes** for mixing the document jar with the library jar:

#### Recipe 1: Jelinek-Mercer (Linear Interpolation) Smoothing
* **Plain English:** Pick a fixed mixing ratio $\lambda$ (say **50% document jar + 50% library jar**, so $\lambda = 0.5$).
* **Formula:**
  $$P_{\text{JM}}(t \mid D) = \lambda \cdot \frac{\text{tf}_{t,D}}{|D|} + (1 - \lambda) \cdot P_{\text{coll}}(t)$$
  *(Here $\lambda$, pronounced "lambda", is between $0$ and $1$ and controls how much you trust the document itself vs. the background library.)*

#### Recipe 2: Dirichlet Prior Smoothing (The Pro Favorite!)
* **Plain English:** Instead of a fixed percentage, pour a fixed number of **"pretend background tiles"** ($\mu$, pronounced "myoo", e.g., $\mu = 10$) straight into every document's jar!
* **Why pros love it:** A *short* document (like 8 words) gets heavily blended with the 10 background tiles (we're less sure about its tiny sample), while a *long* 1,000-word article barely gets diluted by 10 background tiles (we trust its own rich word counts!).
* **Formula:**
  $$P_{\text{Dir}}(t \mid D) = \frac{\text{tf}_{t,D} + \mu \cdot P_{\text{coll}}(t)}{|D| + \mu}$$

### Worked Example: `"cat space"` With Both Smoothing Recipes!

Let's check **Doc 3** (`cat`×1, `space`×0, $|D_{\text{clean}}| = 8$):
* **Jelinek-Mercer ($\lambda = 0.5$):**
  * $P_{\text{JM}}(\text{cat} \mid D_3) = 0.5 \cdot \frac{1}{8} + 0.5 \cdot \frac{2}{43} = 0.06250 + 0.02326 = \mathbf{0.08576}$
  * $P_{\text{JM}}(\text{space} \mid D_3) = 0.5 \cdot 0 + 0.5 \cdot \frac{3}{43} = \mathbf{0.03488}$
  * Multiply: $0.08576 \times 0.03488 = \mathbf{0.002991}$ (Rescued from zero!)
* **Dirichlet ($\mu = 10$):**
  * $P_{\text{Dir}}(\text{cat} \mid D_3) = \frac{1 + 10(2/43)}{8 + 10} = \frac{1.46512}{18} = \mathbf{0.08140}$
  * $P_{\text{Dir}}(\text{space} \mid D_3) = \frac{0 + 10(3/43)}{8 + 10} = \frac{0.69767}{18} = \mathbf{0.03876}$
  * Multiply: $0.08140 \times 0.03876 = \mathbf{0.003155}$

Look at the complete leaderboard across all 5 documents (using cleaned lengths $|D_{\text{clean}}| = [8, 8, 8, 8, 11]$):

| Rank | Doc | Matches | Raw MLE (Broken!) | **Jelinek-Mercer ($\lambda=0.5$)** | **Dirichlet ($\mu=10$)** | Why It Ranks Here |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **#1** | **Doc 1 (Space Cats)** | `cat` + `space` | `0.015625` | **0.008351** | **0.007677** | Has *both* words! |
| **#2** | **Doc 3 (Cat Care)** | `cat` only | `0.000000` | **0.002991** | **0.003155** | Matches the *rarer* word `cat`! |
| **#3** | **Doc 4 (Space Mission)** | `space` only | `0.000000` | **0.002265** | **0.002437** | Matches `space` in an 8-word doc |
| **#4** | **Doc 5 (Laser Tag)** | `space` only | `0.000000` | **0.001868** | **0.001791** | Matches `space`, but diluted in an 11-word jar |
| **#5** | **Doc 2 (Pizza Robot)** | neither | `0.000000` | **0.000811** | **0.001002** | Pure background luck—dead last! |

**Isn't that gorgeous?!** Without even writing a separate IDF formula or length formula, **smoothing automatically rewarded Doc 3 over Doc 4** (because `cat` is rarer than `space`) AND **Doc 4 over Doc 5** (because Doc 4's jar is shorter and more focused)!

*(Pro tip: In real computers, multiplying 20 tiny decimals like `0.001 × 0.0002 × ...` can round down to `0`—called **underflow**. So engines add $\log P(t \mid D)$ instead of multiplying $P(t \mid D)$, which gives the exact same ranking!)*

> ### Pause & Breathe: Big Idea Recap #4
> * The **Query Likelihood Language Model** ranks documents by how likely each document's "jar of words" is to randomly draw your query.
> * **Smoothing** fixes the **Zero-Probability Problem** by blending each document with the whole library.
> * **Jelinek-Mercer** uses a fixed blend ($\lambda$); **Dirichlet** adds a fixed number of imaginary background words ($\mu$), giving short documents more smoothing and long documents less.

---

## Grand Comparison: All 4 Classical Ranking Families Side-by-Side

| Ranking Method | Core Metaphor | Handles Rare Words? | Tames Word Spam? | Fair to Doc Length? |
| :--- | :--- | :---: | :---: | :---: |
| **Raw TF-IDF Sum** | Count weighted detective clues | Yes (IDF) | No | No (favors long docs) |
| **Cosine TF-IDF (Sublinear)** | Angle between word arrows | Yes (IDF) | Yes ($1 + \log_{10}\text{tf}$) | Yes (vector length $\|\vec{d}\|$) |
| **Okapi BM25** | Smart probability odds + two knobs | Yes ($\text{IDF}_{\text{BM25}}$) | Yes (saturation $k_1$) | Yes (tunable knob $b$) |
| **Smoothed Language Model** | Drawing query tiles from a blended word jar | Yes (automatically via $P_{\text{coll}}$!) | Naturally (probabilities) | Yes (divides by $\|D\|$ / $\|D\|+\mu$) |

---

## What's Next?

Now you can rank documents four completely different ways—and you already saw that Raw TF-IDF picks **Doc 5** as #1 for `"red laser space"`, while **BM25** picks **Doc 1**!

So how do search engineers *prove* which ranking system is actually better? You can't guess—you need a **Search Engine Report Card**!

👉 **Continue to [Part 4: Grading a Search Engine — Evaluation Metrics & Relevance Feedback](part-4-evaluation-and-feedback.md)**

🧪 *Want to drag the BM25 $k_1$ and $b$ sliders yourself and watch Doc 1 and Doc 5 battle in real time? Open the **[Interactive IR Discovery Lab](ir-playground.html)**!*
