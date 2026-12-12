# Chapter 04: Compression — Squeezing Data to Shannon's Limit

> **Big Idea in One Sentence:** By giving shorter bit-codes to frequent symbols and longer codes to rare ones, lossless compression can pack messages down right to their Shannon entropy $H(X)$ — and mathematically NEVER any tighter on average.

> **Reading Time:** ~16 min | **Prerequisites:** Chapter 03 (Shannon Entropy & logarithms) | **Interactive Lab:** Live Huffman Tree Builder

## The Everyday Hook

In 1838, long before computers existed, **Samuel Morse** wanted to send English messages over telegraph wires as fast as humanly possible using short dots (`.`) and long dashes (`-`).

How did he decide which letters got the fastest codes? He walked into a Philadelphia newspaper print shop and counted the stacks of metal letter tiles sitting in the typesetter's drawers!

The tray for the letter **`E`** was overflowing with **12,000 tiles**. The trays for **`Q`** and **`Z`** barely held **200 tiles** each. So Morse made a brilliant deal:
- Super-common **`E`** got the tiniest possible code: a single dot (`.`).
- Common **`T`** got a single dash (`-`).
- Rare **`Q`** (`--.-`) and **`Z`** (`--..`) got clunky four-part patterns.

Without knowing a shred of probability theory, Samuel Morse stumbled onto the **Golden Rule of Data Compression**: *spend your shortest codes on common things, and push rare things onto longer codes!*

In Chapter 03, we learned how to measure a source's average surprise — its Shannon Entropy $H(X)$. Now we discover why $H(X)$ is far more than a classroom number: it is the **exact physical speed limit** for shrinking computer files!

---

## Lossless vs. Lossy: Exact Clones vs. Clever Illusions

Every compression algorithm in the world falls into one of two families:

| Family | What Happens When You Decompress? | Typical Savings | Real-World Formats |
| :--- | :--- | :---: | :--- |
| **Lossless** | Restores EVERY single original bit with 100% perfection | 2x to 5x smaller | `.zip`, `.png`, `.flac`, text, code, bank records |
| **Lossy** | Permanently discards tiny details human eyes/ears barely notice | 10x to 100x smaller | `.jpeg` photos, `.mp3` / `.aac` audio, `.mp4` video |

When should you pick each?
- If you zip up a Python program, a video game save file, or a spreadsheet, even ONE wrong bit could crash the entire program — you MUST use **lossless** compression!
- If you snap a vacation photo or stream a song, human eyes cannot spot a 1% tint shift in a cloudy sky and human ears cannot hear an ultra-quiet violin note buried under a crashing cymbal — **lossy** compression shrinks those files dramatically while still looking and sounding awesome!

Most of this chapter focuses on the mathematical magic of **lossless** compression (called **Source Coding**), before we peek at the clever science behind lossy JPEG and MP3 at the end!

---

## Prefix-Free Codes and the Kraft-McMillan Code-Tree Budget

Suppose we want to compress our 4-day weather report from Chapter 03 (Sunny $\frac{1}{2}$, Cloudy $\frac{1}{4}$, Rainy $\frac{1}{8}$, Snowy $\frac{1}{8}$).

A naive **fixed-length code** spends 2 bits on every day (`00`, `01`, `10`, `11`) -> average **$2.00$ bits/day**.

Can we steal Morse's trick and use a **variable-length code**? Careful! Morse code had a sneaky glitch: `.` is `E` and `..` is `I`. If you stream dots with no pauses between letters, does `..` mean `EE` or `I`?! Computers hate adding extra "pause" symbols to binary streams.

The fix is wonderfully clean: build a **prefix-free code** (also called an **instantaneous code**), obeying ONE iron rule:

> **The Prefix-Free Rule:** No codeword is allowed to be the *beginning (prefix)* of any other codeword!

To guarantee a code is prefix-free, hang your symbols ONLY on the **leaves** (dead-end tips) of a binary tree (`0` = turn left, `1` = turn right) — never on an internal fork!

```text
               (Start)
               /     \
             0/       \1
             /         \
         [Sunny]      (fork)
          ("0")       /    \
                    0/      \1
                    /        \
               [Cloudy]     (fork)
                ("10")      /    \
                          0/      \1
                          /        \
                      [Rainy]    [Snowy]
                      ("110")    ("111")
```

