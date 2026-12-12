# Level 1 — Foundations & Strategic Thinking

> **Chapter Hero Header**
> - **Level:** 1 of 8 — Foundations & Normal-Form Games
> - **Reading Time:** ~20–25 minutes (take it one section at a time!)
> - **What You'll Unlock:** Payoff matrices, Dominated Strategies, Iterated Elimination (IEDS), Best Responses, Nash Equilibrium, the Complete Classic 2×2 Game Zoo (+ Rock-Paper-Scissors), Pareto Efficiency, Braess's Paradox, and Zero-Sum vs. Non-Zero-Sum thinking.
> - **Prerequisite Check:** Basic arithmetic (adding, subtracting, comparing negative numbers) and reading a simple grid. Zero advanced math required!
> - **Jump To:** [Academy Roadmap](./00-START-HERE-roadmap.md) | [Interactive Playground](./playground.html) | [Next: Level 2](./02-mixed-strategies-and-minimax.md)

---

## 1. What Even *Is* a Game?

Picture two different mornings before school, Ryan.

On **Monday**, you check the sky, see dark clouds, and decide whether to pack an umbrella. The rain does not look at your backpack and say, *"Aha! Ryan left his umbrella at home—now I'll pour!"* That is a **decision problem**: it's just you versus nature.

On **Tuesday**, you're playing soccer at recess and lining up a penalty kick against your friend Maya in goal. Should you kick left or right? Now everything changes—because Maya is *also* thinking about what you are thinking, and you are thinking about what *she* thinks you are thinking!

Whenever your best choice depends on what **another thinking player** chooses—and their best choice depends on yours—you have stepped into **Game Theory**.

### The 4 Ingredients of Every Game

Every strategic situation in life, sports, economics, or biology boils down to four simple building blocks:

| Ingredient | Plain-English Meaning | Penalty Kick Example |
| :--- | :--- | :--- |
| **1. Players** | The decision-makers whose choices affect one another | Ryan (Kicker) and Maya (Goalie) |
| **2. Actions / Strategies** | The complete set of moves (or full game plans) each player can choose | Kick Left / Kick Right; Dive Left / Dive Right |
| **3. Payoffs** | The scores, rewards, or happiness each player gets from every possible combination of moves | Scoring a goal (`+1`) vs. saving a shot (`+1`) |
| **4. Rules** | Who moves when, what each player knows, and how the game ends | Both move simultaneously; neither sees the other's choice in advance |

### Rationality Does *Not* Mean Selfishness

In game theory, we usually assume players are **rational**. That word gets misunderstood all the time!

Being **rational** does *not* mean being greedy, cold-hearted, or only caring about money. It simply means **you have clear preferences and you pick the move that best achieves what you actually care about**.

If Ryan loves sharing the last slice of pizza with his little brother because seeing his brother smile makes Ryan happier than eating two slices alone, that is 100% rational. We simply put higher payoff numbers on the outcomes where Ryan's brother smiles too!

### Common Knowledge of Rationality: The Muddy Foreheads Puzzle

Knowing something yourself is very different from *everyone knowing that everyone knows it*. Let's see why with one of the coolest logic puzzles in game theory—the **Muddy Foreheads Puzzle** (also famous in math circles as the **Blue-Eyed Islanders Puzzle**).

**The Story:** You (Ryan), Maya, and Leo are playing soccer in the mud. All three of you accidentally smear mud on your own foreheads. You can see Maya's and Leo's muddy foreheads, and they can see yours—but nobody has a mirror, and nobody is allowed to speak or point.

Your coach blows the whistle and announces out loud so everyone hears:
> *"At least one of you has mud on your forehead. Every time I clap, anyone who **knows for sure** they have mud on their own forehead must step forward."*

Wait a second! You *already* saw mud on Maya and Leo. Did the coach really tell you anything new? **YES!** Before the coach spoke, you knew there was mud, and Maya knew there was mud—but you didn't know if Maya knew *that Leo knew* there was mud! The coach's public announcement created **Common Knowledge**: *I know it, you know it, I know you know it, you know I know you know it... forever.*

Watch what happens when the coach starts clapping:

```mermaid
flowchart TD
    S["Coach announces: At least 1 muddy forehead"] --> C1["Clap 1: Nobody steps forward"]
    C1 --> D1["Everyone deduces: At least 2 muddy foreheads!"]
    D1 --> C2["Clap 2: Nobody steps forward"]
    C2 --> D2["Everyone deduces: At least 3 muddy foreheads!"]
    D2 --> C3["Clap 3: Ryan, Maya, and Leo ALL step forward together!"]
```

Let's walk through that step by step:
1. **Clap 1:** Imagine only **1** friend had mud. That friend would see *zero* muddy foreheads on the others, immediately realize *"It must be me!"*, and step forward on Clap 1. Because **nobody** steps forward on Clap 1, every rational player deduces: *there must be at least 2 muddy foreheads!*
2. **Clap 2:** Imagine only **2** friends had mud (say Maya and Leo). Maya would see only 1 muddy forehead (Leo). After nobody stepped on Clap 1, she'd know there are at least 2 muddy foreheads—so she'd realize *"I must be the second one!"* and step forward on Clap 2. Because **nobody** steps forward on Clap 2, everyone deduces: *there must be at least 3 muddy foreheads!*
3. **Clap 3:** You see 2 muddy foreheads (Maya and Leo). You now know there are at least 3. Therefore, **you MUST be the third one!** On Clap 3, all three of you step forward at the exact same instant.

