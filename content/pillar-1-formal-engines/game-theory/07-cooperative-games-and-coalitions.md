# Level 7: Teams, Coalitions & Sharing the Loot
## Cooperative Game Theory, the Core, Shapley Value & Voting Power

> **Chapter Hero Header**
> - **Level:** 7 of 8 (Cooperative Game Theory)
> - **Reading Time:** ~18 minutes
> - **What You'll Unlock:** Characteristic functions $v(S)$, Superadditivity, Imputations, **The Core** (and why it can be empty!), **The Shapley Value** (including the Airport/Taxi Game and Explainable AI's **SHAP**!), **Banzhaf & Shapley-Shubik Voting Power Indices**, and **The Nucleolus**.
> - **Prerequisite Check:** Comfortable with basic fractions, averages, and simple addition. We will teach factorials ($n!$) and counting orders gently right before you need them — zero extra math required!
> - **Navigation:** [Roadmap](./00-START-HERE-roadmap.md) | [Previous: Level 6](./06-mechanism-design-auctions-voting.md) | [Next: Level 8](./08-behavioral-algorithmic-and-frontiers.md) | [Math Toolkit](./09-math-toolkit-glossary-and-challenges.md)

---

## 1. Welcome to the Team-Building Side of Game Theory

In [Level 1](./01-foundations-and-normal-form.md) through [Level 6](./06-mechanism-design-auctions-voting.md), every game followed one strict rule: **you could not sign a legally binding contract.**

If two prisoners promised to stay silent, either one could still rat the other out the second the door closed. Agreements only survived if they were *self-enforcing* (like a Nash equilibrium or a repeated-game threat).

Now flip the switch. What if players **can** team up, sign binding contracts, pool their talents, and agree on how to split the reward?

Welcome to **Cooperative Game Theory** (also called **Coalitional Game Theory**).

| Feature | Non-Cooperative Game Theory (Levels 1–6) | Cooperative Game Theory (Level 7) |
| :--- | :--- | :--- |
| **Main Question** | "What individual move should *I* play?" | "Which *teams* will form, and how should we *split the prize*?" |
| **Binding Contracts?** | No (promises are cheap unless self-enforcing) | Yes (once a team signs a deal, it sticks) |
| **Core Building Block** | Strategies & payoff matrices/trees | **Coalitions** (teams) & the value each team can earn |
| **Big Ideas** | Nash Equilibrium, SPNE, Bayesian Nash, Mechanisms | The Core, Shapley Value, Voting Power, Nucleolus |

> **Common Trap!**
> "Cooperative" does **not** mean everyone is a selfless saint! Players in cooperative games are still completely self-interested. They only join a team if their share of the team's loot is at least as good as what they could get alone — or by breaking away to form a rival team!

---

## 2. Sizing Up Every Possible Team: Characteristic Functions

### The Story: The Weekend Coding Startup
Imagine you (**Ryan**, the coder), **Maya** (the graphic designer), and **Leo** (the marketer) enter a weekend app-building competition where teams sell mini-apps for cash prizes.

Before anyone signs a contract, you check how much money **every possible team** (called a **coalition**) could earn on its own:

- **Nobody** ($\emptyset$): earns $0$ dollars.
- **Ryan alone** ($\{R\}$): builds a plain but useful calculator app $\to$ earns **10 dollars**.
- **Maya alone** ($\{M\}$): sells an icon pack $\to$ earns **10 dollars**.
- **Leo alone** ($\{L\}$): is an awesome marketer, but with no app to sell, he earns **0 dollars**.
- **Ryan + Maya** ($\{R, M\}$): build a sleek, good-looking app $\to$ earn **40 dollars**.
- **Ryan + Leo** ($\{R, L\}$): sell Ryan's basic app to lots of buyers $\to$ earn **30 dollars**.
- **Maya + Leo** ($\{M, L\}$): sell Maya's icon pack $\to$ earn **10 dollars**.
- **All three together** ($\{R, M, L\}$ — called the **Grand Coalition**): build a sleek app *and* market it everywhere $\to$ earn **90 dollars**!

### The Official Math (Zero Scary Symbols!)
A **characteristic function**, written $v(S)$, is simply a lookup table that tells you the total value (loot) that any coalition $S$ can guarantee for itself.

| Coalition $S$ | Value $v(S)$ (dollars) | Why? |
| :--- | :---: | :--- |
| $\emptyset$ | $0$ | Empty team earns nothing |
| $\{R\}$ | $10$ | Ryan codes alone |
| $\{M\}$ | $10$ | Maya designs alone |
| $\{L\}$ | $0$ | Leo has nothing to sell alone |
| $\{R, M\}$ | $40$ | Great app, weak marketing |
| $\{R, L\}$ | $30$ | Plain app, great marketing |
| $\{M, L\}$ | $10$ | Icon pack + marketing |
| $\{R, M, L\}$ | $90$ | Hit app! (Grand Coalition) |

