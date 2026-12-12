# Level 3 — Moves Over Time, Threats & Promises

> **Chapter Hero Header**
> - **Level:** 3 of 8 — Dynamic Games, Game Trees & Bargaining
> - **Reading Time:** ~25–30 minutes
> - **What You'll Unlock:** Extensive-Form Game Trees, Information Sets, Backward Induction, Zermelo's Theorem, the 5-Pirate Gold Puzzle, the Centipede Game, Credible vs. Empty Threats, Subgame Perfect Nash Equilibrium (SPNE), Schelling's Strategic Commitment ("Burning Your Boats"), First-Mover vs. Second-Mover Advantage (Cournot vs. Stackelberg), Ultimatum & Dictator Games, Rubinstein Alternating-Offers Bargaining, and the Nash Bargaining Solution.
> - **Prerequisite Check:** Best Responses and Pure Nash Equilibrium from [Level 1](./01-foundations-and-normal-form.md), plus basic algebra (like solving $x = 1 - 0.8x$). Zero calculus needed—we'll use a cool rectangle trick instead!
> - **Jump To:** [Academy Roadmap](./00-START-HERE-roadmap.md) | [Previous: Level 2](./02-mixed-strategies-and-minimax.md) | [Interactive Playground](./playground.html) | [Next: Level 4](./04-repeated-games-and-evolution.md)

---

## 1. Extensive-Form Games (Drawing Games as Trees!)

In Levels 1 and 2, players locked in their moves at the **exact same instant**, like throwing Rock-Paper-Scissors on "shoot!"

Real life rarely happens all at once. In Chess, card trades, business rivalries, and negotiating allowance with your parents, **someone moves first, someone else sees what happened, and then responds**. To map out time, game theorists upgrade from grids to **Game Trees**—officially called **Extensive-Form Games**.

### Anatomy of a Game Tree

Every game tree has four simple parts:
1. **The Root:** The starting point at the top (or left), where the very first decision happens.
2. **Decision Nodes:** Spots labeled with whichever player chooses next.
3. **Branches:** Arrows showing every legal action available from that node.
4. **Leaves (Terminal Nodes):** The endpoints of the tree, showing final payoffs `(Player 1, Player 2)`—always **First Mover's score first, Second Mover's score second**!

### Perfect vs. Imperfect Information & Information Sets

- A game has **Perfect Information** if every player can see **every previous move** made so far (like Chess, Checkers, and Tic-Tac-Toe).
- A game has **Imperfect Information** if a player must choose **without knowing** what happened on an earlier branch (like Poker, Battleship, or even simultaneous Matching Pennies!).

How do you draw "I can't see which branch we're on" inside a tree? You link those indistinguishable decision nodes with a **dashed line**—called an **Information Set**! Look at how even simultaneous **Matching Pennies** can be drawn as a tree:

```mermaid
flowchart TD
    R["Root: Ryan chooses"] -->|"Heads"| M1["Maya's Turn (Node 1)"]
    R -->|"Tails"| M2["Maya's Turn (Node 2)"]
    M1 -.-|"Information Set: Maya cannot tell Node 1 from Node 2!"| M2
    M1 -->|"Heads"| L1["(1, -1)"]
    M1 -->|"Tails"| L2["(-1, 1)"]
    M2 -->|"Heads"| L3["(-1, 1)"]
    M2 -->|"Tails"| L4["(1, -1)"]
```

Because `Node 1` and `Node 2` are connected in one Information Set, Maya cannot pick "Heads at Node 1 and Tails at Node 2"—she has to pick the **same** move across the whole information set because she cannot see Ryan's coin!

> **Common Trap!**
> Don't confuse an **Action** with a **Strategy** in a game tree! An *action* is one arrow at one node. A **Strategy** is a **complete playbook** telling you what you would do at *every single one* of your decision nodes—including branches that might never even be reached! (You'll see why that matters enormously in Section 3!)

---

## 2. Backward Induction ("Start at the Finish Line!")

Ever try solving a giant paper maze by starting at the **FINISH** and tracing backwards to the **START**? It's ten times easier because you instantly see which paths are dead ends!

Game theorists do the exact same thing on perfect-information game trees. It is called **Backward Induction**:
1. Jump to the **very last** decision nodes (just above the leaves).
2. Figure out what that last player will rationally choose, and cross out the worse branch.
3. Replace that node with the winning payoff, step **one level up**, and repeat all the way back to the Root!

### Zermelo's Theorem (1913): Why Tic-Tac-Toe Is "Solved"

Mathematician **Ernst Zermelo** applied Backward Induction to finite 2-player zero-sum games of perfect information (with no dice or hidden cards) and proved **Zermelo's Theorem**:

In every such game—Tic-Tac-Toe, Connect Four, Checkers, Nim, even Chess—**one of three things MUST be mathematically true** under perfect play:
1. **Player 1** has a guaranteed winning strategy (proven true for **Connect Four**!), OR
2. **Player 2** has a guaranteed winning strategy, OR
3. **Both players** can guarantee at least a **Draw** (proven true for **Tic-Tac-Toe** and **Checkers**!).

