# Chapter 05: Error Correction — Defeating Noise at the Speed of Light

> **Big Idea in One Sentence:** By adding cleverly structured redundancy — like overlapping parity checks — we can detect and auto-repair corrupted bits, and Shannon proved we can transmit with near-zero errors at any speed below a channel's exact capacity $C$.

> **Reading Time:** ~16 min | **Prerequisites:** Chapters 02 (XOR) & 03 (Mutual Information) | **Interactive Lab:** Hamming (7,4) & Channel Capacity

## The Everyday Hook

Right now, more than **15 billion miles** from Earth — far past Pluto, drifting through interstellar space — NASA's **Voyager 1** spacecraft is still whispering home to us.

Its radio transmitter runs on roughly **23 watts** of power — dimmer than the bulb inside your refrigerator! By the time those radio waves travel for over 22 hours across empty space and hit NASA's giant dish antennas on Earth, the signal is billions of times weaker than the battery inside a digital wristwatch, completely buried under hiss and cosmic static.

Yet NASA still receives crisp, clean scientific measurements from Voyager! And closer to home, your smartphone still loads a webpage through two thick concrete walls, and a coffee-stained, torn **QR code** still scans instantly on your screen.

How can a computer rebuild crystal-clear bits out of static, scratches, and cosmic rays? The secret is **Error-Correcting Codes** — the second half of Claude Shannon's 1948 revolution!

---

## Noisy Channels: Bit Flips (BSC) and Missing Pieces (BEC)

In Chapter 04, we stripped away *all* redundancy to shrink files to the bare minimum. That is awesome for storage — yet dangerous for noisy transmission! If every single bit carries pure, packed information, flipping just **one** bit turns your compressed message into gibberish.

Every real path a bit travels — Wi-Fi airwaves, deep-space radio, scratched Blu-ray discs, even cells copying DNA — is a **noisy channel**. Information theorists model noise with two classic, crystal-clear channels:

### 1. The Binary Symmetric Channel (BSC) — Silent Bit Flips!
Each bit you send has probability $1 - p$ of arriving intact, and probability $p$ of **silently flipping** (`0 -> 1` or `1 -> 0`). The scary part: the receiver does *not* know which bits got flipped!

### 2. The Binary Erasure Channel (BEC) — Smudged Blanks!
Each bit arrives intact with probability $1 - \varepsilon$, OR gets smudged into an unmistakable **`?` (erasure)** with probability $\varepsilon$ — like a torn corner on a sticky note! Notice erasures are *much easier* to deal with than flips because you know **exactly where** the missing bit used to be!

```text
  BINARY SYMMETRIC CHANNEL (BSC)         BINARY ERASURE CHANNEL (BEC)
   Input             Output                Input             Output
           1 - p                                  1 - eps
    0 ---------------> 0                    0 ---------------> 0
      \             /                         \
       \  p     p  /                           \  eps
        \    X    /                             +----------->  ? (erased)
         \  / \  /                             /  eps
          \/   \/                             /
    1 ---------------> 1                    1 ---------------> 1
           1 - p                                  1 - eps
```

<details><summary>Go Deeper: The Real Math Behind It</summary>

Using Mutual Information $I(X; Y)$ from Chapter 03, we can calculate the exact maximum usable information per channel use — called the **Channel Capacity $C$** — for both models:

- **Binary Erasure Channel (BEC)** with erasure probability $\varepsilon$:
  $$C_{\text{BEC}} = 1 - \varepsilon \text{ bits per channel use}$$
  Look how astonishingly clean that is: if 30% of bits turn into `?`, you can still recover **100% of the remaining 70%** ($0.70$ bits per transmission) reliably!

- **Binary Symmetric Channel (BSC)** with flip probability $p$:
  $$C_{\text{BSC}} = 1 - H_b(p) = 1 + p \log_2 p + (1 - p) \log_2(1 - p)$$
  Check a BSC that silently flips $p = 10\%$ of bits: from Chapter 03, $H_b(0.1) \approx 0.469$ bits, so $C_{\text{BSC}} \approx 1 - 0.469 = \mathbf{0.531\text{ bits}}$! Notice that $10\%$ *secret flips* hurt you WAY more than $10\%$ *known erasures* ($0.531$ vs. $0.900$) because you have to spend extra information just hunting down *where* the flips hid!