Notice something awesome about this table: whenever two separate teams merge, they earn **at least as much** together as they did apart:
- $v(\{R, M\}) = 40 \ge 10 + 10 = 20$
- $v(\{R, L\}) = 30 \ge 10 + 0 = 10$
- $v(\{M, L\}) = 10 \ge 10 + 0 = 10$
- $v(\{R, M, L\}) = 90 \ge 40 + 0$, $\ge 30 + 10$, and $\ge 10 + 10$.

This property is called **Superadditivity**:
$$v(S \cup T) \ge v(S) + v(T) \quad \text{whenever } S \text{ and } T \text{ share no players.}$$

In plain English: **"Teaming up never shrinks the pie."** When a game is superadditive, forming the Grand Coalition creates the biggest possible pie (90 dollars).

Now comes the million-dollar question: **How should Ryan, Maya, and Leo split those 90 dollars?**

### Step 1 Toward a Fair Split: Imputations
Write a proposed split as $(x_R, x_M, x_L)$. For a split to pass even the most basic sanity check, it must satisfy two rules:

1. **Efficiency (No Money Left on the Table):** Every dollar of the Grand Coalition gets handed out:
   $$x_R + x_M + x_L = v(\{R, M, L\}) = 90$$
2. **Individual Rationality (Beat Going Solo):** Nobody gets less than what they could earn all by themselves:
   $$x_R \ge 10, \quad x_M \ge 10, \quad x_L \ge 0$$

Any split passing both rules is called an **imputation**.

For example, $(15, 20, 55)$ is an imputation: $15 + 20 + 55 = 90$, and everyone beats their solo earnings ($15 \ge 10$, $20 \ge 10$, $55 \ge 0$).

Wait a second... would Ryan and Maya *actually* accept $(15, 20, 55)$? Look closer!

---

## 3. The Core: Splits Where Nobody Wants to Mutiny

Look back at the split $(15, 20, 55)$ for our Coding Startup:
- Ryan gets $15$ and Maya gets $20$, so **together** they only get $15 + 20 = 35$ dollars.
- Wait! Look at our table: $v(\{R, M\}) = 40$ dollars!
- Ryan whispers to Maya: *"Why are we giving Leo 55 dollars? If you and I ditch Leo and work together, we earn 40 dollars — we could split it 20 and 20, or 18 and 22, and BOTH of us end up richer!"*

That's a **coalition mutiny** (officially, $\{R, M\}$ **blocks** the split $(15, 20, 55)$).

### Official Definition: The Core
A split $(x_1, x_2, \dots, x_n)$ is in **The Core** if:
1. **Efficiency:** All players together get the full Grand Coalition pie: $\sum_{i \in N} x_i = v(N)$.
2. **Coalitional Rationality (No Mutiny!):** **Every** possible subgroup $S$ gets at least as much inside the Grand Coalition as it could earn by breaking away:
   $$\sum_{i \in S} x_i \ge v(S) \quad \text{for every coalition } S.$$

Let's check **every** anti-mutiny rule for our Coding Startup! A split $(x_R, x_M, x_L)$ is in the Core if and only if:
- $x_R + x_M + x_L = 90$
- Solo checks: $x_R \ge 10$, $x_M \ge 10$, $x_L \ge 0$
- Pair checks: $x_R + x_M \ge 40$, $x_R + x_L \ge 30$, $x_M + x_L \ge 10$.

Let's test the split **$(40, 30, 20)$**:
- Total: $40 + 30 + 20 = 90$ (Pass!)
- Solo: $40 \ge 10$, $30 \ge 10$, $20 \ge 0$ (Pass!)
- Pairs: $40+30 = 70 \ge 40$, $40+20 = 60 \ge 30$, $30+20 = 50 \ge 10$ (Pass!)

Zero mutinies possible! So **$(40, 30, 20)$ is inside the Core**. (Notice many other splits — like $(50, 25, 15)$ or $(35, 35, 20)$ — are also in the Core.)

### Plot Twist: When the Core Is Completely EMPTY!
Wait — does every cooperative game have a safe, mutiny-proof Core?

**NO!** Meet one of the most famous results in game theory: **Divide 100 Coins by Majority Vote**.

Three students — Alex ($A$), Bea ($B$), and Chris ($C$) — find a treasure chest of **100 coins**. The rule is simple: **any majority (2 or 3 players) can vote to take all 100 coins and split them however they want.** A single player alone gets 0.

- $v(\{A\}) = v(\{B\}) = v(\{C\}) = 0$
- $v(\{A, B\}) = v(\{A, C\}) = v(\{B, C\}) = 100$
- $v(\{A, B, C\}) = 100$

Watch what happens when they try to agree on a split:

