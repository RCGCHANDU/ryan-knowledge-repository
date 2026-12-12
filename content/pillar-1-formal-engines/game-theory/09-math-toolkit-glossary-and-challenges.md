# Level 9: Ryan's Zero-Fear Math Toolkit, A–Z Glossary & Grand Mastery Arena

> **Your All-in-One Reference & Boss Battle Guide**
> - **Use Part A** whenever a formula in Levels 1–8 feels rusty (every tool explained in 60 seconds with friendly examples!).
> - **Use Part B** as your instant plain-English dictionary of **58 essential Game Theory terms** (A to Z, with exact Level links!).
> - **Use Part C** to test your complete mastery across **16 Scenario Challenges** (2 per Level across Levels 1–8!) with hidden step-by-step solutions.
> - **Navigation:** [Start Here Roadmap](./00-START-HERE-roadmap.md) | [Level 1](./01-foundations-and-normal-form.md) | [Level 2](./02-mixed-strategies-and-minimax.md) | [Level 3](./03-dynamic-games-and-trees.md) | [Level 4](./04-repeated-games-and-evolution.md) | [Level 5](./05-secrets-signals-and-bayes.md) | [Level 6](./06-mechanism-design-auctions-voting.md) | [Level 7](./07-cooperative-games-and-coalitions.md) | [Level 8](./08-behavioral-algorithmic-and-frontiers.md) | [Interactive Playground](./playground.html)

---

# Part A: Ryan's Zero-Fear Math Toolkit

You only need **7 bite-sized math tools** to conquer ALL of game theory. Here is every single one — zero scary textbook walls!

---

## Tool 1: Reading a 2x2 Payoff Table (Used in Levels 1, 2, 4, 8)
Every cell holds a pair of numbers: (**Row Player's score**, **Column Player's score**).
- **Row Player (you!)** picks a **row** and looks at the **FIRST** number.
- **Column Player (rival)** picks a **column** and looks at the **SECOND** number.

| Ryan (Row) \ Maya (Col) | Pizza | Tacos |
| :--- | :---: | :---: |
| **Pizza** | (**3**, **3**) | (**0**, **2**) |
| **Tacos** | (**2**, **0**) | (**1**, **1**) |

**How to find Best Responses in 5 seconds:**
1. Freeze Maya's column at **Pizza**: compare Ryan's FIRST numbers (`3` vs `2`). Best for Ryan: **Pizza**!
2. Freeze Maya's column at **Tacos**: compare Ryan's FIRST numbers (`0` vs `1`). Best for Ryan: **Tacos**!
3. Freeze Ryan's row at **Pizza**: compare Maya's SECOND numbers (`3` vs `2`). Best for Maya: **Pizza**!
4. Freeze Ryan's row at **Tacos**: compare Maya's SECOND numbers (`0` vs `1`). Best for Maya: **Tacos**!

Any cell where **BOTH** players picked their best response is a **Pure Nash Equilibrium** — here, **(Pizza, Pizza)** and **(Tacos, Tacos)**!

---

## Tool 2: Fractions & Expected Value (Used in Levels 2, 4, 5, 6, 8)
**Expected Value ($EV$)** is simply your **average score if you played the same chance game 100 times**.

$$\text{Expected Value} = (\text{Chance}_1 \times \text{Score}_1) + (\text{Chance}_2 \times \text{Score}_2) + \dots$$

**Worked Example:** A game spinner lands on **20 points** with probability $\frac{1}{4}$ (25%) and **4 points** with probability $\frac{3}{4}$ (75%).
$$EV = \left(\frac{1}{4} \times 20\right) + \left(\frac{3}{4} \times 4\right) = 5 + 3 = \mathbf{8\text{ points}}$$

Think of it out of 100 spins: 25 spins give 20 points ($500$) and 75 spins give 4 points ($300$). Total $= 800 \div 100 = 8$ points per spin!

---

## Tool 3: Solving 1-Variable Indifference Equations (Used in Levels 2, 4)
To find a **Mixed-Strategy Nash Equilibrium**, set the two expected payoffs equal and solve for the probability $q$ (remember: the two probabilities always add up to $1$, so the other move has probability $1 - q$).

**Worked Example:** Suppose Maya plays Left with probability $q$ and Right with probability $1 - q$. Your expected payoffs are:
- Play **Up:** $4q + 0(1 - q) = 4q$
- Play **Down:** $1q + 3(1 - q) = q + 3 - 3q = 3 - 2q$

Set them equal so you're **indifferent** between Up and Down:
$$4q = 3 - 2q$$
Add $2q$ to both sides:
$$6q = 3 \implies q = \frac{3}{6} = \mathbf{\frac{1}{2}}$$

**Sanity Check:** Plug $q = \frac{1}{2}$ back in! Up $= 4(\frac{1}{2}) = 2$; Down $= 1(\frac{1}{2}) + 3(\frac{1}{2}) = 0.5 + 1.5 = 2$. Exact match!

---

## Tool 4: Infinite Geometric Series $\frac{1}{1-\delta}$ (Used in Level 4)
In repeated games, a coin earned next round is worth $\delta$ times a coin today (where $0 < \delta < 1$). What is an **endless stream** of $1 + \delta + \delta^2 + \delta^3 + \dots$ worth?

Call the total $S$:
$$S = 1 + \delta + \delta^2 + \delta^3 + \dots$$
Notice everything after the `1` is just $\delta \times S$!
$$S = 1 + \delta S \implies S - \delta S = 1 \implies S(1 - \delta) = 1 \implies S = \mathbf{\frac{1}{1 - \delta}}$$