Look how cleanly the decoder reads the compressed bitstream `0101110110` left to right with ZERO pauses and ZERO guessing:

```text
Bitstream:   0  |  10   |  111  |   0   |  110
Decoded:   Sunny  Cloudy  Snowy   Sunny   Rainy
```

The instant your finger hits a leaf, you know the symbol is finished and immediately jump back to `(Start)`!

Now calculate the average bits per weather report:

$$L = \frac{1}{2}(1) + \frac{1}{4}(2) + \frac{1}{8}(3) + \frac{1}{8}(3) = 0.5 + 0.5 + 0.375 + 0.375 = \mathbf{1.75\text{ bits/day}}$$

Wait a minute — remember the Shannon entropy of that exact weather source from Chapter 03? **$H(X) = 1.75$ bits!** Our prefix-free tree hit Shannon's theoretical limit *right on the nose*!

### The Kraft-McMillan Inequality: Your Code-Tree Budget

You might wonder: why not just give *every* symbol a super-short 1-bit code?

Because of the **code-tree budget**! Imagine the entire binary tree starts with a total budget of **$1$ whole pie**:
- Claiming a **length-1** codeword (`0`) cuts off the ENTIRE left half of the tree — no other codeword can ever start with `0`! That costs you **$\frac{1}{2} = 2^{-1}$** of your budget.
- Claiming a **length-2** codeword (`10`) blocks a quarter of the tree — costing **$\frac{1}{4} = 2^{-2}$**.
- In general, claiming a codeword of length $l_i$ spends **$2^{-l_i}$** of your tree!

Because you can NEVER spend more than 100% of the tree, every valid binary prefix-free code with codeword lengths $l_1, l_2, \dots, l_m$ MUST obey the **Kraft-McMillan Inequality**:

$$\sum_{i=1}^{m} 2^{-l_i} \le 1$$

Check our weather code (lengths `1, 2, 3, 3`):

$$2^{-1} + 2^{-2} + 2^{-3} + 2^{-3} = \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \frac{1}{8} = 1.00 \le 1$$

Valid — 100% of the tree budget is used cleanly!

Now test a greedy wish-list of four symbols with lengths `1, 2, 2, 2`:

$$2^{-1} + 2^{-2} + 2^{-2} + 2^{-2} = \frac{1}{2} + \frac{1}{4} + \frac{1}{4} + \frac{1}{4} = 1.25 > 1$$

IMPOSSIBLE! Over budget! No matter how cleverly you shuffle `0`s and `1`s, no binary prefix-free code with lengths `1, 2, 2, 2` can ever exist.

<details><summary>Go Deeper: The Real Math Behind It</summary>

Two mathematicians proved a remarkable double victory here:
1. **Kraft's Theorem (1949):** A binary *prefix-free* code with codeword lengths $l_1, \dots, l_m$ exists **if and only if** $\sum_{i=1}^{m} 2^{-l_i} \le 1$.
2. **McMillan's Theorem (1956):** Even if you allow tricky *non-prefix-free* codes (where the decoder has to peek ahead to figure out boundaries), as long as the code is **uniquely decodable**, its lengths STILL must satisfy $\sum_{i=1}^{m} 2^{-l_i} \le 1$!

That means you **never** lose a single fraction of a bit of compression power by restricting yourself to clean, instant prefix-free trees!

Even better, Kraft's inequality directly proves why no lossless code can beat Shannon entropy $H(X)$! Define a fake probability distribution $q_i = \frac{2^{-l_i}}{Z}$ where $Z = \sum 2^{-l_j} \le 1$. Then the average length $L = \sum p_i l_i$ satisfies:

$$L - H(X) = \sum_{i} p_i \log_2 \frac{p_i}{2^{-l_i}} = D_{KL}(P || Q) + \log_2 \frac{1}{Z} \ge 0$$

Because both $D_{KL}(P || Q) \ge 0$ and $\log_2(\frac{1}{Z}) \ge 0$ (since $Z \le 1$), we immediately get **$L \ge H(X)$**!

</details>

---

## Shannon's Source Coding Theorem & The "Typical Set" Club

Now meet the crown jewel of data compression — **Shannon's First Theorem (The Source Coding Theorem, 1948)**:

1. **The Unbreakable Floor:** No lossless compression algorithm can compress a random source $X$ to an average of strictly fewer than **$H(X)$ bits per symbol**.
2. **The Achievable Ceiling:** By compressing long blocks of $n$ symbols together, you can get as close to **$H(X)$ bits per symbol** as you desire!

Wait — *why* does grouping lots of symbols together magically approach $H(X)$?

### The Secret Behind It: The "Typical Set" VIP Club!

Suppose you flip a biased coin (**75% Heads, 25% Tails**) **$1,000$ times in a row**. Its entropy is $H_b(0.75) \approx 0.811$ bits per flip.

How many total 1,000-flip outcomes exist? **$2^{1000}$** — a number with over 300 digits (trillions of trillions of times larger than the number of atoms in the observable universe!).

Yet pause and think realistically: if you actually flip that 75%-Heads coin 1,000 times, will you *ever* see 1,000 Tails in a row? No! Will you ever see 500 Heads and 500 Tails? Virtually never!

By the Law of Large Numbers, you will **almost certainly** land right around **750 Heads and 250 Tails** (give or take a few dozen). Those realistic sequences form an exclusive VIP club called the **Typical Set**:

```text
All 2^1000 possible 1000-flip sequences (Vast empty desert)
+-------------------------------------------------------------------+
|  (Almost 0% probability out here: 1000 Tails, 50/50 splits, etc.) |
|                                                                   |
|          +---------------------------------------+                |
|          |   THE TYPICAL SET (VIP CLUB!)         |                |
|          |   ~750 Heads, ~250 Tails              |                |
|          |   Size: ONLY ~2^811 sequences!        |                |
|          |   Holds ~99.9999% of ALL probability! |                |
|          +---------------------------------------+                |
+-------------------------------------------------------------------+
```

Here is the jaw-dropper:
- The VIP club contains only about **$2^{n H(X)} \approx 2^{811}$** sequences — a tiny $2^{-189}$ speck of the $2^{1000}$ desert!
- Yet **nearly 100% of the time**, your coin flips land *inside* that VIP club!
- So how do you compress 1,000 flips? Give every member of the VIP club a unique short binary membership badge using just **$\log_2(2^{811}) = 811$ bits** (plus 1 flag bit saying "VIP member" vs. "rare freak outlier sent raw")!
- Divide $812$ bits by $1,000$ flips -> **$0.812$ bits per flip**, practically touching Shannon's $0.811$ limit!

<details><summary>Go Deeper: The Real Math Behind It</summary>

This VIP-club miracle is formally called the **Asymptotic Equipartition Property (AEP)** — information theory's version of the Law of Large Numbers!

For $n$ independent, identically distributed (i.i.d.) draws $X_1, X_2, \dots, X_n$ from source $X$:

$$-\frac{1}{n} \log_2 p(X_1, X_2, \dots, X_n) \to H(X) \text{ in probability as } n \to \infty$$

Translate that into plain English: for large $n$, almost every sequence that actually occurs has roughly the **exact same probability**, around $p(x_1, \dots, x_n) \approx 2^{-n H(X)}$ ("equipartition" = equal slices!).

Because probabilities must sum to at most $1$, the number of sequences inside the typical set $A_\varepsilon^{(n)}$ is sandwiched tightly around:

$$|A_\varepsilon^{(n)}| \approx 2^{n H(X)}$$

And for single-symbol prefix-free coding (coding one letter at a time without blocking), choosing codeword length $l_i = \lceil -\log_2 p_i \rceil$ (a **Shannon code**) always satisfies Kraft's inequality and yields average length:

$$H(X) \le L < H(X) + 1$$

Because rounding up to a whole integer wastes at most $1$ bit per block, grouping $n$ symbols cuts the per-symbol rounding waste to less than $\frac{1}{n}$ bit — shrinking right down to $0$ as $n$ grows!

</details>

---

## Real Compression Algorithms in Action!

Knowing the theoretical limit $H(X)$ is awesome — now let's build the actual algorithms sitting inside your computer right now!

### 1. Huffman Coding (1952): Build the Tree Bottom-Up!

Great true story: in 1951, MIT professor Robert Fano gave his graduate students a choice — take a brutal final exam, OR write a term paper finding the mathematically *most efficient* binary prefix code. Student **David Huffman** chose the paper, spent weeks stuck, and was literally about to toss his notes in the trash and study for the exam when a lightning bolt hit him!