*(Even Chess has one exact Zermelo verdict hidden inside its giant tree of over $10^{40}$ positions—we just haven't finished climbing backwards from the leaves yet, though grandmasters and supercomputers strongly suspect it's a Draw! And in [Level 8](./08-behavioral-algorithmic-and-frontiers.md), you'll learn a dazzling binary shortcut to win the game of **Nim** every single time!)*

---

### Legendary Puzzle #1: The 5-Pirate Gold Puzzle!

Ready to see Backward Induction produce one of the most shocking answers in all of math?

**The Story:** Five hyper-smart pirates—numbered from **Captain #5** (most senior) down to **Rookie #1** (most junior)—just found a chest of **100 gold coins**. Here are the strict pirate rules:
1. The **most senior surviving pirate** proposes how to divide all 100 coins among the surviving crew.
2. **Everyone alive** (including the proposer!) votes **Yes** or **No**.
3. If **at least half** ($\ge 50\%$) vote **Yes** (ties PASS!), the split happens and the game ends.
4. If **fewer than half** vote **Yes**, the proposer walks the plank (thrown overboard!), and the next most senior pirate proposes.
5. **Pirate Priorities (strict order):**
   - Priority 1: **Stay alive!**
   - Priority 2: **Get as many gold coins as possible!**
   - Priority 3 (**Grumpy Tie-Breaker**): If voting Yes and voting No give a pirate the exact same number of coins, they vote **No** (just to toss the captain overboard!). *Meaning: to buy a pirate's Yes vote, you must offer them **at least 1 coin MORE** than they would get if you died!*

What should **Captain #5** propose to survive AND keep the most gold? Most people guess Captain #5 has to give away almost everything so the crew doesn't toss him overboard. **Watch Backward Induction destroy that intuition!**

Let's start at the finish line—with **only 1 pirate left**—and climb backwards to 5!

| Pirates Alive | Votes Needed to Pass ($\ge 50\%$) | Proposer's Optimal Split `(P5, P4, P3, P2, P1)` | Who Votes Yes? | Why It Works! |
| :--- | :---: | :---: | :---: | :--- |
| **1 (`P1`)** | `1 of 1` | `(-, -, -, -, 100)` | `P1` | `P1` is alone—keeps all 100 coins! |
| **2 (`P2, P1`)** | `1 of 2` | `(-, -, -, 100, 0)` | `P2` | `P2` votes Yes for himself = 50% (passes!). `P1` gets **0**! |
| **3 (`P3..P1`)** | `2 of 3` | `(-, -, 99, 0, 1)` | `P3, P1` | If `P3` dies, `P1` gets `0`. Offering `P1` **1 coin** beats `0`! `P2` would demand 101 (impossible), so skip `P2`. |
| **4 (`P4..P1`)** | `2 of 4` | `(-, 99, 0, 1, 0)` | `P4, P2` | `P4` needs only **1** ally! If `P4` dies, `P2` gets `0`. Offering `P2` **1 coin** buys `P2`'s vote! |
| **5 (`P5..P1`)** | `3 of 5` | **`(98, 0, 1, 0, 1)`** | **`P5, P3, P1`** | `P5` needs **2** allies! If `P5` dies, `P3` and `P1` both get `0`. Offering **1 coin each** buys both votes! |

**JAW-DROPPING RESULT:** Captain #5 proposes **`(98, 0, 1, 0, 1)`**—keeping **98 out of 100 gold coins** for himself, giving **1 coin** to Pirate #3 and **1 coin** to Pirate #1, and giving **0** to #4 and #2! Pirates #5, #3, and #1 vote **Yes** (3 out of 5 = 60%), and the deal passes instantly!

---

### Legendary Puzzle #2: The Centipede Game (When Backward Induction Gets *Weird*)

Now let's test whether Backward Induction always matches how real humans behave!

**The Story:** Ryan and Maya sit across a table with a magic jar of coins. You take turns choosing **Take** (grab the bigger pile now and end the game!) or **Pass** (let the jar double and hand the choice to your friend!). Suppose there are 4 turns:

```mermaid
flowchart LR
    N1["Stage 1: Ryan"] -->|"Pass"| N2["Stage 2: Maya"]
    N1 -->|"Take"| L1["(2, 0)"]
    N2 -->|"Pass"| N3["Stage 3: Ryan"]
    N2 -->|"Take"| L2["(1, 4)"]
    N3 -->|"Pass"| N4["Stage 4: Maya"]
    N3 -->|"Take"| L3["(8, 2)"]
    N4 -->|"Pass"| L5["(12, 12)"]
    N4 -->|"Take"| L4["(4, 16)"]
```

Walk backwards from **Stage 4** to **Stage 1**:
1. **Stage 4 (Maya):** Compare `Take` (`16` coins for Maya) vs. `Pass` (`12` coins for Maya). Since $16 > 12$, Maya chooses **`Take`** $\to (4, 16)$.
2. **Stage 3 (Ryan):** Ryan knows if he passes, Maya will Take at Stage 4, leaving Ryan with `4`. Compare `Take` (`8` for Ryan) vs. `Pass` (`4` for Ryan). Since $8 > 4$, Ryan chooses **`Take`** $\to (8, 2)$!
3. **Stage 2 (Maya):** Maya knows if she passes, Ryan will Take at Stage 3, leaving Maya with `2`. Compare `Take` (`4`) vs. `Pass` (`2`). Maya chooses **`Take`** $\to (1, 4)$!
4. **Stage 1 (Ryan):** Ryan knows if he passes, Maya will Take at Stage 2, leaving Ryan with `1`. Compare `Take` (`2`) vs. `Pass` (`1`). Ryan chooses **`Take`** on the **very first move** $\to \mathbf{(2, 0)}$!

**The Paradox:** Pure Backward Induction collapses the entire game on Turn 1, giving `(2, 0)`—leaving a whopping `(12, 12)` sitting untouched on the table!

**Why do real humans pass for a round or two?** In lab experiments, almost *nobody* takes on Turn 1! Why? Because you don't need Maya to be "dumb"—you only need a small chance that Maya might be **friendly/trusting**, OR that Maya thinks *you* might pass too! Passing once risks losing `1` coin (getting `1` instead of `2`) for a shot at winning `8` or `12` coins! *(We'll explore real human psychology much deeper in [Level 8](./08-behavioral-algorithmic-and-frontiers.md).)*

