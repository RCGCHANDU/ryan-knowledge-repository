# Part 5: Searching the Whole Internet — Crawlers, PageRank & Learning to Rank

Welcome to Part 5, Ryan! In Parts 1–4, you built a complete search engine for a neat, well-behaved library like our **Space Cats Mini-Library**. You can index text, score documents with TF-IDF and BM25, and grade how well your rankings perform.

Now it is time to step outside the quiet library and step onto the **World Wide Web**—the wildest, biggest, messiest collection of documents in human history!

---

## What You'll Unlock in This Part

By the end of Part 5, you will know how real web search engines handle the chaos of the entire internet:

- **Why the Web Is Wild** — How searching billions of live web pages differs from searching a neat library.
- **Web Crawlers ("Spiders")** — How search engines politely discover, download, and refresh pages without crashing websites or falling into infinite traps.
- **Near-Duplicate Detection** — How search engines spot copycat pages using **Shingles**, **Jaccard Similarity**, **MinHash**, and **SimHash**.
- **The Shape of the Web** — The famous **Bowtie Model** of how websites connect.
- **Link Analysis (PageRank & HITS)** — How hyperlinks act like votes of trust, worked step-by-step on our **5-Doc Space Cats Mini-Web**!
- **Search Spam & Adversarial IR** — How scammers try to trick search engines, and how search engines fight back.
- **Learning to Rank (LTR)** — How modern search engines use Machine Learning to blend 100+ clues into one smart ranking.

> **Quick Reminder — Our 5 Study Buddies (The Space Cats Mini-Library)**
> - **Doc 1 (Space Cats):** *"Cats love chasing shiny red laser dots in space."* (9 words)
> - **Doc 2 (Pizza Robot):** *"A clever robot baked hot cheese pizza for hungry astronauts."* (10 words)
> - **Doc 3 (Cat Care):** *"Cats sleep all day and love eating fresh tuna fish."* (10 words)
> - **Doc 4 (Space Mission):** *"Astronauts fly fast rockets to Mars and explore deep space."* (10 words)
> - **Doc 5 (Laser Tag):** *"Red laser beams bounce off mirrors during space station laser tag games with robots."* (14 words)

---

## 1. Why the Web Is Nothing Like a Neat Library

In a school library, books are carefully edited, sit still on shelves, and nobody sneaks in overnight to glue fake covers onto them. The World Wide Web is the complete opposite:

| Feature | Neat School Library | The World Wide Web |
| :--- | :--- | :--- |
| **Size** | Thousands of books | **Tens of billions** of pages (and growing every second!) |
| **Order & Quality** | Proofread by publishers | Anyone can post anything—typos, broken code, pop-up ads, and awesome guides all mixed together |
| **Freshness** | Books rarely change | Pages change, move, or vanish (`404 Not Found`) constantly |
| **Connections** | Books mostly stand alone | **Hyperlinks** connect pages into a giant web graph—packed with hidden clues! |
| **Honesty** | Authors want to inform you | **Spammers** actively try to trick the search engine into putting junk at #1 |

Because nobody hands a search engine a tidy folder containing "all web pages on Earth," the very first job of a web search engine is to **go find them**.

---

## 2. Web Crawling ("Spidering"): Exploring the Internet Politely

A **Web Crawler** (also called a **Web Spider** or **Bot**) is an automated program that travels across the web by following links—just like an explorer mapping a giant maze by walking through every doorway it sees and writing down every new hallway it discovers.

### The Crawl Loop: Fetch, Parse, Extract, Repeat

How does a crawler start if it doesn't know what exists? You give it a small starter list of well-known addresses called **Seed URLs** (for example, major news homepages, Wikipedia, and trusted directories). Those go into a giant to-do list called the **URL Frontier**.

```mermaid
flowchart LR
    S["Seed URLs"] --> F["URL Frontier (Priority + Politeness Queues)"]
    F --> D["Downloader (Fetch HTML Page)"]
    D --> P["Parser (Extract Text & Links)"]
    P --> IDX["Send Clean Text to Indexer"]
    P --> SEEN["Seen-URL Filter (Already Visited?)"]
    SEEN -->|New URLs Only| F
```