**Worked Examples:**
- If $\delta = \frac{1}{2}$ (pizza slices cut in half forever): $1 + \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \dots = \frac{1}{1 - 1/2} = \mathbf{2}$.
- If you earn **5 coins** every round forever with $\delta = 0.8$:
  $$\text{Total Value} = 5 \times \frac{1}{1 - 0.8} = 5 \times \frac{1}{0.2} = 5 \times 5 = \mathbf{25\text{ coins!}}$$

---

## Tool 5: Natural-Frequency Bayes' Rule (Used in Level 5)
Don't memorize ugly probability fractions first — **imagine 100 real cases and count!**

**Worked Example:** Out of **100 mystery backpacks**, **10** actually contain a Golden Ticket (10% chance) and **90** are empty. A magic scanner:
- Beeps on **90%** of real tickets ($90\%$ of $10 = \mathbf{9}$ true beeps).
- Accidentally beeps on **10%** of empty backpacks ($10\%$ of $90 = \mathbf{9}$ false alarms).

The scanner beeps on your backpack! What's the chance it really has a Golden Ticket?
- Total backpacks that make the scanner beep $= 9 \text{ (real)} + 9 \text{ (false alarm)} = \mathbf{18}$.
- Fraction of beeps that are real tickets $= \frac{9}{18} = \mathbf{50\%}$! (Not 90%!)

**Official Bayes Formula (same exact math!):**
$$P(\text{Ticket} \mid \text{Beep}) = \frac{P(\text{Beep} \mid \text{Ticket}) \cdot P(\text{Ticket})}{P(\text{Beep})} = \frac{0.9 \times 0.1}{(0.9 \times 0.1) + (0.1 \times 0.9)} = \frac{0.09}{0.18} = 0.50$$

---

## Tool 6: Permutations & Factorials $n!$ (Used in Level 7)
To compute the **Shapley Value** or **Shapley-Shubik Power Index**, we count how many ways $n$ players can arrive in order:

$$n! = n \times (n - 1) \times (n - 2) \times \dots \times 1$$

| Players ($n$) | Formula | Total Arrival Orders ($n!$) |
| :---: | :--- | :---: |
| $2$ | $2 \times 1$ | **$2$** |
| $3$ | $3 \times 2 \times 1$ | **$6$** |
| $4$ | $4 \times 3 \times 2 \times 1$ | **$24$** |
| $5$ | $5 \times 4 \times 3 \times 2 \times 1$ | **$120$** |

**Worked Example:** 4 friends line up for ice cream. There are 4 choices for 1st, 3 remaining for 2nd, 2 for 3rd, and 1 for last $\implies 4 \times 3 \times 2 \times 1 = \mathbf{24}$ possible lines!

---

## Tool 7: Binary Numbers & XOR $\oplus$ (Used in Level 8)
Write each whole number as a sum of powers of 2 ($8, 4, 2, 1$):
- $5 = 4 + 1 = \mathbf{101}_2$
- $7 = 4 + 2 + 1 = \mathbf{111}_2$

**XOR ($\oplus$)** adds each column **without carrying** (same bits $\to 0$, different bits $\to 1$; or even count of `1`s $\to 0$, odd count of `1`s $\to 1$):

```text
    7  =  1 1 1
    5  =  1 0 1
  -------------
  XOR  =  0 1 0   --> 2!
```

**Two Golden Shortcuts:**
- Any number XOR itself cancels to zero: $x \oplus x = 0$.
- Any number XOR zero stays itself: $x \oplus 0 = x$.

---

# Part B: Complete Plain-English A–Z Glossary (58 Key Terms)