</details>

---

## Parity, Repetition, and the Geometry of Hamming Distance

How do you fight back against silent bit flips? Add **smart redundancy**!

### Attempt 1: Single Parity Bit (Detects Errors — Cannot Fix Them!)
Take a 4-bit message like `1011` (three `1`s — odd). Tack on **one extra parity bit** so the total count of `1`s is always **EVEN**: `1011` becomes `10111` (four `1`s — even!).

If a single cosmic ray flips ANY bit, the count of `1`s becomes ODD, and an alarm bell rings immediately!
- **Win:** Super cheap (only 1 extra bit) and catches ANY single bit flip!
- **Catch:** You know *something* broke, yet you have no idea **which** of the 5 bits flipped — so you cannot repair it without asking for a resend!

### Attempt 2: 3x Repetition Code (Fixes Errors — Wastes Tons of Speed!)
Send every `0` three times (`000`) and every `1` three times (`111`). If noise flips one bit — turning `111` into `101` — the receiver takes a **majority vote** (two `1`s beat one `0`) and heals it back to `1`!
- **Win:** Auto-repairs any single flip in a 3-bit block!
- **Catch:** Painfully wasteful! Its **code rate** $R = \frac{\text{data bits}}{\text{total bits}} = \frac{1}{3} \approx 33\%$. Two-thirds of your Wi-Fi speed just evaporated!

### The Big Secret Behind Both: Hamming Distance!

In 1950, Bell Labs mathematician **Richard Hamming** turned error correction into **geometry** by defining the **Hamming Distance** $d(u, v)$ between two equal-length bit strings: simply count **how many positions disagree!**

```text
String u:   1  0  1  1  0  1
String v:   1  1  1  0  0  0
               ^     ^     ^   <-- 3 positions differ!
Hamming Distance d(u, v) = 3
```

Picture every valid codeword as an **island** sitting in a giant ocean of all possible bit strings. Each single bit flip pushes your message **1 step** off its island into the water.

Suppose the **minimum Hamming distance** between any two valid islands is $d_{\min}$:
- **Error Detection:** To stop one island from mutating all the way into *another* valid island, you can detect up to **$d_{\min} - 1$** bit flips!
- **Error Correction:** To guarantee every drifted message is still closer to its *home* island than any rival island, surround each island with a non-overlapping safety bubble of radius $t$. That works whenever $2t + 1 \le d_{\min}$, so you can **auto-correct** up to:

$$t = \lfloor \frac{d_{\min} - 1}{2} \rfloor \text{ errors}$$

(Here $\lfloor \cdot \rfloor$ means "round down to a whole number.")

Check our two attempts instantly:
- **Single parity bit:** Every pair of even-parity strings differs in at least $2$ spots ($d_{\min} = 2$) -> detects $2 - 1 = 1$ error, corrects $\lfloor 1/2 \rfloor = 0$ errors!
- **3x Repetition (`000` and `111`):** $d_{\min} = 3$ -> detects $2$ errors, corrects $\lfloor 2/2 \rfloor = 1$ error!

Can we keep $d_{\min} = 3$ (auto-repairing 1 error!) *without* wasting two-thirds of our bandwidth? **YES — meet Richard Hamming's masterpiece!**

---

## Hamming (7,4) Code: Three Overlapping Circles That Auto-Repair Bits!

Richard Hamming worked on early weekend relay computers that would automatically halt the moment a parity check spotted a glitch. Frustrated after coming in Monday morning to find his calculations aborted yet again, he asked a legendary question:

> *"If the machine can tell there IS an error, why can't it figure out WHERE the error is and fix it itself?!"*

His answer — the **Hamming (7,4) Code** — packs **4 data bits** ($d_1, d_2, d_3, d_4$) plus just **3 clever parity bits** ($p_1, p_2, p_3$) into a **7-bit codeword**! That jumps the code rate from $33\%$ all the way up to **$\frac{4}{7} \approx 57\%$**, while STILL repairing ANY single bit flip automatically!