---

## 3. Credible vs. Empty Threats & Subgame Perfect Nash Equilibrium (SPNE)

Here is one of the sharpest detective skills in all of Game Theory: **spotting an empty bluff!**

**The Story (The Neighborhood Lemonade Turf War):**
Maya currently owns the only lemonade stand on Maple Street and earns **10 coins** a day. Ryan is thinking about opening a rival stand right across the street!
- **Move 1 (Ryan):** Choose **`Stay Out`** (Ryan earns `0`, Maya keeps `10` $\to (0, 10)$) or **`Enter`** the street.
- **Move 2 (Maya, if Ryan Enters):** Choose **`Share`** peacefully (both split customers and earn `(5, 5)`) or launch a **`Price War`** (slash prices to 1 cent so BOTH lose money: `(-2, -2)`!).

Before Ryan decides, Maya shouts across the street: *"Don't even think about setting up a stand, Ryan! If you Enter, I'll start a Price War and crush us both!"*

Should Ryan be scared? Let's draw BOTH the **Game Tree** AND the **2×2 Normal-Form Matrix**!

```mermaid
flowchart TD
    R["Root: Ryan (Challenger)"] -->|"Stay Out"| L1["(0, 10)"]
    R -->|"Enter"| M["Subgame: Maya (Incumbent)"]
    M -->|"Share (BEST!)"| L2["(5, 5)"]
    M -->|"Price War (Empty Threat!)"| L3["(-2, -2)"]
```

Now look at the exact same game written as a 2×2 matrix of complete strategies:

| Ryan \ Maya | Plan: Share (if Enter) | Plan: Price War (if Enter) |
| :--- | :---: | :---: |
| **Stay Out** | `(0, 10*)` | **`(0*, 10*)`** |
| **Enter** | **`(5*, 5*)`** | `(-2, -2)` |

WAIT A SECOND!! Look at the Star Method in the 2×2 matrix—there are **TWO** Nash Equilibria!
1. **`(Enter, Share) = (5, 5)`** — makes total sense!
2. **`(Stay Out, Price War) = (0, 10)`** — **HOLD EVERYTHING!** How is `(Stay Out, Price War)` a Nash Equilibrium?!
   - Given Maya's threat of `Price War`: Ryan compares `Stay Out` (`0`) vs. `Enter` (`-2`) $\implies$ Ryan prefers `Stay Out`!
   - Given Ryan chooses `Stay Out`: Maya earns `10` *no matter what* she planned to do if Ryan entered, so she has zero reason to change her plan!

Technically, `(Stay Out, Price War)` passes the Level 1 Nash test—**yet it is built completely on a FAKE, NON-CREDIBLE THREAT!** If Ryan calls Maya's bluff and actually **Enters**, Maya stands at her node comparing **`+5`** (`Share`) versus **`-2`** (`Price War`). No rational Maya will burn down her own lemonade stand just to punish Ryan!

### Enter Reinhard Selten & Subgame Perfect Nash Equilibrium (SPNE)

In 1965, German economist **Reinhard Selten** (who shared the 1994 Nobel Prize with John Nash!) fixed this exact loophole with a sharper rule:

- A **Subgame** is any smaller tree inside the main tree that starts at a **single decision node** (never cutting through the middle of a multi-node information set!) and includes everything hanging below it.
  - Our Lemonade game has **2 subgames**: (1) the whole tree starting at Ryan's Root, and (2) the smaller subgame starting at Maya's node after Ryan Enters.
- **Official Term — Subgame Perfect Nash Equilibrium (SPNE):** A strategy profile is **Subgame Perfect** if it forms a Nash Equilibrium inside **EVERY single subgame**—even subgames that are never reached!

Check `(Stay Out, Price War)` inside Maya's subgame:
- Is `Price War` a Nash Equilibrium of Maya's subgame? **NO!** Because `Share` (`+5`) beats `Price War` (`-2`)!
- Therefore, **SPNE eliminates the empty threat!**
- **Unique SPNE:** **`(Enter, Share)`** with payoffs **`(5, 5)`**! *(In every finite perfect-information game, Backward Induction finds the SPNE automatically! Try stepping through this exact tree interactively in Tab 3 of the [Interactive Playground](./playground.html)!)*

> **Common Trap!**
> Students often say *"An empty threat is NOT a Nash Equilibrium."* Watch out—an empty threat **CAN** be a Nash Equilibrium! That's the *whole reason* we need **Subgame Perfect Nash Equilibrium (SPNE)** to filter out the fake bluffs from the credible ones!

---

### Pause & Try It, Ryan! #1: The Sibling TV Remote Bluff

Your little brother **Leo** wants to watch cartoons while you want to watch a show you both enjoy.
- **Move 1 (Leo):** `Ask Nicely` $\to$ ends immediately at `(4, 4)` *(Leo gets `4`, Ryan gets `4`)*. Or `Grab Remote` $\to$ goes to Ryan!
- **Move 2 (Ryan, if Leo Grabs):** `Give In` $\to$ `(6, 2)` *(Leo loves his cartoon, Ryan gets annoyed)*. Or `Tell Mom` $\to$ `(0, 0)` *(Mom turns off the TV for BOTH of you!)*.

1. Solve the game by Backward Induction to find the unique **SPNE**.
2. Explain why `(Ask Nicely, Tell Mom)` IS a regular Nash Equilibrium, yet NOT Subgame Perfect!

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Backward Induction (SPNE):**
   - Start at **Ryan's node** (after Leo grabs the remote): Ryan compares `Give In` (`2`) vs. `Tell Mom` (`0`). Since $2 > 0$, Ryan rationally chooses **`Give In`**!
   - Step back to **Leo's node**: Knowing Ryan will Give In, Leo compares `Ask Nicely` (`4`) vs. `Grab Remote` (`6`). Since $6 > 4$, Leo chooses **`Grab Remote`**!
   - **Unique SPNE:** **`(Grab Remote, Give In)`** with payoffs **`(6, 2)`**.
2. **Why `(Ask Nicely, Tell Mom)` is a Nash Equilibrium (but NOT SPNE):**
   - If Leo truly believes Ryan will `Tell Mom`, Leo prefers `Ask Nicely` (`4`) over `Grab Remote` (`0`).
   - If Leo chooses `Ask Nicely`, Ryan's node is never reached—so Ryan gets `4` regardless of what he planned! Neither can improve unilaterally, so it's a Nash Equilibrium.
   - However, inside Ryan's subgame, `Tell Mom` (`0`) loses to `Give In` (`2`). It fails the subgame test—it is an **empty threat**!

</details>

---

### Pause & Try It, Ryan! #2: The 6-Pirate Gold Puzzle!

Remember our 5-pirate table where `P5` survived with **`(P5: 98, P4: 0, P3: 1, P2: 0, P1: 1)`**? Suppose **one more pirate** climbs aboard—now there are **6 pirates** (`P6` down to `P1`) splitting 100 gold coins under the exact same rules (ties $\ge 50\%$ pass!).

What exact split should **Captain `P6`** propose?

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Votes needed:** At least half of 6 = **3 votes**. Since `P6` votes Yes for himself, he needs **2 allies**.
2. **Check what happens if `P6` walks the plank:** We drop to the 5-pirate split we already solved:
   `P5: 98, P4: 0, P3: 1, P2: 0, P1: 1`.
3. **Find the 2 cheapest votes to buy:**
   - `P4` gets `0` if `P6` dies $\implies$ offer `P4` **1 coin**!
   - `P2` gets `0` if `P6` dies $\implies$ offer `P2` **1 coin**!
   - Everyone else (`P5`, `P3`, `P1`) would cost at least 2 coins (or 99 coins!).
4. **Optimal Proposal:** **`(P6: 98, P5: 0, P4: 1, P3: 0, P2: 1, P1: 0)`**! `P6`, `P4`, and `P2` vote Yes (3 of 6 = 50% $\implies$ PASSED!). Captain `P6` STILL keeps 98 coins!

</details>

---

## 4. Strategic Commitment & "Burning Your Boats" (Thomas Schelling)

