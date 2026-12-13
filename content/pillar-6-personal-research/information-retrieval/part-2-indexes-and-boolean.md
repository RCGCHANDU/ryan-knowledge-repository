# Part 2: Finding Anything in Milliseconds — Inverted Indexes & Boolean Search

> **Navigation:** [Curriculum Home](README.md) · [Part 1: Foundations & Text](part-1-foundations-and-text.md) · **Part 2 (You are here)** · [Part 3: Classical Ranking](part-3-ranking-classical.md) · [Interactive Lab](ir-playground.html)

---

## 🗺️ What You'll Unlock in This Part

In [Part 1](part-1-foundations-and-text.md), we cleaned up our **Space Cats Mini-Library** into neat index terms. Now comes the magic trick: **how does a search engine search billions of documents and answer you in 50 milliseconds — faster than you can blink?**

In Part 2, you'll unlock the core machinery that makes instant search possible:

1. **Why scanning every page fails** — and the **Inverted Index** that fixes it forever.
2. **Boolean Retrieval (`AND`, `OR`, `NOT`)**, the blazing-fast **Two-Pointer Merge**, **Query Optimization**, and **Skip Pointers**.
3. **Phrase & Proximity Search** (`"red laser"`, `space /2 laser`) using **Positional Indexes**.
4. **Wildcard Search (`cat*`, `*bot`, `c*t`)** and **Spelling Correction (`"Did you mean...?"`)** using Edit Distance, k-grams, and Soundex.
5. **Building & Compressing Giant Indexes** — **BSBI**, **SPIMI**, **Dynamic Indexing**, **Front Coding**, **Gap Encoding**, **Variable-Byte**, and **Elias Gamma** bit compression!

---

## 1. Why Reading Every Page (`grep`) Fails at Internet Scale

Suppose you want to find every document containing the words `space` and `cat`. The most obvious way is **Linear Scanning** (also called **`grep`**, after the classic command-line search tool — just like pressing `Ctrl+F` on every single file one by one).

* **On our 5-document Space Cats Mini-Library:** Scanning 53 words takes microseconds. Easy!
* **On the real web (50 billion web pages):** Suppose your super-fast computer can scan **1,000 web pages every single second**. How long would ONE search take?

$$\frac{50{,}000{,}000{,}000\text{ pages}}{1{,}000\text{ pages/second}} = 50{,}000{,}000\text{ seconds} \approx \mathbf{578.7\text{ days}\ (1.59\text{ years})!}$$

Imagine typing `space cat` into Google and staring at a loading spinner until you're two grades older!

* **Everyday analogy:** Linear scanning is like flipping through every single page of a 1,000-page encyclopedia to find mentions of Mars. Instead, smart readers flip straight to the **Index in the back of the book** — which jumps you directly to pages 42, 118, and 605 in two seconds!

---

## 2. From Term-Document Matrix to Inverted Index

How do we build an "index in the back of the book" for a computer? Let's take two quick steps.

### Step A: The Term-Document Incidence Matrix (The Giant Checklist)

* **Plain English:** A grid with every unique word as a **row** and every document as a **column**. Put a **`1`** if the word appears in that document, and a **`0`** if it doesn't!
* **Real CS name:** **Term-Document Incidence Matrix**.

Here is a slice of the matrix for 8 key cleaned terms in our **Space Cats Mini-Library** (Docs 1–5):

| Term | Doc 1 (Space Cats) | Doc 2 (Pizza Robot) | Doc 3 (Cat Care) | Doc 4 (Space Mission) | Doc 5 (Laser Tag) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `astronaut` | 0 | **1** | 0 | **1** | 0 |
| `cat` | **1** | 0 | **1** | 0 | 0 |
| `laser` | **1** | 0 | 0 | 0 | **1** |
| `love` | **1** | 0 | **1** | 0 | 0 |
| `mars` | 0 | 0 | 0 | **1** | 0 |
| `red` | **1** | 0 | 0 | 0 | **1** |
| `robot` | 0 | **1** | 0 | 0 | **1** |
| `space` | **1** | 0 | 0 | **1** | **1** |

Wait — notice anything wasteful about this table? **It's packed with zeros!**
Across ALL **34 unique cleaned terms** and **5 documents**, our full matrix has $34 \times 5 = 170$ cells:
* Only **42 cells (24.7%)** are `1`s.
* A whopping **128 cells (75.3%)** are `0`s!

Now scale that up to 1,000,000 terms × 1,000,000 documents = **1 trillion cells**, where over **99.9%** of cells are empty zeros! Computer scientists call a giant table filled mostly with zeros **sparse** (like a giant parking lot with only three cars parked in it). Storing trillions of zeros would blow up any computer's memory!

---

### Step B: The Inverted Index (Only Store the `1`s!)

Why waste memory writing down where a word is *NOT* located? Instead, just record the exact list of documents where each word **IS** located!