### The Magic 3-Overlapping-Circles Venn Diagram

Forget complicated matrices for a moment — draw **three overlapping circles**: **Circle A**, **Circle B**, and **Circle C**!

Place the 4 data bits in the 4 overlapping interior spaces, and put each parity bit in its own private outer crescent:

```text
                        Circle A (pos 1, 3, 5, 7)
                           . - - - - - - - - .
                        .'          p1         '.
                       /          (pos 1)        \
                      |                           |
            . - - - - | - - - .           . - - - | - - - - .
          .'          |        '.       .'        |          '.
         /            |    d1    \     /    d2    |            \
        |     p2      |  (pos 3)  \   /  (pos 5)  |     p3      |
        |   (pos 2)   |            \ /            |   (pos 4)   |
        |             |            / \            |             |
        |              \          | d4|          /              |
        |               '.       (pos 7)       .'               |
         \                ' - - - - - - - - - '                /
          '.                  |    d3     |                  .'
            '.                 \ (pos 6) /                 .'
              ' - - - - - - - . '.     .' . - - - - - - - '
                               ' - - - '
          Circle B                                     Circle C
       (pos 2, 3, 6, 7)                             (pos 4, 5, 6, 7)
```

Wait — look carefully at which bits sit inside each circle (remember our lab uses the exact standard 1-indexed positions `[p1, p2, d1, p3, d2, d3, d4]`!):

| Circle | Parity Rule (Must Have EVEN Total of `1`s!) | Positions Checked | Formula (using XOR $\oplus$) |
| :--- | :--- | :---: | :--- |
| **Circle A** | `p1`, `d1`, `d2`, `d4` | `1, 3, 5, 7` | $p_1 = d_1 \oplus d_2 \oplus d_4$ |
| **Circle B** | `p2`, `d1`, `d3`, `d4` | `2, 3, 6, 7` | $p_2 = d_1 \oplus d_3 \oplus d_4$ |
| **Circle C** | `p3`, `d2`, `d3`, `d4` | `4, 5, 6, 7` | $p_3 = d_2 \oplus d_3 \oplus d_4$ |

Notice the genius geometry: **every single one of the 7 bits belongs to a UNIQUE combination of circles!**
- `p1` (pos 1) is ONLY in Circle A.
- `p2` (pos 2) is ONLY in Circle B.
- `d1` (pos 3) is in Circles A & B.
- `p3` (pos 4) is ONLY in Circle C.
- `d2` (pos 5) is in Circles A & C.
- `d3` (pos 6) is in Circles B & C.
- `d4` (pos 7) sits dead-center in ALL THREE Circles (A, B, and C)!

### Full Step-by-Step Worked Example (Including a Cosmic-Ray Attack!)

**Step 1 — Encode the 4-bit message `1011`** ($d_1 = 1, d_2 = 0, d_3 = 1, d_4 = 1$):
- **Circle A** (`d1, d2, d4` = `1, 0, 1` -> two `1`s, already even) -> set **$p_1 = 0$**.
- **Circle B** (`d1, d3, d4` = `1, 1, 1` -> three `1`s, odd!) -> set **$p_2 = 1$** to make it four `1`s (even!).
- **Circle C** (`d2, d3, d4` = `0, 1, 1` -> two `1`s, already even) -> set **$p_3 = 0$**.

Line up all 7 bits in position order `(pos 1..7) = (p1, p2, d1, p3, d2, d3, d4)`:

```text
Position:    1   2   3   4   5   6   7
Bit role:   p1  p2  d1  p3  d2  d3  d4
Sent:        0   1   1   0   0   1   1
```

**Step 2 — OH NO! A cosmic ray flips Position 6 (`d3`) from `1` to `0`!**
The receiver gets **`0 1 1 0 0 0 1`**.