Everyone before him tried splitting symbols **top-down** (from the root). Huffman flipped the problem upside down and built the tree **bottom-up**:

> **Huffman's Recipe:**
> 1. List every symbol with its count (frequency).
> 2. Pick the **two lowest-count** nodes and merge them into a parent node whose count is their sum.
> 3. Repeat Step 2 until only ONE root node remains!
> 4. Label every left branch `0` and every right branch `1`. Read each symbol's code from root to leaf!

Let's compress the 11-letter word **`MISSISSIPPI`** step by step!

**Counts:** `M`: 1, `P`: 2, `I`: 4, `S`: 4. (Total = 11 characters)

- **Step 1:** Smallest two are `M`(1) and `P`(2). Merge them into node `MP`(3).
  Remaining pool: `MP`(3), `I`(4), `S`(4).
- **Step 2:** Smallest two are `MP`(3) and `I`(4). Merge them into node `MPI`(7).
  Remaining pool: `S`(4), `MPI`(7).
- **Step 3:** Merge the final two, `S`(4) and `MPI`(7), into `Root`(11)!

Draw the finished Huffman tree (`0` left, `1` right):

```text
                  [Root: 11]
                  /        \
                0/          \1
                /            \
            [S: 4]        [MPI: 7]
            ("0")         /      \
                        0/        \1
                        /          \
                    [I: 4]       [MP: 3]
                    ("10")       /     \
                               0/       \1
                               /         \
                           [P: 2]       [M: 1]
                           ("110")      ("111")
```

Check our brand-new prefix-free codebook:

| Letter | Count | Huffman Code | Code Length | Total Bits Used |
| :---: | :---: | :---: | :---: | :---: |
| `S` | 4 | `0` | 1 bit | $4 \times 1 = 4$ |
| `I` | 4 | `10` | 2 bits | $4 \times 2 = 8$ |
| `P` | 2 | `110` | 3 bits | $2 \times 3 = 6$ |
| `M` | 1 | `111` | 3 bits | $1 \times 3 = 3$ |

Encode **`MISSISSIPPI`**: `111` `10` `0` `0` `10` `0` `0` `10` `110` `110` `10` = **`111100010001011011010`**!

Now check the scoreboard:
- **8-bit ASCII:** $11 \times 8 = 88$ bits
- **Fixed 2-bit code (4 unique letters):** $11 \times 2 = 22$ bits
- **Huffman Coding:** **$21$ bits** ($1.909$ bits/letter)
- **Shannon Entropy lower bound:** $11 \times 1.823 = \mathbf{20.05\text{ bits}}$!

Huffman got within **less than 1 single bit** of the mathematical speed limit of the universe — and David Huffman never had to take that final exam! (On even more skewed strings like `"AAAAABBC"`, Huffman drops from 16 fixed bits down to just 11 bits — try it in the lab below!)

### 2. Arithmetic Coding: Shattering the Whole-Bit Barrier!

Huffman coding is provably optimal when you must assign a *whole number of bits* to each individual symbol. Yet what about a 90/10 biased coin ($H = 0.469$ bits/flip)? Individual Huffman has to give Heads `0` (1 bit) and Tails `1` (1 bit) — stuck at $1.0$ bit per flip!

**Arithmetic Coding** pulls off a wild trick: instead of assigning separate bitstrings to separate letters, it maps an **entire message** into one tiny zoom-in interval inside the number line $[0, 1)$!

Suppose `A` has probability $0.8$ (bottom 80% of the bar) and `B` has probability $0.2$ (top 20% of the bar). Watch how we encode **`AAA`**:

```text
Start:     [0.000 ------------------------------------------------- 1.000)
1st 'A':   [0.000 --------------------------------------- 0.800)
2nd 'A':   [0.000 ------------------------------- 0.640)
3rd 'A':   [0.000 ------------------------- 0.512)
```

Notice that the entire binary interval $[0, 0.5)$ — represented by the **single binary bit `0`** (meaning any binary fraction `0.xxxx...`) — fits completely *inside* $[0, 0.512)$! Sending just **1 bit** encoded **three letters** (`AAA`)! That is $0.33$ bits per letter — fractional bits achieved cleanly without huge block lookup tables!