* **Plain English:** A lookup table that maps every word directly to a sorted list of document IDs containing it. (It's called "inverted" because a normal document maps `Document -> Words`, while this flips it backwards to `Word -> Documents`!)
* **Everyday analogy:** The index at the back of a textbook, or a school club directory that lists each club (`Robotics -> [Ryan, Maya, Leo]`) instead of checking every student's backpack.
* **Real CS names (the 3 pieces of every Inverted Index):**
  1. **Dictionary** (also called **Vocabulary** or **Lexicon**): The alphabetical list of all unique index terms.
  2. **Document Frequency (`df`)**: How many documents contain that term.
  3. **Postings List**: The sorted list of `docID`s where the term appears. Each individual `docID` entry is called a **posting**.

```mermaid
flowchart LR
    subgraph DICT["Dictionary (Sorted Terms + df)"]
        T1["astronaut (df = 2)"]
        T2["cat (df = 2)"]
        T3["laser (df = 2)"]
        T4["robot (df = 2)"]
        T5["space (df = 3)"]
    end
    subgraph POST["Postings Lists (Sorted docIDs)"]
        P1["2, 4"]
        P2["1, 3"]
        P3["1, 5"]
        P4["2, 5"]
        P5["1, 4, 5"]
    end
    T1 --> P1
    T2 --> P2
    T3 --> P3
    T4 --> P4
    T5 --> P5
```

### Complete Inverted Index for Our Space Cats Mini-Library (All 34 Terms!)

Keep this table handy — it is our exact, canonical index for Docs 1–5 across the whole course!

| Term | `df` | Postings List | | Term | `df` | Postings List |
| :--- | :---: | :--- | :---: | :--- | :---: | :--- |
| `astronaut` | 2 | `[2, 4]` | | `hungry` | 1 | `[2]` |
| `bake` | 1 | `[2]` | | `laser` | 2 | `[1, 5]` |
| `beam` | 1 | `[5]` | | `love` | 2 | `[1, 3]` |
| `bounce` | 1 | `[5]` | | `mars` | 1 | `[4]` |
| `cat` | 2 | `[1, 3]` | | `mirror` | 1 | `[5]` |
| `chase` | 1 | `[1]` | | `pizza` | 1 | `[2]` |
| `cheese` | 1 | `[2]` | | `red` | 2 | `[1, 5]` |
| `clever` | 1 | `[2]` | | `robot` | 2 | `[2, 5]` |
| `day` | 1 | `[3]` | | `rocket` | 1 | `[4]` |
| `deep` | 1 | `[4]` | | `shiny` | 1 | `[1]` |
| `dot` | 1 | `[1]` | | `sleep` | 1 | `[3]` |
| `eat` | 1 | `[3]` | | `space` | 3 | `[1, 4, 5]` |
| `explore` | 1 | `[4]` | | `station` | 1 | `[5]` |
| `fast` | 1 | `[4]` | | `tag` | 1 | `[5]` |
| `fish` | 1 | `[3]` | | `tuna` | 1 | `[3]` |
| `fly` | 1 | `[4]` | | | | |
| `fresh` | 1 | `[3]` | | | | |
| `game` | 1 | `[5]` | | | | |
| `hot` | 1 | `[2]` | | | | |

---

## 3. Boolean Retrieval (`AND`, `OR`, `NOT`)

With an Inverted Index ready, we can answer exact logical queries using **Boolean Retrieval** (named after mathematician George Boole — where every document is either a clean **YES / True** match or a **NO / False** non-match!).

The three classic Boolean operators work like club rules:
* **`A AND B`** (*Intersection*, $\cap$): Document must contain **BOTH** `A` and `B`.
* **`A OR B`** (*Union*, $\cup$): Document must contain **EITHER** `A`, `B`, or both.
* **`A AND NOT B`** (*Set Difference*, $\setminus$): Document must contain `A`, and **MUST NOT** contain `B`.

Let's run three Boolean queries right on our **Space Cats Mini-Library**!

1. **Query: `space AND cat`**
   * Look up `space`: `[1, 4, 5]`
   * Look up `cat`: `[1, 3]`
   * Keep only docIDs in **both** lists: **`[1]`** -> **Doc 1 (Space Cats)**!

2. **Query: `robot OR astronaut`**
   * Look up `robot`: `[2, 5]`
   * Look up `astronaut`: `[2, 4]`
   * Combine all docIDs from **either** list (no duplicates): **`[2, 4, 5]`** -> **Doc 2, Doc 4, and Doc 5**!

3. **Query: `space AND NOT laser`**
   * Look up `space`: `[1, 4, 5]`
   * Look up `laser`: `[1, 5]`
   * Start with `[1, 4, 5]` and cross out everything in `[1, 5]`: **`[4]`** -> **Doc 4 (Space Mission)**!

---

## 4. Fast Postings Intersection & Query Optimization

Wait: why did we insist that every postings list be **sorted from smallest `docID` to largest `docID`**?

Because sorting unlocks a speed superpower called the **Two-Pointer Merge Algorithm** (linear-time intersection)!

* **Everyday analogy:** Imagine you and your friend each hold a **sorted** list of winning raffle numbers. You put one finger at the top of each list:
  * If both fingers point to the **same** number -> **MATCH!** Write it down and slide *both* fingers forward.
  * If the numbers are **different** -> slide **only the finger on the smaller number** forward! (Why? Because the lists are sorted, that smaller number can *never* appear later in the other list!)
* **Real CS complexity:** Instead of comparing every pair ($x \times y$ checks!), you visit each item at most once — just **$O(x + y)$** steps!

Let's walk through intersecting two slightly bigger lists:
`List 1 = [2, 4, 8, 12, 18, 25]` (6 items) and `List 2 = [1, 4, 9, 12, 20, 25, 30]` (7 items).

| Step | Pointer 1 (`L1`) | Pointer 2 (`L2`) | Comparison | Action | Matches So Far |
| :---: | :---: | :---: | :---: | :--- | :--- |
| 1 | `2` | `1` | `1 < 2` | Move Pointer 2 forward | `[]` |
| 2 | `2` | `4` | `2 < 4` | Move Pointer 1 forward | `[]` |
| 3 | `4` | `4` | `4 == 4` | **MATCH!** Move BOTH | `[4]` |
| 4 | `8` | `9` | `8 < 9` | Move Pointer 1 forward | `[4]` |
| 5 | `12` | `9` | `9 < 12` | Move Pointer 2 forward | `[4]` |
| 6 | `12` | `12` | `12 == 12` | **MATCH!** Move BOTH | `[4, 12]` |
| 7 | `18` | `20` | `18 < 20` | Move Pointer 1 forward | `[4, 12]` |
| 8 | `25` | `20` | `20 < 25` | Move Pointer 2 forward | `[4, 12]` |
| 9 | `25` | `25` | `25 == 25` | **MATCH!** Move BOTH -> `L1` ends! | **`[4, 12, 25]`** |

Just **9 comparisons** instead of $6 \times 7 = 42$ naive checks — and we didn't even have to look at `30`!

### Query Optimization: Always Intersect the Shortest Lists First!

What if a user types a 3-word `AND` query on a real search engine?
Suppose:
* `space` has **`df = 1,000,000`** docs
* `cat` has **`df = 20,000`** docs
* `laser` has **`df = 500`** docs

Which two lists should the engine intersect FIRST for `space AND cat AND laser`?
* **Bad order (`(space AND cat) AND laser`):** Walks through `1,000,000 + 20,000 = 1,020,000` postings just on Step 1!
* **Smart order (`(laser AND cat) AND space`):** Look up the **`df`** counts stored in the Dictionary and sort from **smallest `df` to largest `df`**!
  * First intersect `laser` (500) and `cat` (20,000) -> max 20,500 checks, and the intermediate result can have **at most 500** documents!
  * Then intersect that tiny list (≤500) with `space`!

Even better: **how can we avoid walking all 1,000,000 postings of `space` when we only have 500 docs to check?** Enter **Skip Pointers**!

---

## 5. Skip Pointers (Express Train Stops!)

* **Plain English:** Shortcut arrows attached to a postings list that let the pointer leap over huge chunks of unwanted `docID`s in a single jump!
* **Everyday analogy:** Imagine taking a subway from Station 2 to Station 41. A local train stops at *every single station* (2, 4, 6, 8, 11, 14...). An **Express Train** skips straight from Station 2 -> 11 -> 24! When the express map warns that the next express stop is Station 48 (which would overshoot 41!), you simply hop off at Station 24 and walk locally (29, 35, 41)!
* **Real CS name:** **Skip Pointers** (forming a mini skip-list structure on postings).

**Where do you put express stops?**
* Too many skips = lots of wasted memory and constant peeking.
* Too few skips = tiny jumps that barely save work.
* **The classic rule of thumb:** For a postings list of length $L$, place evenly spaced skip pointers every **$\lfloor \sqrt{L} \rfloor$** items! For $L = 16$, place a skip every $\sqrt{16} = \mathbf{4}$ items:

```text
          +------------->------------->-------------+
          |             |             |             v
Index:   [0]  1  2  3  [4]  5  6  7  [8]  9 10 11 [12] 13 14 15
L1:       2   4  6  8  11  14 17 20  24  29 35 41  48  55 62 70
```

Watch what happens when we intersect `L1` (16 items) with `L2 = [41, 62]`:
* **Without skip pointers:** You must step through `2, 4, 6, 8, 11, 14, 17, 20, 24, 29, 35, 41, 48, 55, 62` — **15 steps**!
* **With skip pointers (every 4 items):**
  1. At `2` (target `41`): peek skip -> `11 ≤ 41` -> **JUMP to `11`!** (Skipped 4, 6, 8!)
  2. At `11` (target `41`): peek skip -> `24 ≤ 41` -> **JUMP to `24`!** (Skipped 14, 17, 20!)
  3. At `24` (target `41`): peek skip -> `48 > 41` (too far! Don't jump!) -> step locally to `29`.
  4. Walk `29 -> 35 -> 41` -> **MATCH `41`!** Advance both (`48` vs `62`).
  5. Walk `48 -> 55 -> 62` -> **MATCH `62`!** Done!

Total loop steps dropped from **15 down to 9** — and on a 1,000,000-item list ($\sqrt{1{,}000{,}000} = 1{,}000$-item leaps!), skip pointers save **hundreds of thousands** of steps!

> ### 🧘 Pause & Breathe: Big Idea Recap #1
> * Scanning every document linearly takes years at web scale; a Term-Document Matrix is mostly empty zeros (**sparse**).
> * An **Inverted Index** stores only the `1`s: **Dictionary** + **Document Frequency (`df`)** + sorted **Postings Lists**.
> * **Two-Pointer Merge** intersects sorted lists in linear $O(x+y)$ time, **Query Optimization** intersects smallest `df` lists first, and **Skip Pointers** (every $\sqrt{L}$ items) leap past huge gaps like an express train!

---

## 6. Phrase Queries & Proximity Search (`"red laser"`, `space /2 laser`)

Suppose Ryan puts quotes around `"red laser"` because he wants those two words **right next to each other in that exact order**.

Our regular Inverted Index tells us `red` is in `[1, 5]` and `laser` is in `[1, 5]` — great, wait... what if a document said `"The laser turned the robot's eyes bright red"`? Both words appear, so `red AND laser` says YES, even though `"red laser"` NEVER appears!

How do search engines handle **Phrase Queries** (`"red laser"`) and **Proximity Queries** (`space /2 laser`, meaning within 2 words of each other)? Two methods!

### Method 1: Biword Indexes (Indexing 2-Word Pairs)
* **Plain English:** Index every consecutive pair of words (**biwords**) as a single dictionary term!
* On Doc 1 (`"Cats love chasing shiny red laser dots in space."`), the biwords are:
  `"cats love"`, `"love chasing"`, `"chasing shiny"`, `"shiny red"`, `"red laser"`, `"laser dots"`, `"dots in"`, `"in space"`.
* **Why it's cool:** Instant lookup for any 2-word phrase like `"red laser"`.
* **Why it struggles:**
  1. **Dictionary explosion:** There are vastly more 2-word pairs than single words!
  2. **Longer phrases can lie:** To search `"shiny red laser"`, you intersect `"shiny red" AND "red laser"` — which could falsely match a page that says *"shiny red apple"* in paragraph 1 and *"red laser pointer"* in paragraph 9!

### Method 2: Positional Indexes (The Real Champion!)
* **Plain English:** Inside each posting, store not only the `docID`, but also the exact **list of word positions** where that word appears inside the document!
* **Everyday analogy:** Not just saying *"Mars is on page 42"*, but saying *"Mars is the 6th word on page 42!"*
* **Real CS name:** **Positional Index**.

> **Important Position Rule:** We number words using **1-based positions from the original sentence** (counting *every* word, including stopwords!). Why? Look at Doc 1: `"...dots(7) in(8) space(9)"`. Keeping original word positions ensures `"dots"` (7) and `"space"` (9) stay 2 spots apart instead of pretending they're right next to each other!

Here is a slice of the **Positional Index** for our Space Cats Mini-Library:

| Term | `df` | Positional Postings (`Doc ID: [word positions]`) |
| :--- | :---: | :--- |
| `cat` | 2 | `Doc 1: [1]`, `Doc 3: [1]` |
| `laser` | 2 | `Doc 1: [6]`, `Doc 5: [2, 10]` |
| `red` | 2 | `Doc 1: [5]`, `Doc 5: [1]` |
| `robot` | 2 | `Doc 2: [3]`, `Doc 5: [14]` |
| `space` | 3 | `Doc 1: [9]`, `Doc 4: [10]`, `Doc 5: [8]` |

*(Double-check Doc 5: `Red(1) laser(2) beams(3) bounce(4) off(5) mirrors(6) during(7) space(8) station(9) laser(10) tag(11) games(12) with(13) robots(14)`!)*

#### Worked Example A: Exact Phrase `"red laser"`
We want a document containing both `red` and `laser` where $\text{pos}(\text{laser}) - \text{pos}(\text{red}) = \mathbf{1}$:
1. First intersect `red` `[1, 5]` and `laser` `[1, 5]` -> candidate docs: **Doc 1** and **Doc 5**.
2. **Check Doc 1:** `red: [5]`, `laser: [6]`. Compute $6 - 5 = \mathbf{1}$ -> **EXACT PHRASE MATCH!** (`"...red laser..."`)
3. **Check Doc 5:** `red: [1]`, `laser: [2, 10]`.
   * Pair `(1, 2)`: $2 - 1 = \mathbf{1}$ -> **EXACT PHRASE MATCH!** (`"Red laser..."`)
   * Pair `(1, 10)`: $10 - 1 = 9 \ne 1$ (that second `"laser"` is way later in `"laser tag"`!).
* **Result:** Both **Doc 1** and **Doc 5** match `"red laser"`!

#### Worked Example B: Proximity Search `space /2 laser`
The `/2` operator means *"find `space` and `laser` within **2 word steps** of each other (in either order!)"*, so $|\text{pos}(\text{laser}) - \text{pos}(\text{space})| \le 2$:
1. Candidate docs (`space AND laser`): **Doc 1** and **Doc 5**.
2. **Check Doc 1:** `space: [9]`, `laser: [6]`. Distance $|6 - 9| = 3 > 2$ -> **Too far! No match.**
3. **Check Doc 5:** `space: [8]`, `laser: [2, 10]`.
   * Check `2` vs `8`: $|2 - 8| = 6 > 2$ (no).
   * Check `10` vs `8`: $|10 - 8| = \mathbf{2} \le 2$ -> **MATCH!** (`"...space(8) station(9) laser(10)..."`)
* **Result:** Only **Doc 5** matches `space /2 laser`!

**Trade-off:** Positional indexes can answer phrases of *any* length AND proximity queries accurately, at the cost of making postings lists roughly **2× to 4× larger** (which is why compression in Section 10 is such a big deal!).

---

## 7. Wildcard Queries (`cat*`, `*bot`, `c*t`)

Sometimes you remember only *part* of a word — or you want every variation at once — so you use the **`*` wildcard** (*"match zero or more mystery letters here!"*):
* **Prefix wildcard (`cat*`):** matches `cat`, `cats`, `catnip`, `catapult`.
* **Suffix wildcard (`*bot`):** matches `robot`, `chatbot`, `nanobot`.
* **Middle wildcard (`c*t`):** matches `cat`, `coat`, `carrot`, `comet`.

How does a search engine handle `*` without scanning every word in a 500,000-word dictionary?

### Tool 1: B-Trees & Reverse B-Trees
* **Plain English:** A **B-Tree** is a balanced, sorted filing cabinet of dictionary words. Because words are sorted alphabetically (`A -> Z`), a prefix wildcard like **`cat*`** is effortless: jump straight to `cat` and collect every word until the prefix changes!
* **What about suffix wildcards (`*bot`)?** Build a second **Reverse B-Tree** where every word is spelled *backwards* (`robot -> tobor`)! Now searching `*bot` simply becomes searching the prefix **`tob*`** in the Reverse B-Tree!
* **What about middle wildcards (`c*t`)?** With B-trees alone, you'd have to search `c*` in the normal B-tree, search `t*` in the Reverse B-tree, and intersect both giant lists. Luckily, there are two cleverer tricks!

### Tool 2: The Permuterm Index (The Spinning-Word Wheel!)
* **Plain English:** Glue a special end-of-word marker **`$`** onto the end of every word (`cat$`), then spin the letters around into **every possible rotation** and put all rotations into ONE regular B-Tree pointing back to the original word!
* **Everyday analogy:** Writing a word around a circular Ferris wheel so you can start reading from *any* seat!
* **Real CS name:** **Permuterm Index**.

Look at all rotations of `cat$` and `robot$`:
* `cat$` -> `cat$`, `at$c`, `t$ca`, `$cat` (all point to `cat`)
* `robot$` -> `robot$`, `obot$r`, `bot$ro`, `ot$rob`, `t$robo`, `$robot` (all point to `robot`)

**The Magic Rule:** Take ANY wildcard query, add `$` to the end, and **rotate it until `*` sits at the very end** — turning it into ONE instant prefix lookup!

| Wildcard Query | Step 1: Add `$` | Step 2: Rotate `*` to the End | Matches in Permuterm B-Tree! |
| :---: | :---: | :---: | :--- |
| **`cat*`** | `cat*$` | **`$cat*`** | `$cat` -> `cat` (and `$cats` -> `cats`, etc.) |
| **`*bot`** | `*bot$` | **`bot$*`** | `bot$ro` -> `robot`! |
| **`c*t`** | `c*t$` | **`t$c*`** | `t$ca` -> `cat`! |

**Trade-off:** Super fast single lookups for prefix, suffix, and middle wildcards — *but* storing every rotation makes the dictionary roughly **4× to 7× larger**!

### Tool 3: The k-Gram Index (Overlapping Letter Tiles!)
* **Plain English:** Pad each word with `$` at the start and end, chop it into overlapping $k$-letter chunks (called **k-grams**, like 2-letter **bigrams** or 3-letter **trigrams**), and build a mini inverted index from tiles -> words!
* **Everyday analogy:** Identifying a puzzle by looking at its individual interlocking pieces.
* **Real CS name:** **k-Gram Index**.

For **`cat`** and **`robot`**, the padded bigrams (`k = 2`) are:
* `cat` -> `$cat$` -> **`$c`, `ca`, `at`, `t$`**
* `robot` -> `$robot$` -> **`$r`, `ro`, `ob`, `bo`, `ot`, `t$`**

Now watch how `c*t` works:
1. Pull out the known bigrams from `$c*t$` -> **`$c`** AND **`t$`**!
2. Intersect their word lists -> returns candidates like `cat`, `carrot`, `chat`, `comet`!
3. **Post-Filtering (Crucial safety check!):** Always check each candidate against the exact original pattern! Why? Suppose someone searches **`red*`** (bigrams: **`$r`**, **`re`**, **`ed`**). The word **`retired`** contains ALL three of those tiles (`$r`, `re`, and `ed` at the end!), even though it does NOT start with `red`! A quick final filter throws out false positives like `retired` before searching the main document index!

---

## 8. Spelling Correction ("Did You Mean...?")

Humans make typos ALL the time (`lazr`, `robt`, `spase`). How does Google instantaneously whisper *"Did you mean: laser?"*

Search engines use **two levels** of spelling correction:

### Level 1: Isolated-Term Correction (Fixing One Misspelled Word)

When a word isn't in the dictionary (like `lazr`), the engine picks the closest valid dictionary word using three classic tools:

#### A. Edit Distance (Levenshtein Distance)
* **Plain English:** The **minimum number of single-letter moves** needed to transform Word A into Word B, where each move costs **1 point**:
  1. **Insert** a letter (`robt` -> `robot`)
  2. **Delete** a letter (`catss` -> `cats`)
  3. **Substitute** (swap) one letter for another (`cat` -> `hat`)
* **Everyday analogy:** Changing Scrabble tiles on your rack using the fewest swaps, pickups, or drops possible.
* **Real CS name:** **Edit Distance** (specifically **Levenshtein Distance**, computed cleanly with a tiny grid via **Dynamic Programming**!).

**Warm-up:** `cat` -> `hat` takes **1** edit (substitute `c -> h`). Edit distance = **`1`**!

**Full Worked Grid: `lazr` -> `laser`**
To fill any cell in the grid, look at its **3 neighbors** and take the **smallest** result:
* **From above:** `+1` (delete a letter from `lazr`)
* **From left:** `+1` (insert a letter from `laser`)
* **From top-left diagonal:** `+0` if the two letters **match**, or `+1` if you must **substitute**!

| | *(empty)* | **l** | **a** | **s** | **e** | **r** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| *(empty)* | `0` | `1` | `2` | `3` | `4` | `5` |
| **l** | `1` | **`0`** | `1` | `2` | `3` | `4` |
| **a** | `2` | `1` | **`0`** | `1` | `2` | `3` |
| **z** | `3` | `2` | `1` | **`1`** | **`2`** | `3` |
| **r** | `4` | `3` | `2` | `2` | `2` | **`2`** |

Look at the bottom-right corner: **Edit Distance(`lazr`, `laser`) = `2`**!
Follow the bold path to see the exact 2 edits:
1. `l = l` (cost 0)
2. `a = a` (cost 0)
3. Substitute `z -> s` (cost +1 -> total 1)
4. Insert `e` (cost +1 -> total 2)
5. `r = r` (cost 0 -> final distance **`2`**!)

#### B. Fast Candidate Filtering: k-Gram Overlap & Jaccard Coefficient
Computing an Edit Distance grid against *every* word in a 200,000-word dictionary would be way too slow! Instead, search engines use their **k-Gram Index** to shortlist words that share lots of letter tiles — measured by the **Jaccard Coefficient**:

$$\text{Jaccard}(A, B) = \frac{|A \cap B|}{|A \cup B|} = \frac{\text{Number of shared k-grams}}{\text{Total unique k-grams in both words combined}}$$

Let's compare our typo **`lazr`** (padded bigrams: `{$l, la, az, zr, r$}` — 5 tiles) against two real words:
* **`laser`** (`{$l, la, as, se, er, r$}` — 6 tiles):
  * Shared tiles: `{$l, la, r$}` = **3**
  * Total unique tiles combined: `{$l, la, az, zr, as, se, er, r$}` = **8**
  * **Jaccard = $3 / 8 = \mathbf{0.375}$** (Strong match!)
* **`lizard`** (`{$l, li, iz, za, ar, rd, d$}` — 7 tiles):
  * Shared tiles: `{$l}` = **1**
  * Total unique tiles combined: **11**
  * **Jaccard = $1 / 11 \approx \mathbf{0.091}$** (Weak match — skip it!)

#### C. Phonetic Correction: Soundex (Words That *Sound* Alike!)
What if someone spells a name or word the way it *sounds* (`Lazer` instead of `Laser`, or `Rupert` instead of `Robert`)?
* **Plain English:** A clever coding trick that collapses similar-sounding letters into the same digit so words that sound alike get the **exact same 4-character code**!
* **Real CS name:** **Soundex** (originally invented over 100 years ago for U.S. census records!).

**The 4-Step Soundex Recipe:**
1. Keep the **first letter** (capitalized).
2. Turn the remaining letters into sound-group digits:
   * `B, F, P, V` -> **`1`** | `C, G, J, K, Q, S, X, Z` -> **`2`** | `D, T` -> **`3`** | `L` -> **`4`** | `M, N` -> **`5`** | `R` -> **`6`**
   * Vowels & silent helpers (`A, E, I, O, U, H, W, Y`) -> **`0`**
3. Collapse back-to-back identical digits into one, then drop all `0`s.
4. Pad with trailing `0`s (or trim) to exactly **4 characters**!

Watch Soundex catch phonetic twins instantly:
* **`Laser`** -> `L` + `a(0) s(2) e(0) r(6)` -> **`L260`**  |  **`Lazer`** -> `L` + `a(0) z(2) e(0) r(6)` -> **`L260`** (IDENTICAL!)
* **`Robot`** -> `R` + `o(0) b(1) o(0) t(3)` -> **`R130`**  |  **`Robbot`** -> `R` + `o(0) b(1) b(1->merged) o(0) t(3)` -> **`R130`** (IDENTICAL!)
* **`Robert`** -> **`R163`**  |  **`Rupert`** -> **`R163`** (IDENTICAL!)
* **`Space`** -> **`S120`**  |  **`Spase`** -> **`S120`** (IDENTICAL!)

---

### Level 2: Context-Sensitive Spelling Correction (Real-Word Typos!)

Wait — what if Ryan types:
> **`astronauts flew form Mars`**

Every single word (`astronauts`, `flew`, `form`, `Mars`) is a **100% correctly spelled English word**! An isolated-term spellchecker shrugs and says *"Looks perfect!"*

That's why modern search engines also do **Context-Sensitive Spelling Correction**:
* Instead of looking at one word in isolation, the engine checks **surrounding words** (bigrams, trigrams, and language models!).
* It notices that `"flew form Mars"` almost *never* appears on the web, while **`"flew from Mars"`** (only Edit Distance 2 away — swapping `o` and `r`!) appears **tens of thousands of times**!
* Result: *"Showing results for: astronauts flew **from** Mars"*!

> ### 🧘 Pause & Breathe: Big Idea Recap #2
> * **Positional Indexes** store exact word positions per document, making exact phrases (`"red laser"`) and proximity queries (`space /2 laser`) accurate.
> * **Wildcards (`*`)** are powered by **B-Trees**, **Permuterm Indexes** (rotate `*` to the end!), or **k-Gram Indexes** (intersect letter tiles + post-filter).
> * **Spelling Correction** blends **Edit Distance**, **k-Gram Jaccard overlap**, **Soundex** (phonetic codes), and **Context-Sensitive** phrase checks!

---

## 9. Building Huge Indexes (When Everything Won't Fit in RAM!)

Building our 5-document Space Cats index takes a microsecond in memory (**RAM** — your computer's super-fast workbench).

What happens when you need to index **50 billion web pages**? There is NO WAY all those words fit on your RAM workbench at once — you have to store data on slower **hard drives / SSDs (disk)**, where jumping randomly around disk is thousands of times slower than reading smoothly in big chunks!

Engineers solved this with three classic architectures:

### 1. BSBI (Blocked Sort-Based Indexing)
* **Everyday analogy:** Imagine sorting 10,000 trading cards on a tiny bedroom desk that only holds 500 cards at a time.
  1. Grab a desk-sized stack (**Block 1**), sort it cleanly in RAM, and put it into Box 1 on the floor (disk).
  2. Repeat until you have 20 sorted boxes on the floor.
  3. Do a **Multi-Way Merge**: peek at the very top card of all 20 boxes, pick the alphabetically smallest one, write it into your giant final binder, and repeat!
* **How BSBI works under the hood:** Assign every unique word a compact integer `termID`, split the corpus into RAM-sized blocks, sort `(termID, docID)` pairs per block, write each sorted block to disk, then merge all blocks in one smooth sequential pass!
* **Its one weakness:** BSBI assumes the global `word -> termID` dictionary fits completely in RAM the entire time. Remember **Heaps' Law** from Part 1? At web scale, the vocabulary keeps growing forever!

### 2. SPIMI (Single-Pass In-Memory Indexing) — The Faster Upgrade!
* **Plain English:** Don't bother creating a global `termID` map ahead of time! Just stream tokens straight into a dynamic **hash table** in RAM (each term immediately builds its own growing postings list right on the spot!).
* When RAM fills up:
  1. Sort just *this block's* terms alphabetically.
  2. Write the mini-index to disk as a single block.
  3. Wipe RAM clean and start the next block!
  4. At the end, merge all blocks cleanly on disk.
* **Why SPIMI wins:** Zero global `termID` map needed, no huge sorting of raw `(termID, docID)` pairs inside each block, simpler, and much faster on gigantic collections!

### 3. Dynamic Indexing (When the Web Changes Every Second!)
Wikipedia edits, breaking news, and new YouTube videos happen *every second*. You can't rebuild a 50-billion-page index from scratch every time someone publishes a cat video!

```mermaid
flowchart LR
    NEW["New Documents Arrive"] --> AUX["Tiny Auxiliary Index (Fast RAM)"]
    DEL["Deleted or Edited Docs"] --> INV["Invalidation Bit-Vector (Hide Old IDs)"]
    MAIN["Giant Main Index (Disk)"] --> MERGE["Search Query Checks BOTH & Filters"]
    AUX --> MERGE
    INV --> MERGE
    AUX -.->|Periodic Merge when full| MAIN
```

* **Main Index (Disk):** Huge, super-optimized, read-only index of almost all documents.
* **Auxiliary Index (RAM):** A tiny, lightning-fast index holding brand-new documents that arrived today.
* **Invalidation Bit-Vector:** A simple checklist of `0`s and `1`s marking old deleted/edited `docID`s so search results instantly hide them without rewriting the giant Main Index!
* **Periodic & Logarithmic Merging:** When the Auxiliary Index fills up, merge it into the Main Index! *(Pro trick: instead of rewriting the giant Main Index every single time, **Logarithmic Merging** keeps a cascade of indexes of sizes $1, 2, 4, 8, 16\dots$ — just like binary carrying! That keeps updates fast even at planet scale!)*

---

## 10. Compressing Huge Indexes (Why Smaller = FASTER!)

Here is one of the coolest counter-intuitive facts in Computer Science: **compressing an index doesn't just save disk space — it actually makes search FASTER!**

Why?
1. Reading data from disk (or even main RAM) is **much slower** than doing tiny bit-math inside your CPU. Reading a compressed posting list off disk and unpacking it inside the CPU beats reading a huge uncompressed list every time!
2. A smaller index fits inside ultra-fast **RAM and CPU cache**, avoiding slow disk trips altogether!

Let's compress BOTH halves of an Inverted Index: the **Dictionary** and the **Postings Lists**!

---

### Part A: Compressing the Dictionary (Dictionary-as-a-String + Front Coding)

If you give every dictionary word a fixed 20-byte box, short words like `cat` waste 17 empty bytes — and long words like `internationalization` barely squeeze in!

1. **Dictionary-as-a-String:** Pack all words end-to-end into ONE long continuous character tape (`astrologyastronautastronomyastrophysics...`) and point to where each word begins. Zero wasted empty padding!
2. **Blocked Storage:** Instead of storing a pointer for *every* word, store **1 pointer per block of $k = 4$ words** and put a tiny 1-byte length number before each word.
3. **Front Coding:** Since dictionary words are sorted alphabetically, neighboring words almost always share the **same prefix**! Write the shared prefix **once**, mark where it ends with `*`, and only write the changing endings (marked by `◊`)!

Watch this work on a 4-word sorted block: **`astrology` (9), `astronaut` (9), `astronomy` (9), `astrophysics` (12)** (shared prefix: **`astro`**):

* **Fixed 20-byte slots:** $4 \times 20 = \mathbf{80\text{ bytes}}$
* **Blocked raw string (1 length byte + characters per word):** $(1+9) + (1+9) + (1+9) + (1+12) = \mathbf{43\text{ bytes}}$
* **Front-Coded Block:** `9astro*logy4◊naut4◊nomy7◊physics`
  * *(In real binary memory, each length number `9, 4, 4, 7` and each marker `*` / `◊` takes just 1 byte!)*
  * Count every byte: `11 + 6 + 6 + 9` = **`32 bytes`**!
  * **Savings:** **60.0% smaller** than fixed-width slots (saved 48 bytes) and **25.6% smaller** than the plain blocked string!

---

### Part B: Compressing Postings Lists (3 Levels of Bit Magic!)

Let's take ONE realistic sorted postings list of 4 document IDs and shrink it step-by-step from **128 bits** all the way down to **44 bits**!

> **Our Example Postings List:** **`[5, 12, 142, 1000]`**
> * **Uncompressed baseline:** Four standard 32-bit integers = $4 \times 32 = \mathbf{128\text{ bits}}$ (**16 bytes**).

---

#### Level 1: Gap (Delta) Encoding
Look closely at sorted `docID`s for a popular word like `"space"` across a million docs: `[5, 12, 142, 1000, ...]`. Near the end of the corpus, every `docID` is huge (`998,401`, `998,404`, `998,405`), even though the **distance (gap)** between consecutive docs is tiny (`3`, `1`)!

* **Plain English:** Keep the first `docID`, then store only the **differences (gaps / deltas)** from one `docID` to the next!
* **Conversion on `[5, 12, 142, 1000]`:**
  * First docID: **`5`**
  * Gap 2: $12 - 5 = \mathbf{7}$
  * Gap 3: $142 - 12 = \mathbf{130}$
  * Gap 4: $1000 - 142 = \mathbf{858}$
* **Gap list:** **`[5, 7, 130, 858]`** *(To decode, just keep a running sum: `5`, `5+7=12`, `12+130=142`, `142+858=1000`!)*

Wait: the gaps are small now, *but* if we still store each gap in a giant 32-bit integer, we haven't saved any bits yet! Now let's pack small numbers into tiny spaces!

---

#### Level 2: Variable-Byte (VB / VByte) Encoding
* **Plain English:** Give tiny gaps (`0` to `127`) just **1 byte**, medium gaps (`128` to `16,383`) **2 bytes**, and only use 3–4 bytes for truly giant gaps!
* **How does the computer know where one number ends and the next begins?**
  Every 8-bit byte uses its **very first (leftmost) bit** as a stop-sign flag, and its remaining **7 bits** to store the actual binary number:
  * Leftmost bit = **`0`**: *"Keep going! More bytes belong to this same number."*
  * Leftmost bit = **`1`**: *"STOP! This is the LAST byte of this number!"*
  *(Note: We use the classic Manning IR textbook convention here; some libraries like Google Protobuf flip `1` = continue / `0` = stop — exact same byte count and idea!)*

Let's encode our gap list **`[5, 7, 130, 858]`** bit-by-bit!

| Gap | Split into 7-bit Chunks (Base 128) | VByte Binary (`[flag] [7 payload bits]`) | Bytes Used |
| :---: | :--- | :--- | :---: |
| **`5`** | Fits in 1 chunk (`5` = `0000101`) | **`1`**`0000101` *(decimal 133)* | **1 byte** |
| **`7`** | Fits in 1 chunk (`7` = `0000111`) | **`1`**`0000111` *(decimal 135)* | **1 byte** |
| **`130`** | $130 = \mathbf{1} \times 128 + \mathbf{2}$ (`0000001`, `0000010`) | **`0`**`0000001` **`1`**`0000010` *(decimals 1, 130)* | **2 bytes** |
| **`858`** | $858 = \mathbf{6} \times 128 + \mathbf{90}$ (`0000110`, `1011010`) | **`0`**`0000110` **`1`**`1011010` *(decimals 6, 218)* | **2 bytes** |

* **Total VByte Size:** $1 + 1 + 2 + 2 = \mathbf{6\text{ bytes}\ (48\text{ bits})}$!
* **Savings:** Down from 128 bits to **48 bits** — a **62.5% space reduction**, AND super fast for CPUs because every number sits neatly on whole 8-bit byte boundaries!

---

#### Level 3: Elias Gamma Coding (Bit-Level Compression!)
Wait — gap `5` only needed 3 binary bits (`101`), yet VByte still spent 8 whole bits on it! Can we squeeze down to **individual bits**?

Yes! **Elias Gamma Coding** (invented by MIT professor Peter Elias in 1975) encodes ANY positive gap $x \ge 1$ using a brilliant 2-step prefix-free rule (zero commas needed between numbers!):

1. Write the gap $x$ in **normal binary** (say it has $k + 1$ bits, starting with `1`).
2. Put exactly **$k$ zeros** right in front of it! *(That tells the decoder: "Count $k$ zeros, then read the next $k+1$ bits to get the number!")*

Total length is always exactly **$2\lfloor \log_2 x \rfloor + 1$ bits**! Check out how tiny small gaps become:

| Gap (`x`) | Normal Binary (`k+1` bits) | Leading Zeros (`k` zeros) | Elias Gamma Code | Total Bits |
| :---: | :---: | :---: | :---: | :---: |
| **`1`** | `1` *(1 bit, $k=0$)* | *(none)* | **`1`** | **1 bit!** |
| **`2`** | `10` *(2 bits, $k=1$)* | `0` | **`010`** | **3 bits** |
| **`3`** | `11` *(2 bits, $k=1$)* | `0` | **`011`** | **3 bits** |
| **`5`** | `101` *(3 bits, $k=2$)* | `00` | **`00101`** | **5 bits** |
| **`7`** | `111` *(3 bits, $k=2$)* | `00` | **`00111`** | **5 bits** |
| **`9`** | `1001` *(4 bits, $k=3$)* | `000` | **`0001001`** | **7 bits** |
| **`13`** | `1101` *(4 bits, $k=3$)* | `000` | **`0001101`** | **7 bits** |

*(Pro Tip: Some textbooks like Manning's IIR write the length prefix in unary ones + `0` and drop the leading `1` of binary — e.g., `5` becomes `110` + `01` = `11001`. Both versions use the EXACT same $2\lfloor \log_2 x \rfloor + 1$ bits and decode unambiguously!)*

Now let's Elias-Gamma-encode our entire gap list **`[5, 7, 130, 858]`**:
* **`5`** (binary `101`, $k=2$): `00` + `101` = **`00101`** *(5 bits)*
* **`7`** (binary `111`, $k=2$): `00` + `111` = **`00111`** *(5 bits)*
* **`130`** (binary `10000010`, $k=7$): `0000000` + `10000010` = **`000000010000010`** *(15 bits)*
* **`858`** (binary `1101011010`, $k=9$): `000000000` + `1101011010` = **`0000000001101011010`** *(19 bits)*

Glue them straight together with ZERO spaces:
`00101001110000000100000100000000001101011010`

* **Total Elias Gamma Size:** $5 + 5 + 15 + 19 = \mathbf{44\text{ bits}\ (5.5\text{ bytes})}$ — **65.6% smaller** than 128 bits!
* **Verify decoding the start yourself!**
  1. Read leading zeros: `00` ($k = 2$ zeros). Read the next $2 + 1 = 3$ bits: `101` -> **`5`**!
  2. Read next leading zeros: `00` ($k = 2$ zeros). Read the next $3$ bits: `111` -> **`7`**!
  3. Read next leading zeros: `0000000` ($k = 7$ zeros). Read the next $8$ bits: `10000010` -> **`130`**!
  4. Read next leading zeros: `000000000` ($k = 9$ zeros). Read the next $10$ bits: `1101011010` -> **`858`**!

**Real-World Trade-off:** **Elias Gamma** squeezes tiny gaps (especially `1, 2, 3`) down to razor-thin bit counts, while **Variable-Byte** is slightly larger but **much faster for CPUs to decode** because computers love byte-aligned chunks! Modern engines (like Apache Lucene / Elasticsearch) use byte-aligned or **SIMD** (*"Single Instruction, Multiple Data"* — a CPU trick that unpacks several compressed numbers at the exact same instant!) block-compression methods built straight on these exact ideas!

> ### 🧘 Pause & Breathe: Big Idea Recap #3
> * **BSBI** sorts blocks of `(termID, docID)` on disk and merges them; **SPIMI** skips the global dictionary by building in-memory hash tables per block; **Dynamic Indexing** pairs a giant Main Index with a fast RAM Auxiliary Index + Invalidation Bit-Vector.
> * **Smaller = Faster!** Compress dictionaries with **Dictionary-as-a-String + Front Coding**, and compress postings lists with **Gaps -> Variable-Byte** (fast!) or **Elias Gamma** (ultra-compact bits!).

---

## 🎮 Try It Yourself! Mini-Puzzles

Test your index-building, wildcard, spellcheck, and bit-compression skills!

### Puzzle 1: Boolean & Positional Detective (Space Cats Mini-Library)
Using our Space Cats Inverted & Positional Indexes from Sections 2 and 6:
1. Which doc(s) match **`(cat OR robot) AND space`**?
2. Which doc(s) match **`astronaut AND NOT space`**?
3. In Doc 5 (`"Red laser beams bounce off mirrors during space station laser tag games with robots."`), `laser` appears at positions **`[2, 10]`** and `tag` appears at position **`[11]`**. Which position of `laser` proves Doc 5 matches the exact phrase **`"laser tag"`**?

<details>
<summary>Check your answer</summary>

1. **`(cat OR robot) AND space`:**
   * `cat` = `[1, 3]`, `robot` = `[2, 5]` -> `cat OR robot` = `[1, 2, 3, 5]`.
   * Intersect with `space` `[1, 4, 5]` -> **`[1, 5]`** (**Doc 1** and **Doc 5**!).
2. **`astronaut AND NOT space`:**
   * `astronaut` = `[2, 4]`, `space` = `[1, 4, 5]`.
   * Remove `4` -> **`[2]`** (**Doc 2: Pizza Robot**!).
3. **`"laser tag"` in Doc 5:**
   * Check `pos(tag) - pos(laser) = 1`:
     * Position 2: $11 - 2 = 9 \ne 1$ (no!).
     * Position **10**: $11 - 10 = \mathbf{1}$ -> **MATCH at positions 10 & 11!**
</details>

---

### Puzzle 2: Wildcard Permuterm & Edit Distance Challenge!
1. **Permuterm Index:** How do you rotate the middle-wildcard query **`m*s`** so it becomes a single prefix search in a Permuterm Index? *(Remember: add `$` first, then spin `*` to the end!)*
2. **Edit Distance:** What is the Levenshtein Edit Distance between:
   * `robt` and `robot`?
   * `mars` and `cats`?

<details>
<summary>Check your answer</summary>

1. **Permuterm rotation for `m*s`:**
   * Step 1 (add `$`): `m*s$`
   * Step 2 (rotate `*` to the end): **`s$m*`**!
   * In our mini-library, `mars$` rotates to `s$mar`, which starts with `s$m` -> instant match for **`mars`**!
2. **Edit Distances:**
   * **`robt` -> `robot` = `1`** (just 1 insert: add `o` between `b` and `t`!).
   * **`mars` -> `cats` = `2`** (substitute `m -> c`, keep `a`, substitute `r -> t`, keep `s`!).
</details>

---

### Puzzle 3: Compress a Postings List Like a Search Engineer!
Take the tiny postings list **`[3, 12]`** (64 bits if stored as two 32-bit integers).
1. Convert `[3, 12]` into **Gap (Delta) Encoding**.
2. Encode those gaps with **Variable-Byte** (1 end-bit `1` + 7 payload bits since both gaps are `< 128`).
3. Encode those same gaps with **Elias Gamma** (classic zeros-then-binary) — how many total bits does it take?!

<details>
<summary>Check your answer</summary>

1. **Gaps:** First docID = `3`, second gap = $12 - 3 = 9$ -> **`[3, 9]`**.
2. **Variable-Byte:**
   * `3` (binary `0000011`) -> **`10000011`** (1 byte = 8 bits)
   * `9` (binary `0001001`) -> **`10001001`** (1 byte = 8 bits)
   * Total VByte: **2 bytes = 16 bits**!
3. **Elias Gamma:**
   * `3` -> binary `11` ($k = 1$ zero) -> **`011`** (3 bits)
   * `9` -> binary `1001` ($k = 3$ zeros) -> **`0001001`** (7 bits)
   * Combined bitstring: **`0110001001`** -> just **10 bits total** (down from 64 bits uncompressed — almost **85% smaller**)!
</details>

---

## 🚀 What's Next?

You just built the blazing-fast engine room of a real search engine — from Inverted Indexes and Skip Pointers all the way to Spellcheck, SPIMI, and bit-level compression!

Wait — before we celebrate, there's ONE giant weakness left in **Boolean Retrieval**: it only answers **YES** or **NO**!
* Type a super-strict query (`space AND cat AND laser AND shiny AND tuna`) -> **0 results** ("famine"!).
* Type a broad query (`space`) on the real web -> **20,000,000 unranked results** ("feast" — good luck scrolling through 20 million pages!).

How do search engines **score** documents and float the absolute **#1 best answer** straight to the top?

👉 **Continue to [Part 3: Ranking the Best Answers — TF-IDF, Vectors, BM25 & Language Models](part-3-ranking-classical.md)**
🧪 **Want to play with Inverted Indexes & Boolean queries live?** Open [ir-playground.html](ir-playground.html) and jump into the **Inverted Index** tab!