Wait a second! Look back at Maya in our **Lemonade Turf War**. Her `Price War` threat failed because Ryan knew Maya still had the *choice* to `Share` (`+5 > -2`).

What if Maya could **destroy her own `Share` option in advance**—publicly tying her own hands?!

### The Legend of Burning Your Boats

In history, generals like **Xiang Yu** in ancient China and **Hernán Cortés** in 1519 famously **burned their own ships** after landing on enemy shores! Why would you destroy your own escape route?!
- Because now your own soldiers know retreat is impossible, AND the **enemy sees** you literally cannot run away—making your threat to fight to the finish **100% credible**!

Nobel Prize winner **Thomas Schelling** turned this into one of the coolest ideas in Game Theory: **Strategic Commitment**!

Imagine playing **Chicken** on two bikes—and before the race begins, you **rip your own handlebars off and throw them into the bushes** while your opponent watches! Suddenly, *you cannot swerve even if you want to!* Your opponent's only rational move is to swerve!

Now watch Maya use **Pre-Commitment** in our Lemonade Turf War:
- Before Ryan decides, Maya posts a legally binding giant banner: **"GUARANTEED LOWEST PRICE: If ANY rival stand opens on this street, our lemonade automatically drops to 1 cent—or we pay every customer 100 coins!"**
- That banner **erases Maya's `Share` branch** from the game tree!

```mermaid
flowchart TD
    R["Root: Ryan (after Maya signs Price-War Contract)"] -->|"Stay Out (BEST!)"| L1["(0, 10)"]
    R -->|"Enter"| M["Maya (Hands Tied!)"]
    M -->|"Automatic Price War"| L3["(-2, -2)"]
```

Now solve by Backward Induction: if Ryan Enters, Maya is locked into `(-2, -2)`. So Ryan compares `Stay Out` (`0`) vs. `Enter` (`-2`), and chooses **`Stay Out`**! Maya keeps the entire street and earns **`10`** instead of `5`!

**Schelling's Paradox:** *Sometimes having **FEWER** choices makes you **STRONGER**!*

