# Chapter 11: Utility and Expected Utility — How to Choose When the Future Is Uncertain

> **The Big Question:** If a coin-flip game has an *infinite* average dollar payout, why wouldn't you pay even \$100 to play it—and how can math capture what actually matters to *you*?

- **Reading time:** ~14 minutes
- **What you need first:** Probability and Expected Value ($\mathbb{E}[X]$ from Chapter 3), plus basic square roots and percentages.

---

## 1. The Contest Bonus Puzzle

Imagine you just won \$100 in your school's coding contest. As you walk off the stage, the organizer smiles and makes you a one-time offer:

- **Option A:** Walk home right now with your guaranteed **\$100**.
- **Option B:** Hand back the \$100 and flip a fair coin. Heads pays **\$220**; Tails pays **\$0**.

Wait a second. From Chapter 3, you can compute the average dollar value of Option B in two seconds:

$$\mathbb{E}[\text{Option B}] = 0.5 \times 220 + 0.5 \times 0 = 110 + 0 = 110 \text{ dollars}$$

Option B pays **\$110 on average**, which beats \$100! Yet most sharp, level-headed people—maybe including you—would gladly take the guaranteed \$100 and walk away.

Does that mean they are bad at math? Not at all. It means **maximizing average dollars is not the whole story of making good decisions**. Welcome to **Decision Theory**—the third and final pillar of our thinking engine.

In Part I, Probability answered: *"What should I believe?"*
In Part II, Causal Inference answered: *"What will actually happen if I intervene?"*
Now, in Part III, Decision Theory answers: *"Given what I believe and what my actions cause, **what should I do?**"*

---

## 2. The Anatomy of a Decision

Every decision under uncertainty—whether it is packing an umbrella, choosing a high school elective, or running a school fundraiser—is built from the same four ingredients:

1. **Actions ($a \in \mathcal{A}$):** The choices under your control. (The fancy script $\mathcal{A}$ simply means the set of all actions available to you.)
2. **States of the World ($s \in \mathcal{S}$):** The uncertain things outside your control that affect how your choice turns out—like tomorrow's weather, or whether a game server crashes.
3. **Outcomes ($o$):** What actually happens when you pick action $a$ and nature lands in state $s$. Mathematicians sometimes write $o = f(a, s)$.
4. **Payoffs:** A score measuring how good or bad each outcome is (often in dollars first, and soon in *utility*).

Let's put these four pieces into a concrete example: **Your School Sports Day Stand**. You can set up one booth for the afternoon, and your net profit depends on the weather:

| Your Action ($a \in \mathcal{A}$) | Sunny ($s_1$) | Cloudy ($s_2$) | Rainy ($s_3$) |
| :--- | :---: | :---: | :---: |
| **Sell Cold Lemonade** | \$180 | \$60 | -\$30 |
| **Sell Hot Cocoa** | \$45 | \$105 | \$150 |
| **Sell Both (Mixed Stand)** | \$105 | \$90 | \$75 |

This grid is called a **payoff table** (or **decision matrix**). Notice the trade-off:
- **Lemonade** makes a killing on a hot sunny day (\$180), but loses \$30 on spoiled supplies if it rains.
- **Hot Cocoa** thrives in the rain (\$150), and still does okay when cloudy (\$105).
- **Both** splits your space and supplies, giving steady middle-of-the-road profits no matter what.

Which booth should you run? It depends on **how much you know about the states**.

---

## 3. Three Worlds: Certainty, Complete Ignorance, and Risk

Decision theorists divide problems into three worlds based on what you know about the states $s \in \mathcal{S}$:

### World 1: Decisions Under Certainty
You know *for sure* which state will happen. If you know Saturday is Sunny, scan down the Sunny column and pick the biggest number: **Lemonade (\$180)**. Easy!

### World 2: Decisions Under Complete Ignorance
What if the weather app is down, you just moved to a new planet, and you genuinely have **zero probabilities** for Sunny, Cloudy, or Rainy? Without probabilities, you cannot compute an average—so thinkers invented four classic rules, each reflecting a different personality:

1. **Maximax (The Optimist):** Look at the *best* payoff each action could possibly give, and pick the biggest of those bests ("maximize the maximum").
   - Lemonade best: **\$180**
   - Hot Cocoa best: \$150
   - Both best: \$105
   - **Winner:** **Lemonade** (\$180).

2. **Maximin (The Cautious Realist / Wald's Rule):** Look at the *worst* payoff each action could possibly suffer, and pick the action whose worst case is least painful ("maximize the minimum").
   - Lemonade worst: -\$30
   - Hot Cocoa worst: \$45
   - Both worst: **\$75**
   - **Winner:** **Both (Mixed Stand)** (\$75).

3. **Minimax Regret (The "No Kick-Yourself" Rule / Savage's Rule):** Imagine the day ends and you look back wishing you had chosen differently. Your **regret** in any state is:
   $$\text{Regret}(a, s) = (\text{best payoff possible in state } s) - (\text{payoff you got from } a \text{ in state } s)$$
   Let's build the exact **Regret Table** column by column:
   - In **Sunny**, the best possible profit is \$180. Regrets: Lemonade $= 180 - 180 = 0$; Hot Cocoa $= 180 - 45 = 135$; Both $= 180 - 105 = 75$.
   - In **Cloudy**, the best possible profit is \$105. Regrets: Lemonade $= 105 - 60 = 45$; Hot Cocoa $= 105 - 105 = 0$; Both $= 105 - 90 = 15$.
   - In **Rainy**, the best possible profit is \$150. Regrets: Lemonade $= 150 - (-30) = 180$; Hot Cocoa $= 150 - 150 = 0$; Both $= 150 - 75 = 75$.

   | Your Action | Regret if Sunny | Regret if Cloudy | Regret if Rainy | **Worst (Max) Regret** |
   | :--- | :---: | :---: | :---: | :---: |
   | **Sell Cold Lemonade** | \$0 | \$45 | \$180 | \$180 |
   | **Sell Hot Cocoa** | \$135 | \$0 | \$0 | \$135 |
   | **Sell Both (Mixed)** | \$75 | \$15 | \$75 | **\$75** |

   Now **minimize your maximum regret**: **Both (Mixed Stand)** caps your worst hindsight regret at \$75.

4. **Laplace's Principle of Insufficient Reason:** If you truly have no reason to favor one state over another, treat all three states as equally likely ($1/3$ each) and compute the plain average:
   - Lemonade: $(180 + 60 + (-30)) / 3 = 210 / 3 = 70$ (**\$70**)
   - Hot Cocoa: $(45 + 105 + 150) / 3 = 300 / 3 = 100$ (**\$100**)
   - Both: $(105 + 90 + 75) / 3 = 270 / 3 = 90$ (**\$90**)
   - **Winner:** **Hot Cocoa** (\$100).

Notice something remarkable: **the exact same table recommends three different booths** depending on your rule!
- Maximax picks **Lemonade**.
- Maximin and Minimax Regret pick **Both**.
- Laplace picks **Hot Cocoa**.

### World 3: Decisions Under Risk
In real life, we almost never live in *complete* ignorance. You check the weather forecast and see: $P(\text{Sunny}) = 0.6$, $P(\text{Cloudy}) = 0.2$, $P(\text{Rainy}) = 0.2$. Once you have probabilities $P(s)$ for the states, you are making a **decision under risk**.

The first instinct is to maximize **Expected Monetary Value (EMV)**—the weighted average dollar payoff:

- $\text{EMV}(\text{Lemonade}) = 0.6(180) + 0.2(60) + 0.2(-30) = 108 + 12 - 6 = 114$ (that is, **\$114**)
- $\text{EMV}(\text{Hot Cocoa}) = 0.6(45) + 0.2(105) + 0.2(150) = 27 + 21 + 30 = 78$ (**\$78**)
- $\text{EMV}(\text{Both}) = 0.6(105) + 0.2(90) + 0.2(75) = 63 + 18 + 15 = 96$ (**\$96**)

EMV crowns **Lemonade (\$114)**. For small, repeatable everyday bets, EMV works nicely. But in 1738, a mathematician named Daniel Bernoulli discovered a coin-flip game that shattered EMV completely.

---

## 4. The St. Petersburg Paradox: When EMV Explodes

Welcome to the St. Petersburg Casino! Here are the rules of the game:

1. You pay an entry fee to play once.
2. The dealer flips a fair coin repeatedly until **Heads** appears for the first time.
3. If the first Heads appears on toss $k$, the casino pays you $2^k$ dollars:
   - Heads on toss 1 (prob $1/2$): win **\$2**
   - Tails, then Heads on toss 2 (prob $1/4$): win **\$4**
   - Tails, Tails, Heads on toss 3 (prob $1/8$): win **\$8**
   - First Heads on toss $k$ (prob $1/2^k$): win **$2^k$ dollars**

Let's calculate the **Expected Monetary Value** of playing this game:

$$\text{EMV} = \frac{1}{2}(2) + \frac{1}{4}(4) + \frac{1}{8}(8) + \frac{1}{16}(16) + \cdots = 1 + 1 + 1 + 1 + \cdots = \infty$$

Every single term equals $1$, and there are infinitely many terms! The average dollar payout is **literally infinity**.

> **Pause & Predict 1:** If someone offered to let you play the St. Petersburg game once for an entry fee of **\$10,000**, EMV says you should jump at the chance (since $\infty > 10{,}000$). Would *you* pay \$10,000 to play? What is the most you'd actually pay, and why?
>
> <details>
> <summary>Check your thinking</summary>
>
> Almost nobody would pay \$10,000—most people wouldn't even pay \$20! Why? Look at the odds:
> - There is a **50%** chance you win only \$2.
> - There is a **75%** chance ($1/2 + 1/4$) you win \$4 or less.
> - There is a **93.75%** chance you win \$16 or less!
>
> The "infinite" average comes entirely from astronomically tiny probabilities of unimaginably huge prizes (like a 1-in-a-billion chance of winning \$2 billion). Even if the casino really had infinite money, winning \$2 billion instead of \$1 billion does *not* make your life twice as happy—whereas losing \$10,000 right now would sting enormously.
>
> </details>

---

## 5. Utility and Diminishing Marginal Utility

Daniel Bernoulli's breakthrough solution to the St. Petersburg Paradox was deceptively simple: **dollars are not the same thing as value to you**.

Think about eating slices of pizza when you are starving:
- The **1st slice** is glorious.
- The **2nd slice** is still great.
- The **5th slice** is barely enjoyable.
- The **9th slice** makes you feel sick.

Money works the same way (minus the stomachache). Going from \$0 to \$100 buys your favorite headphones or a bike repair—a huge jump in happiness. Going from \$1,000,000 to \$1,000,100 barely moves the needle.

Economists and decision theorists call this **diminishing marginal utility**: each *additional* dollar adds less personal value than the dollar before it.

To capture this mathematically, we assign every outcome $o$ a personal happiness or preference score called its **utility**, written $U(o)$ (sometimes informally called "utils"). Instead of maximizing Expected Monetary Value, rational decision-makers maximize **Expected Utility**:

$$\text{EU}(a) = \sum_{s \in \mathcal{S}} P(s)\, U(f(a, s))$$

### Solving the St. Petersburg Paradox with Utility
Suppose your utility for receiving $w$ dollars is the square root of the amount: $U(w) = \sqrt{w}$. Notice how $\sqrt{w}$ grows more slowly as $w$ gets larger:
- Going from \$0 to \$100 gives $\sqrt{100} - \sqrt{0} = 10$ utils.
- Going from \$100 to \$200 gives $\sqrt{200} - \sqrt{100} \approx 14.14 - 10 = 4.14$ utils (less than half as much boost!).

Now let's plug $U(w) = \sqrt{w}$ into the St. Petersburg game (starting from \$0) and watch what happens to each toss's contribution:
- Toss 1 (prob $1/2$, prize \$2): $\frac{1}{2}\sqrt{2} \approx 0.71$ utils
- Toss 2 (prob $1/4$, prize \$4): $\frac{1}{4}\sqrt{4} = 0.50$ utils
- Toss 3 (prob $1/8$, prize \$8): $\frac{1}{8}\sqrt{8} \approx 0.35$ utils
- Toss 4 (prob $1/16$, prize \$16): $\frac{1}{16}\sqrt{16} = 0.25$ utils

$$\text{EU} \approx 0.71 + 0.50 + 0.35 + 0.25 + \cdots$$

Instead of staying stuck at $1 + 1 + 1 + \cdots$ forever, **each term shrinks by nearly 30%** (multiplied by $\approx 0.707$ every toss)! Because the pieces keep getting smaller fast enough, the infinite sum adds up to a calm, finite total: **$\text{EU} \approx 2.4142$ utils**!

How many *guaranteed* dollars give the exact same $2.4142$ utils? Square it:

$$(2.4142)^2 \approx 5.83 \text{ dollars}$$

**Boom!** The infinite paradox collapses to **\$5.83**! (With logarithmic utility $U(w) = \log_2(w)$, it collapses even further to **\$4.00**!) Suddenly the math matches human common sense!

> **Level-Up Math (Optional Deep Dive): Exact Infinite-Series Solution for St. Petersburg**
>
> For $U(w) = \sqrt{w}$, the expected utility is an infinite **geometric series** with ratio $r = \frac{\sqrt{2}}{2} \approx 0.7071 < 1$:
>
> $$\text{EU} = \sum_{k=1}^{\infty} \frac{1}{2^k} \sqrt{2^k} = \sum_{k=1}^{\infty} \left(\frac{\sqrt{2}}{2}\right)^k = \frac{r}{1 - r} = \frac{\sqrt{2}/2}{1 - \sqrt{2}/2} = \frac{\sqrt{2}}{2 - \sqrt{2}} = \sqrt{2} + 1 \approx 2.4142$$
>
> Squaring gives the exact certainty equivalent: $(\sqrt{2} + 1)^2 = 3 + 2\sqrt{2} \approx 5.83$ dollars.
>
> Similarly, for logarithmic utility $U(w) = \log_2(w)$, since $\log_2(2^k) = k$, we get $\text{EU} = \sum_{k=1}^{\infty} \frac{k}{2^k} = 2$ utils, giving a certainty equivalent of $2^2 = 4$ dollars (**\$4.00**).

---

## 6. Risk Aversion, Certainty Equivalent, and Risk Premium

The *shape* of your utility curve $U(w)$ tells the entire story of how you feel about risk:

```text
  Utility U(w)                  Utility U(w)                  Utility U(w)
      |      _______                |        /                    |        /
      |   .-'                       |      /                      |       /
      | .'   Concave                |    /   Linear               |     .' Convex
      |/     (bends down)           |  /     (straight)           |__.-' (bends up)
      +-------------> Wealth        +-------------> Wealth        +-------------> Wealth
       RISK-AVERSE                   RISK-NEUTRAL                  RISK-SEEKING
```

Let's test all three curves on one concrete gamble so you can see every number clearly.

### Worked Example: The 50/50 Wealth Gamble
Suppose a gamble leaves you with **\$100** (50% chance) or **\$400** (50% chance).

- First, compute the **Expected Monetary Value (EMV)**:
  $$\text{EMV} = 0.5(100) + 0.5(400) = 50 + 200 = 250 \text{ dollars}$$

Now let's evaluate this exact same gamble for a **risk-averse** player with $U(w) = \sqrt{w}$:

1. **Compute Expected Utility ($\text{EU}$):**
   $$\text{EU} = 0.5\sqrt{100} + 0.5\sqrt{400} = 0.5(10) + 0.5(20) = 5 + 10 = 15 \text{ utils}$$
2. **Compare with the utility of getting the average (\$250) for sure:**
   $$U(\text{EMV}) = \sqrt{250} \approx 15.811 \text{ utils}$$
   Notice that $15.811 > 15$! Getting \$250 for sure beats the 50/50 gamble with an average of \$250.
3. **Find the Certainty Equivalent ($\text{CE}$):**
   The **certainty equivalent** is the *guaranteed* dollar amount $w_{\text{CE}}$ that makes you just as happy as the gamble—meaning $U(w_{\text{CE}}) = \text{EU}$:
   $$\sqrt{w_{\text{CE}}} = 15 \implies w_{\text{CE}} = 15^2 = 225 \text{ dollars}$$
   To this player, the risky 50/50 gamble between \$100 and \$400 feels *identically valuable* to receiving **\$225 guaranteed**.
4. **Find the Risk Premium ($\text{RP}$):**
   The **risk premium** is how many average dollars you are willing to give up to escape the risk:
   $$\text{RP} = \text{EMV} - \text{CE} = 250 - 225 = 25 \text{ dollars}$$

Now compare all three risk attitudes on the exact same 50/50 gamble (\$100 or \$400, with $\text{EMV} = 250$ dollars):

| Risk Attitude | Curve Shape | Example $U(w)$ | $\text{EU}$ of Gamble | Certainty Equivalent ($\text{CE}$) | Risk Premium ($\text{EMV} - \text{CE}$) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Risk-Averse** | Concave (bends down) | $\sqrt{w}$ | $15$ | **\$225.00** ($< \text{EMV}$) | **+\$25.00** (pays to avoid risk) |
| **Risk-Neutral** | Linear (straight line) | $w$ | $250$ | **\$250.00** ($= \text{EMV}$) | **\$0.00** (cares only about average) |
| **Risk-Seeking** | Convex (bends up) | $w^2$ | $85{,}000$ | **\$291.55** ($> \text{EMV}$) | **-\$41.55** (pays *for* the thrill of risk) |

*(Quick check for Risk-Seeking: $0.5(100^2) + 0.5(400^2) = 0.5(10{,}000) + 0.5(160{,}000) = 5{,}000 + 80{,}000 = 85{,}000$, and $\sqrt{85{,}000} \approx 291.55$.)*

> **Pause & Predict 2 (Why Insurance Exists!):** Suppose you have \$400 in total savings and belongings, including a \$300 bicycle. There is a **10% chance** your bike gets stolen this year (dropping your wealth to \$100), and a **90% chance** it stays safe (wealth remains \$400). Your utility is $U(w) = \sqrt{w}$.
> 1. What is your Certainty Equivalent *without* insurance?
> 2. A bike insurance company (which insures thousands of bikes, so it acts risk-neutral) offers full replacement insurance for **\$35**. Is this a win-win deal for *both* you and the insurance company?
>
> <details>
> <summary>Check your thinking</summary>
>
> 1. **Without insurance:**
>    $$\text{EU}_{\text{no ins}} = 0.9\sqrt{400} + 0.1\sqrt{100} = 0.9(20) + 0.1(10) = 18 + 1 = 19 \text{ utils}$$
>    Squaring gives your Certainty Equivalent: $\text{CE} = 19^2 = 361$ (**\$361**). That means you are willing to pay up to $400 - 361 = 39$ (**\$39**) for full peace of mind!
> 2. **With \$35 insurance:**
>    - **For you:** You pay \$35 and guarantee your wealth stays at $400 - 35 = 365$ (**\$365**, since if the bike is stolen, they replace it). Your utility is $\sqrt{365} \approx 19.105 > 19$! You are strictly happier!
>    - **For the insurer:** Their expected payout is $0.10 \times 300 = 30$ (**\$30**). Charging \$35 earns them $35 - 30 = 5$ (**\$5**) average profit per bike!
>
> That is the secret of insurance: **risk aversion creates a win-win gap** between what a risk-averse person will pay (\$39) and the true average loss (\$30).
>
> </details>

---

## 7. Why Expected Utility? The VNM Axioms & Savage's Extension

A sharp thinker should ask a skeptical question right now: *"Hold on! Who says maximizing expected utility is the 'right' rule? Couldn't I use some other formula, like median utility or squared probability?"*

In 1944, mathematician John von Neumann and economist Oskar Morgenstern answered with one of the crown jewels of 20th-century math. They proved that **you don't have to assume expected utility at all**. You only need your preferences over gambles (which they called **lotteries**) to satisfy four simple rules of basic consistency!

Write $A \succ B$ to mean "you strictly prefer lottery $A$ to lottery $B$," $A \sim B$ to mean "you are indifferent / like them equally" (note: here $\sim$ means preference indifference, not "distributed as" from Part I!), and $A \succeq B$ to mean "you like $A$ at least as much as $B$."

1. **Completeness:** For any two lotteries $A$ and $B$, you can compare them: either $A \succeq B$, or $B \succeq A$, or both ($A \sim B$). You don't freeze up forever refusing to rank them.
2. **Transitivity:** Your preferences don't go in circles. If $A \succeq B$ and $B \succeq C$, then $A \succeq C$.
   - *Why it matters:* If you prefer Apple $\succ$ Banana $\succ$ Cookie $\succ$ Apple, a clever trickster can turn you into a **money pump**—charging you \$1 to trade your Cookie for a Banana, \$1 to trade Banana for Apple, and \$1 to trade Apple back for Cookie, draining your wallet forever while leaving you with the same snack!
3. **Continuity:** No single outcome is infinitely good or infinitely bad. If $A \succ B \succ C$, then there exists *some* probability $p \in (0, 1)$ where a lottery giving $A$ with chance $p$ and $C$ with chance $1 - p$ feels just as good as getting $B$ for sure.
   - *(Think of a tiny chance of stubbing your toe on the way to getting a free scoop of ice cream—you'd still cross the street if the risk $1-p$ is small enough.)*
4. **Independence (Substitution):** If you prefer $A$ over $B$, then mixing *both* with the exact same third lottery $C$ at the same probability $p$ shouldn't flip your preference. In other words, if $A \succ B$, then for any $p \in (0, 1]$ and any $C$:
   $$\text{"}p\text{ chance of } A,\; (1-p)\text{ chance of } C\text{"} \;\succ\; \text{"}p\text{ chance of } B,\; (1-p)\text{ chance of } C\text{"}$$
   Why? Because in the $(1-p)$ world where $C$ happens, both options are *identical*, so the only world that matters is the $p$ world where $A$ faces off against $B$!

> **Level-Up Math (Optional Deep Dive): The Von Neumann-Morgenstern (VNM) Representation Theorem**
>
> **Theorem (Von Neumann & Morgenstern, 1944):** Let $\mathcal{L}$ be the set of lotteries over a finite set of outcomes $\mathcal{O}$. A preference relation $\succeq$ on $\mathcal{L}$ satisfies **Completeness**, **Transitivity**, **Continuity**, and **Independence** *if and only if* there exists a utility function $U : \mathcal{O} \to \mathbb{R}$ such that for all lotteries $L_1, L_2 \in \mathcal{L}$:
>
> $$L_1 \succeq L_2 \iff \mathbb{E}_{L_1}[U(o)] \ge \mathbb{E}_{L_2}[U(o)]$$
>
> Furthermore, $U$ is **unique up to a positive affine transformation**: another function $V(o)$ represents the exact same preferences if and only if
>
> $$V(o) = \alpha\, U(o) + \beta \quad \text{for constants } \alpha > 0 \text{ and } \beta \in \mathbb{R}.$$
>
> **Temperature analogy:** Think of Celsius vs. Fahrenheit ($F = 1.8\, C + 32$). Doubling all utility numbers and adding 100 doesn't change any decision—just as switching from Celsius to Fahrenheit doesn't change which day is hotter! Notice also that **Jensen's Inequality** guarantees that for a strictly concave $U$, $U(\mathbb{E}[W]) > \mathbb{E}[U(W)]$ for any non-degenerate gamble $W$, which is why concavity and risk aversion are mathematically identical.

### Savage's Subjective Expected Utility (When Coins Aren't Involved)
There was just one catch with VNM: it assumed objective, known probabilities (like fair coins or loaded dice). What about real-world events like *"Will my robotics team qualify for finals?"* or *"Will it rain on Saturday?"*—where there is no dice label printed on the universe?

In 1954, Leonard Savage extended VNM to **Subjective Expected Utility (SEU)**. He showed that if your choices over real-world actions obey a similar list of consistency rules (especially the **Sure-Thing Principle**, Savage's version of Independence), then you act *as if* you hold BOTH:
1. A personal **subjective probability distribution** $P(s)$ over states of the world (your degrees of belief), AND
2. A personal **utility function** $U(o)$ over outcomes,

and choose the action maximizing $\text{SEU}(a) = \sum_{s \in \mathcal{S}} P(s)\, U(f(a, s))$. Probability theory and decision theory lock together like puzzle pieces!

---

## 8. Decision Trees and Backward Induction ("Folding Back")

Real decisions often unfold in **stages**: you make a choice, see what happens, and then make a *second* choice! To map multi-stage choices without losing track, we draw a **decision tree** using three standard shapes:
- **Square / Rectangle (`[...]`):** A **decision node** — *you* choose a branch.
- **Circle / Rounded box (`((...))`):** A **chance node** — *nature* rolls the dice (branches have probabilities summing to 1).
- **End leaf:** A **terminal outcome** — final net payoff (or utility).

### Worked Example: Launching a Custom Sticker Shop
You want to earn money before summer break. You have two initial choices:
1. **Sell Plain Notebooks:** Safe and simple. Guaranteed **\$20** net profit.
2. **Design Custom Stickers:** Costs **\$30** upfront to print 10 prototype packs and test demand at school.
   - There is a **60% chance** the prototype is a **Hit** and a **40% chance** it is **Meh**.
   - *After* seeing whether the prototype is a Hit or Meh, you make a **second decision**:
     - **Stop Now:** Walk away (your final net profit is **-\$30**, the upfront design cost).
     - **Order a Big Batch:**
       - If the prototype was a **Hit**: 80% chance you Sell Out (**+\$150** final net profit), 20% chance of Slow Sales (**+\$50** final net profit).
       - If the prototype was **Meh**: 20% chance of a Surprise Hit (**+\$100** final net profit), 80% chance of a Flop (**-\$80** final net profit).

*(All terminal numbers already include the \$30 design cost and any printing costs, so they are true final net profits!)*

```mermaid
flowchart LR
    D1["Decision 1: Start"] -->|"Plain Notebooks"| T1["+$20"]
    D1 -->|"Design Stickers (-$30)"| C1(("Test Prototype"))
    C1 -->|"Hit (0.6)"| D2["Decision 2A: After Hit"]
    C1 -->|"Meh (0.4)"| D3["Decision 2B: After Meh"]
    D2 -->|"Order Big Batch"| C2(("Hit Sales"))
    D2 -->|"Stop Now"| T2["-$30"]
    C2 -->|"Sell Out (0.8)"| T3["+$150"]
    C2 -->|"Slow (0.2)"| T4["+$50"]
    D3 -->|"Order Big Batch"| C3(("Meh Sales"))
    D3 -->|"Stop Now"| T5["-$30"]
    C3 -->|"Surprise Hit (0.2)"| T6["+$100"]
    C3 -->|"Flop (0.8)"| T7["-$80"]
```

How do we solve a decision tree? Using **Backward Induction** (also called **folding back**): start at the **rightmost leaves** and work backward toward the start!
- At every **chance node**, take the **expected value** (weighted average).
- At every **decision node**, take the **maximum** (pick the best branch and prune the rest).

Let's fold back step by step (assuming risk-neutral dollars for clarity):

**Step 1: Evaluate the rightmost chance nodes (`Hit Sales` and `Meh Sales`).**
- `Hit Sales`:
  $$\text{EMV} = 0.8(150) + 0.2(50) = 120 + 10 = 130 \text{ dollars}$$
- `Meh Sales`:
  $$\text{EMV} = 0.2(100) + 0.8(-80) = 20 - 64 = -44 \text{ dollars}$$

**Step 2: Solve the second-stage decision nodes (`Decision 2A` and `Decision 2B`).**
- At `Decision 2A` (after a **Hit**): compare **Order Big Batch** (\$130) vs. **Stop Now** (-\$30).
  - Best choice: **Order Big Batch**, worth **\$130**.
- At `Decision 2B` (after **Meh**): compare **Order Big Batch** (-\$44) vs. **Stop Now** (-\$30).
  - Best choice: **Stop Now**, worth **-\$30**. (Stopping saves you from losing an extra \$14 on average!)

**Step 3: Evaluate the prototype chance node (`Test Prototype`).**
Now that we know our smart future move in *both* worlds:
$$\text{EMV}(\text{Design Stickers}) = 0.6(130) + 0.4(-30) = 78 - 12 = 66 \text{ dollars}$$

**Step 4: Solve the starting decision (`Decision 1`).**
Compare **Design Stickers** (\$66) vs. **Plain Notebooks** (\$20).
- **Optimal Strategy (a complete contingency plan!):** Choose **Design Stickers**. If the prototype is a Hit, **Order a Big Batch**; if it is Meh, **Stop Now**. Expected profit: **\$66**!

Notice the hidden magic of the prototype: the *option to stop* when things look Meh protects you from the -\$44 trap!

> **Pause & Predict 3:** Suppose printing a Big Batch after a **Hit** actually gives \$100 on Sell Out (80%) and \$0 on Slow Sales (20%), while everything else in the Sticker Shop tree stays identical. Re-fold the tree! Should you still Design Stickers instead of selling Plain Notebooks (\$20)?
>
> <details>
> <summary>Check your thinking</summary>
>
> Let's fold back step by step:
> 1. New `Hit Sales` EMV: $0.8(100) + 0.2(0) = 80$ (**\$80**).
> 2. At `Decision 2A` (after Hit): \$80 (Big Batch) beats -\$30 (Stop Now), so this node is worth **\$80**.
> 3. At `Decision 2B` (after Meh): unchanged, Stop Now gives **-\$30**.
> 4. `Test Prototype` EMV: $0.6(80) + 0.4(-30) = 48 - 12 = 36$ (**\$36**).
> 5. At `Decision 1`: \$36 (Design Stickers) still beats \$20 (Plain Notebooks)! So yes—Design Stickers is still the stronger choice.
>
> </details>

---

## 9. Watch Out! Common Traps

1. **Resulting (Outcome Bias):** Judging a *decision* solely by how it turned out. If someone offers you \$100 if a fair six-sided die rolls 1 through 5 (an 83.3% chance!) and \$0 on a 6, and it rolls a 6, you did **not** make a bad decision—you made a great decision and got unlucky. Good process beats lucky outcomes over a lifetime.
2. **Treating utility numbers like literal ratios:** Because VNM utility is only unique up to $V = \alpha U + \beta$, saying "20 utils is twice as happy as 10 utils" is meaningless! Add 100 to every utility and the numbers become 120 and 110—same preferences, totally different ratio. Only *comparisons of differences* (and expected utility rankings) matter.
3. **Thinking risk aversion means "never take risks":** Even a concave utility player happily takes risks when the upside is large enough to beat their risk premium (for instance, risking \$5 for a 50% chance at \$100!).
4. **Using Maximin blindly:** If you literally maximized your worst-case outcome everywhere in life, you would never ride a bike, join a team, or raise your hand in class. Maximin makes sense when the worst case is catastrophic or when playing against a hostile opponent—not for ordinary everyday choices.

---

## Chapter Takeaways

- Every decision consists of **actions** ($a \in \mathcal{A}$), **states** ($s \in \mathcal{S}$), **outcomes**, and **payoffs**.
- Under **complete ignorance**, Maximax, Maximin, Minimax Regret, and Laplace can disagree; under **risk**, probabilities let us weigh outcomes.
- The **St. Petersburg Paradox** shows why **Expected Monetary Value (EMV)** fails for huge stakes: money has **diminishing marginal utility**.
- **Risk aversion** corresponds to a concave utility curve $U(w)$, where **Certainty Equivalent** $\text{CE} < \text{EMV}$ and **Risk Premium** $\text{RP} = \text{EMV} - \text{CE} > 0$.
- The **VNM Representation Theorem** proves that four basic consistency axioms (Completeness, Transitivity, Continuity, Independence) guarantee your choices match **Expected Utility maximization**; **Savage's SEU** extends this to subjective beliefs.
- Multi-stage decisions are solved by drawing a **decision tree** and applying **backward induction** (averaging at chance nodes, maximizing at decision nodes).

**Next up (Chapter 12):** In the Sticker Shop tree, testing a prototype gave us valuable information before committing to a Big Batch. How do we calculate the exact dollar value of *buying* information before we decide—and how do we balance exploring new choices against exploiting what already works? Let's find out!