Here is each step in plain English:
1. **Pick a URL** from the **URL Frontier** (the crawler's smart waiting room).
2. **Fetch (Download)** the web page's HTML over the internet.
3. **Parse** the page: separate the real words from HTML tags, send the clean text to the Indexer, and pull out every outgoing hyperlink.
4. **Check the Seen-URL Filter**: Have we already visited this URL? If yes, skip it so we don't crawl the same page forever. If no, add it to the **URL Frontier**.
5. **Repeat**—billions of times a day across thousands of computers!

### Being a Polite Guest: `robots.txt` and Host Queues

Imagine if a search engine sent 10,000 requests per second to your school's small website. Your school's server would crash instantly! That would look just like a cyberattack.

Real crawlers follow strict **Politeness** rules:

- **`robots.txt` (The Front-Door Sign):** Almost every website puts a tiny plain-text file at `example.com/robots.txt`. Before crawling a site, a polite crawler reads this sign. It might say: *"You may crawl `/articles/`, please stay out of `/private-admin/`, and wait 2 seconds between visits (`Crawl-delay: 2`)."*
- **Host Queues & DNS Caching:** Instead of one messy to-do list, real crawlers (like the classic **Mercator** architecture) split the URL Frontier into two layers:
  - **Front Queues** sort URLs by *importance* (high-priority news pages go ahead of random old pages).
  - **Back Queues** group URLs **by website host** (all `nasa.gov` links wait in one single-file line, all `wikipedia.org` links wait in another). A timer ensures the crawler only asks each website for one page every few seconds, while still downloading thousands of *different* websites in parallel!
  - **Local DNS Cache:** Turning a domain name like `nasa.gov` into an IP address (a server's numeric street address) takes precious milliseconds, so crawlers keep a fast local address book (**DNS cache**) instead of looking up the same site over and over.

### Watch Out for Crawl Traps!

A **Crawl Trap** is a website pattern that tricks a spider into downloading an **infinite** number of useless pages:
- **Infinite Calendars:** A calendar page with a `"Next Month ->"` link that happily generates empty pages for the year `2099`, `3500`, `9999`, and beyond!
- **Session IDs in URLs:** A shopping site that attaches a random visitor ticket (`?session=847291`) to every link, making the exact same page look like a brand-new URL every time.
- **Endless Filter Combos:** A store letting you combine 20 filters in any order (`?color=red&size=m&sort=price...`), creating millions of near-identical URLs.

Crawlers defend themselves by capping maximum URL depth, detecting repeated path patterns, and limiting how many pages they fetch from one host.

### Freshness & Recrawling: Not Everything Changes at the Same Speed

The web never freezes. A breaking-news homepage changes every 5 minutes; a history essay about Mars might not change for 5 years.

Search engines track each page's **change rate** and adjust its revisit schedule:
- **News & weather sites:** Recrawled every few minutes.
- **Active blogs & wikis:** Recrawled every few hours or days.
- **Quiet archival pages:** Recrawled every few weeks or months.
- **Polite Check-ins:** Crawlers send an HTTP header like `If-Modified-Since` (or an `ETag` version stamp) so a server can quickly reply *"304 Not Modified — nothing changed!"* without wasting bandwidth re-sending the whole page.

> **Pause & Breathe: Big Idea Recap**
> A **Web Crawler** maps the internet by looping through **Seed URLs -> URL Frontier -> Fetch -> Parse -> Extract New Links**. Good crawlers obey **`robots.txt`**, space out requests per website using **host queues**, dodge infinite **crawl traps**, and revisit fast-changing pages more often than static ones.

---

## 3. Near-Duplicate Detection: Catching Copycats (Even When One Ad Changes!)

Roughly **20–40% of the web consists of duplicate or near-duplicate pages**—mirrors of the same article, printer-friendly versions, or the same story posted on ten different news sites with slightly different sidebar ads. Storing all those copies wastes gigantic amounts of storage and annoys users with five identical results in a row!

### Why Exact Fingerprints (Hashing) Aren't Enough

You might think: *"Easy! Run each page through a standard cryptographic hash function (like SHA-256) to get a short fingerprint, and delete matching fingerprints."*

That catches **exact** copies. Unfortunately, standard hashes have the **avalanche effect**—if even a single tiny banner ad, view counter, or `"Updated 2 minutes ago"` timestamp changes, the entire hash scrambles into a completely unrelated number!

```text
Page A: "Cats love chasing shiny red laser dots in space."
        -> Exact Hash: 8a4f91c2...

Page B: "Cats love chasing shiny red laser dots in space. BUY NOW"
        -> Exact Hash: 3d71e0b9...   <-- 0% match! Exact hash says "totally different!"
```

We need a way to measure **partial overlap**, not all-or-nothing equality.

### Step 1: Shingles and Jaccard Similarity

A **$k$-shingle** (or **$k$-gram of words**) is a sliding window of $k$ consecutive words—like overlapping roof shingles on a house.

Let's compare **Page A** (our Doc 1, lowercased) with **Page B** (the exact same text plus a tiny `"buy now"` ad at the end) using **3-word shingles ($k = 3$)**!

- **Page A** (`cats love chasing shiny red laser dots in space`) produces **7 shingles**:
  1. `cats love chasing`
  2. `love chasing shiny`
  3. `chasing shiny red`
  4. `shiny red laser`
  5. `red laser dots`
  6. `laser dots in`
  7. `dots in space`
- **Page B** (`cats love chasing shiny red laser dots in space buy now`) produces **9 shingles**: all 7 shingles from Page A, **plus** 2 new ones:
  8. `in space buy`
  9. `space buy now`

Now we measure how much their two shingle sets overlap using **Jaccard Similarity**—which simply means: **"how many shingles they SHARE, divided by how many UNIQUE shingles exist across BOTH pages combined."**

$$\text{Jaccard}(A, B) = \frac{|A \cap B|}{|A \cup B|}$$

- $|A \cap B|$ (Intersection) = number of shingles in **both** A and B = **7**
- $|A \cup B|$ (Union) = total distinct shingles in A or B = **9**

$$\text{Jaccard}(A, B) = \frac{7}{9} \approx 0.7778 \quad (77.8\% \text{ similar!})$$

What if we compare **Page A** against **Doc 2** (`"a clever robot baked hot cheese pizza for hungry astronauts"`, which has 8 three-word shingles)? They share **0** shingles out of **15** unique shingles:

$$\text{Jaccard}(A, \text{Doc 2}) = \frac{0}{15} = 0.0000 \quad (0\% \text{ similar!})$$

If a search engine sets a near-duplicate threshold like `0.75`, it immediately flags Page B as a copycat of Page A while keeping Doc 2!

### Step 2: Scaling to Billions of Pages with MinHash & SimHash

Comparing full shingle sets between billions of pages would still take forever. Computer scientists invented two brilliant shortcuts that shrink an entire page into a tiny **similarity-preserving fingerprint**:

1. **MinHash (Minimum Hash Sketch):**
   - *Everyday analogy:* Imagine shuffling a giant deck of all possible shingles and asking two pages: *"Which of your shingles shows up FIRST in the shuffled deck?"*
   - If two pages share 77.8% of their shingles, there is a **77.8% chance** their very first (minimum) shingle is identical!
   - Instead of comparing thousands of shingles, you run, say, 100 different hash functions, keep only the **smallest hash value** from each function (a tiny 100-number **MinHash signature**), and check what fraction of those 100 slots match! That fraction closely estimates the exact Jaccard Similarity at lightning speed.

2. **SimHash (Locality-Sensitive Fingerprint — famously used by Google!):**
   - *Everyday analogy:* Imagine every word on a page casts a weighted vote (`+weight` or `-weight`) across 64 personality traits (bits). Rare, meaningful words get loud votes; tiny changes like `"buy now"` barely budge the final tally.
   - At the end, each of the 64 totals turns into `1` (if positive) or `0` (if negative), creating a compact **64-bit fingerprint**.
   - **Magic property:** Unlike SHA-256, near-duplicate pages produce 64-bit SimHashes that differ in only **0 to 3 bits** (a tiny **Hamming distance**—the count of bit positions where two binary strings disagree)! Comparing 64-bit integers takes a single CPU instruction.

### Try It Yourself! #1 — Shingle Detective

Suppose two tiny captions are:
- **Caption 1:** `"space cats chase lasers"`
- **Caption 2:** `"space cats love lasers"`

Using **2-word shingles ($k = 2$)**, what is the **Jaccard Similarity** between Caption 1 and Caption 2?

<details>
<summary>Check your answer</summary>

1. List the 2-word shingles of **Caption 1**:
   - `{"space cats", "cats chase", "chase lasers"}` (3 shingles)
2. List the 2-word shingles of **Caption 2**:
   - `{"space cats", "cats love", "love lasers"}` (3 shingles)
3. Find the **Intersection** (shared shingles):
   - Only `{"space cats"}` -> **1 shared shingle**.
4. Find the **Union** (all unique shingles combined):
   - `{"space cats", "cats chase", "chase lasers", "cats love", "love lasers"}` -> **5 unique shingles**.
5. Divide Intersection by Union:
   $$\text{Jaccard} = \frac{1}{5} = 0.2000 \text{ (or } 20\%)$$

Notice how changing just ONE word right in the middle broke **two** shingles (`"cats chase"` and `"chase lasers"`), which is why shingles work best on full articles rather than 4-word sentences!
</details>

---

## 4. The Shape of the Web: The Famous Bowtie Model

If you zoomed way out and drew every web page as a dot and every hyperlink as a one-way arrow, what shape would the internet make?

In 2000, researchers (Broder et al.) mapped 200 million web pages and discovered a surprising shape that looks like a **Bowtie**!

```mermaid
flowchart LR
    IN["IN Component (Links Into Core, Cannot Return)"] --> SCC["SCC Core (Strongly Connected Center: Any Page Can Reach Any Other)"]
    SCC --> OUT["OUT Component (Reached From Core, Never Links Back)"]
    IN --> T1["Tendrils (Offshoots From IN)"]
    T2["Tendrils (Lead Into OUT)"] --> OUT
    IN -.->|"Tube: Direct Bypass"| OUT
    DISC["Disconnected Islands (Isolated Sites)"]
```

Here is what each piece means:
- **SCC (Strongly Connected Component — The Core):** The bustling downtown of the internet (roughly a quarter of the web). From any page in the Core, you can follow links to reach *any other page* in the Core! Major news sites, Wikipedia, universities, and popular hubs live here.
- **IN:** New pages or personal blogs that link *into* the Core (like linking to Wikipedia), while nobody in the Core links back to them yet.
- **OUT:** Destination sites (like corporate pages, PDFs, or reference archives) that the Core links *to*, but that don't link back into the Core.
- **Tendrils & Tubes:** Side alleys branching off IN or feeding into OUT, plus rare "Tubes" that connect IN straight to OUT without touching the Core.
- **Disconnected Islands:** Isolated pockets of pages with no links touching the main Bowtie at all—impossible for a crawler to find unless given a seed URL!

**Why does this shape matter for IR?** Because **where** you drop your crawler's seed URLs decides which parts of the web you can even discover, and because **link structure** itself carries huge clues about which pages are trustworthy!

---

## 5. Link Analysis: Listening to What the Web Recommends

In Parts 1–3, a search engine only read the words *inside* a page. On the open web, that's dangerous: anyone can write *"Best Space Pizza on Earth!!"* on a terrible webpage.

The big breakthrough of web search in the late 1990s was realizing that **hyperlinks are human recommendations**. Even if a page brags about itself, what do *other* pages say about it?

### Clue #1: Anchor Text (What Other Pages Call You!)

**Anchor Text** is the clickable blue text inside a hyperlink pointing to a page. For example, if hundreds of space blogs include:
```html
Check out <a href="doc1.html">cute zero-gravity kitties</a>!
```
Notice that Doc 1 (*"Cats love chasing shiny red laser dots in space."*) never uses the words `"cute"`, `"zero-gravity"`, or `"kitties"`. Yet because so many *other* sites describe Doc 1 using that anchor text, the search engine attaches those anchor words to Doc 1's index!

Often, anchor text is **clearer and more honest** than a page's own text (for instance, NASA's homepage might not repeat `"US space agency"`, yet thousands of sites link to `nasa.gov` with the anchor text `"US space agency"`!).

---

### Clue #2: PageRank — The Random Web Surfer

Invented by Larry Page and Sergey Brin (the founders of Google!), **PageRank** measures a page's **importance / authority** purely from the web's link graph—before you even type a query!

Let's build up the idea in 4 gentle steps:

1. **Simple Voting:** Every link pointing to Page X is a "vote" for Page X.
2. **Weighted Voting (Quality Over Quantity!):** Not all votes are equal! A recommendation from NASA should count far more than a vote from a random empty blog. Also, if a page links to **10** different pages, it splits its voting power 10 ways (each gets $\frac{1}{10}$ of its vote). If it links to only **1** page, that single target gets **100%** of its vote!
3. **The Random Surfer Analogy:** Imagine a curious surfer clicking links completely at random forever. On any page, they pick one of its outgoing links at random and click it. After millions of clicks, **PageRank is simply the fraction of time the surfer spends on each page!** Popular pages that important pages point to attract tons of surfer traffic.
4. **Two Bugs & The Teleportation Fix:**
   What could go wrong for our poor Random Surfer?
   - **Dead Ends (Dangling Nodes):** A page with **zero** outgoing links! The surfer arrives and gets trapped with nowhere to click (ranking power leaks out of the system!).
   - **Spider Traps:** A page (or tiny group of pages) that only links to itself (`A -> B -> C -> C`). Once the surfer wanders in, they can *never* leave, so eventually **100%** of all PageRank gets sucked into the trap!

   **The Fix — Teleportation & the Damping Factor ($d = 0.85$):**
   Before every click, our surfer flips a weighted coin:
   - With probability **$d = 0.85$ (85% of the time)**: follow a random outgoing link on the current page.
   - With probability **$1 - d = 0.15$ (15% of the time)**: get bored, type a random address, and **teleport** uniformly to *any* page on the web! (And if stuck on a dead end with 0 outgoing links, teleport with 100% probability.)

   Look how teleportation rescues a simple 3-page Spider Trap (`A -> B`, `B -> C`, `C -> C`):
   - **Without teleportation ($d = 1.00$):** `PR(A) = 0.0000`, `PR(B) = 0.0000`, `PR(C) = 1.0000` (C steals EVERYTHING!).
   - **With teleportation ($d = 0.85$):** `PR(A) = 0.0500`, `PR(B) = 0.0925`, `PR(C) = 0.8575` (C still ranks highest, while A and B stay alive because the surfer teleports back to them!).

#### The PageRank Formula (Plain English First!)

In plain English:
> **Page $i$'s new PageRank** = **(a tiny guaranteed share from random teleportation)** + **85% of (the sum of every incoming neighbor's PageRank divided by how many links that neighbor sends out)**.