**Step 3 — Syndrome Decoding (Check Each Circle!):**
The receiver computes three parity checks (called the **syndrome** bits $s_1, s_2, s_3$ — `0` means EVEN/OK, `1` means ODD/ALARM!):
- **Circle A** (pos `1, 3, 5, 7` -> `0, 1, 0, 1`): sum $= 2$ (even!) -> **$s_1 = 0$ (OK!)**
- **Circle B** (pos `2, 3, 6, 7` -> `1, 1, 0, 1`): sum $= 3$ (odd!) -> **$s_2 = 1$ (ALARM!)**
- **Circle C** (pos `4, 5, 6, 7` -> `0, 0, 0, 1`): sum $= 1$ (odd!) -> **$s_3 = 1$ (ALARM!)**

Now look at BOTH ways to spot the culprit instantly:
1. **By the Venn Diagram:** Which ONE bit sits inside Circles B and C, yet *outside* Circle A? **`d3` (Position 6)!**
2. **By Binary Magic:** Put the syndrome bits together as a 3-bit binary number **$s_3 s_2 s_1$**:
   $$s_3 s_2 s_1 = \texttt{110}_2 = 4 + 2 + 0 = \mathbf{6}$$
   THE SYNDROME LITERALLY SPELLS OUT THE CORRUPTED BIT POSITION IN BINARY!!

**Step 4 — Auto-Repair!**
Flip Position 6 back from `0` to `1` -> **`0 1 1 0 0 1 1`**, extract data bits `(d1, d2, d3, d4)` = **`1011`** — 100% healed with zero resends! (And if a *parity* bit itself gets flipped — say Position 4 — only Circle C alarms, syndrome = `100` = 4, and it fixes the parity bit cleanly!)

**What if TWO bits flip at once?** Because $d_{\min} = 3$, Hamming (7,4) can only correct 1 flip. If 2 bits flip, the syndrome points to a *third* innocent bit and flips it by mistake! That is why real server RAM uses **Extended Hamming (8,4)** — adding one overall parity bit raises $d_{\min}$ to $4$, letting it **correct 1 error AND detect 2 errors** (called **SECDED**)!

<details><summary>Go Deeper: The Real Math Behind It</summary>

Hamming (7,4) is a **linear block code** over the binary field $\mathbb{F}_2$ (where addition is XOR $\oplus$). Its **Parity-Check Matrix** $H$ is simply the numbers $1$ through $7$ written vertically in binary as its 7 columns:

```text
        pos:  1  2  3  4  5  6  7
Row s1 (1s): [1  0  1  0  1  0  1]   <-- Circle A
Row s2 (2s): [0  1  1  0  0  1  1]   <-- Circle B
Row s3 (4s): [0  0  0  1  1  1  1]   <-- Circle C
```

For any valid 7-bit codeword $c$, multiplying $H c^T = (0, 0, 0)^T$ (mod 2). If noise adds a single-bit error vector $e$ (a single `1` at position $k$), the received vector is $r = c \oplus e$, so its syndrome is:

$$s = H r^T = H (c \oplus e)^T = H c^T \oplus H e^T = 0 \oplus H e^T = \text{column } k \text{ of } H$$

Because column $k$ of $H$ IS the binary representation of $k$, the syndrome literally prints $k$!

Even cooler, check the **Hamming Sphere-Packing Bound**: each of the $2^4 = 16$ valid codewords sits at the center of a radius-1 bubble containing $1$ center $+ 7$ single-flip neighbors $= 8$ strings. Multiply: $16 \times 8 = 128 = 2^7$! Every single 7-bit string in existence belongs to **exactly one** bubble with ZERO gaps and ZERO overlaps — making Hamming (7,4) a mathematically **Perfect Code**!

</details>

---

## Shannon's Noisy-Channel Coding Theorem: The Miracle of Capacity

Before 1948, every radio engineer assumed a gloomy rule of thumb: *"To make communication errors approach zero, you have to repeat yourself more and more — driving your effective data speed down toward ZERO!"*

Then Claude Shannon dropped **Theorem 2 (The Noisy-Channel Coding Theorem)** — one of the biggest plot twists in engineering history!