*(Schelling also named **Brinkmanship**—"the threat that leaves something to chance." If nobody believes you'd deliberately jump off a cliff, you might edge dangerously close to the slippery rim where a gust of wind could knock both of you off, forcing your rival to back down!)*

> **Common Trap!**
> A secret commitment does NOTHING! If you rip off your handlebars *inside your garage where your rival can't see*, they think you can still swerve—and you both crash! For strategic commitment to work, it must be **visible** AND **irreversible** (too costly to undo).

---

## 5. First-Mover vs. Second-Mover Advantage

Does going **first** give you an edge, or is it better to wait and go **second**? The answer in Game Theory is: **it depends on the game!** Let's see both sides clearly.

### Part A: Cournot (Simultaneous) vs. Stackelberg (Leader-Follower) Lemonade Stands!

**The Story:** Ryan and Maya both sell cold lemonade cups at the park. Thanks to Grandma's lemon tree, making each cup costs **0 coins**! However, park buyers will only pay so much—the more total cups ($q_R + q_M$) you two bring, the lower the price per cup:
$$\text{Price per cup} = 12 - (q_R + q_M) \text{ coins}$$
$$\text{Your Profit} = \text{Your Cups} \times \text{Price}$$

#### Zero-Calculus Secret: The Square-Beats-Rectangle Trick!
Suppose Maya brings $q_M$ cups, and Ryan wants to pick $q_R$ to maximize:
$$\text{Ryan's Profit} = q_R \times \big((12 - q_M) - q_R\big)$$
Notice the two factors $q_R$ and $(12 - q_M) - q_R$ always **add up to the exact same number**: $S = 12 - q_M$!
Think of a rectangle whose length and width add up to $S$ (for example, $10$). Which rectangle has the **biggest area**?
- $1 \times 9 = 9$
- $2 \times 8 = 16$
- $3 \times 7 = 21$
- $4 \times 6 = 24$
- **$5 \times 5 = 25$ (A SQUARE — right in the middle: $\frac{S}{2}$!)**

That one elementary geometry fact gives us **both players' exact Best-Response formulas** without a drop of calculus:
$$q_R^* = \frac{12 - q_M}{2}, \qquad q_M^* = \frac{12 - q_R}{2}$$

#### Case 1 — Cournot Competition (Simultaneous Moves)
Neither sees the other's batch before setting up. We look for a Nash Equilibrium where both formulas hold at once! Try $q_R = 4$ and $q_M = 4$:
- If Maya makes `4`, Ryan's best response is $\frac{12 - 4}{2} = \mathbf{4}$.
- If Ryan makes `4`, Maya's best response is $\frac{12 - 4}{2} = \mathbf{4}$.
- Price $= 12 - (4 + 4) = 4$ coins/cup.
- **Cournot Profits:** Ryan earns $4 \times 4 = \mathbf{16\text{ coins}}$; Maya earns $4 \times 4 = \mathbf{16\text{ coins}}$!

#### Case 2 — Stackelberg Competition (Ryan Moves FIRST, Maya Sees Ryan's Cups!)
Now suppose Ryan wakes up early, mixes a visible jug of $q_R$ cups, and sets it on the table **before** Maya mixes hers! Ryan uses **Backward Induction**—he knows Maya will respond with $q_M^* = \frac{12 - q_R}{2}$! Test Ryan's choices in a table:

| Ryan's First Move ($q_R$) | Maya's Best Response ($q_M^* = \frac{12 - q_R}{2}$) | Total Cups ($Q$) | Price ($12 - Q$) | **Ryan's Profit** | Maya's Profit |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `4` | `4.0` | `8.0` | `4.0` | `16.0` | `16.0` |
| `5` | `3.5` | `8.5` | `3.5` | `17.5` | `12.25` |
| **`6`** | **`3.0`** | **`9.0`** | **`3.0`** | **`18.0` (MAX!)** | **`9.0`** |
| `7` | `2.5` | `9.5` | `2.5` | `17.5` | `6.25` |
| `8` | `2.0` | `10.0` | `2.0` | `16.0` | `4.0` |

WHOA!! Look at the jump from Cournot to Stackelberg:
- **Cournot (simultaneous):** `(4, 4)` $\implies$ Profits **`(16, 16)`**.
- **Stackelberg (Ryan leads):** **`(6, 3)`** $\implies$ Profits **`(18, 9)`**!

Because Ryan **committed first** to making `6` cups (more than Cournot's `4`), Maya saw the park was already pretty full and had to shrink her batch down to `3` cups! That is a textbook **First-Mover Advantage**!

#### When Does Going *Second* Win? (Second-Mover Advantage!)
Try playing **Rock-Paper-Scissors** or **Matching Pennies** where Player 1 has to show their hand **first**! Player 2 sees your move and beats you **100% of the time**! Similarly, in business, sometimes a second-mover startup lets the pioneer spend millions figuring out what customers like—and then copies the winning design cheaply!

---

### Pause & Try It, Ryan! #3: Can the Stackelberg Leader Over-Flood?

In our Stackelberg lemonade stand (`Price = 12 - (q_R + q_M)`), suppose Ryan gets super greedy and thinks, *"If making 6 cups beat 4 cups, I'll make **8 cups** to completely crush Maya!"*

Check the numbers: What is Maya's best response $q_M^*$, what is the new price, and how much profit does Ryan earn compared to `6` cups?

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Maya's best response:** $q_M^* = \frac{12 - 8}{2} = \mathbf{2\text{ cups}}$.
2. **Total cups and Market Price:** $Q = 8 + 2 = 10$ cups $\implies \text{Price} = 12 - 10 = \mathbf{2\text{ coins/cup}}$.
3. **Profits:**
   - Ryan: $8 \times 2 = \mathbf{16\text{ coins}}$ (DOWN from `18` coins!).
   - Maya: $2 \times 2 = \mathbf{4\text{ coins}}$.
4. **Lesson:** Flooding the market too hard crashes the price so low that you hurt yourself too—`6` cups is the exact Stackelberg sweet spot!

</details>

---

### Part B: The Ultimatum Game & The Dictator Game

Two tiny games became the most famous lab experiments in all of social science:

1. **The Ultimatum Game:** Someone hands Ryan **10 coins** to split with Maya.
   - **Move 1 (Ryan):** Propose any whole-coin split—say, keep `10 - x` and offer `x` to Maya.
   - **Move 2 (Maya):** Either **Accept** (both get the proposed split) or **Reject** (**BOTH get `0`!**).
   - **Backward Induction (if Maya only cares about coins):** Even if Ryan offers **1 coin** (`(9, 1)`), Maya compares `1` coin vs. `0` coins and **Accepts**! *(If fractional coins or `0` are accepted on indifference, Ryan takes almost the whole pot!)*
   - **Real-World Twist:** When researchers play this around the globe with real cash, proposers usually offer **4 or 5 coins**, and responders routinely **Reject** insulting offers of 1 or 2 coins—willing to give up free money just to punish unfairness!
2. **The Dictator Game:** Exact same setup, EXCEPT **Maya has NO reject button**—she simply takes whatever Ryan hands her. Pure selfishness predicts Ryan gives `0`. Yet in real experiments, many people STILL give **2 or 3 coins**, proving human generosity isn't *only* fear of getting rejected! *(We'll unpack fairness and social preferences in [Level 8](./08-behavioral-algorithmic-and-frontiers.md)!)*

---

## 6. Bargaining Theory: The Melting Ice Cream Cone (Rubinstein) & Nash Bargaining

In the Ultimatum Game, Ryan got a "take-it-or-leave-it" superpower. What happens in real negotiations—like trading cards or setting a price—when **both sides can say No and make a counter-offer**?

### Rubinstein Alternating-Offers Bargaining (1982)

**The Story:** Ryan and Maya just won a **100-coin giant ice cream tub** (or 100 coins to split), and it's sitting outside in the warm sun!
- **Round 1:** Ryan proposes a split. If Maya says **Yes**, done! If Maya says **No**, we wait until Round 2—**and 20% of the ice cream melts!** Only a fraction $\delta = 0.8 = \frac{4}{5}$ (called the **discount factor**) survives!
- **Round 2:** Maya proposes how to split the remaining **80%**! If Ryan says **No**, another 20% melts ($\delta^2 = 0.64$ left) and Ryan proposes in Round 3...

#### Warm-Up 1: Only 2 Rounds Allowed (Melts to 0 After Round 2!)
Solve by Backward Induction:
- **Round 2 (Maya proposes on 80 coins):** Since rejecting gives `0`, Maya keeps all **`80`** and offers Ryan **`0`**.
- **Round 1 (Ryan proposes on 100 coins):** Ryan knows Maya can walk away with `80` in Round 2. So Ryan offers Maya **`80`** right now and keeps $100 - 80 = \mathbf{20}$! Maya says Yes immediately (zero ice cream melts!).

#### Warm-Up 2: 3 Rounds Allowed
- **Round 3 (Ryan proposes on 64 coins):** Ryan keeps **`64`**, Maya gets **`0`**.
- **Round 2 (Maya proposes on 80 coins):** Maya offers Ryan `64` (so he says Yes) and keeps $80 - 64 = \mathbf{16}$.
- **Round 1 (Ryan proposes on 100 coins):** Ryan offers Maya **`16`** and keeps $100 - 16 = \mathbf{84}$! Maya says Yes immediately!

#### The Big Breakthrough: Infinite Rounds (No Final Deadline!)
What if you can keep making counter-offers **forever** while the ice cream keeps shrinking by $\delta$ each round? Israeli game theorist **Ariel Rubinstein** solved this in 1982 with **ONE brilliant line of algebra!**

Call the full starting pie `1` (`100%`), and suppose the unique SPNE gives whoever proposes first on a fresh pie a fraction **$x^*$**.
- Look at Round 2 (if Maya rejects Round 1): **Maya** is now the proposer on a shrunken pie of size $\delta$! Because an infinite game starting in Round 2 looks *identical* to an infinite game starting in Round 1 (just scaled by $\delta$), Maya will get **$\delta \cdot x^*$** in Round 2!
- Therefore, in Round 1, Ryan only needs to offer Maya **$\delta \cdot x^*$** right now to make her say Yes!
- That leaves Ryan with **$1 - \delta x^*$**! Since Ryan's Round-1 share IS $x^*$, we get:
$$x^* = 1 - \delta x^*$$

Solve this one-step junior-high equation!
$$x^* + \delta x^* = 1 \implies x^*(1 + \delta) = 1 \implies \mathbf{x^* = \frac{1}{1 + \delta}}$$

Plug in our melting factor $\delta = 0.8 = \frac{4}{5}$:
- **Ryan (First Mover) gets:** $\frac{1}{1 + 0.8} = \frac{1}{1.8} = \mathbf{\frac{5}{9} \approx 55.6\%}$ (about 55.6 coins!).
- **Maya (Second Mover) gets:** $1 - \frac{5}{9} = \mathbf{\frac{4}{9} \approx 44.4\%}$ (about 44.4 coins!).
- **Best of all:** Maya accepts **immediately in Round 1**—not a single drop of ice cream melts!

Notice two super intuitive insights:
1. **Patience is Power!** As the ice cream melts slower and slower ($\delta \to 1$), $\frac{1}{1 + 1} = \frac{1}{2}$—the first-mover advantage fades into a **50-50 split**! (And if one player is *more patient* than the other, the patient player walks away with a bigger slice!)
2. **Waiting Hurts:** Real-world strikes and stalled trades waste value—just like melting ice cream!

---

### Pause & Try It, Ryan! #4: Scorching Summer Day Bargaining!

Suppose it's a blazing hot July afternoon, so **HALF** the ice cream melts every time someone says No ($\delta = \frac{1}{2}$)!

1. Use Rubinstein's formula $x^* = \frac{1}{1 + \delta}$ to find **Ryan's** Round-1 share and **Maya's** Round-1 share.
2. Double-check by verifying that Maya gets the **exact same amount** if she rejects and becomes the Round-2 proposer on half a tub!

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Plug $\delta = \frac{1}{2}$ into the formula:**
   $$x^* = \frac{1}{1 + \frac{1}{2}} = \frac{1}{\frac{3}{2}} = \mathbf{\frac{2}{3} \text{ (about 66.7\%)}}$$
   - **Ryan (First Mover)** keeps **$\frac{2}{3}$** of the tub.
   - **Maya (Second Mover)** gets $1 - \frac{2}{3} = \mathbf{\frac{1}{3}}$ of the tub.
2. **Sanity Check (Indifference Verification):**
   - If Maya says No in Round 1, half the ice cream melts—only **$\frac{1}{2}$** remains in Round 2.
   - As the Round-2 proposer, Maya gets $\frac{2}{3}$ of that remaining $\frac{1}{2}$:
     $$\frac{1}{2} \times \frac{2}{3} = \mathbf{\frac{1}{3}}$$
   - Exact match! Maya has zero reason to delay, so she accepts $\frac{1}{3}$ immediately in Round 1!

</details>

---

### Brief Bridge: The Nash Bargaining Solution (1950)

Even earlier than Rubinstein, **John Nash** looked at bargaining from a totally different angle: instead of tracing turn-by-turn offers, what **fair axiomatic split** should two rational players agree on if they each have a walk-away fallback option (**disagreement payoffs** $d_1, d_2$)?

Nash proved that the unique split satisfying fairness, efficiency, and symmetry **maximizes the product of their gains above walking away**—called the **Nash Product**:
$$\max \; (u_1 - d_1) \times (u_2 - d_2)$$

**Quick Example:** Ryan and Maya are splitting **100 coins**. If they fail to agree, Ryan already has a backup job paying $d_1 = 20$ coins, while Maya's backup pays $d_2 = 0$ coins.
1. First, guarantee each player their fallback (`20` for Ryan, `0` for Maya). That leaves a **surplus** of $100 - 20 = 80$ extra coins.
2. We want to maximize $(u_1 - 20) \times (u_2 - 0)$ where those two gains add up to `80`.
3. By our **Square-Beats-Rectangle trick** from Section 5, the biggest product is right in the middle: `+40` extra for each ($40 \times 40 = 1600$)!
4. **Nash Bargaining Split:** Ryan gets $20 + 40 = \mathbf{60\text{ coins}}$; Maya gets $0 + 40 = \mathbf{40\text{ coins}}$!

*(Awesome connection: As $\delta \to 1$ with equal patience, Rubinstein's turn-by-turn game converges right to Nash's Bargaining Solution! And when 3 or more players negotiate coalitions, we'll enter Cooperative Game Theory in [Level 7](./07-cooperative-games-and-coalitions.md)!)*

---

## Real-World Sightings

- **Store "Price-Match Guarantees":** Ever wonder why big electronics stores happily promise *"We'll match any competitor's lower price!"*? It looks generous—yet just like Maya's lemonade banner, it's **Schelling Strategic Commitment** warning rivals: *"Don't bother cutting your prices to steal our customers—we're locked into matching you instantly!"*
- **First-Mover Business Plays (Stackelberg):** Building massive factories or locking up prime store corners early commits a company to high output—just like Ryan setting out `6` lemonade jugs early!
- **Sports Contract & Union Negotiations:** Every day a baseball lockout or Hollywood writers' strike drags on, ticket sales and studio revenues melt away like **Rubinstein's ice cream cone**!

---

## Chapter Cheat-Card Summary

- **Game Trees (Extensive Form):** Show moves over time using a Root, Decision Nodes, Branches, and Payoff Leaves. **Information Sets** (dashed lines) mark nodes a player cannot tell apart (Imperfect Information).
- **Backward Induction:** Start at the final leaves, pick the best move for the last player, and walk backwards to the Root. Powers **Zermelo's Theorem**, the **5-Pirate Gold Puzzle** (`98, 0, 1, 0, 1`), and the **Centipede Game**.
- **Empty Threats & SPNE (Selten):** Regular Nash Equilibrium allows fake bluffs off the path. **Subgame Perfect Nash Equilibrium (SPNE)** requires a Nash Equilibrium inside *every* subgame, erasing non-credible threats!
- **Strategic Commitment (Schelling):** Visibly and irreversibly cutting off your own escape route ("burning your boats") turns an empty threat into a credible one—sometimes *fewer* choices make you *stronger*!
- **First-Mover vs. Second-Mover:** Committing early wins in **Stackelberg** quantity competition (`(18, 9)` vs. Cournot `(16, 16)`); going second wins in info-sensitive games like Rock-Paper-Scissors.
- **Ultimatum vs. Dictator Games:** Backward induction predicts tiny offers, yet real people care about fairness and reject greedy splits.
- **Bargaining:** In **Rubinstein** alternating offers with discount factor $\delta$, the first mover gets $x^* = \frac{1}{1 + \delta}$ right away in Round 1! In **Nash Bargaining**, players maximize $(u_1 - d_1)(u_2 - d_2)$, splitting the surplus above their walk-away options.

---

**What happens when you play the Prisoner's Dilemma over and over again with the SAME friend—and what happens when animals and bacteria play games without even having brains?** Dive into **[Level 4 — Playing Again & Again, and Evolution](./04-repeated-games-and-evolution.md)**, or test Backward Induction live in the **[Interactive Playground (Tab 3)](./playground.html)**!
