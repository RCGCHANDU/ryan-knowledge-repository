# Level 2 — Randomness, Bluffing & Zero-Sum Mastery

> **Chapter Hero Header**
> - **Level:** 2 of 8 — Mixed Strategies, Minimax & Correlated Equilibrium
> - **Reading Time:** ~22–28 minutes
> - **What You'll Unlock:** Expected Value, Mixed Strategies, the Indifference Principle, computing Mixed-Strategy Nash Equilibria (for symmetric & asymmetric games), Best-Response curves, John von Neumann's Minimax Theorem & Saddle Points, Nash's Existence Theorem (via Brouwer's Fixed-Point Theorem), and Robert Aumann's Correlated Equilibrium ("the traffic light miracle").
> - **Prerequisite Check:** Comfortable reading a 2×2 payoff matrix from [Level 1](./01-foundations-and-normal-form.md), basic fractions/percentages, and solving one-variable equations like $2p + 1 = 5 - 2p$. (We'll teach Expected Value gently right at the start!)
> - **Jump To:** [Academy Roadmap](./00-START-HERE-roadmap.md) | [Previous: Level 1](./01-foundations-and-normal-form.md) | [Interactive Playground](./playground.html) | [Next: Level 3](./03-dynamic-games-and-trees.md)

---

## 1. Gentle Math Micro-Bridge: Expected Value ("If You Played 100 Times")

Before we unlock randomness in games, let's warm up one super handy math tool—you can learn it in 60 seconds!

**The Story:** At a school carnival, you spin a wheel divided into 4 equal slices. Three slices pay **0 coins**, and one lucky gold slice pays **20 coins**. How much is one spin worth *on average*?

Imagine spinning the wheel **100 times**:
- About **75 times** ($\frac{3}{4}$ of the time), you win `0` coins $\implies 75 \times 0 = 0$ coins.
- About **25 times** ($\frac{1}{4}$ of the time), you win `20` coins $\implies 25 \times 20 = 500$ coins.
- Across 100 spins, you win about **500 coins total**—which is $\frac{500}{100} = \mathbf{5\text{ coins per spin}}$!

Now notice the shortcut! Instead of simulating 100 spins every time, just multiply each outcome's **probability** by its **score** and add them up:
$$EV = \left(\frac{3}{4} \times 0\right) + \left(\frac{1}{4} \times 20\right) = 0 + 5 = \mathbf{5\text{ coins}}$$

**Official Term & Why It Matters:** That weighted average is called **Expected Value ($EV$)**. Whenever probabilities enter a game, rational players compare moves by their Expected Value! *(If you ever want extra fraction practice, check [Level 9: Ryan's Zero-Fear Math Toolkit](./09-math-toolkit-glossary-and-challenges.md).)*

> **Common Trap!**
> An Expected Value does *not* have to be a score you can win on a single turn! When you roll a fair 6-sided die, the expected value is $\frac{1+2+3+4+5+6}{6} = 3.5$, even though there is no `3.5` painted on the die. Expected value tells you the **long-run average**.

---

### Pause & Try It, Ryan! #1: The Mystery Loot Box

A video game sells a Mystery Loot Box for **28 coins**. Inside, there is:
- a **60%** ($0.6$) chance of getting **10 coins**,
- a **30%** ($0.3$) chance of getting **30 coins**, and
- a **10%** ($0.1$) chance of getting **100 coins**.

What is the Expected Value of opening one Loot Box? Should you pay 28 coins for it?

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. Multiply each probability by its reward and add them up:
   $$EV = (0.6 \times 10) + (0.3 \times 30) + (0.1 \times 100)$$
   $$EV = 6 + 9 + 10 = \mathbf{25\text{ coins}}$$
2. *(Quick 100-box sanity check: 60 boxes give 600 coins, 30 boxes give 900 coins, 10 boxes give 1,000 coins $\implies$ 2,500 coins across 100 boxes = 25 coins per box!)*
3. **Verdict:** Since $25 < 28$, paying 28 coins loses **3 coins per box on average**. Skip it!

</details>

---

## 2. Why Being Predictable Loses (and What a Mixed Strategy Is)

At the end of [Level 1](./01-foundations-and-normal-form.md), we hit a cliffhanger: **Matching Pennies** and **Rock-Paper-Scissors** have **ZERO** pure-strategy Nash equilibria!

Why? Imagine playing Rock-Paper-Scissors if you always throw Rock—Maya throws Paper and beats you 100% of the time. Imagine shooting a soccer penalty kick if you *always* aim for the left corner—the goalie dives left before your cleat even touches the ball. Imagine Hide-and-Seek if you always hide behind the exact same oak tree!

Whenever your opponent can predict your move, they pick the perfect counter. Your weapon against predictability is **deliberate randomness**.

**Official Term:** A **Pure Strategy** puts 100% probability on one move (like "Always Kick Left"). A **Mixed Strategy** assigns **probabilities** (numbers between $0$ and $1$ that add up to $1$, or $100\%$) to your available moves—as if you secretly spun a custom spinner or rolled a die behind your back before choosing!

Let's set up two simple letters we'll use for every 2×2 game:
- $p$ = probability **Ryan (Row)** plays Row 1 (so $1 - p$ is the probability Ryan plays Row 2).
- $q$ = probability **Maya (Column)** plays Column 1 (so $1 - q$ is the probability Maya plays Column 2).

---

## 3. The Indifference Principle (The Wildest Twist in Game Theory!)

Suppose you are playing a 2×2 game and you decide to mix between Row 1 and Row 2. Pause and ask yourself a super sharp question:

> *"If Row 1 gave me a HIGHER expected payoff than Row 2, why would I EVER waste probability on Row 2?"*

You wouldn't! You would switch 100% to Row 1! The **only** time a rational player is willing to randomly mix between two moves is when **both moves give the EXACT same expected payoff**—in other words, when you are **indifferent** between them!

Now comes the mind-bending twist that trips up even college students:
- **Whose indifference determines RYAN's mix ($p$)?** **MAYA's indifference!**
- **Whose indifference determines MAYA's mix ($q$)?** **RYAN's indifference!**

Wait—*WHAT?!* Why on earth do **Maya's** numbers decide **Ryan's** probabilities?

Think about it: If Ryan chooses a mix $p$ that makes Maya strictly prefer Column 1, then Maya will stop mixing and go 100% Column 1—and then Ryan will stop mixing to counter Column 1! The **only** mix $p$ that keeps Maya from exploiting Ryan is the exact mix $p$ that makes Maya's two moves tie!

```mermaid
flowchart LR
    R["Ryan's Mix (p, 1-p)"] -->|"Balances Maya's scores"| MI["Maya is INDIFFERENT: EV(Col 1) = EV(Col 2)"]
    M["Maya's Mix (q, 1-q)"] -->|"Balances Ryan's scores"| RI["Ryan is INDIFFERENT: EV(Row 1) = EV(Row 2)"]
```

**Official Term & Why It Matters:** This is the **Indifference Principle** (also called the Fundamental Theorem of Mixed-Strategy Nash Equilibrium). In equilibrium, you do not randomize to confuse yourself—you randomize at the **exact** percentages that cancel out your opponent's incentive to exploit you!

> **Common Trap!**
> Never solve for **your own** probability $p$ by setting **your own** two rows equal! Always use the **Cross-Over Rule**:
> - Set **Opponent's Col 1 EV = Opponent's Col 2 EV** $\implies$ solve for **Your $p$**!
> - Set **Your Row 1 EV = Your Row 2 EV** $\implies$ solve for **Opponent's $q$**!

---

## 4. Computing Mixed-Strategy Nash Equilibria: 3 Worked Classics

Let's master this by working through **three** awesome 2×2 games, from warm-up to asymmetric soccer to Battle of the Sexes!

### Example A (Warm-Up): Matching Pennies

Remember Matching Pennies from Level 1:

| Ryan \ Maya | Heads ($q$) | Tails ($1-q$) |
| :--- | :---: | :---: |
| **Heads ($p$)** | `(1, -1)` | `(-1, 1)` |
| **Tails ($1-p$)** | `(-1, 1)` | `(1, -1)` |

1. **Find Ryan's mix ($p$)** by making **Maya** indifferent between Heads and Tails (read Maya's **second** numbers!):
   - Maya's $EV(\text{Heads}) = p(-1) + (1 - p)(1) = -p + 1 - p = 1 - 2p$
   - Maya's $EV(\text{Tails}) = p(1) + (1 - p)(-1) = p - 1 + p = 2p - 1$
   - Set them equal:
     $$1 - 2p = 2p - 1 \implies 2 = 4p \implies p = \mathbf{\frac{1}{2}} \text{ (50\% Heads, 50\% Tails)}$$
2. **Find Maya's mix ($q$)** by making **Ryan** indifferent between Heads and Tails (read Ryan's **first** numbers!):
   - Ryan's $EV(\text{Heads}) = q(1) + (1 - q)(-1) = 2q - 1$
   - Ryan's $EV(\text{Tails}) = q(-1) + (1 - q)(1) = 1 - 2q$
   - Set them equal:
     $$2q - 1 = 1 - 2q \implies 4q = 2 \implies q = \mathbf{\frac{1}{2}} \text{ (50\% Heads, 50\% Tails)}$$
3. **Expected Payoff:** Plug $q = \frac{1}{2}$ into Ryan's EV: $2\left(\frac{1}{2}\right) - 1 = \mathbf{0}$. Both players expect **0** coins on average!

---

### Example B (Asymmetric Game): The Soccer Penalty Kick!

Real life is rarely 50-50! Suppose Ryan has a **super-strong Left-corner shot** and a slightly weaker Right-corner shot. Maya is the goalie. Each cell shows `(Ryan's Goal %, Maya's Save %)`—notice they always sum to `100%` (a constant-sum game!).

| Ryan (Kicker) \ Maya (Goalie) | Dive Left ($q$) | Dive Right ($1-q$) |
| :--- | :---: | :---: |
| **Kick Left ($p$)** | `(50, 50)` | `(90, 10)` |
| **Kick Right ($1-p$)** | `(80, 20)` | `(20, 80)` |

Look closely at Ryan's numbers: kicking Left is *way* stronger! Even if Maya guesses Left, Ryan still blasts it past her **50%** of the time (versus only **20%** if Maya guesses Right). Should Ryan just kick Left all the time? No—then Maya dives Left 100% and drops Ryan to 50%! Let's find the exact equilibrium mix!

#### Step 1: Find Maya's Dive Mix ($q$) by making RYAN indifferent
Compare Ryan's **first** numbers (Goal %):
- Ryan's $EV(\text{Kick Left}) = 50q + 90(1 - q) = 50q + 90 - 90q = 90 - 40q$
- Ryan's $EV(\text{Kick Right}) = 80q + 20(1 - q) = 80q + 20 - 20q = 20 + 60q$

Set them equal:
$$90 - 40q = 20 + 60q$$
$$70 = 100q \implies q = \frac{70}{100} = \mathbf{\frac{7}{10} \text{ (70\% Dive Left, 30\% Dive Right)}}$$

Check Ryan's expected scoring rate at $q = 0.7$:
- Kick Left: $90 - 40(0.7) = 90 - 28 = \mathbf{62\%}$
- Kick Right: $20 + 60(0.7) = 20 + 42 = \mathbf{62\%}$ *(Exact match!)*

#### Step 2: Find Ryan's Kick Mix ($p$) by making MAYA indifferent
Compare Maya's **second** numbers (Save %):
- Maya's $EV(\text{Dive Left}) = 50p + 20(1 - p) = 50p + 20 - 20p = 20 + 30p$
- Maya's $EV(\text{Dive Right}) = 10p + 80(1 - p) = 10p + 80 - 80p = 80 - 70p$

Set them equal:
$$20 + 30p = 80 - 70p$$
$$100p = 60 \implies p = \frac{60}{100} = \mathbf{\frac{3}{5} \text{ (60\% Kick Left, 40\% Kick Right)}}$$

Check Maya's expected save rate at $p = 0.6$:
- Dive Left: $20 + 30(0.6) = 20 + 18 = \mathbf{38\%}$
- Dive Right: $80 - 70(0.6) = 80 - 42 = \mathbf{38\%}$ *(And $62\% + 38\% = 100\%$!)*

**The Pro Insight:** Because Ryan's Left shot is so dangerous, Maya guards Left **70%** of the time! And Ryan still kicks to his "weaker" Right corner **40%** of the time—not because Right is stronger, but to **punish Maya whenever she over-commits to Left**! Studies of thousands of real World Cup and European league penalty kicks show pro players actually come remarkably close to these exact mixed-strategy ratios!

---

### Example C (Non-Zero-Sum): Battle of the Sexes

Remember Friday night from [Level 1](./01-foundations-and-normal-form.md) (Arcade vs. Movies)? We already found TWO pure Nash equilibria: `(Arcade, Arcade) = (3, 2)` and `(Movies, Movies) = (2, 3)`. Now let's find the hidden **THIRD** Nash Equilibrium—the mixed one!

| Ryan \ Maya | Arcade ($q$) | Movies ($1-q$) |
| :--- | :---: | :---: |
| **Arcade ($p$)** | `(3, 2)` | `(0, 0)` |
| **Movies ($1-p$)** | `(0, 0)` | `(2, 3)` |

1. **Find Ryan's mix ($p$ = prob Arcade)** by making **Maya** indifferent:
   - Maya's $EV(\text{Arcade}) = 2p + 0(1 - p) = 2p$
   - Maya's $EV(\text{Movies}) = 0p + 3(1 - p) = 3 - 3p$
   - Set equal: $2p = 3 - 3p \implies 5p = 3 \implies p = \mathbf{\frac{3}{5} \text{ (60\% Arcade, 40\% Movies)}}$.
2. **Find Maya's mix ($q$ = prob Arcade)** by making **Ryan** indifferent:
   - Ryan's $EV(\text{Arcade}) = 3q + 0(1 - q) = 3q$
   - Ryan's $EV(\text{Movies}) = 0q + 2(1 - q) = 2 - 2q$
   - Set equal: $3q = 2 - 2q \implies 5q = 2 \implies q = \mathbf{\frac{2}{5} \text{ (40\% Arcade, 60\% Movies)}}$.
3. **Expected Payoffs:**
   - Ryan: $3 \times \frac{2}{5} = \frac{6}{5} = \mathbf{1.2\text{ points}}$.
   - Maya: $2 \times \frac{3}{5} = \frac{6}{5} = \mathbf{1.2\text{ points}}$.

Ouch! Look how often they accidentally miss each other when randomizing independently:
- Meet at Arcade: $\frac{3}{5} \times \frac{2}{5} = \frac{6}{25} = 24\%$
- Meet at Movies: $\frac{2}{5} \times \frac{3}{5} = \frac{6}{25} = 24\%$
- **Sit alone (`0, 0`):** $100\% - 48\% = \mathbf{52\%}$ of the time! *(Remember this pain—we are about to fix it with a miracle in Section 7!)*

### Visualizing All 3 Equilibria: Best-Response Curves

If you plot Ryan's best $p$ for every $q$, and Maya's best $q$ for every $p$, you get two step-shaped **Best-Response Correspondences**. Every point where the two paths **cross or touch** is a Nash Equilibrium!

```text
q (Maya's prob of Arcade)
1.0 |                                  M=======* (1, 1) Pure Nash #1: (Arcade, Arcade)
    |                                  M       R
    |                                  M       R
0.4 | RRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRXRRRRRRRR  <-- Mixed Nash (p=0.6, q=0.4)
    | R                                M
    | R                                M
0.0 | *================================M          Pure Nash #2: (Movies, Movies)
    +-------------------------------------------> p (Ryan's prob of Arcade)
     0.0                              0.6     1.0

Key: R = Ryan's best response to q | M = Maya's best response to p
     * and X = the 3 intersections (ALL 3 Nash Equilibria!)
```

Look how clean that visual is:
- If $q < 0.4$, Ryan's best move is $p = 0$ (Movies). If $q > 0.4$, Ryan jumps to $p = 1$ (Arcade). Right *at* $q = 0.4$, **every** $p$ from $0$ to $1$ ties—making the horizontal line!
- If $p < 0.6$, Maya's best move is $q = 0$. If $p > 0.6$, Maya jumps to $q = 1$. Right *at* $p = 0.6$, Maya's vertical line crosses Ryan's horizontal line at **`X = (0.6, 0.4)`**!
- *(Cool math fact: Almost all normal 2×2 games have an **odd** number of Nash equilibria—either 1 or 3!)*

---

### Pause & Try It, Ryan! #2: Castle Guard vs. Sneaky Thief

Ryan is a sneaky thief trying to grab treasure from a castle (`Front Gate` or `Back Window`), while Maya is the guard (`Patrol Front` or `Patrol Back`). This is a **zero-sum** game—payoffs are `(Ryan's loot points, Maya's points)`:

| Ryan (Thief) \ Maya (Guard) | Patrol Front ($q$) | Patrol Back ($1-q$) |
| :--- | :---: | :---: |
| **Front Gate ($p$)** | `(-2, +2)` | `(+6, -6)` |
| **Back Window ($1-p$)** | `(+4, -4)` | `(0, 0)` |

Use the Indifference Principle to find:
1. Maya's equilibrium patrol mix ($q$).
2. Ryan's equilibrium sneak mix ($p$).
3. Both players' expected payoffs!

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Find Maya's mix ($q$ = prob Patrol Front)** by making **Ryan** indifferent (use Ryan's first numbers):
   - Ryan's $EV(\text{Front}) = -2q + 6(1 - q) = 6 - 8q$
   - Ryan's $EV(\text{Back}) = 4q + 0(1 - q) = 4q$
   - Set equal: $6 - 8q = 4q \implies 6 = 12q \implies q = \mathbf{\frac{1}{2}}$ (`50%` Patrol Front, `50%` Patrol Back).