Every noisy channel has an exact speed limit called its **Channel Capacity $C$**, defined using Mutual Information from Chapter 03 as the maximum possible overlap between what you send ($X$) and what arrives ($Y$):

$$C = \max_{p(x)} I(X; Y)$$

Translate that formula: *"Tune how often you send each input symbol $p(x)$ to squeeze the maximum possible mutual information $I(X; Y)$ out of the noisy channel."*

Now read Shannon's jaw-dropping theorem:

1. **The Miracle ($R < C$):** As long as your transmission rate $R$ is strictly **below** channel capacity $C$, there **EXIST** clever error-correcting codes that push your error probability as tiny as you want ($10^{-12}$, $10^{-30}$, anything!) — **WITHOUT slowing your speed down toward zero!**
2. **The Brick Wall ($R > C$):** If you try to push bits faster than capacity ($R > C$), errors are **mathematically unavoidable** — no fancy decoder in the universe can rescue your signal!

### Why Is That Possible? High-Dimensional Sphere Packing!

Remember **Typical Sets** from Chapter 04? The same law of large numbers rescues noisy channels too!

Suppose you send a **1,000-bit codeword** across a BSC that flips 10% of bits ($p = 0.1$). You do *not* know WHICH 100 bits will flip, yet you know with near-100% certainty that **around 100 bits** will flip — landing your received message inside a crisp, predictable **"noise sphere"** around the true codeword!

```text
Space of all 2^n received n-bit strings:

     . - - .              . - - .              . - - .
   .'       '.          .'       '.          .'       '.
  |   ( c1 )  |        |   ( c2 )  |        |   ( c3 )  |
   '.       .'          '.       .'          '.       .'
     ' - - '              ' - - '              ' - - '
  Noise bubble         Noise bubble         Noise bubble
  around codeword 1    around codeword 2    around codeword 3
```

Because high-dimensional space is mind-bogglingly roomy, as long as your rate $R < C$, you can pick $2^{nR}$ well-spaced codewords whose noise bubbles virtually **never collide**! The receiver just snaps the noisy signal back to the center of whichever bubble it landed inside!

<details><summary>Go Deeper: The Real Math Behind It</summary>

Check the exact sphere-packing counting argument for a BSC with flip rate $p$ and long block length $n$:

- Total possible $n$-bit received strings: $2^n$.
- By the Typical Set (AEP) from Chapter 04, a typical noise pattern flips about $np$ bits, and there are roughly $\binom{n}{np} \approx 2^{n H_b(p)}$ typical noise patterns inside each codeword's bubble!
- How many non-overlapping bubbles fit inside $2^n$ total strings? Divide total volume by one bubble's volume:

$$\text{Max non-overlapping codewords } M \le \frac{2^n}{2^{n H_b(p)}} = 2^{n(1 - H_b(p))}$$

Take $\frac{1}{n}\log_2 M$ to get the maximum reliable rate $R$:

$$R < 1 - H_b(p) = C_{\text{BSC}}$$

Shannon amazed the world by proving that picking codewords *completely at random* achieves this exact bound as $n \to \infty$ — though it took engineers another 50 years to build practical, fast-decoding codes (LDPC, Turbo, Polar) that actually match Shannon's random-code dream!

</details>

---

## Continuous Channels: Wi-Fi Through Walls & Shannon-Hartley

So far we talked about discrete `0`s and `1`s. What about real-world radio waves — Wi-Fi routers, 5G cell towers, GPS satellites — carrying smooth continuous signals mixed with random background thermal static (called **Gaussian noise**)?

Claude Shannon and Ralph Hartley proved the single most famous equation in wireless engineering — the **Shannon-Hartley Theorem**:

$$C = B \log_2 (1 + \frac{S}{N})$$

Translate every symbol immediately:
- **$C$**: Maximum error-free speed (**Channel Capacity**) in **bits per second (bps)**.
- **$B$**: **Bandwidth** in **Hertz (Hz)** — how wide your radio frequency highway is (think: number of highway lanes!).
- **$\frac{S}{N}$**: **Signal-to-Noise Ratio (SNR)** — how strong your signal power $S$ is compared to background noise power $N$ (talking loudly vs. cafeteria roar!).