Now here it is in math symbols:

$$\text{PR}(i) = \frac{1 - d}{N} + d \sum_{j \to i} \frac{\text{PR}(j)}{\text{Out}(j)}$$

- $N$ = total number of pages in our web ($N = 5$ in our Mini-Web)
- $d$ = damping factor (standard value: $d = 0.85$)
- $\frac{1 - d}{N}$ = the teleportation slice every page receives each round ($\frac{1 - 0.85}{5} = \frac{0.15}{5} = 0.03$)
- $j \to i$ = every page $j$ that has a link pointing to page $i$
- $\text{Out}(j)$ = how many outgoing links page $j$ has

---

### Full Worked Example: PageRank on Our 5-Doc Space Cats Mini-Web!

Suppose our 5 Space Cats documents are real web pages linked like this:

```mermaid
flowchart LR
    D1["Doc 1: Space Cats (out=2)"] --> D3["Doc 3: Cat Care (out=1)"]
    D1 --> D4["Doc 4: Space Mission (out=2)"]
    D2["Doc 2: Pizza Robot (out=1)"] --> D4
    D3 --> D1
    D4 --> D1
    D4 --> D5["Doc 5: Laser Tag (out=2)"]
    D5 --> D4
    D5 --> D2
```

Let's list every link and who votes for whom:

| Page | Outgoing Links | Out-Degree $\text{Out}(j)$ | Incoming Links (Who Votes For It?) |
| :--- | :--- | :---: | :--- |
| **Doc 1 (Space Cats)** | Doc 3, Doc 4 | 2 | Doc 3 (gives $\frac{1}{1}$), Doc 4 (gives $\frac{1}{2}$) |
| **Doc 2 (Pizza Robot)** | Doc 4 | 1 | Doc 5 (gives $\frac{1}{2}$) |
| **Doc 3 (Cat Care)** | Doc 1 | 1 | Doc 1 (gives $\frac{1}{2}$) |
| **Doc 4 (Space Mission)** | Doc 1, Doc 5 | 2 | Doc 1 (gives $\frac{1}{2}$), Doc 2 (gives $\frac{1}{1}$), Doc 5 (gives $\frac{1}{2}$) |
| **Doc 5 (Laser Tag)** | Doc 4, Doc 2 | 2 | Doc 4 (gives $\frac{1}{2}$) |

Notice there are **no dead ends** (every page has at least 1 outgoing link!), $N = 5$, $d = 0.85$, and the teleportation base is always:
$$\frac{1 - 0.85}{5} = 0.03$$

#### Iteration 0 (Starting Point)
We start fair—every page gets an equal slice of the pie:
$$\text{PR}_0(1) = \text{PR}_0(2) = \text{PR}_0(3) = \text{PR}_0(4) = \text{PR}_0(5) = \frac{1}{5} = 0.2000$$