2. **Find Ryan's mix ($p$ = prob Front Gate)** by making **Maya** indifferent (use Maya's second numbers):
   - Maya's $EV(\text{Patrol Front}) = 2p - 4(1 - p) = 6p - 4$
   - Maya's $EV(\text{Patrol Back}) = -6p + 0(1 - p) = -6p$
   - Set equal: $6p - 4 = -6p \implies 12p = 4 \implies p = \mathbf{\frac{1}{3}}$ (`33.3%` Front Gate, `66.7%` Back Window).
3. **Expected Payoffs:**
   - Ryan: $4\left(\frac{1}{2}\right) = \mathbf{+2\text{ points}}$.
   - Maya: $-6\left(\frac{1}{3}\right) = \mathbf{-2\text{ points}}$.
4. **Cool Surprise:** Even though `Front Gate` has the bigger jackpot (`+6` vs. `+4`), Ryan sneaks through the **Back Window two-thirds of the time** because getting caught at the Front hurts (`-2` vs. `0`)!

</details>

---

## 5. Zero-Sum Games & John von Neumann's Minimax Theorem

Long before John Nash, a brilliant mathematician named **John von Neumann** (who also helped invent modern computers!) launched Game Theory in 1928 by solving **every 2-player zero-sum game in existence**.

**The Story:** Imagine playing a zero-sum game against a **mind-reading supercomputer**. Whatever strategy you pick, the computer instantly knows it and hits you with the **worst possible counter-move**. How do you guarantee yourself the highest possible safety floor?