### Worked Example: Wi-Fi Next to the Router vs. Behind Brick Walls!

Suppose your home Wi-Fi channel has bandwidth **$B = 20\text{ MHz}$** ($20$ million Hertz):

1. **Sitting right next to the router** (crisp signal, $\frac{S}{N} = 1023$):
   $$C = 20 \times \log_2(1 + 1023) = 20 \times \log_2(1024) = 20 \times 10 = \mathbf{200\text{ Mbps}}$$
2. **Walking behind two thick brick walls** (weak signal, $\frac{S}{N} = 7$):
   $$C = 20 \times \log_2(1 + 7) = 20 \times \log_2(8) = 20 \times 3 = \mathbf{60\text{ Mbps}}$$

Spot the huge engineering insight hidden in that formula! **Doubling bandwidth $B$ DOUBLES your maximum speed**, whereas **doubling transmitter power $S$ only adds a tiny logarithmic bump**! That is why phone companies pay billions of dollars at auctions for wider slices of 5G radio bandwidth instead of just cranking up phone battery power!

---

## Real-World Champions: From QR Codes to 5G and Voyager

Engineers spent decades turning Shannon's 1948 blueprint into the rock-solid codes protecting your digital life every second:

| Code Family | Key Superpower | Where You Meet It Every Day |
| :--- | :--- | :--- |
| **Hamming & Extended Hamming (SECDED)** | Ultra-fast single-bit repair + double-bit detection | Server ECC RAM protecting data centers from cosmic rays |
| **Reed-Solomon Codes (1960)** | Fixes whole *bursts* of scrambled bytes at once! | **QR codes** (survive up to 30% damage!), Blu-ray/CDs, **Voyager** spacecraft |
| **Turbo Codes (1993)** | Iterative message-passing decoders nearly reaching Shannon's limit | 3G/4G LTE cellular networks, NASA Mars rovers |
| **LDPC Codes (Gallager 1962 / 1990s)** | Sparse parity-check graphs operating hair's-breadth from capacity $C$ | Modern **Wi-Fi (802.11n/ac/ax)**, **5G data channels**, satellite TV, SSD drives |
| **Polar Codes (Arikan 2009)** | First explicit, mathematically *provably* capacity-achieving code with fast decoding! | **5G control channels** connecting billions of phones worldwide |

---

## Common Traps (Myth Busters)

> **Myth 1: "A noisy channel that flips 100% of bits ($p = 1$) has ZERO capacity because every single bit arrives wrong."**
> **Busted!** Look at the BSC capacity formula $C = 1 - H_b(p)$: when $p = 1$, $H_b(1) = 0$, so **$C = 1$ full bit!** A 100%-consistent liar gives you *perfect* information — just flip every received bit back (`NOT` gate)! True zero capacity happens at **$p = 0.5$**, where the output is pure 50/50 coin-flip noise completely unrelated to what you sent!

> **Myth 2: "Error-correcting codes make communication 100% error-free no matter how many bits get corrupted."**
> **Busted!** Every finite code has a breaking point — Hamming (7,4) repairs any **1** flip in a 7-bit block, yet fails if **2** bits flip in the same block! Shannon's theorem achieves *arbitrarily tiny* error probability (say $10^{-15}$, way rarer than lightning striking your computer!) by using long block lengths — it never eliminates every tiny mathematical sliver of probability on finite blocks!

---

Now it is time to play cosmic-ray zapper! In the **Hamming (7,4) & Channel Capacity Lab** below:
1. Toggle the 4 data bits (`d1, d2, d3, d4`) to watch the 3 overlapping circles automatically light up the parity bits (`p1, p2, p3`)!
2. Click ANY of the 7 transmitted bits to zap it with a cosmic ray — watch the broken circles turn red, compute the live binary syndrome, and auto-heal your message! (Then try zapping **two** bits at once to see why $d_{\min} = 3$ has a 1-error limit!)
3. Below that, slide **Bandwidth $B$** and **SNR** in the Shannon-Hartley explorer to test how walls hurt Wi-Fi speed!