| Term | Plain-English Definition | Level |
| :--- | :--- | :---: |
| **Adverse Selection** | When hidden bad quality ("lemons") scares away buyers and drives good items out of a market. | [Level 5](./05-secrets-signals-and-bayes.md) |
| **Algorithmic Game Theory** | The field blending computer science and game theory to study how algorithms, networks, and AIs play games. | [Level 8](./08-behavioral-algorithmic-and-frontiers.md) |
| **Arrow's Impossibility Theorem** | Proof that no ranked voting system with 3+ choices can satisfy all basic fairness axioms without a dictator. | [Level 6](./06-mechanism-design-auctions-voting.md) |
| **Backward Induction** | Solving a multi-step game tree by starting at the final moves and working backward to the start. | [Level 3](./03-dynamic-games-and-trees.md) |
| **Banzhaf Power Index** | Measures a voter's real power by their share of all "swing" situations where leaving turns a win into a loss. | [Level 7](./07-cooperative-games-and-coalitions.md) |
| **Battle of the Sexes** | A classic 2x2 coordination game where both players want to be together, but each prefers a different spot. | [Level 1](./01-foundations-and-normal-form.md) |
| **Bayes' Rule** | The exact math rule for updating your beliefs after seeing a new clue or signal. | [Level 5](./05-secrets-signals-and-bayes.md) |
| **Bayesian Nash Equilibrium (BNE)** | A Nash equilibrium when players have secret "types" and maximize expected payoff using probabilities. | [Level 5](./05-secrets-signals-and-bayes.md) |
| **Bayesian Persuasion** | Influencing a rational decision-maker by cleverly choosing *how informative* a test or signal is. | [Level 5](./05-secrets-signals-and-bayes.md) |
| **Best Response** | Your highest-scoring move given a specific choice (or mix of choices) by the other player(s). | [Level 1](./01-foundations-and-normal-form.md) |
| **Bounded Rationality** | The reality that human brains have limited time and memory, often picking "good enough" (*satisficing*) over perfection. | [Level 8](./08-behavioral-algorithmic-and-frontiers.md) |
| **Braess's Paradox** | The shocking traffic paradox where adding a brand-new shortcut road makes every driver's commute slower. | [Level 1](./01-foundations-and-normal-form.md) |
| **Characteristic Function $v(S)$** | A table giving the total loot (or cost) that every possible team/coalition $S$ can earn on its own. | [Level 7](./07-cooperative-games-and-coalitions.md) |
| **Cheap Talk** | Costless, unverifiable messages that are easy to fake unless both players' goals mostly align. | [Level 5](./05-secrets-signals-and-bayes.md) |
| **Chicken (Hawk-Dove)** | A 2x2 game of nerve where swerving feels weak, but neither player swerving causes a disaster for both. | [Level 1](./01-foundations-and-normal-form.md) |
| **Coarse Correlated Equilibrium (CCE)** | A broad equilibrium reached automatically whenever every player runs a simple No-Regret learning algorithm. | [Level 8](./08-behavioral-algorithmic-and-frontiers.md) |
| **Combinatorial Game Theory** | The study of alternating-turn, zero-luck, perfect-information win/lose games like Nim and Chess endgames. | [Level 8](./08-behavioral-algorithmic-and-frontiers.md) |
| **Common Knowledge** | A fact that everyone knows, everyone knows everyone knows, and so on forever. | [Level 1](./01-foundations-and-normal-form.md) |
| **Condorcet Paradox** | When majority votes cycle endlessly ($A$ beats $B$, $B$ beats $C$, and $C$ beats $A$) even though every voter has logical rankings. | [Level 6](./06-mechanism-design-auctions-voting.md) |
| **Cooperative Game Theory** | The branch where players can sign binding contracts, form teams (coalitions), and divide shared rewards. | [Level 7](./07-cooperative-games-and-coalitions.md) |
| **Core (The Core)** | The set of cooperative team splits where NO subgroup wants to mutiny and break away on its own. | [Level 7](./07-cooperative-games-and-coalitions.md) |
| **Correlated Equilibrium** | A strategy where players obey a shared random signal (like a traffic light) to beat mixed Nash payoffs. | [Level 2](./02-mixed-strategies-and-minimax.md) |
| **Counterfactual Regret Minimization (CFR)** | A tree-based No-Regret learning algorithm that powers superhuman Texas Hold'em Poker AIs like Pluribus. | [Level 8](./08-behavioral-algorithmic-and-frontiers.md) |
| **Credible Threat** | A threat that you would *actually* still want to carry out if the other player called your bluff. | [Level 3](./03-dynamic-games-and-trees.md) |
| **Discount Factor ($\delta$)** | A number from $0$ to $1$ measuring how much you value future rounds (patience or chance the game continues). | [Level 4](./04-repeated-games-and-evolution.md) |
| **Dominant Strategy** | A move that beats (or ties) your other moves no matter what your opponent decides to do. | [Level 1](./01-foundations-and-normal-form.md) |
| **Envy-Free Division** | A way of slicing a cake or prize so that no player wishes they could trade their slice for anyone else's. | [Level 6](./06-mechanism-design-auctions-voting.md) |
| **Evolutionarily Stable Strategy (ESS)** | A strategy that, once adopted by a whole population, cannot be invaded by any rare mutant strategy. | [Level 4](./04-repeated-games-and-evolution.md) |
| **Extensive-Form Game** | A game drawn as a branching decision tree showing who moves when, what they know, and the leaf payoffs. | [Level 3](./03-dynamic-games-and-trees.md) |
| **Folk Theorem** | Proof that in an infinitely repeated game with patient players ($\delta$ near 1), almost any mutually profitable deal can be sustained. | [Level 4](./04-repeated-games-and-evolution.md) |
| **Gale-Shapley (Deferred Acceptance)** | The famous proposal algorithm that ALWAYS creates a stable matching with zero blocking pairs. | [Level 6](./06-mechanism-design-auctions-voting.md) |
| **Gibbard-Satterthwaite Theorem** | Proof that any deterministic, non-dictatorial election with 3+ choices can sometimes be gamed by strategic voting. | [Level 6](./06-mechanism-design-auctions-voting.md) |
| **Grim Trigger** | A strict repeated-game strategy: cooperate until the rival cheats *once*, then defect forever. | [Level 4](./04-repeated-games-and-evolution.md) |
| **Imperfect vs. Incomplete Information** | *Imperfect*: you don't see past moves (hidden cards); *Incomplete*: you don't know another player's payoffs/type. | [Level 5](./05-secrets-signals-and-bayes.md) |
| **Imputation** | A cooperative split that hands out the entire team pie and gives every player at least their solo value. | [Level 7](./07-cooperative-games-and-coalitions.md) |
| **Incentive Compatibility** | A rule design where telling the truth or following the designer's intended move is genuinely each player's best strategy. | [Level 6](./06-mechanism-design-auctions-voting.md) |
| **Indifference Principle** | In a mixed Nash equilibrium, your random mix is chosen to make your *opponent* indifferent between their active moves. | [Level 2](./02-mixed-strategies-and-minimax.md) |
| **Inequity Aversion (Fehr-Schmidt)** | A behavioral payoff model showing humans lose happiness from unfair gaps (envy $\alpha$ and guilt $\beta$). | [Level 8](./08-behavioral-algorithmic-and-frontiers.md) |
| **Information Set** | A dashed loop on a game tree connecting nodes a player cannot tell apart because of hidden moves. | [Level 3](./03-dynamic-games-and-trees.md) |
| **Iterated Elimination (IEDS)** | Repeatedly crossing out strictly dominated moves that no rational player would ever pick. | [Level 1](./01-foundations-and-normal-form.md) |
| **Level-$k$ Thinking** | A behavioral model where real people think only 1 or 2 steps deep rather than infinitely deep (like in Guess $\frac{2}{3}$ of Average). | [Level 8](./08-behavioral-algorithmic-and-frontiers.md) |
| **Mechanism Design** | "Reverse game theory": engineering the rules of an auction, market, or vote so selfish players produce a great outcome. | [Level 6](./06-mechanism-design-auctions-voting.md) |
| **Minimax Theorem** | Von Neumann's proof that in 2-player zero-sum games, your best safe floor (maximin) equals your rival's best ceiling (minimax). | [Level 2](./02-mixed-strategies-and-minimax.md) |
| **Mixed Strategy** | Deliberately randomizing between moves using chosen probabilities to stay unpredictable. | [Level 2](./02-mixed-strategies-and-minimax.md) |
| **Moral Hazard** | Taking hidden risks or slacking off once someone else absorbs the cost of your bad outcome. | [Level 5](./05-secrets-signals-and-bayes.md) |
| **Nash Equilibrium** | The "No-Regret Zone": a set of strategies where NO single player can improve by switching moves alone. | [Level 1](./01-foundations-and-normal-form.md) |
| **Nim-Sum (XOR $\oplus$)** | Binary column addition without carrying; a Nim position is a losing trap (P-position) if and only if its Nim-Sum is 0. | [Level 8](./08-behavioral-algorithmic-and-frontiers.md) |
| **Nucleolus** | The unique cooperative split that shrinks the *single loudest coalition complaint* as low as possible. | [Level 7](./07-cooperative-games-and-coalitions.md) |
| **Pareto Efficiency** | An outcome where you cannot make ANY player better off without making at least one other player worse off. | [Level 1](./01-foundations-and-normal-form.md) |
| **PPAD-Completeness** | The computer-science proof that finding a general Nash equilibrium is computationally hard even though one always exists. | [Level 8](./08-behavioral-algorithmic-and-frontiers.md) |
| **Price of Anarchy (PoA)** | The ratio comparing the worst selfish Nash outcome to the best possible central-planner outcome. | [Level 8](./08-behavioral-algorithmic-and-frontiers.md) |
| **Prisoner's Dilemma** | The iconic game where each player's dominant selfish move traps both players in a worse outcome than cooperation. | [Level 1](./01-foundations-and-normal-form.md) |
| **Shapley Value** | The unique fair cooperative split, equal to each player's average marginal contribution across all $n!$ arrival orders. | [Level 7](./07-cooperative-games-and-coalitions.md) |
| **Subgame Perfect Equilibrium (SPNE)** | A Nash equilibrium that remains a Nash equilibrium inside every single sub-branch of a game tree (eliminating empty threats!). | [Level 3](./03-dynamic-games-and-trees.md) |
| **Tit-for-Tat** | A champion repeated-game strategy: cooperate on Round 1, then simply copy whatever your rival did last round. | [Level 4](./04-repeated-games-and-evolution.md) |
| **VCG Mechanism** | A clever truthful auction/mechanism where each player pays the exact *harm* their participation imposes on everyone else. | [Level 6](./06-mechanism-design-auctions-voting.md) |
| **Vickrey Auction** | A sealed-bid second-price auction where the highest bidder wins and pays the *second-highest* bid — making honesty dominant! | [Level 6](./06-mechanism-design-auctions-voting.md) |
| **Zero-Sum Game** | A pure win-lose conflict where every point you gain is a point your opponent loses (payoffs sum to 0). | [Level 1](./01-foundations-and-normal-form.md) |