```mermaid
flowchart LR
    S1["Try Equal Split: (33.3, 33.3, 33.3)"] -->|"A & B ditch C!"| S2["Pair Split: (50, 50, 0)"]
    S2 -->|"C bribes B!"| S3["New Deal: (0, 60, 40)"]
    S3 -->|"A bribes C!"| S4["Counter-Deal: (40, 0, 60)"]
    S4 -->|"B bribes A!"| S2
```

No matter *what* split you propose, **two players can always gang up to beat it!** Let's prove it in 3 lines of clean algebra:

Suppose some split $(x_A, x_B, x_C)$ were in the Core. Then:
1. $x_A + x_B \ge 100$ (so $\{A,B\}$ won't mutiny)
2. $x_A + x_C \ge 100$ (so $\{A,C\}$ won't mutiny)
3. $x_B + x_C \ge 100$ (so $\{B,C\}$ won't mutiny)

Now **add all three inequalities together**:
$$(x_A + x_B) + (x_A + x_C) + (x_B + x_C) \ge 300$$
$$2(x_A + x_B + x_C) \ge 300 \implies x_A + x_B + x_C \ge 150$$

**Impossible!** There are only **100 coins**, not 150! Therefore, **the Core is completely empty.**

> **Common Trap!**
> Students sometimes think the Core is the same thing as a single "fair" answer. It's actually neither! The Core is about **stability** (preventing breakaway teams), not fairness. Sometimes the Core is huge (hundreds of splits — including very lopsided ones!), and sometimes the Core is **empty**. That's why we need a second, sharper tool: **the Shapley Value**.

---

### Pause & Try It, Ryan! #1: Mutiny Detector
In the Coding Startup game above ($v(R)=10, v(M)=10, v(L)=0, v(RM)=40, v(RL)=30, v(ML)=10, v(RML)=90$), test these two proposed splits:
1. Split A: $(25, 65, 0)$
2. Split B: $(50, 20, 20)$

Which one is inside the Core, and which one gets blocked by a mutiny?

<details>
<summary>Tap to reveal step-by-step answer</summary>

Let's check every coalition rule for both splits!

**Split A: $(25, 65, 0)$**
- Total: $25 + 65 + 0 = 90$ (OK)
- Solo: $25 \ge 10$, $65 \ge 10$, $0 \ge 0$ (OK)
- $\{R, M\}$: $25 + 65 = 90 \ge 40$ (OK)
- $\{M, L\}$: $65 + 0 = 65 \ge 10$ (OK)
- $\{R, L\}$: $25 + 0 = 25 < 30 = v(\{R, L\})$! **MUTINY!**
  - Ryan and Leo only get 25 together, even though the two of them could walk away and earn 30 (for instance, 27 for Ryan and 3 for Leo). So **Split A is NOT in the Core!**

**Split B: $(50, 20, 20)$**
- Total: $50 + 20 + 20 = 90$ (OK)
- Solo: $50 \ge 10$, $20 \ge 10$, $20 \ge 0$ (OK)
- $\{R, M\}$: $50 + 20 = 70 \ge 40$ (OK)
- $\{R, L\}$: $50 + 20 = 70 \ge 30$ (OK)
- $\{M, L\}$: $20 + 20 = 40 \ge 10$ (OK)
- Every single coalition is happy! **Split B IS in the Core.**

</details>

---

## 4. The Shapley Value: The Ultimate Fairness Machine

In 1953, mathematician **Lloyd Shapley** (who later won the Nobel Prize in Economics) asked a brilliant question:

> *"Forget guessing! If we write down 4 rock-solid fairness rules that every reasonable person agrees on, is there ONE unique formula that satisfies all four?"*

The answer was **YES** — and it is one of the crown jewels of game theory!

### The 4 Fairness Axioms (In Plain English)
1. **Efficiency:** All of the Grand Coalition's loot is divided up — zero wasted coins.
2. **Symmetry (Equal Contribution = Equal Pay):** If two players add the exact same value to every team they could join, they must receive the exact same share. (Names don't matter!)
3. **Dummy / Null Player:** If a player adds **zero** value to every team (they contribute nothing anywhere), their share must be **0**.
4. **Additivity:** If the same group plays two independent games (say, a Saturday app contest and a Sunday bake sale), your fair total pay is simply your fair pay from Game 1 **plus** your fair pay from Game 2.

### Gentle Math Micro-Bridge: Factorials & Arrival Orders ($n!$)
To compute Shapley's unique formula, we need one tiny counting skill: **how many ways can $n$ people walk through a door one-by-one?**

- For **2 people** ($A, B$): $2$ orders ($AB$ or $BA$). We write $2! = 2 \times 1 = 2$.
- For **3 people** ($A, B, C$): pick who goes 1st (3 choices), then 2nd (2 choices left), then 3rd (1 choice left):
  $$3! = 3 \times 2 \times 1 = 6 \text{ orders!}$$
  They are: `ABC`, `ACB`, `BAC`, `BCA`, `CAB`, `CBA`.
- For **4 people**: $4! = 4 \times 3 \times 2 \times 1 = 24$ orders.

That exclamation mark in $n!$ is called **$n$ factorial**. It isn't shouting at you — it just means "multiply all whole numbers from $n$ down to 1"!

### The "Arriving One-by-One" Formula
Here is Shapley's magical recipe, in plain English:

1. Imagine the players arriving in a room **one-by-one** in some order.
2. When player $i$ walks in, look at how much the team's value **jumps up** because of them. That jump is player $i$'s **marginal contribution**:
   $$\text{Marginal Contribution of } i = v(\text{team before } i \cup \{i\}) - v(\text{team before } i)$$
3. Because arrival order shouldn't unfairly favor who walked in early or late, compute each player's marginal contribution across **ALL $n!$ possible arrival orders**, and take the **average**!

$$\phi_i(v) = \frac{1}{n!} \sum_{\text{all orders}} \bigl(v(S_{\text{before } i} \cup \{i\}) - v(S_{\text{before } i})\bigr)$$

Let's run this machine by hand on **two unforgettable examples**!

---

### Worked Example A: The 3-Friend Shared Taxi (Airport Game)
Three friends — **Alex ($A$)**, **Bea ($B$)**, and **Chris ($C$)** — land at the airport and share one taxi home. Conveniently, they all live along the **same straight highway**:

```
Airport (0) ----- 6 dollars -----> [Alex] ----- +6 -----> [Bea] -------- +18 --------> [Chris]
                                  (at 6)                 (at 12)                       (at 30)
```

- A taxi for Alex alone costs **6 dollars**.
- A taxi for Bea alone costs **12 dollars**.
- A taxi for Chris alone costs **30 dollars**.
- Because they're on the same road, the taxi bill for **any group** is just the fare of the **farthest rider** in that group!
  - $c(\{A,B\}) = 12$, $c(\{A,C\}) = 30$, $c(\{B,C\}) = 30$, $c(\{A,B,C\}) = 30$.

Sharing saves them 18 dollars ($6+12+30 = 48$ apart vs. $30$ together!). Now let's ask: **how much of the 30-dollar taxi bill should each friend pay?**

- Equal split $(10, 10, 10)$? No way — Alex would pay 10 dollars when a solo cab only costs 6!
- Let's use the **Shapley Value** (tracking each friend's marginal *cost* added as they hop into the cab in all $3! = 6$ orders):

| Arrival Order | Alex ($A$) adds | Bea ($B$) adds | Chris ($C$) adds | Check Sum |
| :--- | :---: | :---: | :---: | :---: |
| **1. A, B, C** | $6 - 0 = 6$ | $12 - 6 = 6$ | $30 - 12 = 18$ | $30$ |
| **2. A, C, B** | $6 - 0 = 6$ | $30 - 30 = 0$ | $30 - 6 = 24$ | $30$ |
| **3. B, A, C** | $12 - 12 = 0$ | $12 - 0 = 12$ | $30 - 12 = 18$ | $30$ |
| **4. B, C, A** | $30 - 30 = 0$ | $12 - 0 = 12$ | $30 - 12 = 18$ | $30$ |
| **5. C, A, B** | $30 - 30 = 0$ | $30 - 30 = 0$ | $30 - 0 = 30$ | $30$ |
| **6. C, B, A** | $30 - 30 = 0$ | $30 - 30 = 0$ | $30 - 0 = 30$ | $30$ |
| **Total (sum of 6 orders)** | **$12$** | **$30$** | **$138$** | **$180$** |
| **Shapley Cost ($\div 6$)** | **$2$ dollars** | **$5$ dollars** | **$23$ dollars** | **$30$ dollars** |

Look at those crystal-clear numbers: **Alex pays 2 dollars, Bea pays 5 dollars, and Chris pays 23 dollars!**

**Bonus "Whoa!" Shortcut:** Look at each stretch of highway separately and split it equally among everyone riding on that stretch:
- Mile 0 to 6 (costs 6 dollars): **all 3** ride it $\to 6 \div 3 = 2$ each.
- Mile 6 to 12 (costs 6 extra dollars): **Bea and Chris** ride it $\to 6 \div 2 = 3$ each.
- Mile 12 to 30 (costs 18 extra dollars): **only Chris** rides it $\to 18 \div 1 = 18$.
- Add them up: Alex $= 2$, Bea $= 2 + 3 = 5$, Chris $= 2 + 3 + 18 = 23$!

Exact same answer — and this is literally how real **airport landing fees** are split among small, medium, and jumbo jets that need different runway lengths! (Small planes only share the first part of the runway; jumbo jets pay for the long extension!)

---

### Worked Example B: Our 3-Friend Coding Startup
Now let's run the exact same Shapley machine on our Coding Startup ($v(R)=10, v(M)=10, v(L)=0, v(RM)=40, v(RL)=30, v(ML)=10, v(RML)=90$):

| Arrival Order | Ryan ($R$) adds | Maya ($M$) adds | Leo ($L$) adds | Check Sum |
| :--- | :---: | :---: | :---: | :---: |
| **1. R, M, L** | $10 - 0 = 10$ | $40 - 10 = 30$ | $90 - 40 = 50$ | $90$ |
| **2. R, L, M** | $10 - 0 = 10$ | $90 - 30 = 60$ | $30 - 10 = 20$ | $90$ |
| **3. M, R, L** | $40 - 10 = 30$ | $10 - 0 = 10$ | $90 - 40 = 50$ | $90$ |
| **4. M, L, R** | $90 - 10 = 80$ | $10 - 0 = 10$ | $10 - 10 = 0$ | $90$ |
| **5. L, R, M** | $30 - 0 = 30$ | $90 - 30 = 60$ | $0 - 0 = 0$ | $90$ |
| **6. L, M, R** | $90 - 10 = 80$ | $10 - 0 = 10$ | $0 - 0 = 0$ | $90$ |
| **Total (sum of 6 orders)** | **$240$** | **$180$** | **$120$** | **$540$** |
| **Shapley Share ($\div 6$)** | **$40$ dollars** | **$30$ dollars** | **$20$ dollars** | **$90$ dollars** |

Look at what the Shapley Value revealed:
- Even though **Leo earns 0 dollars alone**, he is NOT a dummy player! When he joins Ryan+Maya, the revenue rockets from 40 to 90 dollars (+50!). So Leo fairly earns **20 dollars**.
- **Ryan** gets **40 dollars** and **Maya** gets **30 dollars** because Ryan is valuable with *both* teammates ($v(RL)=30$), whereas Maya needs Ryan's code to really shine ($v(ML)=10$).
- And remember from Section 3: $(40, 30, 20)$ is safely inside **The Core**!

> **Modern AI Twist: SHAP (Explainable AI)!**
> Did you know one of the most famous tools in modern Artificial Intelligence is literally Lloyd Shapley's 1953 formula?
>
> When a machine-learning model predicts *"This house costs 400,000 dollars"* or *"This patient has high flu risk"*, doctors and engineers ask: **Why did the AI say that?**
>
> A tool called **SHAP (SHapley Additive exPlanations)** treats each input feature (square footage, neighborhood, number of bedrooms — or fever, cough, age) as a **"player" in a cooperative game**, and the AI's prediction as the **"team payout"**. It computes each feature's **Shapley Value** to assign exact, mathematically fair credit for the AI's decision!

---

### Pause & Try It, Ryan! #2: The 3-Friend Bake Sale Shapley Value
Three friends run a lemonade & cookie stand:
- **Sam ($S$)** brings the recipe ($v(S) = 0$)
- **Tessa ($T$)** brings the oven ($v(T) = 0$)
- **Uma ($U$)** brings the table ($v(U) = 0$)

Without *both* the recipe and the oven, nobody can bake a single cookie! Adding Uma's fancy table boosts sales from 12 dollars to 18 dollars.
- $v(\{S, T\}) = 12$
- $v(\{S, U\}) = 0$, $v(\{T, U\}) = 0$
- $v(\{S, T, U\}) = 18$

Compute the **Shapley Value** for Sam, Tessa, and Uma! *(Hint: Notice Sam and Tessa are symmetric!)*

<details>
<summary>Tap to reveal step-by-step answer</summary>

Let's list all $3! = 6$ arrival orders and each person's marginal contribution:

1. **S, T, U:** $S$ adds $0$, $T$ adds $12 - 0 = 12$, $U$ adds $18 - 12 = 6$.
2. **S, U, T:** $S$ adds $0$, $U$ adds $0 - 0 = 0$, $T$ adds $18 - 0 = 18$.
3. **T, S, U:** $T$ adds $0$, $S$ adds $12 - 0 = 12$, $U$ adds $18 - 12 = 6$.
4. **T, U, S:** $T$ adds $0$, $U$ adds $0 - 0 = 0$, $S$ adds $18 - 0 = 18$.
5. **U, S, T:** $U$ adds $0$, $S$ adds $0 - 0 = 0$, $T$ adds $18 - 0 = 18$.
6. **U, T, S:** $U$ adds $0$, $T$ adds $0 - 0 = 0$, $S$ adds $18 - 0 = 18$.

Sum and divide by 6:
- **Sam ($S$):** $(0 + 0 + 12 + 18 + 0 + 18) \div 6 = 48 \div 6 = \mathbf{8}$ **dollars**
- **Tessa ($T$):** $(12 + 18 + 0 + 0 + 18 + 0) \div 6 = 48 \div 6 = \mathbf{8}$ **dollars**
- **Uma ($U$):** $(6 + 0 + 6 + 0 + 0 + 0) \div 6 = 12 \div 6 = \mathbf{2}$ **dollars**

Check Efficiency: $8 + 8 + 2 = 18$ dollars!
Check Symmetry: Sam and Tessa got the exact same share ($8 = 8$)!
Check Core: $x_S + x_T = 16 \ge 12$, all others $\ge 0$ — safely in the Core!

</details>

---

## 5. Voting Power Indices: Why 2 Votes Can Equal 49 Votes!

### The Story: The 100-Seat School Council
Suppose your school council has **100 seats**, divided among three clubs:
- **Robotics Club (Party A):** 49 seats
- **Drama Club (Party B):** 49 seats
- **Chess Club (Party C):** 2 seats

To pass any rule, a coalition needs a majority of **51 votes** (the **quota**, written $q = 51$). We write this weighted voting game as:
$$[51;\; 49,\; 49,\; 2]$$

Quick question, Ryan: **How much real voting power does the tiny 2-seat Chess Club have?**
Two percent? Think again!

Let's list **every coalition that can reach 51 votes** (the **winning coalitions**):
- Solo clubs: $49 < 51$, $49 < 51$, $2 < 51$. (Nobody wins alone!)
- **$\{A, B\}$:** $49 + 49 = 98 \ge 51$ — **WINS!**
- **$\{A, C\}$:** $49 + 2 = 51 \ge 51$ — **WINS!**
- **$\{B, C\}$:** $49 + 2 = 51 \ge 51$ — **WINS!**
- **$\{A, B, C\}$:** $49 + 49 + 2 = 100 \ge 51$ — **WINS!**

Wait a minute... **EVERY pair of clubs wins, and NO single club wins!** That means Robotics (49 seats), Drama (49 seats), and Chess (2 seats) play the **exact same strategic role**!

Game theorists measure this real power with **two famous indices**:

### Index 1: The Banzhaf Power Index (Counting "Swing" Votes)
A player is **critical** (a **swing voter**) in a winning coalition if **removing them turns the win into a loss**.

Let's count every swing voter in $[51;\; 49, 49, 2]$:

| Winning Coalition | Total Votes | Who is Critical (if they quit, votes drop $< 51$)? |
| :--- | :---: | :--- |
| $\{A, B\}$ | $98$ | **$A$** (drops to 49) and **$B$** (drops to 49) |
| $\{A, C\}$ | $51$ | **$A$** (drops to 2) and **$C$** (drops to 49) |
| $\{B, C\}$ | $51$ | **$B$** (drops to 2) and **$C$** (drops to 49) |
| $\{A, B, C\}$ | $100$ | **Nobody!** (drop $A \to 51$, drop $B \to 51$, drop $C \to 98$ — all still win!) |

Count each club's critical swings:
- $A$: **2 swings**
- $B$: **2 swings**
- $C$: **2 swings**
- Total swings = $6$.

Divide by total swings to get the **Banzhaf Power Index**:
$$\text{Banzhaf} = \left(\frac{2}{6},\; \frac{2}{6},\; \frac{2}{6}\right) = \left(\frac{1}{3},\; \frac{1}{3},\; \frac{1}{3}\right) \approx (33.3\%,\; 33.3\%,\; 33.3\%)$$

The tiny 2-seat Chess Club has **1/3 of all the power** — equal to the 49-seat giants!

### Index 2: The Shapley-Shubik Power Index (Counting "Pivots")
The **Shapley-Shubik Power Index** is just the **Shapley Value** applied to voting! (A winning coalition has value $1$, a losing coalition has value $0$.)

Line up all clubs in all $n!$ orders as they walk into the vote. The **pivotal voter** is the exact club whose arrival pushes the running total from $< q$ to $\ge q$:

| Order | Running Vote Total | Who Pushes Total $\ge 51$ (Pivot)? |
| :--- | :--- | :---: |
| $A, B, C$ | $49 \to \mathbf{98} \to 100$ | **$B$** |
| $A, C, B$ | $49 \to \mathbf{51} \to 100$ | **$C$** |
| $B, A, C$ | $49 \to \mathbf{98} \to 100$ | **$A$** |
| $B, C, A$ | $49 \to \mathbf{51} \to 100$ | **$C$** |
| $C, A, B$ | $2 \to \mathbf{51} \to 100$ | **$A$** |
| $C, B, A$ | $2 \to \mathbf{51} \to 100$ | **$B$** |

Pivot counts: $A = 2$, $B = 2$, $C = 2$ out of 6 orders:
$$\text{Shapley-Shubik} = \left(\frac{1}{3},\; \frac{1}{3},\; \frac{1}{3}\right)$$

### Watch What Happens If Just ONE Seat Moves: $[51;\; 50,\; 49,\; 1]$!
Now suppose Robotics ($A$) steals 1 seat from Chess ($C$), making the council **$[51;\; 50,\; 49,\; 1]$**.

Wait — check $\{B, C\}$ now! $49 + 1 = 50 < 51$! **Drama and Chess can NO LONGER pass anything without Robotics!** Robotics just gained **veto power**!

Watch what happens to BOTH power indices now:
- **Winning coalitions:** only $\{A, B\}$ (99), $\{A, C\}$ (51), and $\{A, B, C\}$ (100).
- **Banzhaf swings:**
  - $\{A, B\}$: $A$ and $B$ are critical.
  - $\{A, C\}$: $A$ and $C$ are critical.
  - $\{A, B, C\}$: **only $A$** is critical (dropping $A$ leaves 50, a loss; dropping $B$ leaves 51, still a win; dropping $C$ leaves 99, still a win!).
  - Totals: $A = 3$, $B = 1$, $C = 1$ (sum $= 5$) $\implies$ **Banzhaf $= \left(\frac{3}{5}, \frac{1}{5}, \frac{1}{5}\right) = (60\%, 20\%, 20\%)$**!
- **Shapley-Shubik pivots** (6 orders):
  - $A, B, C$: $50 \to \mathbf{99}$ ($B$ pivots)
  - $A, C, B$: $50 \to \mathbf{51}$ ($C$ pivots)
  - $B, A, C$: $49 \to \mathbf{99}$ ($A$ pivots)
  - $B, C, A$: $49 \to 50 \to \mathbf{100}$ ($A$ pivots)
  - $C, A, B$: $1 \to \mathbf{51}$ ($A$ pivots)
  - $C, B, A$: $1 \to 50 \to \mathbf{100}$ ($A$ pivots)
  - Totals: $A = 4$, $B = 1$, $C = 1$ (sum $= 6$) $\implies$ **Shapley-Shubik $= \left(\frac{4}{6}, \frac{1}{6}, \frac{1}{6}\right) = \left(\frac{2}{3}, \frac{1}{6}, \frac{1}{6}\right) \approx (66.7\%, 16.7\%, 16.7\%)$**!

Two mind-blowing takeaways from that single seat shift:
1. Even though Drama has **49 seats** and Chess has **1 seat**, they STILL have the **exact same voting power** ($1/5$ in Banzhaf, $1/6$ in Shapley-Shubik)!
2. **Banzhaf and Shapley-Shubik do NOT always give the exact same number!** Banzhaf treats every *coalition* as equally likely, while Shapley-Shubik treats every *arrival order* as equally likely.

> **Common Trap!**
> Never assume "percentage of seats = percentage of power." In real-world parliaments, corporate boards, and the UN Security Council, a tiny swing party can hold as much power as a giant party — OR a party with several seats can actually be a **dummy voter** with **0%** real power!

---

### Pause & Try It, Ryan! #3: Spot the Dummy Voter!
Consider a 3-player committee with quota $q = 6$ and vote weights $[6;\; 4,\; 4,\; 1]$ (Players $A=4$, $B=4$, $C=1$).
Find both the **Banzhaf** and **Shapley-Shubik** power indices for $A$, $B$, and $C$. How much power does $C$ have?

<details>
<summary>Tap to reveal step-by-step answer</summary>

First, find all winning coalitions (sum $\ge 6$):
- Solo: $4, 4, 1$ (none win).
- $\{A, B\} = 8 \ge 6$ — **WINS!**
- $\{A, C\} = 5 < 6$ — loses.
- $\{B, C\} = 5 < 6$ — loses.
- $\{A, B, C\} = 9 \ge 6$ — **WINS!**

Notice $C$'s 1 vote can **never** make a losing coalition win, and removing $C$ can **never** turn a winning coalition into a loss! $C$ is a **dummy voter**!

- **Banzhaf:**
  - In $\{A, B\}$: $A$ and $B$ are critical.
  - In $\{A, B, C\}$: $A$ is critical (dropping $A$ leaves 5), $B$ is critical (dropping $B$ leaves 5), $C$ is NOT critical (dropping $C$ leaves 8).
  - Swings: $A = 2$, $B = 2$, $C = 0$.
  - **Banzhaf Power Index $= \left(\frac{1}{2},\; \frac{1}{2},\; 0\right) = (50\%, 50\%, 0\%)$.**
- **Shapley-Shubik:**
  - In every single one of the 6 orders, whoever arrives second between $A$ and $B$ pushes the total to 8 (or 9). By symmetry, $A$ pivots in 3 orders and $B$ pivots in 3 orders; $C$ pivots in 0 orders!
  - **Shapley-Shubik Power Index $= \left(\frac{1}{2},\; \frac{1}{2},\; 0\right) = (50\%, 50\%, 0\%)$.**

Player $C$ has **0% voting power** despite holding 1/9 of the votes! (Real history fact: from 1958 to 1972, Luxembourg held 1 vote in the European Economic Community Council $[12;\; 4, 4, 4, 2, 2, 1]$ — and mathematically had **0% voting power** because all other weights were even numbers and the quota was even!)

</details>

---

## 6. The Nucleolus: Keeping the Most Unhappy Team Happy

Wait — remember two slight quirks we noticed earlier?
- **The Core** can be **empty** (like the 100-coin majority vote game) or **huge** (leaving you unsure which split inside it to pick).
- **The Shapley Value** always gives one clean answer, **but** in some games, the Shapley Value can accidentally land *outside* the Core (causing a subgroup to mutiny)!

In 1969, mathematician **David Schmeidler** invented an ingenious compromise called **The Nucleolus**.

### The Big Idea (Zero Heavy Math!)
For any proposed split $x$, measure every coalition $S$'s **complaint** (officially called its **excess**):
$$\text{Complaint of } S = v(S) - \sum_{i \in S} x_i$$

- If the complaint is **positive** (like $+5$), coalition $S$ is mad — they could earn 5 more dollars by quitting!
- If the complaint is **negative** (like $-20$), coalition $S$ is thrilled — they have a 20-dollar surplus above their breakaway option!

**How the Nucleolus works:**
1. Find the **single most unhappy coalition** (the largest complaint) and adjust the split to push that worst complaint **as low as possible**.
2. If there's a tie, push the **second-worst complaint** as low as possible, then the third-worst, and so on!

Think of it like a school principal trying to calm down angry clubs: always shrink the **loudest complaint in the room** first!

### Why Game Theorists Love the Nucleolus
1. **Always exists & always unique** — even when the Core is empty! (For example, in the 100-coin majority vote game where the Core is empty, the Nucleolus gives the exact fair split $(33\frac{1}{3}, 33\frac{1}{3}, 33\frac{1}{3})$ because any lopsided split makes the poorest pair complain even louder!)
2. **Always inside the Core (whenever the Core isn't empty)!** Because a split is in the Core if and only if *every* complaint is $\le 0$, minimizing the worst complaint automatically pulls the solution inside the Core whenever a Core exists!

*(In fact, in the ancient Talmud's famous bankruptcy/estate division puzzles from 2,000 years ago, Robert Aumann and Michael Maschler later proved in 1985 that the Talmud's ancient division rules match the **Nucleolus** of the corresponding bankruptcy game!)*

---

## 7. Real-World Sightings

- **Airport Runway Fees:** Real airports use the Airport Game Shapley formula so tiny commuter planes don't overpay for giant runways built for Boeing 747s.
- **Explainable AI (SHAP):** Data scientists use Shapley Values every day to explain why AI models approve loans, flag spam, or diagnose medical scans.
- **Marketing & Esports Attribution:** Companies use Shapley Values to split credit fairly when a buyer sees an Instagram ad, a YouTube review, and a search link before purchasing — and esports analytics platforms use it to measure how much each teammate contributes to a team's win rate.
- **Parliament & UN Security Council Power:** The 5 permanent members of the UN Security Council hold veto power, giving them vastly more Banzhaf and Shapley-Shubik power than the 10 rotating members — just like Party A in our $[51;\; 50, 49, 1]$ council!
- **Cloud & Delivery Cost-Sharing:** Logistics companies sharing trucks or cargo ships use Core and Nucleolus splits so no partner gets overcharged and leaves the alliance.

---

## 8. Chapter Cheat-Card Summary

| Concept | Plain-English Meaning | Key Formula / Rule |
| :--- | :--- | :--- |
| **Characteristic Function $v(S)$** | Lookup table of how much loot each team $S$ can earn on its own | $v(\emptyset) = 0$ |
| **Superadditivity** | Merging two separate teams never shrinks total loot | $v(S \cup T) \ge v(S) + v(T)$ |
| **Imputation** | Efficient split where everyone beats going solo | $\sum x_i = v(N)$ and $x_i \ge v(\{i\})$ |
| **The Core** | Mutiny-proof splits: no subgroup wants to break away (can be empty!) | $\sum_{i \in S} x_i \ge v(S)$ for all $S$ |
| **Shapley Value** | The unique fair split (Efficiency, Symmetry, Dummy, Additivity) | Average marginal contribution across all $n!$ arrival orders |
| **Banzhaf Power Index** | Voting power based on fraction of **critical swings** | $(\text{player's swings}) \div (\text{total swings})$ |
| **Shapley-Shubik Power Index** | Voting power based on fraction of **pivotal arrivals** | $(\text{orders where player pivots}) \div n!$ |
| **The Nucleolus** | Unique split that minimizes the **worst coalition's complaint** | Always exists; always inside the Core if non-empty! |

**Try It Live!** Head over to **Tab 6 (Fair Split — Shapley Value)** in the [Interactive Playground](./playground.html) to experiment with your own shared-taxi routes and startup teams, see all 6 arrival orders instantly, and watch the live Core checker!

**Up Next:** So far, we assumed players are lightning-fast math robots. What happens when **real humans** (who care about fairness, make mistakes, and only think 2 steps ahead) and **modern AIs** play games? Jump into [Level 8: Real Humans, AI & Modern Frontiers](./08-behavioral-algorithmic-and-frontiers.md)!