<!-- LAB:hamming-noise -->

---

## Check Yourself

<!-- QUIZ_START -->
### Q1: What is the Hamming distance between the two 6-bit strings `101101` and `111000`?
- [ ] 1
- [ ] 2
- [x] 3
- [ ] 6
> **Hint:** Line the two strings up one above the other and count every column where the top bit disagrees with the bottom bit.
> **Explanation:** Comparing position by position: pos 1 (`1` vs `1` match), pos 2 (`0` vs `1` **differ**), pos 3 (`1` vs `1` match), pos 4 (`1` vs `0` **differ**), pos 5 (`0` vs `0` match), pos 6 (`1` vs `0` **differ**). Total differences = **3**!

### Q2: In a Hamming (7,4) receiver, Circle A passes ($s_1 = 0$), Circle B fails ($s_2 = 1$), and Circle C fails ($s_3 = 1$). Reading the binary syndrome $s_3 s_2 s_1 = \texttt{110}_2$, which bit position was corrupted?
- [ ] Position 3 (`d1`)
- [ ] Position 5 (`d2`)
- [x] Position 6 (`d3`)
- [ ] Position 7 (`d4`)
> **Hint:** Convert the 3-bit binary number `110` to decimal ($4 + 2 + 0$), or look at which bit lies inside BOTH Circles B and C while staying outside Circle A!
> **Explanation:** $\texttt{110}_2 = 4 + 2 + 0 = 6$. In Hamming (7,4), Position 6 (`d3`) is the unique bit shared by Circles B and C alone!

### Q3: According to the Shannon-Hartley Theorem $C = B \log_2(1 + \frac{S}{N})$, if a wireless channel has bandwidth $B = 10\text{ MHz}$ and signal-to-noise ratio $\frac{S}{N} = 15$, what is its theoretical maximum capacity $C$?
- [ ] $15\text{ Mbps}$
- [ ] $25\text{ Mbps}$
- [x] $40\text{ Mbps}$
- [ ] $150\text{ Mbps}$
> **Hint:** First compute $1 + 15 = 16$, then find $\log_2(16)$ (what power of 2 equals 16?), and multiply by $10\text{ MHz}$!
> **Explanation:** $1 + \frac{S}{N} = 16$, and $\log_2(16) = 4$ (since $2^4 = 16$). Multiplying by $B = 10\text{ MHz}$ gives $C = 10 \times 4 = 40\text{ Mbps}$!
<!-- QUIZ_END -->

---

## Chapter Recap & What's Next

- **Two faces of noise:** Binary Symmetric Channels (BSC) silently flip bits with probability $p$; Binary Erasure Channels (BEC) turn bits into known `?` blanks with probability $\varepsilon$.
- **Geometry beats static:** Hamming distance $d_{\min}$ sets the exact safety radius — detecting up to $d_{\min} - 1$ errors and correcting up to $\lfloor \frac{d_{\min} - 1}{2} \rfloor$ errors.
- **Hamming (7,4) Venn magic:** Three overlapping parity circles protect 4 data bits in 7 total bits, and the 3-bit syndrome literally prints the corrupted bit position in binary!
- **Shannon's Capacity Miracle:** Below Channel Capacity $C = \max_{p(x)} I(X; Y)$ — or $C = B \log_2(1 + \frac{S}{N})$ for analog radio waves — smart codes like Reed-Solomon, LDPC, Turbo, and Polar codes achieve near-zero errors at blazing positive speeds!

**What's Next:** Huge milestone — you just mastered ALL of **Part II: Information Theory**! You now understand how to measure surprise (Ch 03), compress messages right down to Shannon's limit (Ch 04), and send them safely through static and cosmic rays (Ch 05). Now we pivot to our second twin superpower: **Part III: Automata & Formal Languages**! Flip to **Chapter 06: Finite Automata & Regular Expressions** to build our very first abstract computing machines — tiny state-map "brains" powering everything from vending machines to code search!