---

# Part C: The Grand Mastery Arena (16 Scenario Challenges!)

Ready to prove you've conquered ALL of Game Theory, Ryan? Try **2 challenges from every single Level (1 through 8)**! Grab scratch paper, work out your answer first, and then tap to reveal the full step-by-step check.

---

## Level 1 Challenges: Foundations & Normal Form

### Challenge 1 (Level 1): 3x3 Elimination Master (IEDS)
Ryan (Row) and Maya (Column) play this 3x3 simultaneous game. Use **Iterated Elimination of Strictly Dominated Strategies (IEDS)** to find the unique Nash Equilibrium!

| Ryan \ Maya | Left | Center | Right |
| :--- | :---: | :---: | :---: |
| **Top** | $(4,\, 3)$ | $(5,\, 1)$ | $(2,\, 2)$ |
| **Mid** | $(2,\, 5)$ | $(6,\, 4)$ | $(4,\, 1)$ |
| **Bot** | $(1,\, 6)$ | $(3,\, 2)$ | $(1,\, 8)$ |

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Check Ryan's rows:** Compare **Bot** vs **Top**:
   - Against Left: $1 < 4$
   - Against Center: $3 < 5$
   - Against Right: $1 < 2$
   - **Bot** is strictly dominated by **Top**! Cross out **Bot**.
2. **Check Maya's columns (in surviving rows Top and Mid):**
   - Left gives Maya $(3, 5)$; Center gives $(1, 4)$; Right gives $(2, 1)$.
   - Compare **Center** vs **Left**: $1 < 3$ and $4 < 5 \implies$ **Center** is strictly dominated!
   - Compare **Right** vs **Left**: $2 < 3$ and $1 < 5 \implies$ **Right** is strictly dominated!
   - Cross out both **Center** and **Right** — Maya MUST play **Left**!
3. **Final choice for Ryan (knowing Maya plays Left):** Compare Top ($4$) vs Mid ($2$). Ryan picks **Top**!

**Unique Nash Equilibrium:** **`(Top, Left)` with payoffs `(4, 3)`!**

</details>

### Challenge 2 (Level 1): Spot the Classic Game & Pareto Check
Two YouTubers secretly decide whether to film a **Big Collab** or a **Solo Video**:

| Creator 1 \ Creator 2 | Big Collab | Solo Video |
| :--- | :---: | :---: |
| **Big Collab** | $(6,\, 6)$ | $(0,\, 4)$ |
| **Solo Video** | $(4,\, 0)$ | $(3,\, 3)$ |

1. Find all **Pure-Strategy Nash Equilibria**.
2. Which famous 2x2 game from the Classic Zoo is this?
3. Are ALL of its Nash equilibria Pareto Efficient?

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Pure Nash Equilibria:**
   - **(Big Collab, Big Collab) $\to (6, 6)$:** Switching to Solo drops your score from $6$ to $4$ $\implies$ **Nash!**
   - **(Solo Video, Solo Video) $\to (3, 3)$:** Switching to Collab drops your score from $3$ to $0$ $\implies$ **Nash!**
   - Off-diagonals `(0, 4)` and `(4, 0)`: whoever got $0$ switches to Solo for $3 \implies$ not Nash.
2. **Classic Game Name:** **Stag Hunt!** (High-reward trust equilibrium vs. safe, low-reward solo equilibrium.)
3. **Pareto Efficiency:** `(Big Collab, Big Collab)` IS Pareto Efficient, but `(Solo Video, Solo Video)` is **NOT** Pareto Efficient because `(6, 6)` makes BOTH creators strictly better off than `(3, 3)`!

</details>

---

## Level 2 Challenges: Mixed Strategies & Minimax

### Challenge 3 (Level 2): Asymmetric Soccer Penalty Kick
Ryan (Kicker) faces Maya (Goalie) in a zero-sum shootout (Ryan is stronger kicking Left!). Payoffs are `(Ryan's points, Maya's points)`:

| Ryan \ Maya | Dive Left | Dive Right |
| :--- | :---: | :---: |
| **Kick Left** | $(2,\, -2)$ | $(8,\, -8)$ |
| **Kick Right** | $(6,\, -6)$ | $(0,\, 0)$ |

Find the exact **Mixed-Strategy Nash Equilibrium** (both probabilities $p$ and $q$) and the expected value of the game!

<details>
<summary>Tap to reveal step-by-step answer</summary>

**Step 1: Find Maya's mix ($q$ = Dive Left, $1-q$ = Dive Right) to make Ryan indifferent.**
- $E[\text{Kick Left}] = 2q + 8(1 - q) = 8 - 6q$
- $E[\text{Kick Right}] = 6q + 0(1 - q) = 6q$
- Set equal: $8 - 6q = 6q \implies 12q = 8 \implies q = \mathbf{\frac{2}{3}}$ (Dive Left $\frac{2}{3}$, Dive Right $\frac{1}{3}$).
- Ryan's expected score $= 6 \times \frac{2}{3} = \mathbf{4}$ points!

**Step 2: Find Ryan's mix ($p$ = Kick Left, $1-p$ = Kick Right) to make Maya indifferent.**
- $E[\text{Dive Left}] = -2p - 6(1 - p) = -6 + 4p$
- $E[\text{Dive Right}] = -8p + 0(1 - p) = -8p$
- Set equal: $-6 + 4p = -8p \implies 12p = 6 \implies p = \mathbf{\frac{1}{2}}$ (Kick Left $\frac{1}{2}$, Kick Right $\frac{1}{2}$).
- Maya's expected score $= -8 \times \frac{1}{2} = \mathbf{-4}$ points!

**Answer:** Ryan kicks **50% Left / 50% Right**; Maya dives **2/3 Left / 1/3 Right**; Expected Game Value $= \mathbf{4}$ for Ryan ($-4$ for Maya)!

</details>

### Challenge 4 (Level 2): Saddle Point Scanner
In this 2x2 zero-sum game (table shows **Row's** payoff; Column's payoff is the negative):

| Row \ Col | X | Y |
| :--- | :---: | :---: |
| **A** | $5$ | $2$ |
| **B** | $7$ | $4$ |

Compute Row's **Maximin** and Column's **Minimax**. Do they need to randomize, or is there a **Saddle Point**?

<details>
<summary>Tap to reveal step-by-step answer</summary>

- **Row's worst-case (row minimums):**
  - Row A minimum: $\min(5, 2) = 2$
  - Row B minimum: $\min(7, 4) = \mathbf{4}$
  - **Maximin** $= \max(2, 4) = \mathbf{4}$ (play **B**).
- **Column's worst-case (column maximums, since Column wants to minimize Row's gain):**
  - Col X maximum: $\max(5, 7) = 7$
  - Col Y maximum: $\max(2, 4) = \mathbf{4}$
  - **Minimax** $= \min(7, 4) = \mathbf{4}$ (play **Y**).

Since $\text{Maximin} = \text{Minimax} = 4$, **`(B, Y)` is a pure Saddle Point (Nash Equilibrium)** with game value **4**! Neither player needs to randomize!

</details>

---

## Level 3 Challenges: Dynamic Games & Trees

### Challenge 5 (Level 3): Call the Arcade Bluff! (SPNE)
An Indie Arcade decides whether to **Stay Out** or **Enter** a town controlled by a giant Arcade Chain:
- If Indie **Stays Out**, the game ends with payoffs `(Indie: 0, Chain: 10)`.
- If Indie **Enters**, the Chain chooses **Share** $\to$ `(Indie: 4, Chain: 5)` OR **Price War** $\to$ `(Indie: -3, Chain: -1)`.