**Official Term & Why It Matters:** **Common Knowledge of Rationality (CKR)** means not only is every player smart, but every player *knows* everyone else is smart, *knows* they know it, and so on. That chain of logic (the exact same reasoning that solves the legendary Blue-Eyed Islanders puzzle for $k$ islanders on Night $k$) powers nearly every strategic prediction we are about to make.

> **Common Trap!**
> Don't mix up *"Everyone knows Fact X"* with *"Fact X is Common Knowledge."* In Muddy Foreheads, everyone *already* knew someone had mud before the coach spoke—yet nothing could happen until the coach said it **out loud** so everyone knew that everyone else knew it too!

---

## 2. Reading a Payoff Matrix (Your Strategic Scoreboard)

When two players choose their moves at the **same time** (without seeing the other's pick), game theorists draw a grid called a **Payoff Matrix** (or **Normal-Form Game**). Think of it like a scoreboard that shows what happens for every possible pair of choices.

**The Story:** Ryan and Maya are running two competing homework-help booths at lunch. Neither knows what the other is offering until the bell rings. Ryan can offer **Math Help** or **Science Help**, and Maya can offer **Math Help** or **Science Help**.

Here is the payoff matrix showing how many happy students (points) each of you gets:

| Ryan (Row) \ Maya (Col) | Maya: Math Help | Maya: Science Help |
| :--- | :---: | :---: |
| **Ryan: Math Help** | `(4, 4)` | `(8, 6)` |
| **Ryan: Science Help** | `(6, 8)` | `(3, 3)` |

How do you read a box like `(8, 6)` without ever getting dizzy? Use the golden rule:

> **The R-C Rule:** **R**ow comes before **C**olumn!
> - The **Row Player** (Ryan, listed on the left) gets the **FIRST** number.
> - The **Column Player** (Maya, listed across the top) gets the **SECOND** number.

Let's check one box together:
- Find the row **Ryan: Math Help** and the column **Maya: Science Help**.
- They meet at `(8, 6)`.
- **Ryan** gets **8** points (first number). **Maya** gets **6** points (second number).

Look how easy it is to compare your own choices! If you want to know what **Ryan** prefers when Maya picks `Math Help`, freeze Maya's `Math Help` column and compare Ryan's **first** numbers vertically: `4` (Math) vs. `6` (Science). Ryan prefers `6`!

To know what **Maya** prefers when Ryan picks `Math Help`, freeze Ryan's `Math Help` row and compare Maya's **second** numbers horizontally: `4` (Math) vs. `6` (Science). Maya prefers `6`!

> **Common Trap!**
> The #1 beginner mistake is accidentally reading the *first* number when checking the Column player, or comparing *across rows* instead of *down columns*. Always whisper to yourself: **"Row compares vertically using Number 1; Column compares horizontally using Number 2."**

---

## 3. Dominated Strategies & Pruning the Game (IEDS)

Before doing anything fancy in a game, check if any move is a **total no-brainer**—or a **total lemon** you should throw in the trash right away!

### Strictly vs. Weakly Dominant (and Dominated) Strategies

- A strategy $A$ **strictly dominates** strategy $B$ if $A$ gives you a **strictly higher** payoff than $B$ **no matter what** your opponent does. (Then $B$ is **strictly dominated**—a rational player will NEVER play it!)
- A strategy $A$ **weakly dominates** strategy $B$ if $A$ is **at least as good** as $B$ against every opponent move (ties are allowed), AND **strictly better** against at least one opponent move.
- A **strictly dominant strategy** is a superpower move that strictly beats *every* other move you have!

### Worked 3×3 Example: The Food Truck Showdown (IEDS)

**The Story:** Ryan runs a taco truck and Maya runs a rival snack truck at the school carnival.
- Ryan can serve **Tacos (`A`)**, **Burritos (`B`)**, or **Mystery Soup (`C`)**.
- Maya can serve **Burgers (`X`)**, **Pizza (`Y`)**, or **Breadsticks (`Z`)**. *(Fun twist: Breadsticks usually flop, EXCEPT if Ryan serves Mystery Soup—then hungry kids buy tons of breadsticks to dip in the soup!)*

Here is the full 3×3 payoff matrix (`(Ryan's coins, Maya's coins)`):

| Ryan \ Maya | Burgers (`X`) | Pizza (`Y`) | Breadsticks (`Z`) |
| :--- | :---: | :---: | :---: |
| **Tacos (`A`)** | `(3, 5)` | `(4, 3)` | `(7, 2)` |
| **Burritos (`B`)** | `(5, 2)` | `(6, 4)` | `(2, 1)` |
| **Mystery Soup (`C`)** | `(1, 1)` | `(2, 1)` | `(1, 9)` |

At first glance, neither player has a single strictly dominant move. Ryan likes `Burritos` against Burgers/Pizza (`5 > 3` and `6 > 4`), yet prefers `Tacos` against Breadsticks (`7 > 2`). Maya can't cross out `Breadsticks` yet because it scores a massive `9` if Ryan serves Mystery Soup!

Now watch what happens when we delete strictly dominated moves **one round at a time**—using Common Knowledge of Rationality:

#### Step 1: Cross out Ryan's `Mystery Soup (C)`
Compare Ryan's first numbers in Row `C` `(1, 2, 1)` against Row `A` `(3, 4, 7)`:
- Against `X`: $1 < 3$
- Against `Y`: $2 < 4$
- Against `Z`: $1 < 7$

`Mystery Soup (C)` is **strictly dominated** by `Tacos (A)` (and by `Burritos (B)` too!). Ryan would *never* serve it. Cross out Row `C`!

| Ryan \ Maya | Burgers (`X`) | Pizza (`Y`) | Breadsticks (`Z`) |
| :--- | :---: | :---: | :---: |
| **Tacos (`A`)** | `(3, 5)` | `(4, 3)` | `(7, 2)` |
| **Burritos (`B`)** | `(5, 2)` | `(6, 4)` | `(2, 1)` |

#### Step 2: Cross out Maya's `Breadsticks (Z)`
Maya is smart—she *knows* Ryan will never serve Mystery Soup! Look at Maya's **second** numbers in the remaining two rows:
- `Burgers (X)` gives Maya `(5, 2)`.
- `Pizza (Y)` gives Maya `(3, 4)`.
- `Breadsticks (Z)` gives Maya `(2, 1)`.

Without Mystery Soup on the menu, `Breadsticks (Z)` loses to `Burgers (X)` in every remaining row ($2 < 5$ and $1 < 2$)—and loses to `Pizza (Y)` too ($2 < 3$ and $1 < 4$)! So `Z` is now **strictly dominated**. Cross out Column `Z`!

| Ryan \ Maya | Burgers (`X`) | Pizza (`Y`) |
| :--- | :---: | :---: |
| **Tacos (`A`)** | `(3, 5)` | `(4, 3)` |
| **Burritos (`B`)** | `(5, 2)` | `(6, 4)` |

#### Step 3: Cross out Ryan's `Tacos (A)`
Ryan knows Maya won't bother with Breadsticks anymore. Look at Ryan's **first** numbers in the surviving 2×2 grid:
- Against `Burgers (X)`: `Burritos` gives `5` vs. `Tacos` gives `3` ($5 > 3$).
- Against `Pizza (Y)`: `Burritos` gives `6` vs. `Tacos` gives `4` ($6 > 4$).

Now `Tacos (A)` is **strictly dominated** by `Burritos (B)`! Cross out Row `A`!

| Ryan \ Maya | Burgers (`X`) | Pizza (`Y`) |
| :--- | :---: | :---: |
| **Burritos (`B`)** | `(5, 2)` | `(6, 4)` |

#### Step 4: Cross out Maya's `Burgers (X)`
Maya knows Ryan is definitely serving `Burritos (B)`. Comparing Maya's second numbers in Row `B`: `Pizza (Y)` gives `4` while `Burgers (X)` gives `2` ($4 > 2$). Cross out Column `X`!

**Unique Survivor:** **`(Burritos, Pizza)` with payoffs `(6, 4)`!**

**Official Term & Why It Matters:** You just ran **Iterated Elimination of Dominated Strategies (IEDS)**. By putting yourself in your opponent's shoes—and realizing *they* are putting themselves in *your* shoes—a messy 3×3 game collapsed cleanly to one exact prediction!

> **Common Trap!**
> **Order matters for WEAK dominance, NOT for STRICT dominance!** If you only eliminate *strictly* dominated strategies, you always land on the exact same surviving grid no matter which order you cross them out. With *weakly* dominated strategies, crossing them out in a different order can sometimes throw away real equilibria—so be extra careful with ties!

---

### Pause & Try It, Ryan! #1: The Ice Cream Cart Showdown

You and Maya each run an ice cream cart at the park. You simultaneously pick **Normal Price** or **Discount Sale**. Payoffs are `(Ryan's coins, Maya's coins)`:

| Ryan \ Maya | Normal Price | Discount Sale |
| :--- | :---: | :---: |
| **Normal Price** | `(8, 8)` | `(3, 10)` |
| **Discount Sale** | `(10, 3)` | `(5, 5)` |

1. Does Ryan have a **strictly dominant** strategy? What about Maya?
2. What outcome will rational players end up in?
3. Notice anything painful about that outcome compared to `(Normal, Normal)`?

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Check Ryan (Row — first numbers):**
   - If Maya picks `Normal Price`: Ryan gets `10` from `Discount` vs. `8` from `Normal` ($10 > 8$).
   - If Maya picks `Discount Sale`: Ryan gets `5` from `Discount` vs. `3` from `Normal` ($5 > 3$).
   - **`Discount Sale` strictly dominates `Normal Price` for Ryan!**
   - **Check Maya (Column — second numbers):** Because the table is symmetric, `Discount Sale` beats `Normal Price` against both of Ryan's moves ($10 > 8$ and $5 > 3$). **`Discount Sale` is strictly dominant for Maya too!**
2. **Prediction:** Both players choose **`(Discount Sale, Discount Sale)`**, earning **`(5, 5)`**.
3. **The Painful Twist:** Both of you would have earned **`(8, 8)`** if you had both stayed at `Normal Price`! Yet individual temptation dragged you down to `(5, 5)`. You just discovered the **Prisoner's Dilemma** in disguise!

</details>

---

### Pause & Try It, Ryan! #2: Board Game Night (Mini 3×2 IEDS)

You are picking a game (**Chess**, **Catan**, or **Uno**) while Maya picks the ruleset (**Quick Rules** or **Full Rules**). Use IEDS to shrink this 3×2 matrix down to a single winning box!

| Ryan \ Maya | Quick Rules | Full Rules |
| :--- | :---: | :---: |
| **Chess** | `(4, 5)` | `(6, 2)` |
| **Catan** | `(5, 6)` | `(3, 4)` |
| **Uno** | `(2, 1)` | `(1, 9)` |

<details>
<summary>Tap to reveal step-by-step answer</summary>

- **Step 1 (Check Ryan's rows):** Compare `Uno` `(2, 1)` against `Chess` `(4, 6)`: $2 < 4$ and $1 < 6$. (`Catan` `(5, 3)` also strictly dominates `Uno`.) Neither `Quick` nor `Full` dominates for Maya yet because `Full` gives `9` on `Uno`. **Eliminate `Uno`!**
- **Step 2 (Check Maya's columns on `Chess` and `Catan`):**
  - `Quick Rules` gives Maya `(5, 6)`.
  - `Full Rules` gives Maya `(2, 4)`.
  - Since $5 > 2$ and $6 > 4$, `Quick Rules` strictly dominates `Full Rules`! **Eliminate `Full Rules`!**
- **Step 3 (Final choice for Ryan against `Quick Rules`):** Compare `Chess` (`4`) vs. `Catan` (`5`). Since $5 > 4$, **eliminate `Chess`!**
- **Unique Survivor:** **`(Catan, Quick Rules)` with payoffs `(5, 6)`!**

</details>

---

## 4. Best Responses & Pure-Strategy Nash Equilibrium ("The No-Regret Zone")

What if NO strategy is dominated, so IEDS can't cross anything out? That happens in *most* interesting games! We need a sharper tool invented by mathematician **John Nash** (who wrote a legendary 27-page PhD thesis at age 21 and won the 1994 Nobel Prize).

### Step 1: Finding Best Responses (The Star Method)

A **Best Response** is simply your highest-scoring move *assuming you already know your opponent's choice*.

Let's mark best responses with a star (`*`):
1. **For Ryan (Row):** Look down **one column at a time**. Find Ryan's largest **first** number in that column and put a `*` next to it. (If there's a tie for highest, star both!)
2. **For Maya (Column):** Look across **one row at a time**. Find Maya's largest **second** number in that row and put a `*` next to it.

### Step 2: Spotting the No-Regret Zone

Look back at our homework-help booth matrix from Section 2, now with best-response stars added:

| Ryan \ Maya | Maya: Math Help | Maya: Science Help |
| :--- | :---: | :---: |
| **Ryan: Math Help** | `(4, 4)` | `(8*, 6*)` |
| **Ryan: Science Help** | `(6*, 8*)` | `(3, 3)` |

Let's double-check every star:
- Column `Math Help`: Ryan compares `4` vs. `6` $\implies$ star `6*`!
- Column `Science Help`: Ryan compares `8` vs. `3` $\implies$ star `8*`!
- Row `Math Help`: Maya compares `4` vs. `6` $\implies$ star `6*`!
- Row `Science Help`: Maya compares `8` vs. `3` $\implies$ star `8*`!

Look at the TWO boxes that have **BOTH numbers starred**: `(8*, 6*)` and `(6*, 8*)`!

**Official Term & Why It Matters:** A **Pure-Strategy Nash Equilibrium** is an outcome where **every player is playing a best response to everyone else**. Think of it as the **No-Regret Zone**: once everyone reveals their move, *nobody* says, *"Aw man, I wish I had switched!"* Because no single player can gain anything by unilaterally changing their move, a Nash Equilibrium is **self-enforcing**—it's a resting point where strategic forces balance out.

> **Common Trap!**
> 1. A Nash Equilibrium is **NOT** always the "best outcome for both players together" (as we just saw in the Ice Cream Cart game!).
> 2. Games do **NOT** always have exactly one pure Nash Equilibrium—some have **two** (like our booth game!), some have **many**, and some have **zero** pure Nash equilibria!

---

## 5. The Complete Classic 2×2 Zoo (+ Rock-Paper-Scissors)

Almost every strategic dilemma in history, business, sports, and friendship is a cousin of **six legendary games**. Learn these six, and you'll start spotting them *everywhere*—like putting on X-ray glasses!

*(Want to test every single one of these interactively? Open Tab 1 of the [Interactive Playground](./playground.html) while you read!)*

---

### Zoo Game 1: The Prisoner's Dilemma (The Temptation Trap)

**The Story:** Two suspects are questioned in separate rooms—or closer to home, you and Maya are paired on a big history poster. You can **Cooperate** (work hard) or **Defect** (slack off and play video games).
- If both work hard: great grade, fair effort `(3, 3)`.
- If one works hard and the other slacks off: the slacker gets a free ride `(5)` while the worker does double work `(0)`.
- If both slack off: rushed sloppy poster `(1, 1)`.

*(In the classic police-interrogation version, payoffs are years in jail like `(-1, -1)` for staying silent, `(0, -10)` for ratting out a silent partner, and `(-5, -5)` if both confess—exact same strategic logic!)*

| Ryan \ Maya | Cooperate (`C`) | Defect (`D`) |
| :--- | :---: | :---: |
| **Cooperate (`C`)** | `(3, 3)` | `(0, 5*)` |
| **Defect (`D`)** | `(5*, 0)` | **`(1*, 1*)`** |

```mermaid
flowchart LR
    CC["(C, C) = (3, 3)"] -->|"Maya switches to D"| CD["(C, D) = (0, 5)"]
    CC -->|"Ryan switches to D"| DC["(D, C) = (5, 0)"]
    CD -->|"Ryan switches to D"| DD["(D, D) = (1, 1) NASH"]
    DC -->|"Maya switches to D"| DD
```

- **Pure Nash Equilibrium:** **`(Defect, Defect) = (1, 1)`** (unique, and strictly dominant for both!).
- **The Big Lesson:** Individual self-interest can trap smart players in a worse outcome than cooperation. *(In [Level 4](./04-repeated-games-and-evolution.md), you'll discover how playing the game repeatedly escapes this trap!)*
- **Real-World Twins:** Arms races between countries, athletes tempted to cheat, overfishing shared oceans, and nations polluting the climate.

---

### Zoo Game 2: Stag Hunt (Trust vs. Playing It Safe)

**The Story:** Philosopher Jean-Jacques Rousseau imagined two hunters who can either team up to catch a giant **Stag** (huge feast!) or go solo to catch a small **Hare**. You can't catch a stag alone—if your partner ditches you for a hare, you go home hungry!

In school terms: team up on the epic **Big Project (Stag)** or do the safe **Solo Worksheet (Hare)**.

| Ryan \ Maya | Stag (`Big Project`) | Hare (`Solo`) |
| :--- | :---: | :---: |
| **Stag (`Big Project`)** | **`(5*, 5*)`** | `(0, 3)` |
| **Hare (`Solo`)** | `(3, 0)` | **`(3*, 3*)`** |

- **Best-Response Arrows:** `(Stag, Hare)` $\to$ Ryan switches to `Hare` (`(Hare, Hare)`), Maya switches to `Stag` (`(Stag, Stag)`). `(Hare, Stag)` $\to$ Ryan switches to `Stag` (`(Stag, Stag)`), Maya switches to `Hare` (`(Hare, Hare)`). Arrows pull into BOTH corners!
- **Two Pure Nash Equilibria:**
  1. **`(Stag, Stag) = (5, 5)`** — the **high-trust, high-reward** equilibrium (called *payoff-dominant*).
  2. **`(Hare, Hare) = (3, 3)`** — the **low-trust, play-it-safe** equilibrium (called *risk-dominant*).
- **The Big Lesson:** Unlike Prisoner's Dilemma, nobody wants to backstab a cooperating partner here (`5 > 3`)! The danger isn't greed—it's **fear** that the other person won't trust you.
- **Real-World Twins:** Bank runs (everyone leaves money in if they trust others will too; everyone panics if they fear a rush), switching to a new group-chat app with friends, and international climate treaties.

---

### Zoo Game 3: Chicken / Hawk-Dove (Who Blinks First?)

**The Story:** Two kids on bikes speed toward a narrow one-lane bridge from opposite sides (or two rivals in the classic teen-movie car dare). Each can **Swerve** (be polite/cautious, a *Dove*) or go **Straight** (act tough, a *Hawk*).
- Both Swerve: smooth, safe pass `(6, 6)`.
- One goes Straight, the other Swerves: the tough one breezes through `(7)` while the swerver wobbles onto the grass `(2)`.
- Both go Straight: **CRASH!** Total wipeout `(0, 0)`!

| Ryan \ Maya | Swerve (`Dove`) | Straight (`Hawk`) |
| :--- | :---: | :---: |
| **Swerve (`Dove`)** | `(6, 6)` | **`(2*, 7*)`** |
| **Straight (`Hawk`)** | **`(7*, 2*)`** | `(0, 0)` |

- **Best-Response Arrows:** From `(Swerve, Swerve)` $\to$ either player switches to `Straight` (`7 > 6`). From `(Straight, Straight)` $\to$ either player switches to `Swerve` (`2 > 0`). Arrows push away from the diagonal and lock onto the two off-diagonal boxes!
- **Two Pure Nash Equilibria:** **`(Swerve, Straight) = (2, 7)`** and **`(Straight, Swerve) = (7, 2)`**.
- **The Big Lesson:** This is an **anti-coordination** game—you want to do the *opposite* of your opponent! *(Keep these exact numbers `(6,6), (2,7), (7,2), (0,0)` in mind—they will perform a jaw-dropping magic trick in [Level 2](./02-mixed-strategies-and-minimax.md) and return in animal evolution in [Level 4](./04-repeated-games-and-evolution.md)!)*
- **Real-World Twins:** Merging two lanes of highway traffic, nuclear standoffs (the 1962 Cuban Missile Crisis), labor strikes, and animals fighting over territory.

---

### Zoo Game 4: Battle of the Sexes (Compromise & Coordination)

**The Story:** It's Friday night! Ryan wants to go to the **Arcade**; Maya wants to go to the **Movies**. Here's the catch: both of you are best friends, so **hanging out together** at your second-choice spot is *way* better than going to your favorite spot alone! Suppose both phones died, so you have to pick blindly.

| Ryan \ Maya | Arcade | Movies |
| :--- | :---: | :---: |
| **Arcade** | **`(3*, 2*)`** | `(0, 0)` |
| **Movies** | `(0, 0)` | **`(2*, 3*)`** |

- **Best-Response Arrows:** From `(Arcade, Movies)` $\to$ Ryan switches to `Movies` (`2 > 0`) or Maya switches to `Arcade` (`2 > 0`). From `(Movies, Arcade)` $\to$ Ryan switches to `Arcade` (`3 > 0`) or Maya switches to `Movies` (`3 > 0`). Arrows pull into both matching corners!
- **Two Pure Nash Equilibria:** **`(Arcade, Arcade) = (3, 2)`** and **`(Movies, Movies) = (2, 3)`**.
- **The Big Lesson:** Both players want to **coordinate** on the same choice, yet they disagree on *which* choice is better. Communication, traditions, or flipping a coin suddenly become super valuable!
- **Real-World Twins:** Tech standards (USB-C vs. Lightning cables, Blu-ray vs. HD-DVD), deciding which side of the road a country drives on, and friends agreeing on a pizza place.

---

### Zoo Game 5: Matching Pennies (Pure Mind Games!)

**The Story:** Ryan and Maya each secretly place a penny **Heads** or **Tails** under their hand, then reveal at the same time.
- If the coins **MATCH** (`HH` or `TT`), Ryan wins `+1` coin from Maya.
- If the coins **DIFFER** (`HT` or `TH`), Maya wins `+1` coin from Ryan.

| Ryan \ Maya | Heads (`H`) | Tails (`T`) |
| :--- | :---: | :---: |
| **Heads (`H`)** | `(1*, -1)` | `(-1, 1*)` |
| **Tails (`T`)** | `(-1, 1*)` | `(1*, -1)` |

```mermaid
flowchart LR
    HH["(H, H): Ryan wins"] -->|"Maya switches to T"| HT["(H, T): Maya wins"]
    HT -->|"Ryan switches to T"| TT["(T, T): Ryan wins"]
    TT -->|"Maya switches to H"| TH["(T, H): Maya wins"]
    TH -->|"Ryan switches to H"| HH
```

- **Pure Nash Equilibria:** **ZERO!** Look at the table—not a single box has two stars! Wherever you land, the loser immediately wants to switch, sending the best-response arrows chasing each other around an endless loop.
- **The Big Lesson:** In pure competition games, **being predictable is fatal**. You need controlled randomness—which unlocks **Mixed Strategies** in [Level 2](./02-mixed-strategies-and-minimax.md)!
- **Real-World Twins:** Soccer penalty kicks, tennis serves, spy-vs-spy codebreaking, and calling bluffs in poker.

---

### Zoo Game 6: Rock-Paper-Scissors (The 3×3 Cycle)

Everyone knows this recess classic—now see it through game-theory X-ray glasses (`+1` for win, `0` for tie, `-1` for loss):

| Ryan \ Maya | Rock | Paper | Scissors |
| :--- | :---: | :---: | :---: |
| **Rock** | `(0, 0)` | `(-1, 1*)` | `(1*, -1)` |
| **Paper** | `(1*, -1)` | `(0, 0)` | `(-1, 1*)` |
| **Scissors** | `(-1, 1*)` | `(1*, -1)` | `(0, 0)` |

- **Best-Response Arrows:** Every tie cell pushes either player to switch to the winning counter (`Rock` $\to$ `Paper` $\to$ `Scissors` $\to$ `Rock`), and every win-loss cell pushes the loser to switch—an endless 3-way loop with zero double-starred boxes!
- **Pure Nash Equilibria:** **ZERO!** Every choice has a kryptonite counter (`Rock` crushed by `Paper` cut by `Scissors` smashed by `Rock`).
- **Real-World Twins:** Male **side-blotched lizards** in California actually play real-life Rock-Paper-Scissors with three mating strategies (more in [Level 4](./04-repeated-games-and-evolution.md)!), and video game balance triangles (Tank vs. Assassin vs. Mage).

---

### Pause & Try It, Ryan! #3: Spot the Hidden Zoo Game

You and Leo are logging into an online co-op video game, and chat is down. You must pick **Server North** (has awesome rare boss loot, but you need TWO players to beat the boss!) or **Server South** (easy solo farming). Payoffs are `(Ryan's fun, Leo's fun)`:

| Ryan \ Leo | Server North | Server South |
| :--- | :---: | :---: |
| **Server North** | `(4, 4)` | `(0, 2)` |
| **Server South** | `(2, 0)` | `(2, 2)` |

1. Use the Star Method to find ALL Pure-Strategy Nash Equilibria.
2. Which classic Zoo Game is this wearing a video-game costume?

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Star Method:**
   - **Ryan (Row — compare vertically):**
     - If Leo picks `North`: `4` (North) vs. `2` (South) $\implies$ star `4*` at `(North, North)`.
     - If Leo picks `South`: `0` (North) vs. `2` (South) $\implies$ star `2*` at `(South, South)`.
   - **Leo (Column — compare horizontally):**
     - If Ryan picks `North`: `4` (North) vs. `2` (South) $\implies$ star `4*` at `(North, North)`.
     - If Ryan picks `South`: `0` (North) vs. `2` (South) $\implies$ star `2*` at `(South, South)`.
   - **Two Pure Nash Equilibria:** **`(Server North, Server North) = (4, 4)`** and **`(Server South, Server South) = (2, 2)`**!
2. **Hidden Zoo Game:** This is **Stag Hunt**! Both of you want the high-reward `(4, 4)` team boss, yet if you worry Leo will play it safe, you play it safe too and get stuck at `(2, 2)`.

</details>

---

## 6. Pareto Efficiency & Braess's Paradox (When Smart Moves Hurt Everyone!)

In the Prisoner's Dilemma, smart individual choices led to `(1, 1)` even though `(3, 3)` was strictly better for *both* players. Economist **Vilfredo Pareto** gave us exact language to talk about wasted potential.

- A **Pareto Improvement** is a change that makes **at least one player better off** without making **anyone else worse off**.
- An outcome is **Pareto Efficient** (or **Pareto Optimal**) if **no Pareto Improvement is possible**—meaning you literally cannot help one person without hurting someone else.

Look back at the Prisoner's Dilemma `(3,3), (0,5), (5,0), (1,1)`:
- Is `(1, 1)` Pareto Efficient? **NO!** Moving to `(3, 3)` makes *both* players happier (a huge Pareto Improvement).
- Is `(3, 3)` Pareto Efficient? **YES!** Neither player can exceed `3` without dropping the other player down to `0`.
- **Plot Twist:** Are `(5, 0)` and `(0, 5)` Pareto Efficient too? **YES!** Because to move away from `(5, 0)`, you would have to lower Ryan's score from `5`.

> **Common Trap!**
> **Pareto Efficiency is about ZERO WASTE, NOT FAIRNESS!** Giving 100 coins to Ryan and 0 coins to Maya is technically Pareto Efficient because you can't give Maya a coin without taking one from Ryan. Never confuse "efficient" with "fair"!

### Mind-Blower: Braess's Paradox (Adding a Road Makes Traffic *Worse*!)

Think Prisoner's Dilemma only happens with two people? Wait until you see **Braess's Paradox** (discovered by mathematician Dietrich Braess in 1968).

**The Story:** Every morning, **4,000 parents** drive kids from **Home (`Start`)** to **School (`End`)**. There are two routes:
- **Top Route (`Start -> A -> End`):** First a narrow bridge `Start -> A` whose travel time depends on traffic: if $T$ cars use it, it takes $\frac{T}{100}$ minutes. Then a wide highway `A -> End` that always takes **45 minutes**.
- **Bottom Route (`Start -> B -> End`):** First a wide highway `Start -> B` that always takes **45 minutes**. Then a narrow bridge `B -> End` that takes $\frac{T}{100}$ minutes if $T$ cars use it.

```mermaid
flowchart LR
    Start["Home (4,000 cars)"] -->|"Narrow Bridge: T/100 min"| A["Junction A"]
    A -->|"Wide Highway: 45 min"| End["School"]
    Start -->|"Wide Highway: 45 min"| B["Junction B"]
    B -->|"Narrow Bridge: T/100 min"| End
    A -.->|"NEW Shortcut: 0 min!"| B
```

#### Before the Shortcut Is Built
The 4,000 cars split evenly: **2,000** take the Top Route and **2,000** take the Bottom Route.
- **Top commute time:** $\frac{2000}{100} + 45 = 20 + 45 = \mathbf{65\text{ minutes}}$.
- **Bottom commute time:** $45 + \frac{2000}{100} = 45 + 20 = \mathbf{65\text{ minutes}}$.

Is this a Nash Equilibrium? **Yes!** If any single driver switches from Top to Bottom, Bottom gets 2,001 cars ($\frac{2001}{100} + 45 = 65.01$ minutes), which is slower. Nobody wants to switch. Everyone gets to school in **65 minutes**.

#### Now the City Builds a Magical 0-Minute One-Way Tunnel from `A` to `B`!
Everyone cheers—a super-fast shortcut! Now watch what every rational driver does:
1. Leaving **Home**, compare `Start -> A` vs. `Start -> B`. Even if **all 4,000 cars** pack onto `Start -> A`, it takes at most $\frac{4000}{100} = 40$ minutes—which STILL beats the 45-minute highway `Start -> B`! So **every single driver chooses `Start -> A`!**
2. Arriving at **Junction A**, compare `A -> End` (45 minutes) vs. taking the tunnel `A -> B -> End` ($0 + \frac{T}{100}$ minutes). Even if **all 4,000 cars** take `B -> End`, it takes at most $\frac{4000}{100} = 40$ minutes—which STILL beats 45 minutes! So **every single driver chooses `A -> B -> End`!**

Taking `Start -> A -> B -> End` is a **strictly dominant route** for every driver! Now calculate everyone's new commute time when all 4,000 cars pile onto both narrow bridges:
$$\text{Total Commute} = \frac{4000}{100} + 0 + \frac{4000}{100} = 40 + 0 + 40 = \mathbf{80\text{ minutes!}}$$

Read that again, Ryan: **adding a brand-new 0-minute shortcut made EVERY SINGLE DRIVER 15 minutes slower** (from 65 minutes up to 80 minutes)! Closing the shortcut instantly speeds everyone back up to 65 minutes!

**Official Term & Why It Matters:** Computer scientists measure this selfish traffic penalty using the **Price of Anarchy (PoA)**—the ratio of the worst Nash Equilibrium cost to the best coordinated (socially optimal) cost:
$$\text{Price of Anarchy} = \frac{80\text{ minutes}}{65\text{ minutes}} = \frac{16}{13} \approx 1.23$$
Selfish routing wastes about **23% extra commute time**! (We'll revisit Price of Anarchy for internet packets and AI routing in [Level 8](./08-behavioral-algorithmic-and-frontiers.md).)

---

### Pause & Try It, Ryan! #4: Fixing Braess's Paradox

Suppose instead of a 0-minute tunnel, the city builds a slower bridge from `A` to `B` that takes **$t$ minutes**. Starting from the balanced 2,000 / 2,000 split (where everyone commutes in 65 minutes), what is the **smallest** travel time $t$ so that **zero drivers** are even tempted to switch onto the zig-zag route `Start -> A -> B -> End`?

<details>
<summary>Tap to reveal step-by-step answer</summary>

- At the balanced 2,000 / 2,000 split:
  - `Start -> A` currently takes $\frac{2000}{100} = 20$ minutes.
  - `B -> End` currently takes $\frac{2000}{100} = 20$ minutes.
- If one driver tries switching onto the zig-zag shortcut `Start -> A -> B -> End`, their commute time is approximately:
  $$20 + t + 20 = 40 + t \text{ minutes}$$
- For no driver to prefer this over their current **65-minute** commute, we need:
  $$40 + t \ge 65 \implies t \ge \mathbf{25\text{ minutes}}$$
- Weirdly, making the shortcut *at least 25 minutes slow* saves the city from the 80-minute traffic jam!

</details>

---

## 7. Zero-Sum vs. Non-Zero-Sum Games

Before we wrap Level 1, zoom out and sort every game you just saw into two huge universes:

| Universe | The Rule | Payoff Sum | Examples | Strategic Mindset |
| :--- | :--- | :--- | :--- | :--- |
| **Zero-Sum (Constant-Sum)** | Pure tug-of-war: every `+1` you gain is `-1` your opponent loses! | Always adds to `0` (or a fixed constant like `100%`) | Matching Pennies, Rock-Paper-Scissors, Chess, Penalty Kicks | Pure competition—outsmart and stay unpredictable |
| **Non-Zero-Sum** | The total pie can **grow** OR **shrink**! Both can win together or crash together. | Varies from box to box! | Prisoner's Dilemma, Stag Hunt, Chicken, Battle of the Sexes, Trade | Mix of cooperation, trust, coordination, and competition |

> **Common Trap!**
> One of the biggest mistakes people make in real life is treating **non-zero-sum** games (like school projects, friendships, or trade) as if they were **zero-sum**! When you trade your extra trading card for a friend's spare card that you needed, *both* of you walk away happier—the total pie actually grew!

---

## Real-World Sightings

- **42nd Street in New York City (1990) & Cheonggyecheon Expressway in Seoul (2003):** City planners closed major roads—and traffic flow across the surrounding neighborhoods *improved*! Real-life Braess's Paradox in action!
- **Streaming & Tech Format Wars:** Blu-ray vs. HD-DVD and VHS vs. Betamax were real-world **Battle of the Sexes** games worth billions of dollars.
- **Climate Agreements:** Countries deciding whether to cut carbon emissions face a giant multi-player **Prisoner's Dilemma** (or **Stag Hunt** when green technology gets cheaper!).

---

## Chapter Cheat-Card Summary

- **Game vs. Decision:** A game exists whenever your best move depends on another thinking player's move.
- **Payoff Matrix (R-C Rule):** **Row** player reads the **first** number (compare vertically); **Column** player reads the **second** number (compare horizontally).
- **Rationality $\neq$ Selfishness:** Rational just means acting consistently toward whatever you value.
- **Common Knowledge:** Everyone knows X, everyone knows everyone knows X, and so on—the engine behind Muddy Foreheads and **IEDS**.
- **Dominance & IEDS:** Cross out strictly dominated strategies step by step. (Watch out: elimination order can matter for *weak* dominance!)
- **Nash Equilibrium:** The **No-Regret Zone**—every player is playing a best response, so no one gains by unilaterally switching.
- **The Classic Zoo:** Prisoner's Dilemma (1 bad Nash), Stag Hunt (2 Nash: trust vs. safe), Chicken (2 anti-coordination Nash), Battle of the Sexes (2 coordination Nash), Matching Pennies & RPS (0 pure Nash!).
- **Pareto Efficiency vs. Nash:** Nash equilibria can waste value (Prisoner's Dilemma, Braess's Paradox). Pareto Efficiency means zero waste—not necessarily fairness.

---

**Ready for the next superpower, Ryan?** Matching Pennies and Rock-Paper-Scissors had *zero* pure Nash equilibria—so how do pros play them without getting read like an open book? Jump into **[Level 2 — Randomness, Bluffing & Zero-Sum Mastery](./02-mixed-strategies-and-minimax.md)**, or test your skills in the **[Interactive Playground (Tab 1)](./playground.html)**!