#### Iteration 1 (One Step of Clicking & Teleporting)
Plug Iteration 0's values into the formula for each doc:
- **Doc 1** (from Doc 3 all + Doc 4 half):
  $$0.03 + 0.85 \times \left(\frac{0.20}{1} + \frac{0.20}{2}\right) = 0.03 + 0.85 \times (0.20 + 0.10) = 0.03 + 0.255 = \mathbf{0.2850}$$
- **Doc 2** (from Doc 5 half):
  $$0.03 + 0.85 \times \left(\frac{0.20}{2}\right) = 0.03 + 0.85 \times 0.10 = 0.03 + 0.085 = \mathbf{0.1150}$$
- **Doc 3** (from Doc 1 half):
  $$0.03 + 0.85 \times \left(\frac{0.20}{2}\right) = 0.03 + 0.085 = \mathbf{0.1150}$$
- **Doc 4** (from Doc 1 half + Doc 2 all + Doc 5 half):
  $$0.03 + 0.85 \times \left(\frac{0.20}{2} + \frac{0.20}{1} + \frac{0.20}{2}\right) = 0.03 + 0.85 \times 0.40 = 0.03 + 0.340 = \mathbf{0.3700}$$
- **Doc 5** (from Doc 4 half):
  $$0.03 + 0.85 \times \left(\frac{0.20}{2}\right) = 0.03 + 0.085 = \mathbf{0.1150}$$

*Sanity check:* $0.2850 + 0.1150 + 0.1150 + 0.3700 + 0.1150 = \mathbf{1.0000}$! All probability is conserved!

#### Iteration 2 (Now Important Pages Give Stronger Votes!)
Now plug **Iteration 1's** scores into the exact same formula:
- **Doc 1** (from Doc 3's `0.1150` all + Doc 4's `0.3700` half):
  $$0.03 + 0.85 \times \left(\frac{0.1150}{1} + \frac{0.3700}{2}\right) = 0.03 + 0.85 \times (0.1150 + 0.1850) = 0.03 + 0.85 \times 0.3000 = \mathbf{0.2850}$$