1. Why is `(Stay Out, Threaten Price War)` technically a Nash Equilibrium?
2. Use **Backward Induction** to find the unique **Subgame Perfect Nash Equilibrium (SPNE)**.

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Why `(Stay Out, Price War)` is Nash:** If the Chain promises "Price War," Indie gets $0$ from Staying Out vs. $-3$ from Entering (so Staying Out is Indie's best response!). And since Indie Stays Out, the Chain gets $10$ regardless of its threat (so threatening Price War costs nothing!).
2. **Backward Induction (SPNE):** Jump to the final decision node after Indie enters. The Chain compares **Share** ($5$) vs. **Price War** ($-1$). Since $5 > -1$, a rational Chain will **Share** — the Price War threat is an empty bluff! Stepping back to Round 1, Indie knows entering pays $4 > 0$, so Indie **Enters**.

**Unique SPNE:** **`(Enter, Share)` with payoffs `(4, 5)`!**

</details>

### Challenge 6 (Level 3): The Melting Chocolate Bargain
Ryan and Leo must split **100 chocolate coins** over 2 rounds. Between Round 1 and Round 2, 60% of the coins melt ($\delta = 0.4$), leaving only **40 coins** in Round 2!
- **Round 1:** Ryan proposes a split $(x,\, 100 - x)$. If Leo accepts, they get it. If Leo rejects, move to Round 2.
- **Round 2 (Final):** Leo makes a take-it-or-leave-it offer on the remaining **40 coins**. If Ryan rejects, both get 0.

Use Backward Induction to find the SPNE offer Ryan makes in Round 1!

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Solve Round 2 first:** Only **40 coins** remain, and Leo makes the final ultimatum. Any positive sliver beats 0 for Ryan, so at the exact mathematical limit Leo offers Ryan **$0$** and keeps all **40 coins** for himself!
2. **Step back to Round 1:** Ryan knows Leo can earn **40 coins** by rejecting and waiting for Round 2. To make Leo accept right now, Ryan must offer Leo at least **40 coins**. Ryan keeps the rest: $100 - 40 = \mathbf{60}$ **coins**!

**SPNE Outcome:** Ryan offers **`(60 for Ryan, 40 for Leo)`** in Round 1, and Leo accepts immediately — zero chocolate melts!

</details>

---

## Level 4 Challenges: Repeated Games & Evolution

### Challenge 7 (Level 4): How Patient Must You Be for Grim Trigger?
Two players play an infinitely repeated Prisoner's Dilemma with stage payoffs:
- Mutual Cooperate $R = 4$, Temptation to cheat $T = 6$, Mutual Defect $P = 1$, Sucker $S = 0$.

If both use **Grim Trigger**, what is the **exact minimum discount factor $\delta$** that makes mutual cooperation a Nash equilibrium?

<details>
<summary>Tap to reveal step-by-step answer</summary>

Compare staying loyal forever vs. cheating once (and triggering permanent defection):
- **Cooperate forever:** $\frac{4}{1 - \delta}$
- **Cheat today ($6$), then Mutual Defect ($1$) forever:** $6 + \frac{1 \cdot \delta}{1 - \delta}$

Set Cooperate $\ge$ Cheat:
$$\frac{4}{1 - \delta} \ge 6 + \frac{\delta}{1 - \delta}$$
Multiply every term by $(1 - \delta)$:
$$4 \ge 6(1 - \delta) + \delta = 6 - 5\delta \implies 5\delta \ge 2 \implies \delta \ge \mathbf{\frac{2}{5} = 0.4}$$

*(Shortcut check: $\delta \ge \frac{T - R}{T - P} = \frac{6 - 4}{6 - 1} = \frac{2}{5} = 0.4$!)* As long as there is at least a **40% chance** the game continues each round, cooperation holds!

</details>

### Challenge 8 (Level 4): Desert Bird Hawk-Dove ESS
Desert birds compete over a water hole worth **$V = 6$** fitness points, while a fight costs an injured bird **$C = 10$** points:
- Hawk vs. Hawk: $\frac{6 - 10}{2} = -2$ each
- Hawk vs. Dove: Hawk gets $6$, Dove gets $0$
- Dove vs. Dove: $\frac{6}{2} = 3$ each

Find the **Evolutionarily Stable Strategy (ESS)** percentage of Hawks in the population!

<details>
<summary>Tap to reveal step-by-step answer</summary>

Let $p$ be the fraction of Hawks ($1 - p$ Doves). At the mixed ESS, Hawk and Dove earn identical average fitness:
- $E[\text{Hawk}] = p(-2) + (1 - p)(6) = 6 - 8p$
- $E[\text{Dove}] = p(0) + (1 - p)(3) = 3 - 3p$

Set them equal:
$$6 - 8p = 3 - 3p \implies 3 = 5p \implies p^* = \frac{3}{5} = \mathbf{60\%\text{ Hawks (and } 40\%\text{ Doves)}}$$

*(Shortcut check: since $V < C$, $p^* = \frac{V}{C} = \frac{6}{10} = 60\%$! Both types earn average fitness $1.2$!)*

</details>

---

## Level 5 Challenges: Secrets, Signals & Bayes

### Challenge 9 (Level 5): The Used Console Lemons Crash
Online sellers list used game consoles: **50% are Peaches** (worth **100 dollars** to buyers; owners refuse to sell below **80 dollars**) and **50% are Lemons** (worth **40 dollars** to buyers; owners refuse to sell below **30 dollars**). Buyers can't inspect them before buying!

What is the highest price a buyer will offer for a mystery console, and what happens to the Peach market?

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. If all consoles were listed, a buyer's expected value is:
   $$EV = 0.5(100) + 0.5(40) = 50 + 20 = \mathbf{70\text{ dollars}}$$
2. **Adverse Selection strikes!** No Peach seller will accept 70 dollars because their minimum is **80 dollars**! Every Peach seller pulls their console off the site!
3. Realizing only Lemons remain, buyers drop their max price to **40 dollars**. Only Lemons sell (between 30 and 40 dollars) — the good market completely **unravels**!

</details>

### Challenge 10 (Level 5): Duel Against a Mystery Type (BNE)
You enter an online duel without knowing if your rival is a **Rookie** or a **Pro**:
- Against a Rookie (who always plays Cautious): **Attack** scores **10**, **Defend** scores **4**.
- Against a Pro (who always plays Counter): **Attack** scores **0**, **Defend** scores **5**.

1. If rivals are **60% Rookie / 40% Pro**, should you Attack or Defend?
2. What if rivals are **30% Rookie / 70% Pro**?

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **At 60% Rookie / 40% Pro:**
   - $E[\text{Attack}] = 0.6(10) + 0.4(0) = \mathbf{6.0}$
   - $E[\text{Defend}] = 0.6(4) + 0.4(5) = 2.4 + 2.0 = \mathbf{4.4}$
   - Best move: **Attack!** ($6.0 > 4.4$)
2. **At 30% Rookie / 70% Pro:**
   - $E[\text{Attack}] = 0.3(10) + 0.7(0) = \mathbf{3.0}$
   - $E[\text{Defend}] = 0.3(4) + 0.7(5) = 1.2 + 3.5 = \mathbf{4.7}$
   - Best move flips to **Defend!** ($4.7 > 3.0$)

*(Bonus: the exact tipping point is when $\frac{6}{11} \approx 54.5\%$ of rivals are Pros!)*

</details>

---

## Level 6 Challenges: Mechanism Design, Auctions & Voting

### Challenge 11 (Level 6): Catch the Vickrey Liar!
You truly value a signed basketball at **50 dollars** in a **Second-Price Sealed-Bid (Vickrey) Auction**.
1. Pick a specific highest rival bid where **overbidding 70 dollars** hurts you compared to bidding 50.
2. Pick a specific highest rival bid where **underbidding 35 dollars** hurts you compared to bidding 50.

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Overbidding 70 hurts** whenever the highest rival bid is between 50 and 70 — for example, **60 dollars**:
   - Bidding truthfully (**50**): you lose $\implies$ profit $= \mathbf{0}$.
   - Overbidding (**70**): you win and pay the second-highest bid (**60**) for a ball worth 50 $\implies$ profit $= 50 - 60 = \mathbf{-10\text{ dollars}}$!
2. **Underbidding 35 hurts** whenever the highest rival bid is between 35 and 50 — for example, **40 dollars**:
   - Bidding truthfully (**50**): you win and pay **40** $\implies$ profit $= 50 - 40 = \mathbf{+10\text{ dollars}}$!
   - Underbidding (**35**): you lose $\implies$ profit $= \mathbf{0}$ (you threw away 10 dollars of surplus!).

That's why truthful bidding (**50 dollars**) weakly dominates every lie in a Vickrey auction!

</details>

### Challenge 12 (Level 6): Run Gale-Shapley Club Matching!
Three students (**Ryan, Maya, Leo**) apply to three clubs (**Robotics, Chess, Film**). Preferences (1st $\to$ 3rd):
- **Ryan:** Robotics $\succ$ Chess $\succ$ Film
- **Maya:** Robotics $\succ$ Film $\succ$ Chess
- **Leo:** Chess $\succ$ Robotics $\succ$ Film
- **Robotics:** Maya $\succ$ Leo $\succ$ Ryan
- **Chess:** Ryan $\succ$ Leo $\succ$ Maya
- **Film:** Ryan $\succ$ Maya $\succ$ Leo

Run **Gale-Shapley Deferred Acceptance** (students propose) to find the final stable matching!

<details>
<summary>Tap to reveal step-by-step answer</summary>

- **Round 1:** Ryan $\to$ Robotics, Maya $\to$ Robotics, Leo $\to$ Chess.
  - Robotics holds **Maya** (prefers Maya over Ryan) and rejects Ryan.
  - Chess holds **Leo**.
- **Round 2:** Rejected Ryan proposes to his #2 choice, **Chess**.
  - Chess compares Ryan vs. Leo, prefers **Ryan**, holds Ryan, and rejects Leo!
- **Round 3:** Rejected Leo proposes to his #2 choice, **Robotics**.
  - Robotics compares Maya vs. Leo, prefers **Maya**, holds Maya, and rejects Leo!
- **Round 4:** Rejected Leo proposes to his #3 choice, **Film**.
  - Film holds **Leo**!

**Final Stable Matching:** **Maya – Robotics**, **Ryan – Chess**, **Leo – Film**!
*(Stability check: Maya got her #1; Ryan only prefers Robotics, which prefers Maya over Ryan; Leo prefers Chess & Robotics, which prefer Ryan and Maya over Leo. Zero blocking pairs!)*

</details>

---

## Level 7 Challenges: Cooperative Games & Coalitions

### Challenge 13 (Level 7): The Garage Band Shapley Split
Three friends form a band: **Alex (Guitar)**, **Bea (Drums)**, **Chris (Singer)**.
- Solo: $v(A) = v(B) = v(C) = 0$.
- Pairs: $v(AB) = 0$, $v(AC) = 12$, $v(BC) = 12$.
- Full band: $v(ABC) = 18$.

1. Compute the exact **Shapley Value** for Alex, Bea, and Chris.
2. Is the Shapley Value inside **The Core**?

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **All $3! = 6$ arrival orders and marginal contributions:**
   - `A, B, C`: $A=0,\; B=0,\; C=18$
   - `A, C, B`: $A=0,\; C=12,\; B=6$
   - `B, A, C`: $B=0,\; A=0,\; C=18$
   - `B, C, A`: $B=0,\; C=12,\; A=6$
   - `C, A, B`: $C=0,\; A=12,\; B=6$
   - `C, B, A`: $C=0,\; B=12,\; A=6$
   - Totals $\div 6$:
     - **Alex:** $(0+0+0+6+12+6) \div 6 = 24 \div 6 = \mathbf{4}$
     - **Bea:** $(0+6+0+0+6+12) \div 6 = 24 \div 6 = \mathbf{4}$
     - **Chris:** $(18+12+18+12+0+0) \div 6 = 60 \div 6 = \mathbf{10}$
   - Check sum: $4 + 4 + 10 = 18$!
2. **Core Check for $(4, 4, 10)$:**
   - Solo: $4 \ge 0$, $4 \ge 0$, $10 \ge 0$ (OK)
   - Pairs: $A+B = 8 \ge 0$, $A+C = 14 \ge 12$, $B+C = 14 \ge 12$ (ALL OK!)
   - **YES — $(4, 4, 10)$ is safely inside The Core!**

</details>

### Challenge 14 (Level 7): Weighted Board Power Audit
A 3-member student council votes with quota $q = 7$ and weights **$[7;\; 5,\; 3,\; 2]$** (Alice = 5, Ben = 3, Clara = 2).
Compute **both** the **Banzhaf** and **Shapley-Shubik** power indices!

<details>
<summary>Tap to reveal step-by-step answer</summary>

**Winning coalitions ($\ge 7$):** $\{A, B\} = 8$, $\{A, C\} = 7$, $\{A, B, C\} = 10$. (Notice $\{B, C\} = 5 < 7$ loses! Alice has veto power!)

- **Banzhaf swings:**
  - $\{A, B\}$: $A$ and $B$ are critical.
  - $\{A, C\}$: $A$ and $C$ are critical.
  - $\{A, B, C\}$: only **$A$** is critical (drop $A \to 5$, loss; drop $B \to 7$, win; drop $C \to 8$, win).
  - Totals: $A = 3, B = 1, C = 1$ (sum $= 5$) $\implies$ **Banzhaf $= \left(\frac{3}{5},\; \frac{1}{5},\; \frac{1}{5}\right) = (60\%, 20\%, 20\%)$**.
- **Shapley-Shubik pivots (6 orders):**
  - `A, B, C` ($5 \to 8$: **B**), `A, C, B` ($5 \to 7$: **C**)
  - `B, A, C` ($3 \to 8$: **A**), `B, C, A` ($3 \to 5 \to 10$: **A**)
  - `C, A, B` ($2 \to 7$: **A**), `C, B, A` ($2 \to 5 \to 10$: **A**)
  - Totals: $A = 4, B = 1, C = 1$ (out of 6) $\implies$ **Shapley-Shubik $= \left(\frac{2}{3},\; \frac{1}{6},\; \frac{1}{6}\right)$**!

</details>

---

## Level 8 Challenges: Behavioral, Combinatorial & Modern Frontiers

### Challenge 15 (Level 8): Fairness Cutoff in the Ultimatum Game
You are the Responder in a 100-coin Ultimatum Game with Fehr-Schmidt envy penalty **$\alpha = 2$**. For any offer $x \le 50$, your happiness from accepting is:
$$U_R = x - 2\bigl((100 - x) - x\bigr)$$
What is the **smallest offer $x$** you will accept rather than rejecting (which gives $0$)?

<details>
<summary>Tap to reveal step-by-step answer</summary>

Set $U_R \ge 0$:
$$x - 2(100 - 2x) \ge 0$$
$$x - 200 + 4x \ge 0$$
$$5x \ge 200 \implies x \ge \mathbf{40\text{ coins!}}$$

**Check:** At $x = 40$, Proposer keeps 60 (gap $= 20$), so $U_R = 40 - 2(20) = 0$ (Accept!). At $x = 39$, Proposer keeps 61 (gap $= 22$), so $U_R = 39 - 44 = -5 < 0$ (Reject!).

</details>

### Challenge 16 (Level 8): Nim Final Boss!
Three piles of stones sit on the table: **`(1, 4, 7)`**. It is **your turn** in normal-play Nim (last stone wins).
1. Compute the **Nim-Sum** $1 \oplus 4 \oplus 7$.
2. Is `(1, 4, 7)` an N-position (winning) or P-position (losing)?
3. Find the **exact unique winning move**!

<details>
<summary>Tap to reveal step-by-step answer</summary>

**Step 1:** Convert to binary and XOR:
```text
    1  =  0 0 1
    4  =  1 0 0
    7  =  1 1 1
  -------------
  XOR  =  0 1 0   --> Nim-Sum = 2!
```

**Step 2:** Since Nim-Sum $= 2 \neq 0$, this is a **Winning (N) position**!

**Step 3:** Look at the leftmost `1` of the Nim-Sum (`010` $\to$ the **2s column**).
- Only **Pile 7 (`111`)** has a `1` in the 2s column!
- Target size for Pile 7: $7 \oplus 2 = 111_2 \oplus 010_2 = 101_2 = \mathbf{5}$.

**Unique Winning Move:** Remove **2 stones from the 7-pile**, leaving **`(1, 4, 5)`**!
*(Check: $001_2 \oplus 100_2 \oplus 101_2 = 000_2 = 0$. Your opponent is trapped!)*

</details>

---

**Congratulations, Ryan!** If you worked through those 16 challenges, you just used the exact core theorems of undergraduate and graduate game theory — from Nash Equilibrium and Gale-Shapley matching to the Shapley Value and Nim XOR! Jump back to the [Roadmap](./00-START-HERE-roadmap.md) or experiment freely in the [Interactive Playground](./playground.html) anytime!
