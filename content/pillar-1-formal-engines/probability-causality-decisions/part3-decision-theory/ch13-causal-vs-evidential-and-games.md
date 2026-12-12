# Chapter 13: Causal vs. Evidential Decisions and Game Theory — When Actions Signal Secrets or Face Other Minds

> **The Big Question:** If a mind-reading predictor already guessed your choice before you walked into the room, should you take one box or two—and how do you choose when another smart player is trying to outthink you?

- **Reading time:** ~15 minutes
- **What you need first:** Conditional probability $P(s \mid a)$ (Chapter 2), Causal DAGs & Pearl's do-operator $P(s \mid \operatorname{do}(a))$ (Chapters 7 & 9), and Expected Utility & Decision Trees (Chapter 11).

---

## 1. The Smoking Lesion Puzzle: When Bad News Isn't Bad Causation

Before we touch a single equation, step into a famous science-fiction medical thought experiment called **The Smoking Lesion Problem**.

*(Quick real-world note: in real life, smoking directly causes lung cancer, so don't smoke! This thought experiment intentionally imagines a fictional biological twist to test how decision theory uses causality.)*

Suppose scientists discover a rare hidden gene $G$ in a fictional population:
- **50%** of people have the gene ($G = 1$); **50%** do not ($G = 0$).
- The gene does **two** separate things:
  1. It causes a dangerous **Lung Lesion ($S = 1$)** (100% of people with the gene get the lesion; 0% without it do).
  2. It also creates an intense craving to **Smoke ($A = 1$)**: **90%** of gene-carriers smoke, compared to only **10%** of non-carriers.
- In this fictional world, **smoking itself does NOT cause the lesion**—there is *no arrow* from $A$ to $S$! It is a classic **fork** (confounder) from Chapter 7:

```mermaid
flowchart TD
    G["Hidden Gene (G)"] -->|"causes craving"| A["Action: Smoke (A)"]
    G -->|"causes illness"| S["State: Lung Lesion (S)"]
```

Now look at the utility scores:
- Getting the **Lung Lesion** costs **$-100$ utils**.
- Enjoying **Smoking** gives **$+10$ utils** of pleasure (regardless of whether you have the lesion).

| Your Action ($a$) | Have Lesion ($S = 1$) | No Lesion ($S = 0$) |
| :--- | :---: | :---: |
| **Smoke ($A = 1$)** | $-100 + 10 = -90$ | $0 + 10 = +10$ |
| **Don't Smoke ($A = 0$)** | $-100$ | $0$ |

Wait a second! In this fictional world, **should you smoke or not?**

Look at the two completely different ways of plugging probabilities into Expected Utility—and watch Part II (Causal Inference) collide head-on with Part III (Decision Theory)!

---

## 2. Evidential vs. Causal Decision Theory (EDT vs. CDT)

In Chapter 11, we wrote $\text{EU}(a) = \sum_s P(s)\, U(a, s)$, assuming the state $s$ didn't depend on our action $a$. When $a$ and $s$ are correlated, which probability belongs inside the sum?

### Approach 1: Evidential Decision Theory (EDT) — "Look at the News"
**Evidential Decision Theory (EDT)** weights each outcome by the ordinary conditional probability **$P(s \mid a)$**—asking, *"If I observed myself taking action $a$, how likely would state $s$ be?"*

$$\text{EU}_{\text{EDT}}(a) = \sum_{s \in \mathcal{S}} P(s \mid a)\, U(a, s)$$

Let's plug in the Smoking Lesion numbers using Bayes' Theorem:
- Probability of having the lesion *given you observe yourself smoking*:
  $$P(S = 1 \mid A = 1) = \frac{P(A = 1 \mid G = 1)P(G = 1)}{P(A = 1 \mid G = 1)P(G = 1) + P(A = 1 \mid G = 0)P(G = 0)} = \frac{0.9(0.5)}{0.9(0.5) + 0.1(0.5)} = \frac{0.45}{0.50} = 0.90$$
- Probability of having the lesion *given you observe yourself not smoking*:
  $$P(S = 1 \mid A = 0) = \frac{0.1(0.5)}{0.1(0.5) + 0.9(0.5)} = \frac{0.05}{0.50} = 0.10$$

Now compute EDT's expected utilities:
- $\text{EU}_{\text{EDT}}(\text{Smoke}) = 0.90(-90) + 0.10(+10) = -81 + 1 = -80$
- $\text{EU}_{\text{EDT}}(\text{Don't Smoke}) = 0.10(-100) + 0.90(0) = -10 + 0 = -10$

Because $-10 > -80$, **EDT shouts: "Don't Smoke!"**

Hold on! Think about how silly that is! You *already* either have the gene or you don't—forcing yourself not to smoke won't rewrite your DNA! EDT is refusing $+10$ utils of enjoyment just because seeing yourself smoke would be **bad news** about your genes. Critics call this **"managing the news"** (like hiding your thermometer so you won't find out you have a fever!).

### Approach 2: Causal Decision Theory (CDT) — "Apply Graph Surgery!"
**Causal Decision Theory (CDT)** pulls out Pearl's **do-operator** from Chapter 9! Instead of conditioning on *observing* $a$, CDT asks what happens when you **intervene** to set $A = a$:

$$\text{EU}_{\text{CDT}}(a) = \sum_{s \in \mathcal{S}} P\big(s \mid \operatorname{do}(a)\big)\, U(a, s)$$

Remember **graph surgery**: setting $\operatorname{do}(A = a)$ **cuts the incoming arrow** $G \to A$! Your free choice no longer tells you about $G$, and there is no causal path from $A$ to $S$, so the probability of the lesion stays at the prior $0.50$ either way:

$$P\big(S = 1 \mid \operatorname{do}(A = 1)\big) = P\big(S = 1 \mid \operatorname{do}(A = 0)\big) = 0.50$$

Now compute CDT's expected utilities:
- $\text{EU}_{\text{CDT}}(\text{Smoke}) = 0.50(-90) + 0.50(+10) = -45 + 5 = -40$
- $\text{EU}_{\text{CDT}}(\text{Don't Smoke}) = 0.50(-100) + 0.50(0) = -50 + 0 = -50$

Because $-40 > -50$, **CDT says: "Smoke!"** Look back at the payoff table: whether you have the lesion ($-90 > -100$) or don't ($+10 > 0$), smoking gives $+10$ more utils in *every* state without causing the lesion. CDT wins round 1 easily!

...or does it? Enter the most famous mind-bender in decision theory!

---

## 3. Newcomb's Problem: The Billion-Dollar Counterpunch

In 1960, physicist William Newcomb invented a puzzle (made famous by philosopher Robert Nozick in 1969) that has split brilliant mathematicians down the middle for over 50 years:

You walk into a room with two boxes on a table:
- **Box A (Transparent):** You can clearly see **\$1,000** sitting inside.
- **Box B (Opaque):** Closed tight. It contains *either* **\$1,000,000** or **\$0**.

You have two choices:
- **One-Box:** Take *only* opaque Box B.
- **Two-Box:** Take *both* Box A and Box B.

Here is the catch: **Yesterday**, an ultra-advanced AI **Predictor** analyzed a complete brain scan of how you think and made a prediction about what you will choose today:
- If the Predictor predicted **One-Box**, it placed **\$1,000,000** in Box B.
- If the Predictor predicted **Two-Box**, it left Box B **empty (\$0)**.

You have watched 1,000 people play before you, and the Predictor was right **99% of the time** ($P(\text{Full} \mid \text{One-Box}) = 0.99$, $P(\text{Empty} \mid \text{Two-Box}) = 0.99$). The Predictor has already left the building—whatever is inside Box B is **already sitting there**.

| Your Choice | Box B Is Full (\$1,000,000) | Box B Is Empty (\$0) |
| :--- | :---: | :---: |
| **One-Box (B only)** | \$1,000,000 | \$0 |
| **Two-Box (A + B)** | \$1,001,000 | \$1,000 |

Watch EDT and CDT collide head-on:

1. **What EDT calculates (One-Boxer):**
   $$\text{EU}_{\text{EDT}}(\text{One-Box}) = 0.99(1{,}000{,}000) + 0.01(0) = 990{,}000 \text{ dollars}$$
   $$\text{EU}_{\text{EDT}}(\text{Two-Box}) = 0.01(1{,}001{,}000) + 0.99(1{,}000) = 10{,}010 + 990 = 11{,}000 \text{ dollars}$$
   EDT takes **One Box** and expects **\$990,000**!

2. **What CDT calculates (Two-Boxer):**
   Your hand movement today *cannot reach backward in time* to change what the Predictor put in Box B yesterday! Let $p = P(\text{Full} \mid \operatorname{do}(\text{anything}))$ be whatever fixed chance Box B is currently full:
   $$\text{EU}_{\text{CDT}}(\text{Two-Box}) = p(1{,}001{,}000) + (1 - p)(1{,}000) = 1{,}000{,}000\, p + 1{,}000$$
   $$\text{EU}_{\text{CDT}}(\text{One-Box}) = p(1{,}000{,}000) + (1 - p)(0) = 1{,}000{,}000\, p$$
   No matter what $p$ is, **Two-Boxing beats One-Boxing by exactly \$1,000!** CDT takes **Two Boxes**!

Now hear the two sides argue:
- **CDT's argument:** *"The money is already in the box! Leaving \$1,000 sitting right in front of you on the table is throwing away free cash!"*
- **EDT's legendary comeback ("Why ain'tcha rich?"):** *"Every time this game is played, 99% of One-Boxers walk out millionaires and 99% of Two-Boxers walk out with \$1,000. If you're so smart, why aren't you rich?"*

> **Level-Up Math (Optional Deep Dive): Functional / Updateless Decision Theory (FDT / UDT)**
>
> Wait—is there a theory that gets **both** puzzles right (smokes in the fictional Smoking Lesion problem *and* walks away with \$1,000,000 in Newcomb's problem)? Modern researchers (building on ideas from Wei Dai, Eliezer Yudkowsky, and Caspar Oesterheld) proposed **Functional Decision Theory (FDT)** (closely related to **Updateless Decision Theory, UDT**).
>
> Instead of asking "what does my *physical hand movement* cause?" (CDT) or "what is my action *evidence* of?" (EDT), FDT asks: **"What is the output of my *decision algorithm*, and what depends logically on which algorithm I am?"**
> - In the **Smoking Lesion**, the gene $G$ doesn't simulate your decision algorithm—it's just a physical craving, so changing your decision rule doesn't alter $G$: FDT chooses **Smoke**.
> - In **Newcomb's Problem**, the Predictor *literally ran a simulation of your decision algorithm* yesterday! So the contents of Box B depend functionally on the output of your algorithm: FDT chooses **One-Box** and goes home a millionaire!

> **Pause & Predict 1:** Imagine a twist called **Transparent Newcomb's Problem**: *both* Box A and Box B are made of clear glass! You walk in and see with your own eyes that Box B contains **\$1,000,000**. (The Predictor predicted you'd One-Box even if Box B were glass!) Now should you One-Box or Two-Box—and why does this make the puzzle even weirder?
>
> <details>
> <summary>Check your thinking</summary>
>
> Both **CDT** and **EDT** now agree: once you *see* the \$1,000,000 sitting in Box B, $P(\text{Full}) = 1$ no matter what you do, so both CDT and EDT say **Two-Box** and take \$1,001,000!
>
> *Wait—here's the twist!* If the Predictor *knew* you were the type of person who would Two-Box upon seeing a full transparent Box B, the Predictor would have **left Box B empty**! Only an **Updateless (UDT/FDT)** thinker—who pre-commits *before seeing inside* to One-Box even when staring straight at both boxes—actually sees the \$1,000,000 sitting inside!
>
> </details>

---

## 4. Enter Other Minds: Strategic Decision Theory (Game Theory)

In every decision so far, you played against **Nature** (weather, coins, Mars batteries). Nature doesn't scheme against you.

Now imagine your opponent is **another smart decision-maker** who knows you are trying to outthink them—and you know they know! Welcome to **Game Theory** (strategic decision theory).

### Normal-Form Games & Payoff Matrices
We write a 2-player simultaneous game in a **payoff matrix**:
- **Row Player** chooses a row; their payoff is the **first** number in each pair `(Row, Column)`.
- **Column Player** chooses a column; their payoff is the **second** number in `(Row, Column)`.

### Strict Dominance, Weak Dominance, and IEDS
Sometimes a strategy is just plain bad no matter what your opponent does:
- Strategy $A$ **strictly dominates** strategy $B$ if $A$ gives you a **strictly higher** payoff ($>$) than $B$ against *every single* move your opponent could pick. (Never play a strictly dominated strategy!)
- Strategy $A$ **weakly dominates** strategy $B$ if $A$ is **at least as good** ($\ge$) against every opponent move, and **strictly better** ($>$) against at least one.

Even better: if you know your opponent is rational and won't play *their* strictly dominated strategies, you can cross those out too, step by step! This domino-effect method is called **Iterated Elimination of Dominated Strategies (IEDS)**.

#### Worked IEDS Example: The Tech Club Booth Game
Maya (Row) chooses between `Top`, `Middle`, and `Bottom` booths; Sam (Column) chooses `Left` or `Right`:

| Maya \ Sam | **Left** | **Right** |
| :--- | :---: | :---: |
| **Top** | `(4, 1)` | `(1, 3)` |
| **Middle** | `(3, 2)` | `(5, 4)` |
| **Bottom** | `(2, 6)` | `(0, 1)` |

Watch the dominoes fall:
- **Step 1 (Maya):** Compare Maya's first numbers in `Top` `(4, 1)` vs. `Bottom` `(2, 0)`. Since $4 > 2$ and $1 > 0$, `Top` **strictly dominates** `Bottom`! Cross out `Bottom`.
- **Step 2 (Sam):** Knowing Maya will *never* play `Bottom`, Sam only looks at the remaining two rows (`Top` and `Middle`). Sam's second numbers are: `Left` gives `(1, 2)`, while `Right` gives `(3, 4)`. Since $3 > 1$ and $4 > 2$, `Right` now **strictly dominates** `Left`! Cross out `Left`. *(Notice Sam couldn't eliminate `Left` before Step 1 because of the `6` in `Bottom`!)*
- **Step 3 (Maya):** Knowing Sam will play `Right`, Maya compares `Top` (`1`) vs. `Middle` (`5`). Since $5 > 1$, `Middle` strictly dominates `Top`!

**Unique survivor:** **`(Middle, Right)`** with payoffs **`(5, 4)`**!

---

## 5. Three Classic Games That Explain Half the World

What happens when IEDS doesn't eliminate everything? We look for a **Nash Equilibrium** (named after mathematician John Nash):

> **Nash Equilibrium:** A pair of strategies where **neither player can improve their own payoff by switching alone**, given what the other player is doing. Nobody has unilateral regret!

Let's meet the three most famous 2x2 games in history:

### Game 1: The Prisoner's Dilemma (When Individual Logic Hurts Everyone)
Two rival school-fair lemonade stands decide simultaneously whether to **Keep Fair Prices (Cooperate)** or **Slash Prices (Defect)** to steal the other's customers (payoffs in dollars of profit):

| Stand 1 \ Stand 2 | **Cooperate (Fair)** | **Defect (Slash)** |
| :--- | :---: | :---: |
| **Cooperate (Fair)** | `(6, 6)` | `(1, 9)` |
| **Defect (Slash)** | `(9, 1)` | **`(3, 3)`** |

Check Stand 1's best move:
- If Stand 2 Cooperates: Defect gives `9` > Cooperate `6`.
- If Stand 2 Defects: Defect gives `3` > Cooperate `1`.

**Defect strictly dominates Cooperate** for *both* stands! The **unique Nash Equilibrium** is **`(Defect, Defect)`** with payoffs **`(3, 3)`**—even though `(Cooperate, Cooperate)` would give **`(6, 6)`** to both! Individual rationality collides with group welfare.

### Game 2: The Stag Hunt (Trust and Coordination)
Two hunters can team up to catch a big **Stag** (worth `5` each, *only* if both cooperate) or safely catch a small **Hare** alone (guaranteed `3` either way):

| Hunter 1 \ Hunter 2 | **Stag** | **Hare** |
| :--- | :---: | :---: |
| **Stag** | **`(5, 5)`** | `(0, 3)` |
| **Hare** | `(3, 0)` | **`(3, 3)`** |

Check for Nash Equilibria:
- At `(Stag, Stag)`: switching alone drops you from `5` to `3`. **Nash Equilibrium!** (High-trust, high-reward!)
- At `(Hare, Hare)`: switching alone drops you from `3` to `0`. **Nash Equilibrium!** (Safe, low-trust!)

Unlike the Prisoner's Dilemma, nobody wants to betray a partner who hunts Stag—the challenge is **trusting** that your partner won't play it safe!

### Game 3: The Game of Chicken / Hawk-Dove (Brinkmanship)
Two cyclists race toward a narrow one-lane bridge from opposite ends. Each chooses **Swerve** (yield) or **Straight** (charge through):

| Cyclist 1 \ Cyclist 2 | **Swerve** | **Straight** |
| :--- | :---: | :---: |
| **Swerve** | `(0, 0)` | **`(-1, 3)`** |
| **Straight** | **`(3, -1)`** | `(-10, -10)` |

Check for pure Nash Equilibria:
- If Cyclist 2 goes `Straight`, your best move is `Swerve` (`-1 > -10`).
- If Cyclist 2 goes `Swerve`, your best move is `Straight` (`3 > 0`).

There are **two asymmetric pure Nash Equilibria**: **`(Straight, Swerve)`** and **`(Swerve, Straight)`**! *(Plus a symmetric **mixed** equilibrium where each charges Straight 25% of the time and Swerves 75% of the time—let's learn how to compute mixed equilibria next!)*

---

## 6. Pure vs. Mixed-Strategy Nash Equilibria (Worked 2x2 Calculation!)

What if a game has **NO pure-strategy Nash equilibrium** at all?

Welcome to a **Soccer Penalty Kick**! The **Kicker** (Row) kicks `Left` or `Right`; the **Goalkeeper** (Column) dives `Left` or `Right` at the exact same instant. Suppose the Kicker is slightly stronger kicking Left when unblocked, giving the exact percentage chance of a Goal (Kicker's payoff) vs. Save (Goalie's payoff, so payoffs sum to 100):

| Kicker \ Goalie | **Dive Left** | **Dive Right** |
| :--- | :---: | :---: |
| **Kick Left** | `(30, 70)` | `(90, 10)` |
| **Kick Right** | `(70, 30)` | `(30, 70)` |

Verify there is **no pure Nash equilibrium**:
- If Kicker always kicks `Left`, Goalie dives `Left` (70 > 10) $\to$ Kicker switches to `Right` (70 > 30) $\to$ Goalie switches to `Right` (70 > 30) $\to$ Kicker switches back to `Left` (90 > 30)... an endless circle!

To break the circle, players must **randomize**—playing a **Mixed Strategy**!

Here is the crucial insight (the **Indifference Principle**): in a mixed-strategy Nash equilibrium, **you pick your mixing probability to make your OPPONENT indifferent between their two moves!** Why? If your opponent strictly preferred `Left` over `Right`, they wouldn't mix—they'd play `Left` 100% of the time and crush you!

Let's solve for both players step by step:

### Step 1: Find the Goalie's mix ($q$ = prob Goalie dives Left, $1 - q$ = prob Right)
Pick $q$ so the **Kicker** gets the exact same expected goal rate from `Kick Left` and `Kick Right`:
- Kicker's expected score if kicking **Left**:
  $$\mathbb{E}[\text{Kicker } L] = 30q + 90(1 - q) = 90 - 60q$$
- Kicker's expected score if kicking **Right**:
  $$\mathbb{E}[\text{Kicker } R] = 70q + 30(1 - q) = 30 + 40q$$

Set them equal and solve for $q$:
$$90 - 60q = 30 + 40q \implies 60 = 100q \implies q = \frac{60}{100} = 0.60$$

So the Goalie dives **Left 60%** of the time and **Right 40%** of the time!
- Plugging $q = 0.60$ back in gives the Kicker's equilibrium scoring rate:
  $$90 - 60(0.60) = 90 - 36 = 54\% \text{ goals}$$

### Step 2: Find the Kicker's mix ($p$ = prob Kicker kicks Left, $1 - p$ = prob Right)
Pick $p$ so the **Goalie** gets the exact same expected save rate from `Dive Left` and `Dive Right`:
- Goalie's expected save rate if diving **Left**:
  $$\mathbb{E}[\text{Goalie } L] = 70p + 30(1 - p) = 30 + 40p$$
- Goalie's expected save rate if diving **Right**:
  $$\mathbb{E}[\text{Goalie } R] = 10p + 70(1 - p) = 70 - 60p$$

Set them equal and solve for $p$:
$$30 + 40p = 70 - 60p \implies 100p = 40 \implies p = \frac{40}{100} = 0.40$$

So the Kicker kicks **Left 40%** of the time and **Right 60%** of the time!
- Plugging $p = 0.40$ back in gives the Goalie's equilibrium save rate:
  $$30 + 40(0.40) = 30 + 16 = 46\% \text{ saves} \quad (\text{and } 54 + 46 = 100!)$$

**Pause and marvel at that surprise!** The Kicker's **Left** kick is their *stronger* unblocked shot (`90%` vs. `70%`), yet in Nash equilibrium the Kicker shoots Left **LESS** often (**40%**) than Right (**60%**)!! Why? Because the Goalie guards the dangerous Left corner **60%** of the time—and the Kicker shifts more shots to the Right to keep the Goalie guessing!

> **Level-Up Math (Optional Deep Dive): Nash's Existence Theorem (1950)**
>
> John Nash proved (using Kakutani's Fixed-Point Theorem) that **every finite game** (finite number of players, finite set of pure strategies) possesses **at least one Nash Equilibrium**—possibly in mixed strategies! Even in a tangled 10-player game with no pure equilibrium, a stable mixed equilibrium is mathematically guaranteed to exist.

> **Pause & Predict 2:** In our Penalty Kick game above, suppose the Kicker gets greedy and decides to kick Left **80%** of the time instead of 40%. What is the Goalie's best response—and what happens to the Kicker's goal rate?
>
> <details>
> <summary>Check your thinking</summary>
>
> If the Kicker kicks Left with $p = 0.80$:
> - Goalie diving **Left** saves: $70(0.80) + 30(0.20) = 56 + 6 = 62\%$!
> - Goalie diving **Right** saves: $10(0.80) + 70(0.20) = 8 + 14 = 22\%$.
>
> The Goalie stops mixing and dives **Left 100% of the time**, dropping the Kicker's scoring rate from **54%** down to $100 - 62 = 38\%$! Deviating from equilibrium makes you exploitable.
>
> </details>

---

## 7. Extensive-Form Games & Subgame Perfect Equilibrium (Credible Threats)

Not all games are simultaneous—many unfold **in turns**! We draw sequential games as **game trees** (**extensive-form games**) and solve them using our old friend from Chapter 11: **backward induction**!

### The Bake-Sale Entry Game
Suppose an **Incumbent** cookie stand currently has the whole school courtyard to itself (profit `10`). A **Challenger** decides whether to **Enter** the market or **Stay Out**.
- If Challenger chooses **Stay Out**: game over, payoffs are `(Challenger 0, Incumbent 10)`.
- If Challenger chooses **Enter**: Incumbent moves second and chooses either **Share Market** $\to$ `(4, 5)` or launch a nasty **Price War** $\to$ `(-2, 1)`.

```mermaid
flowchart LR
    P1["Challenger"] -->|"Stay Out"| T1["(Challenger 0, Incumbent 10)"]
    P1 -->|"Enter"| P2["Incumbent"]
    P2 -->|"Share Market"| T2["(Challenger 4, Incumbent 5)"]
    P2 -->|"Price War"| T3["(Challenger -2, Incumbent 1)"]
```

Before Challenger moves, Incumbent sends a scary message: *"If you enter my courtyard, I'll start a brutal Price War and you'll lose 2 dollars!"*

Wait a second! In the ordinary payoff table, `(Stay Out, Price War)` is technically a **Nash Equilibrium**: if Incumbent really plays `Price War`, Challenger prefers `Stay Out` (`0 > -2`); and if Challenger stays out, Incumbent's threat is never tested, so switching doesn't change Incumbent's `10`!

Yet **the threat is a bluff (not credible)**! Use **backward induction** starting at Incumbent's node:
1. **If Challenger actually Enters**, Incumbent faces a real choice between `Share Market` (**5**) and `Price War` (**1**). Since $5 > 1$, a rational Incumbent will **Share Market**—never fight a self-destructive Price War!
2. **Knowing this**, Challenger looks at `Stay Out` (**0**) vs. `Enter` (leading to **4**). Since $4 > 0$, Challenger chooses **Enter**!

This sharper solution concept is called a **Subgame Perfect Equilibrium (SPE)**: a strategy profile that forms a Nash Equilibrium not just for the whole game, but in **every smaller sub-tree (subgame)**—automatically filtering out empty, non-credible threats! Here, the unique SPE is **`(Enter, Share Market)`** with payoffs **`(4, 5)`**.

---

## 8. Mechanism Design & The Vickrey Second-Price Auction

So far, Game Theory asked: *"Given the rules of the game, how should I play?"*
**Mechanism Design**—often called "reverse game theory"—flips the question upside down:

> **How can we design the *rules* of a game so that selfish, strategic players voluntarily behave honestly?**

Here is its most celebrated masterpiece: **The Vickrey (Second-Price) Sealed-Bid Auction** (invented by Nobel laureate William Vickrey in 1961).

Suppose a classmate is auctioning a rare collectible card using sealed envelopes. To you, the card is worth **exactly \$40** (your true valuation $v = 40$: if you win it for price $p$, your profit is $v - p = 40 - p$).
- In an ordinary **first-price auction** (highest bidder wins and pays *their own* bid), bidding \$40 makes you \$0 profit! So you try to guess everyone else's bids and underbid (maybe \$28)—stressful and easy to miscalculate.
- In a **Vickrey (second-price) auction**: **the highest bidder wins, BUT pays the SECOND-highest bid!**

**Amazing theorem:** In a Vickrey auction, **bidding your exact true value ($b = v$) is a weakly dominant strategy!** No matter what everyone else bids, you can *never* do better by lying!

Let's prove it concretely with your true value **\$40** ($v = 40$) and let **$m$** be the highest bid among all *other* players:

| Highest Rival Bid ($m$) | Bid Honestly ($b = 40$) | Overbid ($b = 50$) | Underbid ($b = 30$) |
| :---: | :--- | :--- | :--- |
| **\$25** | Win, pay \$25 $\to$ **+\$15** | Win, pay \$25 $\to$ +\$15 (tie) | Win, pay \$25 $\to$ +\$15 (tie) |
| **\$35** | Win, pay \$35 $\to$ **+\$5** | Win, pay \$35 $\to$ +\$5 (tie) | **Lose!** $\to$ **\$0** (missed +\$5!) |
| **\$45** | Lose $\to$ **\$0** | **Win, pay \$45 $\to$ -\$5** (ouch!) | Lose $\to$ \$0 (tie) |
| **\$55** | Lose $\to$ **\$0** | Lose $\to$ \$0 (tie) | Lose $\to$ \$0 (tie) |

Look at why truthfulness is unbeatable:
- **Overbidding ($b > v$)** *only* changes the outcome when $v < m < b$—and in that exact zone, you win an item worth \$40 for a price above \$40, **losing money** ($v - m < 0$)!
- **Underbidding ($b < v$)** *only* changes the outcome when $b < m < v$—and in that exact zone, you throw away a bargain where you could have paid less than \$40 and **gained profit** ($v - m > 0$)!

By separating *who wins* (your bid) from *what you pay* (the second-highest bid), William Vickrey turned honesty into the smartest selfish move!

> **Pause & Predict 3:** You are in a Vickrey second-price auction for a rare game controller that you value at **\$60**. A friend whispers a rumor that the highest rival bid will probably be around **\$45**. Should you lower your bid to \$48 to save money, or still bid **\$60**?
>
> <details>
> <summary>Check your thinking</summary>
>
> **Still bid exactly \$60!** If the highest rival really bids \$45, you pay **\$45** whether you bid \$48 or \$60—lowering your bid doesn't save you a single penny! Meanwhile, if the rumor is slightly off and the rival actually bids \$52, bidding \$48 causes you to lose out on an \$8 bargain, whereas bidding \$60 still wins and pays \$52 for a +\$8 gain!
>
> </details>

---

## 9. Tragedy of the Commons & Schelling Focal Points

Two final real-world game theory ideas show up everywhere from ecology to group projects:

### The Tragedy of the Commons
Imagine a shared village pasture—or a shared school-club snack jar, or a neighborhood lake full of fish. Every time one person takes an extra fish (or extra snack), **they get 100% of the benefit**, while the **cost** (fewer fish next year, empty jar) is **spread across everyone**.

This is a **multi-player Prisoner's Dilemma**: each individual's dominant short-term move is to overuse the shared resource, leading to collapse for all! That is why real communities solve the Tragedy of the Commons not by hoping everyone acts like saints, but by changing the game's rules—through clear quotas, transparent monitoring, and community norms (the exact institutions studied by Nobel Prize winner Elinor Ostrom).

### Schelling Focal Points
Now imagine a **pure coordination game** with *no conflict at all*: you and a friend are visiting New York City, both your phones die at 9:00 AM, and you didn't pick a meeting spot. You both just want to end up in the **same place at the same time** today.

Mathematically, *every* pair `(Location, Time)` is an equally valid Nash Equilibrium—there are millions of them! Yet when economist Thomas Schelling ran this experiment with real people, a huge majority wrote down the exact same answer: **Grand Central Terminal at 12:00 noon**!

A **Schelling Focal Point** is an equilibrium that stands out naturally because of shared culture, symmetry, or prominence—allowing people to coordinate smoothly even without talking!

---

## 10. Watch Out! Common Traps

1. **Thinking a Nash Equilibrium is "the best outcome for everyone":** The Prisoner's Dilemma proves the opposite! A Nash Equilibrium just means *nobody can improve by switching alone*—it can still trap everyone in a miserable `(3, 3)` outcome instead of `(6, 6)`.
2. **Confusing strict and weak dominance in IEDS:** Eliminating *strictly* dominated strategies always leads to the exact same final set regardless of the order you eliminate them. Eliminating *weakly* dominated strategies can actually give different answers depending on elimination order—be careful!
3. **Thinking EDT and CDT always disagree:** In ordinary decisions where your choice directly causes the result (and isn't confounded by a hidden common cause or super-predictor), $P(s \mid a) = P(s \mid \operatorname{do}(a))$, so EDT and CDT give the **exact same answer**!
4. **Misunderstanding mixed strategies:** You don't pick your mixed-strategy probability to maximize your own direct payoff against a fixed move—you pick it to make your **opponent indifferent** so they have no way to exploit you.

---

## Chapter Takeaways

- **Evidential Decision Theory (EDT)** weights outcomes by $P(s \mid a)$ ("good news"), whereas **Causal Decision Theory (CDT)** uses Pearl's intervention $P(s \mid \operatorname{do}(a))$ ("good causes").
- **The Smoking Lesion** exposes EDT's "managing the news" flaw; **Newcomb's Problem** exposes CDT's "why ain'tcha rich?" dilemma—and **FDT/UDT** hints at resolving both by reasoning over decision algorithms.
- In **Game Theory**, **strictly dominated** strategies can be pruned step by step via **IEDS**, and **Nash Equilibria** capture stable points where no player wants to switch unilaterally (as seen in the **Prisoner's Dilemma**, **Stag Hunt**, and **Chicken**).
- When no pure equilibrium exists, **Mixed-Strategy Nash Equilibria** are found by making your opponent indifferent (as in our Soccer Penalty Kick).
- **Subgame Perfect Equilibrium** uses backward induction on extensive-form trees to weed out non-credible threats.
- **Mechanism Design** (like the **Vickrey second-price auction**) engineers rules where honesty is a weakly dominant strategy; **Tragedy of the Commons** and **Schelling Focal Points** show how group dilemmas break down or coordinate in the wild.

**Next up (Chapter 14):** We now hold the complete gold standard of rational choice—Expected Utility, Bayes, Causality, and Game Theory. In our final Decision Theory chapter, we turn the mirror on *real human brains*: why smart people break VNM axioms on simple puzzles, how to bet over repeated rounds without going broke, and how to measure whether your own probabilities are genuinely calibrated!