- **Doc 2** (from Doc 5's `0.1150` half):
  $$0.03 + 0.85 \times \left(\frac{0.1150}{2}\right) = 0.03 + 0.85 \times 0.0575 = 0.03 + 0.048875 = \mathbf{0.0789} \text{ (exact: } 0.078875\text{)}$$
- **Doc 3** (from Doc 1's `0.2850` half):
  $$0.03 + 0.85 \times \left(\frac{0.2850}{2}\right) = 0.03 + 0.85 \times 0.1425 = 0.03 + 0.121125 = \mathbf{0.1511} \text{ (exact: } 0.151125\text{)}$$
- **Doc 4** (from Doc 1's `0.2850` half + Doc 2's `0.1150` all + Doc 5's `0.1150` half):
  $$0.03 + 0.85 \times \left(0.1425 + 0.1150 + 0.0575\right) = 0.03 + 0.85 \times 0.3150 = 0.03 + 0.26775 = \mathbf{0.2978} \text{ (exact: } 0.29775\text{)}$$
- **Doc 5** (from Doc 4's `0.3700` half):
  $$0.03 + 0.85 \times \left(\frac{0.3700}{2}\right) = 0.03 + 0.85 \times 0.1850 = 0.03 + 0.15725 = \mathbf{0.1873} \text{ (exact: } 0.18725\text{)}$$

*Sanity check:* $0.285000 + 0.078875 + 0.151125 + 0.297750 + 0.187250 = \mathbf{1.000000}$!

#### Converged PageRank (After ~30+ Iterations — Scores Stop Changing!)

If we keep repeating until the numbers settle down (called **convergence**), here is the complete journey:

| Document | Iter 0 | Iter 1 | Iter 2 | Converged PR | Share of Surfer's Time | Final Rank |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Doc 4 (Space Mission)** | `0.2000` | `0.3700` | `0.2978` | **`0.3029`** (`0.302860`) | **30.3%** | **#1** |
| **Doc 1 (Space Cats)** | `0.2000` | `0.2850` | `0.2850` | **`0.2884`** (`0.288400`) | **28.8%** | **#2** |
| **Doc 5 (Laser Tag)** | `0.2000` | `0.1150` | `0.1873` | **`0.1587`** (`0.158716`) | **15.9%** | **#3** |
| **Doc 3 (Cat Care)** | `0.2000` | `0.1150` | `0.1511` | **`0.1526`** (`0.152570`) | **15.3%** | **#4** |
| **Doc 2 (Pizza Robot)** | `0.2000` | `0.1150` | `0.0789` | **`0.0975`** (`0.097454`) | **9.7%** | **#5** |
| **Total** | `1.0000` | `1.0000` | `1.0000` | **`1.0000`**\* | **100.0%** | — |

*\*Exact 6-decimal values sum to `1.000000` (the 4-decimal rounded column sums to `1.0001` due to rounding).*

**Look at the coolest insight in that table:**
- **Doc 4 (Space Mission)** wins #1 because 3 pages point to it.
- **Doc 1 (Space Cats)** only has 2 incoming links, yet it *almost catches Doc 4* (`0.2884` vs `0.3029`)! Why? Because the #1 superstar (**Doc 4**) sends half its vote to Doc 1, AND **Doc 3** sends 100% of its vote straight to Doc 1!
- Meanwhile, **Doc 5**, **Doc 3**, and **Doc 2** each have exactly **1 incoming link**—yet Doc 5 (`0.1587`) beats Doc 2 (`0.0975`) by more than 60% because Doc 5 gets a vote from #1 superstar **Doc 4**, while Doc 2 only gets a vote from #3 **Doc 5**! **Who links to you matters!**

### Try It Yourself! #2 — Tweaking the Teleportation Coin

Imagine our Random Surfer gets distracted much more easily and teleports **50% of the time** ($d = 0.50$) instead of 15% of the time ($d = 0.85$). Starting from Iteration 0 (`0.2000` for every doc), what is **Doc 4's** PageRank after **Iteration 1**?

*(Hint: Recall Doc 4 receives incoming votes of `0.20/2` from Doc 1, `0.20/1` from Doc 2, and `0.20/2` from Doc 5.)*

<details>
<summary>Check your answer</summary>

1. First compute the new teleportation base with $d = 0.50$ and $N = 5$:
   $$\frac{1 - 0.50}{5} = \frac{0.50}{5} = 0.10$$
2. Sum the incoming votes to Doc 4 from Iteration 0:
   $$\frac{0.20}{2} + \frac{0.20}{1} + \frac{0.20}{2} = 0.10 + 0.20 + 0.10 = 0.40$$
3. Multiply by $d = 0.50$ and add the teleportation base:
   $$\text{PR}_1(4) = 0.10 + 0.50 \times 0.40 = 0.10 + 0.20 = \mathbf{0.3000}$$

Compare that with `0.3700` when $d = 0.85$! Lowering $d$ pulls all pages closer to the uniform average (`0.2000`) because links matter less and random teleportation matters more! (In fact, for all 5 docs at $d = 0.50$, Iteration 1 gives: Doc 1 = `0.2500`, Doc 4 = `0.3000`, and Docs 2, 3, 5 = `0.1500`.)
</details>

---

### Clue #3: The HITS Algorithm — Hubs vs. Authorities

Around the exact same time PageRank was invented, computer scientist Jon Kleinberg created another famous link algorithm called **HITS (Hyperlink-Induced Topic Search)**.

HITS noticed something clever: on the web, there are **two totally different kinds of awesome pages**:
- **Authorities (Primary Sources):** Pages packed with great information that lots of other pages point *to* (like NASA's Mars mission page, or a famous textbook).
- **Hubs (Great Directories / Curators):** Pages that might not have all the original research themselves, yet maintain an awesome curated list of links pointing *to* the best Authorities (like a teacher's *"Best Space Science Links"* resource page!).

HITS uses **Mutual Reinforcement**:
- A page is a great **Authority** if many great **Hubs** point to it:
  $$\text{Auth}(i) = \sum_{j \to i} \text{Hub}(j)$$
- A page is a great **Hub** if it points to many great **Authorities**:
  $$\text{Hub}(i) = \sum_{i \to j} \text{Auth}(j)$$
- After each round, we divide every Authority score by the vector length $\sqrt{\sum \text{Auth}^2}$ (L2 normalization) and do the same for Hub scores, so the numbers stay tidy between `0` and `1` instead of blowing up to infinity!

#### Quick Look at HITS on Our 5-Doc Mini-Web

Start every page with $\text{Hub}_0 = 1.0$ and $\text{Auth}_0 = 1.0$:
- **Iteration 1 (Update Auth from Hubs, then Hub from new Auth):**
  - Raw Authorities = count of incoming links: `Doc 1: 2`, `Doc 2: 1`, `Doc 3: 1`, `Doc 4: 3`, `Doc 5: 1`. Vector length = $\sqrt{2^2 + 1^2 + 1^2 + 3^2 + 1^2} = \sqrt{16} = 4.0000$.
  - Normalized Auth (Iter 1): **Doc 4 = `0.7500`**, Doc 1 = `0.5000`, Docs 2, 3, 5 = `0.2500`.
  - Raw Hubs (sum of target raw Auth scores): Doc 1 links to Docs 3 & 4 (`1 + 3 = 4`), Doc 5 links to Docs 4 & 2 (`3 + 1 = 4`), Doc 2 links to Doc 4 (`3`), Doc 4 links to Docs 1 & 5 (`2 + 1 = 3`), Doc 3 links to Doc 1 (`2`). Vector length = $\sqrt{4^2+3^2+2^2+3^2+4^2} = \sqrt{54} \approx 7.3485$.
  - Normalized Hub (Iter 1): **Doc 1 = `0.5443`**, **Doc 5 = `0.5443`**, Doc 2 = `0.4082`, Doc 4 = `0.4082`, Doc 3 = `0.2722`.

- **Converged HITS Scores (After Many Rounds):**

| Document | Converged Authority | Converged Hub | Role in Our Mini-Web |
| :--- | :---: | :---: | :--- |
| **Doc 4 (Space Mission)** | **`0.8881`** (#1!) | `0.0000` | **Top Authority** (pointed to by our best Hubs!) |
| **Doc 1 (Space Cats)** | `0.0000` | **`0.6280`** (Tied #1!) | **Top Hub** (points directly to Authorities Doc 4 & Doc 3!) |
| **Doc 5 (Laser Tag)** | `0.0000` | **`0.6280`** (Tied #1!) | **Top Hub** (points directly to Authorities Doc 4 & Doc 2!) |
| **Doc 2 (Pizza Robot)** | `0.3251` (Tied #2) | `0.4597` (#3) | Solid Hub (links to Doc 4) & Secondary Authority |
| **Doc 3 (Cat Care)** | `0.3251` (Tied #2) | `0.0000` | Secondary Authority (pointed to by top Hub Doc 1!) |

*Wait—why did Doc 1's Authority drop to `0.0000` when HITS converged, even though PageRank ranked Doc 1 #2?*
Great question! Look closely at the arrows in our tiny 5-doc graph: `{Doc 1, Doc 2, Doc 5}` ONLY link into `{Doc 2, Doc 3, Doc 4}`, while `{Doc 3, Doc 4}` ONLY link into `{Doc 1, Doc 5}`! Because HITS has no teleportation, it locks onto the single strongest Hub-to-Authority team (`Hubs {1, 2, 5} -> Authorities {2, 3, 4}`), crowning **Doc 4** the #1 Authority and **Docs 1 & 5** the #1 Hubs!

**PageRank vs. HITS in One Sentence:** PageRank computes **one global score** offline across the whole web (with teleportation), whereas HITS computes **two roles (Hub + Authority)** usually on a **query-specific subgraph** of relevant pages!

> **Pause & Breathe: Big Idea Recap**
> Links let search engines borrow the wisdom of the crowd! **Anchor text** reveals what other sites call a page. **PageRank** models a Random Surfer who follows links 85% of the time and teleports 15% of the time (`d = 0.85`), turning incoming link quality into one authority score. **HITS** splits pages into **Hubs** (great link lists) and **Authorities** (great primary sources) that mutually boost each other.

---

## 6. Search Spam & Adversarial IR: The Cat-and-Mouse Game

The moment ranking #1 on Google became worth millions of dollars, a dark side appeared: **Web Spam** (also called **Adversarial IR**—meaning *"search when some authors are actively trying to trick you!"*).

Here are the three classic spam tricks and why they broke early search engines:

1. **Keyword Stuffing (Attacking TF-IDF / BM25):**
   - *The trick:* Hide 500 copies of `"free concert tickets cheap tickets best tickets"` in white text on a white background at the bottom of a scam page.
   - *Why naive IR failed:* Classic TF-IDF blindly cheered *"Whoa, high term frequency!"*
   - *Defense:* BM25's term-frequency saturation (Part 3), hidden-text HTML detectors, and spam classifiers.
2. **Link Farms (Attacking PageRank):**
   - *The trick:* Create 10,000 fake robot websites that all link to each other and to one spammy store page to manufacture fake "votes."
   - *Defense:* **TrustRank** (start trust only from human-verified trusted seeds!), unnatural link-burst detectors, and `rel="nofollow"` tags (so comment sections and ads don't pass PageRank votes!).
3. **Cloaking (Two-Faced Websites):**
   - *The trick:* Detect when a visitor is `Googlebot` (the crawler) and show it a squeaky-clean encyclopedia page about space cats—then when a real human clicks the link, serve them pop-up ads and malware!
   - *Defense:* Crawlers occasionally visit disguised as regular human browsers and compare the two pages; sites caught cloaking get banned from the index.

Because spammers constantly invent new tricks, no single formula like BM25 or PageRank can survive alone. Modern search engines combine **hundreds of signals**—and teach a Machine Learning model how to weigh them!

---

## 7. Learning to Rank (LTR): Blending 100+ Clues with Machine Learning

Imagine you are building a real search engine. For any query and document, you now have dozens (or hundreds!) of clues—called **Features**:
- Text relevance: **BM25** on the body, **BM25** on the title, exact phrase match, **anchor text** match.
- Web authority: **PageRank**, **HITS Authority**, site trustworthiness, spam score.
- Context & quality: **Freshness** (how recently updated), page load speed, mobile-friendliness, past user click-through rate (CTR) and dwell time!

**The problem:** Should PageRank be worth `2x` BM25 or `0.3x` BM25? Should Title Match matter more than Freshness? Guessing 200 magic weights by hand is impossible!

**The solution: Learning to Rank (LTR)**—using **Machine Learning** to automatically learn the best ranking function from real training examples!

### How Training Data Looks

You gather thousands of past `(query, document)` pairs, extract their feature numbers, and attach a human relevance grade (just like the `0–3` qrels from Part 4!):

```text
Example Row: (Query = "space cats", Doc 1)
  Features x = [ BM25 = 1.5076,  PageRank = 0.2884,  TitleMatch = 1.0 ]
  Human Label y = 3  (Perfect Match!)
```

### Tiny Worked Example: Combining 3 Clues on `"space cats"`

Suppose a simple linear LTR model learns these weights:
$$\text{LTR Score} = 0.5 \times \text{BM25} + 2.0 \times \text{PageRank} + 1.0 \times \text{TitleMatch}$$

Here are the **real** Part 3 BM25 scores (for `"space cats"`), **real** converged PageRank scores, and Title Match fraction (`1.0` if both `"space"` and `"cat"` appear in the title, `0.5` if one appears, `0.0` if neither):

| Document | Title | BM25 (`"space cats"`) | Converged PageRank | TitleMatch | LTR Score* | BM25 Rank -> LTR Rank |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Doc 1** | Space Cats | `1.5076` | `0.2884` | `1.0` | **`2.3306`** | #1 -> **#1** |
| **Doc 4** | Space Mission | `0.5518` | `0.3029` | `0.5` | **`1.3816`** | #3 -> **#2** (boosted by PageRank!) |
| **Doc 3** | Cat Care | `0.8962` | `0.1526` | `0.5` | **`1.2533`** | #2 -> **#3** |
| **Doc 5** | Laser Tag | `0.4765` | `0.1587` | `0.0` | **`0.5557`** | #4 -> **#4** |
| **Doc 2** | Pizza Robot | `0.0000` | `0.0975` | `0.0` | **`0.1949`** | #5 -> **#5** |

*\*Computed using exact unrounded feature values before rounding to 4 decimal places.*

Notice how real LTR systems usually use **Gradient Boosted Decision Trees (GBDTs)**—thousands of tiny decision trees teaming up—so they can learn smart nonlinear rules like *"PageRank only matters IF the page actually matches the query words!"*

### The Three Families of Learning to Rank

How do we train an ML model to rank well? There are three classic approaches, each smarter about what ranking really means:

| LTR Family | Plain-English Idea | Everyday Analogy | Famous Algorithms | Pros & Watch-outs |
| :--- | :--- | :--- | :--- | :--- |
| **Pointwise** | Look at **one document at a time** and predict its numeric grade (`0` to `3`). Then sort by predicted score. | A teacher grading each essay independently out of 100. | Linear Regression, Logistic Regression, PRank | Simple and fast—but ignores the *relative order* between documents! |
| **Pairwise** | Look at **pairs of documents** `(Doc A, Doc B)` for the same query and ask: *"Should A beat B?"* Penalize swaps where a worse doc ranks above a better one. | A tennis tournament deciding who beats whom head-to-head. | **RankNet**, **RankBoost**, **LambdaRank** | Directly optimizes ordering! Watch-out: treats a mistake at Rank #99 vs #100 as equal to #1 vs #2 unless weighted. |
| **Listwise** | Look at the **entire ranked list at once** and directly push up a whole-list evaluation metric like **NDCG** (from Part 4!). | A coach arranging the entire starting lineup together to maximize team wins. | **ListNet**, **LambdaMART** | Best accuracy—cares most about getting the Top 3 right! Slightly trickier to train. |

*(Cool industry secret: **LambdaMART** sits right at the bridge between Pairwise and Listwise! It compares pairs of documents, then scales every training nudge by **how much swapping that pair would improve NDCG**. For over a decade, LambdaMART has been one of the toughest ranking champions on Earth!)*

### Try It Yourself! #3 — Spot the Spam & Pick the LTR Family

1. A sneaky website writes `"mars rockets mars rockets mars rockets"` 400 times in tiny invisible white text, AND sets up 50 fake empty websites all linking to it. Which **two** spam techniques is it using?
2. You are training a ranking model. During training, you feed it pairs like `(Doc 1 should beat Doc 3)` and `(Doc 3 should beat Doc 2)` and adjust the model whenever it gets a pair backward. Which LTR family is this (**Pointwise**, **Pairwise**, or **Listwise**)?

<details>
<summary>Check your answer</summary>

1. **Keyword Stuffing** (hiding repeated query words to fool text scoring) AND a **Link Farm** (building fake sites to manufacture PageRank votes)!
2. **Pairwise** Learning to Rank! Because the training signal comes from comparing two documents head-to-head (`A > B`) for the same query.
</details>

---

## Pause & Breathe: You Just Mastered Web-Scale Classic Search!

Take a second to appreciate how far you've come:
- You know how **Crawlers** politely explore billions of pages while dodging **crawl traps**.
- You can detect copycat pages with **Shingles**, **Jaccard Similarity**, **MinHash**, and **SimHash**.
- You calculated real **PageRank** and **HITS** scores by hand on a live web graph.
- You know how **Learning to Rank (Pointwise, Pairwise, Listwise)** fuses hundreds of signals together and beats **Web Spam**.

> **Hands-On Lab Time!** Want to *watch* the Random Surfer bounce around our 5-Doc Mini-Web, slide the damping factor `d` up and down, and even test adding a dangling dead-end node live? Open **[`ir-playground.html`](./ir-playground.html)** in your browser and try **Tab 5: PageRank Random Surfer Lab**!

---

## What's Next -> Part 6

Even with Crawlers, PageRank, and Learning to Rank, classical keyword search still has ONE giant blind spot: **it doesn't truly understand meaning!** If you search for `"hungry feline on a spaceship"`, BM25 doesn't know that `"feline"` means `"cats"` or `"spaceship"` means `"space"` and `"rockets"`.

Ready to unlock how modern AI search engines understand *ideas*—and how ChatGPT-style systems use search to stop hallucinating?

**Continue to:** [Part 6: Modern AI Search — Embeddings, Vector Search, Hybrid & RAG](./part-6-modern-neural-ir-and-rag.md)