### 3. Run-Length Encoding (RLE): Shrinking Streaks

Suppose you scan a black-and-white pixel-art cloud row: `WWWWWWWWWWBBBWWWW`. Instead of writing 17 individual letters, just count each consecutive run: **`10W 3B 4W`**! **Run-Length Encoding** is blazingly fast for simple cartoons, icons, and fax sheets — though terrible for noisy photos where colors change every pixel!

### 4. Dictionary Coding (LZ77 & LZW): How `.zip` and `.png` Really Work!

Real English text and computer code have patterns far bigger than single-letter frequencies — whole *words* and *phrases* repeat!

In 1977, **Abraham Lempel and Jacob Ziv** invented **LZ77**, which slides a memory window across your file. Whenever it spots a chunk that already appeared earlier, it replaces the repeat with a tiny backward pointer `(distance back, length)`:

```text
Original:   t o _ b e _ o r _ n o t _ t o _ b e
Index:      0 1 2 3 4 5 6 7 8 9 ...  13 14 15 16 17

LZ77 out:   to be or not (back 13, len 5)
```

A cousin called **LZW** (Lempel-Ziv-Welch) builds a numbered dictionary of repeated phrases on the fly (famous in `.gif` images). And here is a secret you use every week: the **DEFLATE** algorithm powering **`.zip` archives and `.png` images** is literally **LZ77 + Huffman Coding** teamed up together — LZ77 shrinks repeated phrases, and Huffman shrinks the remaining symbols!

---

## Lossy Compression & Rate-Distortion Theory (JPEG & MP3)

What if we break the lossless rule and allow *tiny, controlled imperfections*?

Claude Shannon ALSO invented **Rate-Distortion Theory** to map the exact trade-off between:
- **Rate $R$:** how many bits per symbol you spend, and
- **Distortion $D$:** how much average error you tolerate between the original and the compressed copy.

```text
Bits Needed (Rate R)
  H(X) |*
       | \        <-- Lossless lives right here (D = 0, R = H(X))
       |  \
       |   '.
       |     '-.       <-- Allow tiny invisible distortion D > 0,
       |        '---._     and bit rate R drops dramatically!
     0 +--------------*----------> Allowed Distortion (D)
```

Real-world engineers exploit human biology to sneak far down that curve:
- **JPEG photos** cut an image into $8 \times 8$ pixel squares, split each square into smooth waves vs. fine jittery waves (using a math tool called the **Discrete Cosine Transform**), and gently round away the super-high-frequency jitters your eyes barely detect.
- **MP3 and AAC music** use **psychoacoustics**: when a loud bass drum hits, your inner ear temporarily ignores faint quiet tones right beside it (*auditory masking*). Why spend precious bits storing sounds your brain literally cannot hear?

---

## Common Traps (Myth Busters)

> **Myth 1: "A genius programmer could invent a lossless compressor that shrinks EVERY file smaller!"**
> **Busted — and mathematically IMPOSSIBLE!** Prove it in two sentences with the **Pigeonhole Principle**: there are $2^{1000}$ distinct 1,000-bit files, yet strictly *fewer* than $2^{1000}$ shorter bitstrings of length $0$ through $999$ (specifically $2^{1000} - 1$ total shorter strings!). You cannot squeeze $2^{1000}$ pigeons into $2^{1000} - 1$ pigeonholes without two different files colliding into the exact same compressed output — making lossless decompression impossible! Therefore, **every** lossless compressor that shrinks structured files (text, code, drawings) MUST leave truly random files the same size or *slightly bigger*! (That is why zipping an already-zipped file often makes it grow by a few bytes!)

> **Myth 2: "Huffman coding always compresses every message right down to exact Shannon entropy $H(X)$."**
> **Busted!** Huffman is provably the best *single-symbol* prefix-free code, yet because each letter must receive a *whole integer* number of bits, it can lag behind $H(X)$ by up to nearly 1 bit per symbol whenever probabilities aren't neat powers of $\frac{1}{2}$ (like $\frac{1}{2}, \frac{1}{4}, \frac{1}{8}$). Grouping symbols into blocks or switching to Arithmetic Coding closes that rounding gap!

---