### Step 1: Maximin, Minimax, and Saddle Points

In a 2-player zero-sum game, we only need to write **Row's (Ryan's) payoff** in each box—because Column (Maya) wants to **minimize** Ryan's score!

Look at this 3×3 zero-sum game (numbers = Ryan's points; Maya loses whatever Ryan wins):

| Ryan \ Maya | Col 1 | Col 2 | Col 3 | **Row Minimum (Ryan's Worst Case)** |
| :--- | :---: | :---: | :---: | :---: |
| **Row 1** | `3` | `5` | `1` | `1` |
| **Row 2** | `5` | `6` | **`4`** | **`4` $\leftarrow$ MAXIMIN!** |
| **Row 3** | `2` | `7` | `3` | `2` |
| **Col Maximum (Maya's Worst Case)** | `5` | `7` | **`4` $\leftarrow$ MINIMAX!** | |

Walk through the two safety checks:
1. **Ryan's Maximin (Best of the Worst):** For each row, find the **minimum** (worst thing Maya can do to you): Row 1 $\to 1$, Row 2 $\to 4$, Row 3 $\to 2$. Pick the **maximum** of those minimums: **Maximin = `4`** (by playing `Row 2`). Ryan guarantees **at least 4 points** no matter what!
2. **Maya's Minimax (Lowest Ceiling on Ryan):** For each column, find the **maximum** Ryan could score: Col 1 $\to 5$, Col 2 $\to 7$, Col 3 $\to 4$. Pick the **minimum** of those maximums: **Minimax = `4`** (by playing `Col 3`). Maya guarantees Ryan gets **at most 4 points** no matter what!

Look at the cell **`(Row 2, Col 3) = 4`**:
- It is the **lowest** number in its row (`4` out of `5, 6, 4`).
- It is the **highest** number in its column (`4` out of `1, 4, 3`).
- Like the center of a horse's saddle (lowest front-to-back, highest side-to-side), this is called a **Saddle Point**! Whenever $\text{Maximin} = \text{Minimax}$, that Saddle Point is a **Pure-Strategy Nash Equilibrium**—no randomness needed!

### Step 2: What If Maximin < Minimax? (Enter the Minimax Theorem!)

In Matching Pennies, Ryan's pure Maximin is `-1` (whether he plays H or T, a mind-reader holds him to `-1`), while Maya's pure Minimax is `+1` (there's a gap from `-1` to `+1`!).

**John von Neumann's Minimax Theorem (1928):** Once you allow **mixed strategies**, the gap between Maximin and Minimax **disappears completely** in EVERY finite 2-player zero-sum game:
$$\max_{p} \min_{q} EV(p, q) \;=\; \min_{q} \max_{p} EV(p, q) \;=\; v$$

That exact meeting number $v$ is called the **Value of the Game**!

Check it on our **Soccer Penalty Kick** from Section 4!
- If Ryan commits to $p = \frac{3}{5}$ (60% Left, 40% Right)—even if he **announces it on a megaphone** to Maya—what happens?
  - If Maya dives Left: Ryan scores $50(0.6) + 80(0.4) = \mathbf{62\%}$.
  - If Maya dives Right: Ryan scores $90(0.6) + 20(0.4) = \mathbf{62\%}$.
  - Ryan **guarantees at least 62%** against *any* defense!
- If Maya announces $q = \frac{7}{10}$ (70% Left, 30% Right), she **caps Ryan at most 62%** against *any* kick!

**Why Security Strategy = Optimal Strategy in Zero-Sum Games:** In a 2-player zero-sum game, playing defensively to protect your worst-case floor (**Maximin**) gives you the **exact same strategy** as playing a **Nash Equilibrium**! *(Not true in non-zero-sum games like Stag Hunt or Battle of the Sexes, where pure defense is way too timid because your partner isn't trying to destroy you!)*

---

### Pause & Try It, Ryan! #3: Hunt the Saddle Point

Here is a 2×3 zero-sum game showing **Ryan's** points (Maya wants Ryan's score to be as **small** as possible):

| Ryan \ Maya | Shield Left | Shield Center | Shield Right |
| :--- | :---: | :---: | :---: |
| **Attack High** | `2` | `8` | `6` |
| **Attack Low** | `4` | `7` | `5` |

1. Compute Ryan's **Maximin** (highest of the row minimums).
2. Compute Maya's **Minimax** (lowest of the column maximums).
3. Does this game have a **Saddle Point**? Do Ryan or Maya need to randomize?

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Row Minimums (Ryan's worst cases):**
   - `Attack High`: $\min(2, 8, 6) = 2$
   - `Attack Low`: $\min(4, 7, 5) = 4$
   - **Maximin = `4`** (achieved by `Attack Low`).
2. **Column Maximums (highest Ryan could score in each column):**
   - `Shield Left`: $\max(2, 4) = 4$
   - `Shield Center`: $\max(8, 7) = 8$
   - `Shield Right`: $\max(6, 5) = 6$
   - **Minimax = `4`** (achieved by `Shield Left`).
3. **Verdict:** Since $\text{Maximin} = \text{Minimax} = 4$, **`(Attack Low, Shield Left) = 4`** is a **unique Saddle Point**! Neither player needs to randomize—Ryan locks in `Attack Low`, Maya locks in `Shield Left`, and the Value of the Game is `4`.

</details>

---

## 6. Nash's Existence Theorem (Stirring Cocoa & Crumpling a Map!)

Pause for a huge big-picture question, Ryan:
- Matching Pennies had **0** pure Nash equilibria, yet **1** mixed Nash equilibrium.
- Battle of the Sexes had **2** pure + **1** mixed = **3** Nash equilibria.
- Could someone invent a super weird game—say with 7 players and 20 moves each—that has **ZERO** Nash equilibria even with mixed strategies?

In 1950, **John Nash proved the answer is NO!**

> **Nash's Existence Theorem:** **Every** finite game (finite number of players, finite number of moves) has **at least one Nash Equilibrium** once mixed strategies are allowed!

How on earth did Nash prove that for *every possible game in the universe* without solving them one by one? He borrowed a mind-blowing piece of geometry called **Brouwer's Fixed-Point Theorem** (and its cousin, Kakutani's Fixed-Point Theorem).

You don't need university topology to feel why Brouwer's Theorem is true—just picture two everyday miracles:

1. **Stirring a Cup of Hot Cocoa:** Gently swirl a cup of hot cocoa (without spilling any out!). Wait for it to settle. Brouwer proved that **at least one tiny drop of cocoa MUST end up in the exact same spot where it started!**
2. **Crumpling a School Map:** Take two identical paper maps of your town. Lay Map A flat on your desk. Crumple Map B into a smooth wad (no tearing!) and drop it anywhere inside the borders of Map A. Brouwer guarantees that **at least one point on the crumpled map sits directly above the exact same point on the flat map!**

```mermaid
flowchart LR
    P["Any mix of strategies (point on the map)"] -->|"Best-Response Nudge (stir the cocoa!)"| P2["New slightly better mix (still inside the map)"]
    P2 -->|"Brouwer's Fixed-Point Theorem"| FP["At least one point maps RIGHT BACK TO ITSELF = Nash Equilibrium!"]
```

**Connecting Cocoa to Nash:** Imagine the space of all possible mixed strategies as the flat map—it is closed, smooth, and has no holes or edges you can fall off. Now imagine a gentle "Best-Response Stirrer" that looks at everyone's current probabilities and nudges each player toward whichever moves beat their current score.

Because every point smoothly moves to another point *inside the same map*, Brouwer's Theorem guarantees a **Fixed Point**—a strategy mix that gets nudged **nowhere at all**. And a strategy mix where nobody wants to budge is, by definition, a **Nash Equilibrium**!

*(Wait—knowing an equilibrium EXISTS is different from being able to COMPUTE it fast! In [Level 8](./08-behavioral-algorithmic-and-frontiers.md), you'll see why finding a Nash equilibrium in giant games is famously hard even for supercomputers!)*

---

## 7. Correlated Equilibrium: The Traffic Light Miracle!

Remember how tragic the mixed Nash Equilibrium of **Battle of the Sexes** felt in Section 4? Because Ryan and Maya flipped separate coins in secret, they missed each other **52% of the time** and only earned **1.2 points** each!

Now watch what happens if we add **one tiny everyday tool**: a **shared signal** (invented by Nobel laureate **Robert Aumann** in 1974).

### Miracle 1: A Public Coin Flip in Battle of the Sexes

Before Ryan and Maya leave home, they flip **one coin together** (or glance at a traffic light!):
- **Heads (50%):** Both go to `Arcade` $\implies (3, 2)$.
- **Tails (50%):** Both go to `Movies` $\implies (2, 3)$.

Would *anyone* ever disobey the coin?
- If the coin lands **Heads**, Ryan knows Maya is heading to `Arcade`. Obeying gives Ryan `3`; switching to `Movies` gives `0`! Maya gets `2` by obeying vs. `0` by switching! **100% self-enforcing—no police officer needed!**
- Expected payoff for **both** Ryan and Maya:
  $$EV_{\text{Ryan}} = \frac{1}{2}(3) + \frac{1}{2}(2) = \mathbf{2.5}, \qquad EV_{\text{Maya}} = \frac{1}{2}(2) + \frac{1}{2}(3) = \mathbf{2.5}$$

Compare **2.5 points each** versus **1.2 points each**—they MORE THAN DOUBLED their happiness, completely eliminated missing each other, and kept it 100% fair! That is why **traffic lights work**: nobody obeys a red light just to be polite—you obey Red because you know the cross-street driver saw Green and is coming right through!

### Miracle 2: A *Private* Signal in Chicken Beats EVERY Nash Equilibrium!

Wait—can a correlated signal do even BETTER than simply flipping a coin between pure Nash equilibria? **YES!!** Watch Aumann's legendary trick on our Level 1 **Chicken** game:

| Ryan \ Maya | Swerve | Straight |
| :--- | :---: | :---: |
| **Swerve** | `(6, 6)` | `(2, 7)` |
| **Straight** | `(7, 2)` | `(0, 0)` |

First, check the scores we already know:
- **Pure Nash (`(2, 7)` or `(7, 2)`):** Flipping a 50/50 public coin between them averages $\frac{2 + 7}{2} = \mathbf{4.5\text{ points}}$ each.
- **Mixed Nash Equilibrium:** Set $EV(\text{Swerve}) = 6p + 2(1 - p) = 2 + 4p$ equal to $EV(\text{Straight}) = 7p + 0(1 - p) = 7p$. That gives $2 = 3p \implies p = \frac{2}{3}$ Swerve, $\frac{1}{3}$ Straight! Expected payoff $= 7\left(\frac{2}{3}\right) = \frac{14}{3} \approx \mathbf{4.67\text{ points}}$ each (with a $\frac{1}{9}$ chance of crashing!).

Now suppose a **smart private traffic light** secretly sends each player their OWN instruction (you see ONLY your own light, never the other person's!), picking from these probabilities:
- **$\frac{1}{3}$ chance:** Tell Ryan `Swerve`, tell Maya `Swerve` $\to (6, 6)$
- **$\frac{1}{3}$ chance:** Tell Ryan `Swerve`, tell Maya `Straight` $\to (2, 7)$
- **$\frac{1}{3}$ chance:** Tell Ryan `Straight`, tell Maya `Swerve` $\to (7, 2)$
- **$0$ chance:** NEVER tell both `Straight`! (`0%` crashes!)

Let's test whether Ryan **obeys** his private light!
1. **Suppose Ryan's light says `Straight`:** Ryan checks the table above—there is ONLY ONE way he sees `Straight`, and in that case Maya was **100% told `Swerve`!**
   - Obey (`Straight`): Ryan gets **`7`**.
   - Disobey (`Swerve`): Ryan gets `6`.
   - Since $7 > 6$, Ryan **definitely obeys!**
2. **Suppose Ryan's light says `Swerve`:** There are TWO equally likely ways Ryan sees `Swerve` (`1/3` chance Maya got `Swerve`, `1/3` chance Maya got `Straight`—so given Ryan sees `Swerve`, it's a **50/50** split for what Maya saw!).
   - Obey (`Swerve`): $EV = \frac{1}{2}(6) + \frac{1}{2}(2) = 3 + 1 = \mathbf{4.0}$.
   - Disobey (`Straight`): $EV = \frac{1}{2}(7) + \frac{1}{2}(0) = 3.5 + 0 = \mathbf{3.5}$.
   - Since $4.0 > 3.5$, Ryan **happily obeys!**

Now compute each player's expected score under this private signal:
$$EV = \frac{1}{3}(6) + \frac{1}{3}(2) + \frac{1}{3}(7) = \frac{15}{3} = \mathbf{5.0\text{ points EACH!}}$$

Look at that scoreboard jump:

| Strategy Type in Chicken | Crash Chance | Ryan's EV | Maya's EV |
| :--- | :---: | :---: | :---: |
| **50/50 Public Coin (between Pure Nash)** | `0%` | `4.50` | `4.50` |
| **Independent Mixed Nash ($p = 2/3$)** | `11.1%` | `4.67` | `4.67` |
| **Private Correlated Signal (`1/3, 1/3, 1/3`)** | **`0%`** | **`5.00`** | **`5.00`** |
| **Max Correlated Signal (`1/2, 1/4, 1/4`)** | **`0%`** | **`5.25`** | **`5.25`** |

**Official Term & Why It Matters:** A **Correlated Equilibrium** is a recommendation system where, once each player sees their own signal, **obeying is a best response**. Every Nash Equilibrium is a Correlated Equilibrium, yet Correlated Equilibria can reach **strictly higher payoffs** than ANY Nash Equilibrium (even beating averages of Nash equilibria!)—and unlike Nash equilibria, computers can find them super fast!

> **Common Trap!**
> A Correlated Equilibrium is *not* a boss forcing you to obey with handcuffs! The magic is that **obeying is purely in your own self-interest**—even if you're free to cheat, cheating lowers your expected score!

---

### Pause & Try It, Ryan! #4: Can the Traffic Light Get *Too* Nice?

In our Chicken game `(6,6), (2,7), (7,2), (0,0)`, suppose a super-optimistic traffic light tries to recommend `(Swerve, Swerve)` **most** of the time:
- `(Swerve, Swerve)` with probability $\frac{3}{4}$
- `(Swerve, Straight)` with probability $\frac{1}{8}$
- `(Straight, Swerve)` with probability $\frac{1}{8}$
- `(Straight, Straight)` with probability $0$

If Ryan's private light says **`Swerve`**, will Ryan obey—or will he cheat and go `Straight`? *(Hint: find the conditional chances of Maya's light given Ryan saw `Swerve`!)*

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Find the conditional probabilities given Ryan sees `Swerve`:**
   - Total probability that Ryan gets told `Swerve` $= \frac{3}{4} + \frac{1}{8} = \frac{6}{8} + \frac{1}{8} = \frac{7}{8}$.
   - Out of those 7 parts: **6 parts** (`6/7`) have Maya also told `Swerve`, and **1 part** (`1/7`) has Maya told `Straight`!
2. **Compare Ryan's Expected Values:**
   - If Ryan **obeys (`Swerve`)**:
     $$EV(\text{Obey}) = \frac{6}{7}(6) + \frac{1}{7}(2) = \frac{36 + 2}{7} = \frac{38}{7} \approx \mathbf{5.43}$$
   - If Ryan **cheats (`Straight`)**:
     $$EV(\text{Cheat}) = \frac{6}{7}(7) + \frac{1}{7}(0) = \frac{42}{7} = \mathbf{6.00}$$
3. **Verdict:** Since $6.00 > 5.43$, Ryan **CHEATS**! Because the light promised safety *too* often (over `1/2` of the time), the tiny `1/7` risk of crashing isn't scary enough to stop Ryan from grabbing `7`. This signal is **NOT** a Correlated Equilibrium!

</details>

---

## Real-World Sightings

- **Pro Sports Analytics:** Economists checked over 1,400 pro soccer penalty kicks and Wimbledon tennis serves—athletes mix left and right almost *exactly* at the Indifference Principle ratios!
- **Traffic Lights & GPS Routing:** Every stoplight at a 4-way intersection is a physical **Correlated Equilibrium** machine turning a deadly Chicken game into safe, self-enforcing coordination.
- **Poker & Cybersecurity:** Modern superhuman poker AIs (which you'll meet in [Level 8](./08-behavioral-algorithmic-and-frontiers.md)) use randomized bluffing frequencies straight out of von Neumann's Minimax Theorem!

---

## Chapter Cheat-Card Summary

- **Expected Value ($EV$):** Multiply each outcome's probability by its score and add them up ("average over 100 plays").
- **Mixed Strategy:** Assigning deliberate probabilities $(p, 1-p)$ to hide your move so opponents can't exploit patterns.
- **The Indifference Principle (Cross-Over Rule):** To find **your** equilibrium mix $p$, set **your opponent's** two column EVs equal! To find **their** mix $q$, set **your** two row EVs equal!
- **Best-Response Curves:** Every intersection of Row's and Column's best-response steps is a Nash Equilibrium.
- **Zero-Sum & Minimax Theorem (von Neumann):** A **Saddle Point** occurs when pure $\text{Maximin} = \text{Minimax}$. With mixed strategies, $\text{Maximin} = \text{Minimax} = v$ ALWAYS holds in 2-player zero-sum games—so your safest defensive strategy *is* your optimal Nash strategy!
- **Nash's Existence Theorem:** Via Brouwer's Fixed-Point Theorem (stirring cocoa / crumpling a map), **every** finite game has at least one Nash Equilibrium in mixed strategies.
- **Correlated Equilibrium (Aumann):** A shared or private signal where obeying is a best response—achieving higher scores and fewer crashes than independent mixed Nash!

---

**What happens when players DON'T move at the same time—when someone moves first, makes threats, burns their boats, or bargains over a melting ice cream cone?** Head straight into **[Level 3 — Moves Over Time, Threats & Promises](./03-dynamic-games-and-trees.md)**, or experiment live with mixed strategies in the **[Interactive Playground (Tab 1)](./playground.html)**!