Time to build real Huffman trees live! Open the **Huffman Tree Builder** below, try presets like `"BANANA BANDANA"`, `"AAAAABBC"`, and `"HELLO RYAN"` — or type `"MISSISSIPPI"` to verify our hand-built tree! Watch the live SVG tree grow and compare Fixed-Length bits vs. Huffman bits vs. Shannon's Entropy floor!

<!-- LAB:huffman-coder -->

---

## Check Yourself

<!-- QUIZ_START -->
### Q1: Why must a binary prefix-free code NEVER make one codeword the beginning (prefix) of another codeword?
- [ ] So every codeword has the exact same length
- [x] So the decoder can recognize each symbol instantly left-to-right without needing special pause markers
- [ ] Because computers cannot store codewords longer than 3 bits
- [ ] Because prefix-free codes are required for lossy JPEG compression
> **Hint:** Think about why Morse code needs pauses between letters when `.` is `E` and `..` is `I`.
> **Explanation:** When no codeword starts with another codeword, every symbol sits on a leaf of the binary tree. The moment the decoder reaches a leaf, there is zero ambiguity — it outputs the symbol immediately and starts the next one!

### Q2: According to the Kraft-McMillan Inequality ($\sum 2^{-l_i} \le 1$), can you build a binary prefix-free code for 4 symbols using codeword lengths `1, 2, 2, 2`?
- [ ] Yes, because the sum of lengths is $1 + 2 + 2 + 2 = 7$
- [ ] Yes, because $2^{-1} + 2^{-2} + 2^{-2} + 2^{-2} = 1.00$
- [x] No, because $2^{-1} + 2^{-2} + 2^{-2} + 2^{-2} = 1.25$, which exceeds the tree budget of $1$
- [ ] Only if the symbols are equally likely
> **Hint:** Compute each symbol's tree-budget cost: length 1 costs $\frac{1}{2}$, and each length 2 costs $\frac{1}{4}$. Add all four fractions!
> **Explanation:** $\frac{1}{2} + \frac{1}{4} + \frac{1}{4} + \frac{1}{4} = \frac{5}{4} = 1.25 > 1$. That overspends the binary tree budget, so no prefix-free (or even uniquely decodable) binary code with those lengths can exist!

### Q3: Why is it mathematically impossible to build a lossless compressor that shrinks EVERY possible file by at least 1 bit?
- [ ] Modern CPUs are not fast enough to inspect every bit
- [x] By the Pigeonhole Principle, there are strictly fewer shorter bitstrings than longer bitstrings, so two different files would collide into the same compressed output
- [ ] Because Shannon entropy is always greater than 8 bits per byte
- [ ] Because all computer files already have Huffman coding built into hardware
> **Hint:** Count how many possible 1,000-bit files exist ($2^{1000}$) versus how many total bitstrings exist of length 999 or less!
> **Explanation:** There are $2^n$ strings of length $n$, yet only $2^n - 1$ strings shorter than $n$. A one-to-one lossless mapping cannot cram $2^n$ files into $2^n - 1$ smaller slots!
<!-- QUIZ_END -->

---

## Chapter Recap & What's Next

- **Lossless vs. Lossy:** Lossless compression restores every bit perfectly (`.zip`, `.png`); lossy compression trades tiny, barely noticeable errors for huge size reductions (`.jpeg`, `.mp3`).
- **Prefix-free trees & Kraft-McMillan:** Putting codewords only on tree leaves allows instant decoding, governed by the tree-budget rule $\sum 2^{-l_i} \le 1$.
- **Shannon's Source Coding Theorem:** Because long messages almost always land inside a surprisingly small **Typical Set** of size $\approx 2^{n H(X)}$, Shannon entropy $H(X)$ is the exact lossless compression limit!
- **Real algorithms:** Huffman builds optimal single-symbol trees bottom-up; Arithmetic Coding achieves fractional bits via number-line zooming; LZ77/LZW compress repeated phrases (teaming up with Huffman inside `.zip` and `.png`!).

**What's Next:** In this chapter, we squeezed out every drop of wasted redundancy to make files ultra-compact. Wait a second — what happens when you send an ultra-compressed message through Wi-Fi static, a scratched QR code, or 15 billion miles of outer space, and ONE tiny cosmic ray flips a single bit? Total chaos! In **Chapter 05: Error Correction — Defeating Noise at the Speed of Light**, we learn how to add *smart* redundancy back in so messages magically heal themselves!
