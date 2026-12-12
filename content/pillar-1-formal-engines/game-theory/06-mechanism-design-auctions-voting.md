# Level 6: Designing the Rules of the Game — Auctions, Matching & Voting

> **Chapter Hero Card**
> - **Level:** 6 of 8 — *Reverse Game Theory & Fair Institutions*
> - **Reading Time:** ~28 minutes
> - **What You'll Unlock:** How to invent rules that make honesty a player's *selfish* best move (**Mechanism Design & the Revelation Principle**), the four classic auctions and the secret magic of **Vickrey** and **VCG**, the **Winner's Curse**, how hospitals and schools match people fairly (**Gale-Shapley & Top Trading Cycles**), why no ranked voting rule is perfect (**Arrow's & Gibbard-Satterthwaite Theorems**), and **envy-free cake cutting**!
> - **Prerequisite Check:** You should know dominant strategies ([Level 1](./01-foundations-and-normal-form.md)), expected value ([Level 2](./02-mixed-strategies-and-minimax.md)), and private types / Bayesian Nash Equilibrium ([Level 5](./05-secrets-signals-and-bayes.md)). Need a quick math tune-up? Check [Ryan's Math Toolkit](./09-math-toolkit-glossary-and-challenges.md).

---

## 1. Mechanism Design: "Reverse Game Theory"

### The Story
In Levels 1 through 5, someone handed you the rules of a game and asked: *"If players are smart and self-interested, what happens?"*

Now flip the whole script! **YOU are the Game Architect.** You start with a goal you want—like giving a concert ticket to the fan who loves the band most, matching students to clubs without drama, or splitting a birthday cake with zero jealousy—and you **work backward to invent rules** so selfish players *accidentally* create your dream outcome!

```mermaid
flowchart LR
    G1["Classic Game Theory: Rules given -> Predict outcome"] --> G2["Mechanism Design: Dream outcome given -> Design the rules"]
```

### Two Superpower Ideas: Incentive Compatibility & The Revelation Principle
Suppose you try to build a fair rule by simply begging players: *"Please don't lie about how much you want this!"* We already saw in [Level 5](./05-secrets-signals-and-bayes.md) how badly wishing for honesty fails when secrets pay off!

Instead, a mechanism designer aims for **Incentive Compatibility (IC)**: **design the rules so that telling the exact truth is every player's OWN best strategy!**

Wait—could some super-weird, complicated bluffing game achieve something that a simple truth-telling rule cannot? In the 1970s, economists (including Nobel laureate **Roger Myerson**) proved the jaw-dropping **Revelation Principle**:

> **The Revelation Principle (Plain English):** Imagine you invented a complicated game where players have to bluff and calculate clever tricks to win. You could *always* replace it with a **Direct Truthful Mechanism**—picture a trustworthy robot assistant who says: *"Whisper your true secret value to me, and I will automatically run your exact clever bluffing strategy for you!"*
>
> Because the robot already executes the smartest possible move for your true type, lying to your own robot can only make it play a worse strategy on your behalf!

**Why this matters:** Whenever economists, engineers, or computer scientists hunt for the best possible auction, tax rule, or school-choice system, they don't have to search millions of bizarre bluffing games—they only need to search **truth-telling mechanisms**!

---

## 2. Auction Theory: The Big Four, Vickrey's Magic & The Winner's Curse

### Meet the Big Four Auctions
Suppose you are auctioning off a rare signed comic book, and every bidder has their own private value (how much they personally love it). Here are the four classic ways to run the auction:

| Auction Type | How It Works | What the Winner Pays | Best Strategy (Private Values) |
| :--- | :--- | :--- | :--- |
| **1. English (Ascending)** | Price climbs out loud until only 1 bidder stays in. | Final standing price (just above 2nd-highest dropout). | Stay in up to your exact true value, then drop out! |
| **2. Dutch (Descending)** | Clock ticks *down* from a huge price; first to shout "MINE!" wins. | The exact price when they shouted. | Wait below your true value (**shade your bid**)! |
| **3. First-Price Sealed-Bid** | Secret envelopes; highest bid wins. | Their **own** bid. | **Shade your bid** below your true value! |
| **4. Vickrey (Second-Price Sealed-Bid)** | Secret envelopes; highest bid wins. | The **second-highest** bid! | Bid your **EXACT true value**! |

Wait—why must you **shade your bid** in a First-Price Sealed-Bid auction? Because if the comic is worth 50 dollars to you and you bid 50 dollars, then even when you win you earn $50 - 50 = \mathbf{0}$ profit! You *have* to bid lower (like 35 or 40 dollars) to leave room for profit—guessing what everyone else will bid.

*(Notice a neat twin link: **Dutch** and **First-Price Sealed-Bid** are strategically identical! In a Dutch auction, deciding ahead of time "I will shout MINE if the clock reaches 38 dollars" is the exact same choice as sealing 38 dollars in an envelope!)*

### Full Intuitive Proof: Why Honesty Always Wins in a Vickrey Auction!
In 1961, Nobel laureate **William Vickrey** showed something magical about the **Second-Price Sealed-Bid Auction** (which also powers eBay's automatic "max bid" system!).

Suppose the signed comic book is worth **50 dollars** to you ($v = 50$). Let **$H$** stand for the **highest bid among all other bidders** (you don't know $H$ when you seal your envelope).
- If you win, your profit is **$50 - H$** (notice: *your own bid does NOT set the price you pay—$H$ does!*).
- If you lose, your profit is **$0$**.

Let's test whether lying can EVER beat bidding your exact true value ($b = 50$)!

#### Test A: What if you UNDERBID (say $b = 40$ instead of $50$)?
There are only three possible places the rival's top bid $H$ can land:
- **Case 1 ($H < 40$, say $H = 30$):** Bidding $50$ wins and pays $30$ (profit $+20$). Bidding $40$ also wins and pays $30$ (profit $+20$). **Tie!**
- **Case 2 ($H > 50$, say $H = 65$):** Both bids lose (profit $0$). **Tie!**
- **Case 3 ($40 < H < 50$, say $H = 45$):** Bidding $50$ **WINS** and pays $45 \implies$ profit **$+5$ dollars**! Bidding $40$ **LOSES** $\implies$ profit **$0$**! **Underbidding strictly hurt you!**

#### Test B: What if you OVERBID (say $b = 60$ instead of $50$)?
Check all three zones for $H$:
- **Case 1 ($H < 50$, say $H = 30$):** Both bids win and pay $30$ (profit $+20$). **Tie!**
- **Case 2 ($H > 60$, say $H = 70$):** Both bids lose (profit $0$). **Tie!**
- **Case 3 ($50 < H < 60$, say $H = 55$):** Bidding $50$ **LOSES safely** (profit $0$). Bidding $60$ **WINS** and forces you to pay $55$ for a 50-dollar comic $\implies$ profit **$-5$ dollars**! **Overbidding strictly hurt you!**

**Proof complete!** No matter what anyone else bids, bidding your exact true value ($b = v$) is a **Weakly Dominant Strategy**—it never does worse than lying, and in the exact zone where your lie changes the winner, honesty strictly wins!

---

### Pause & Try It, Ryan! #1: Testing Vickrey Honesty
You value a vintage skateboard at **80 dollars** in a Vickrey (second-price) auction. Compare your profit from bidding **80** (honest), **70** (underbid), and **90** (overbid) in two separate scenarios:
1. **Scenario 1:** Other bidders submit **65, 72, and 85**.
2. **Scenario 2:** The 85 bidder drops out, leaving only **65 and 72**.

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Scenario 1 (Highest rival bid $H = 85$):**
   - Bid **80**: Lose to 85 $\implies$ profit **$0$**.
   - Bid **70**: Lose to 85 $\implies$ profit **$0$**.
   - Bid **90**: Win, pay second-highest bid ($85$) $\implies$ profit $80 - 85 = \mathbf{-5}$ dollars! *(Overbidding burned you!)*

2. **Scenario 2 (Highest rival bid $H = 72$):**
   - Bid **80**: Win, pay $72 \implies$ profit $80 - 72 = \mathbf{+8}$ dollars!
   - Bid **70**: Lose to 72 $\implies$ profit **$0$**! *(Underbidding cost you 8 dollars!)*
   - Bid **90**: Win, pay $72 \implies$ profit $80 - 72 = \mathbf{+8}$ dollars.

**Takeaway:** Bidding **80** achieves the best possible outcome in **both** scenarios without needing to guess who else showed up!
</details>

---

### The Revenue Equivalence Theorem (A Stunning Surprise!)
Wait a second! If you are the *seller* of that comic book, which auction makes you more money: **First-Price** (winner pays their *own* bid) or **Vickrey** (winner only pays the *second* bid)?

At first glance, First-Price sounds way richer! Yet under clean standard conditions (symmetric, independent private values and risk-neutral bidders), the **Revenue Equivalence Theorem** proves that **ALL FOUR standard auctions earn the seller the EXACT SAME expected revenue!**

Let's prove it right now on a tiny **2-bidder example** where each bidder's private value is picked uniformly at random between **0 and 100 dollars**:
- **In a Vickrey Auction:** Both bidders bid their true values ($v_1, v_2$). The seller collects the **smaller** of the two random numbers, $\min(v_1, v_2)$.
  - *Ruler Trick:* Imagine dropping 2 random pins on a 0-to-100 ruler. By symmetry, those 2 pins split the ruler into **3 equal average pieces** of length **$33\frac{1}{3}$**! So the smaller pin averages **$33\frac{1}{3}$ dollars**, and the larger pin averages **$66\frac{2}{3}$ dollars**!
  - **Vickrey Expected Revenue $= 33\frac{1}{3}$ dollars.**
- **In a First-Price Sealed-Bid Auction:** Because bidders shade their bids, what is the Bayesian Nash Equilibrium bid when your value is $v$? **Bid exactly HALF your value: $b(v) = \frac{v}{2}$!**
  - *Quick Algebra Check (Zero Calculus!):* Suppose your opponent uses $b_2 = \frac{v_2}{2}$ (a random bid uniformly between 0 and 50). If you bid $b$ (between 0 and 50), you beat them whenever $\frac{v_2}{2} < b \iff v_2 < 2b$, which happens with probability $\frac{2b}{100} = \frac{b}{50}$.
  - Your expected profit is $\text{Win Chance} \times \text{Profit} = \frac{b}{50}(v - b)$.
  - Remember how a rectangle's area $b \times (v - b)$ is maximized when its two sides are equal (a square!)? Set $b = v - b \implies 2b = v \implies \mathbf{b = \frac{v}{2}}$!
  - Now what does the seller collect? The **larger** of the two bids, which is half of the larger value: $\frac{1}{2} \times 66\frac{2}{3} = \mathbf{33\frac{1}{3}}$ **dollars**!

**$33\frac{1}{3}$ vs. $33\frac{1}{3}$ — an exact tie!** The extra bid shading in First-Price *perfectly cancels out* the lower second-price rule in Vickrey!

### The Winner's Curse (Common-Value Auctions)
Hold on—our comic book had **private values** (knowing your friend values the comic at 20 doesn't change how much *you* love it). What if everyone is bidding on a giant **glass jar stuffed with quarters**?

Now the jar has ONE **common value** (say **40 dollars**), except nobody knows the exact count! Twenty students guess around 40—some guess 33, some 39, some 42, and one overly optimistic kid guesses **54 dollars**.

If everyone bids their honest guess, **who wins the jar?** Not the average guesser—the person who made the **BIGGEST OVERESTIMATE** (54 dollars), instantly losing 14 dollars!

This trap is called **The Winner's Curse**: in common-value auctions (like oil-drilling leases, sports free-agent contracts, or buying companies), **winning delivers bad news**—it tells you that *everyone else* estimated the prize was worth less than you did! Smart bidders beat the Winner's Curse by deliberately **shading their bid downward** to adjust for the "I had the highest guess" news.

### VCG Mechanisms: Pay the Harm You Cause Others!
Vickrey works for 1 item. How did **William Vickrey, Edward Clarke, and Theodore Groves** generalize honesty to **multiple items** (like search-engine ad slots) or **community projects**?

Welcome to the **VCG Mechanism**! It has just two golden rules:
1. **Pick the allocation that maximizes total reported value** (social welfare).
2. **Charge each player the exact HARM (externality) their presence imposes on everyone else:**
   $$\text{VCG Payment of } i = (\text{Others' best total value WITHOUT } i) - (\text{Others' actual value WITH } i)$$

#### Worked Example: 2 Sponsored Search Ad Slots
Suppose a search website sells **2 Ad Slots** for "cool skate shoes":
- **Top Slot:** gets **100 clicks/day**.
- **Second Slot:** gets **60 clicks/day**.
- **No Slot:** gets **0 clicks/day**.

Three shops submit their true value per click:
- **Sneaker Shop (A):** 5 dollars/click
- **Skate Shop (B):** 3 dollars/click
- **Hat Shop (C):** 1 dollar/click

**Step 1 — Maximize Total Value:** Give the best slot to the highest bidder!
- **A** gets Top Slot: $100 \times 5 = \mathbf{500}$ dollars value.
- **B** gets Second Slot: $60 \times 3 = \mathbf{180}$ dollars value.
- **C** gets No Slot: $\mathbf{0}$ dollars value.

**Step 2 — Calculate Each Shop's VCG Payment (Harm Imposed on Others):**
- **Shop C (Hat Shop):** If C vanished, A and B would keep the exact same slots. Harm $= 0 \implies$ **C pays 0 dollars**.
- **Shop B (Skate Shop):**
  - *Others' value WITH B:* A gets 500, C gets 0 $\implies$ total **500**.
  - *Others' best value WITHOUT B:* A still gets Top (500), and **C moves up to Second Slot** ($60 \times 1 = 60$) $\implies$ total **560**.
  - *Harm B caused:* $560 - 500 = \mathbf{60}$ **dollars!** (Profit for B: $180 - 60 = 120$.)
- **Shop A (Sneaker Shop):**
  - *Others' value WITH A:* B gets Second Slot (180), C gets 0 $\implies$ total **180**.
  - *Others' best value WITHOUT A:* **B moves up to Top Slot** ($100 \times 3 = 300$) AND **C moves up to Second Slot** ($60 \times 1 = 60$) $\implies$ total **360**.
  - *Harm A caused:* $360 - 180 = \mathbf{180}$ **dollars!** (Profit for A: $500 - 180 = 320$.)

Just like Vickrey, **telling the exact truth is a weakly dominant strategy in VCG!** Why? Because your payment depends *only* on other people's bids—you literally align your own profit with total social welfare! *(Notice that for a single slot, VCG collapses right back to the Vickrey second-price auction!)*

---

### Pause & Try It, Ryan! #2: The Neighborhood Footbridge (VCG Pivot Tax)
Three neighbors—**Priya, Marcus, and Zoe**—are deciding whether to build a small wooden footbridge over a creek that costs **100 dollars** total. Their true values for having the bridge are:
- **Priya:** 60 dollars | **Marcus:** 50 dollars | **Zoe:** 20 dollars

1. Should the VCG mechanism build the bridge?
2. Using the VCG rule (*pay the net harm you cause to the rest of the group*), how much does **each** neighbor pay? *(Hint: check whether the bridge would STILL be built if that neighbor vanished!)*

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Decision:** Total value $= 60 + 50 + 20 = 130 > 100$ build cost (net social gain $= +30$). **Yes—build the bridge!**

2. **VCG Payments (Clarke Pivot Rule):** Remember to include the $-100$ construction cost when measuring the rest of the group's net welfare if the bridge is built!
   - **Priya (value 60):**
     - With Priya (Built): others' net welfare $= 50 + 20 - 100 = -30$.
     - Without Priya: $50 + 20 = 70 < 100$, so best choice is **Skip** (net welfare $= 0$).
     - Harm Priya caused others $= 0 - (-30) = \mathbf{30}$ **dollars!** (She tipped the bridge from Skip to Build, paying the exact 30-dollar shortfall!)
   - **Marcus (value 50):**
     - With Marcus (Built): others' net welfare $= 60 + 20 - 100 = -20$.
     - Without Marcus: $60 + 20 = 80 < 100$, so best choice is **Skip** (net welfare $= 0$).
     - Harm Marcus caused others $= 0 - (-20) = \mathbf{20}$ **dollars!**
   - **Zoe (value 20):**
     - With Zoe (Built): others' net welfare $= 60 + 50 - 100 = +10$.
     - Without Zoe: $60 + 50 = 110 > 100$, so best choice is **STILL Build** (net welfare $= +10$)!
     - Harm Zoe caused others $= 10 - 10 = \mathbf{0}$ **dollars!** (Zoe wasn't pivotal—the bridge gets built either way!)

*Cool real-world bonus:* Notice total VCG taxes collected $= 30 + 20 + 0 = 50$ dollars, which is less than the 100-dollar build cost! That illustrates a famous mechanism-design fact: VCG always delivers truth-telling and efficient decisions, though public projects sometimes need an outside sponsor or city budget to cover the gap.
</details>

---

## 3. Matching Theory: Stable Clubs, Dorm Swaps & Saving Lives

### The Story: Matching 3 Students to 3 After-School Clubs
Some things shouldn't be auctioned for cash—like spots in school clubs, public high schools, medical residencies, or organ donations! Instead, both sides submit **preference rankings**.

Suppose **3 students** (Ryan, Maya, Leo) are matching to **3 clubs** (Robotics, Chess, Film), with 1 open spot per club:

| Student | 1st Choice | 2nd Choice | 3rd Choice | | Club | 1st Choice | 2nd Choice | 3rd Choice |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: |
| **Ryan** | Robotics | Chess | Film | | **Robotics** | Maya | Ryan | Leo |
| **Maya** | Chess | Film | Robotics | | **Chess** | Leo | Maya | Ryan |
| **Leo** | Robotics | Chess | Film | | **Film** | Ryan | Leo | Maya |

What makes a matching **Stable**? There must be **ZERO Blocking Pairs**—no student and club who aren't matched together yet *both* strictly prefer each other over who they got stuck with! (If a blocking pair exists, they'd sneak off, ditch their partners, and unravel the whole system!)

### Step-by-Step Walkthrough: Deferred Acceptance (Gale-Shapley Algorithm)
In 1962, mathematicians **David Gale and Lloyd Shapley** invented a remarkably simple algorithm called **Deferred Acceptance** (which later won Shapley and **Alvin Roth** the 2012 Nobel Prize!).

Let's run **Student-Proposing Deferred Acceptance** (each round, every unmatched student applies to their *highest-ranked club that hasn't rejected them yet*; each club **tentatively holds** its favorite applicant so far and rejects the rest):

- **Round 1:**
  - **Ryan** proposes to Robotics (1st choice).
  - **Leo** proposes to Robotics (1st choice).
  - **Maya** proposes to Chess (1st choice).
  - *Clubs decide:* Robotics compares Ryan vs. Leo (prefers **Ryan > Leo**) $\implies$ **Robotics tentatively holds Ryan**, **rejects Leo**! Chess receives Maya $\implies$ **Chess tentatively holds Maya**.
- **Round 2:**
  - Only **Leo** is free! Leo crosses off Robotics and proposes to his 2nd choice: **Chess**.
  - *Clubs decide:* Chess compares its current hold (**Maya**) against newcomer **Leo**. Chess prefers **Leo > Maya**! $\implies$ **Chess BUMPS Maya** and **tentatively holds Leo**! *(That's why holds are called "deferred"—nothing is final until the very end!)*
- **Round 3:**
  - Now **Maya** is free! Maya crosses off Chess and proposes to her 2nd choice: **Film**.
  - *Clubs decide:* **Film tentatively holds Maya**!
- **All 3 students are held—STOP!**

**Final Student-Proposing Matching:**
- **Ryan $\leftrightarrow$ Robotics** (Ryan's #1)
- **Leo $\leftrightarrow$ Chess** (Leo's #2)
- **Maya $\leftrightarrow$ Film** (Maya's #2)

Let's check for **Blocking Pairs**:
- Ryan got his #1 choice (Robotics) $\implies$ can't block!
- Leo got Chess (#2); only prefers Robotics. Does Robotics prefer Leo over its partner Ryan? Robotics ranks Ryan > Leo $\implies$ **No!**
- Maya got Film (#2); only prefers Chess. Does Chess prefer Maya over its partner Leo? Chess ranks Leo > Maya $\implies$ **No!**
- **ZERO blocking pairs! 100% STABLE!**

### Three Magical Theorems About Gale-Shapley
1. **Always Terminates & Always Stable:** Why? Because each student applies down their finite list at most once, so it *must* end. And suppose Student $S$ prefers Club $C$ over their final match—then $S$ *must* have proposed to $C$ earlier and been rejected, which means $C$ already had someone it liked even more—and since clubs only ever trade *up*, $C$ strictly prefers its final match over $S$! No blocking pair is possible!
2. **Proposer-Optimal!** Look what happens if we flip our exact same table and let the **Clubs propose to Students** instead:
   - Round 1: Robotics proposes to **Maya**, Chess proposes to **Leo**, Film proposes to **Ryan**! Every student gets one offer, ending immediately at **Maya–Robotics, Leo–Chess, Ryan–Film**!
   - Check stability: every club got its #1 choice, so it is **also 100% stable**—yet notice Ryan dropped from #1 to #3, Maya dropped from #2 to #3, and Leo stayed at #2, while every club soared to #1! **Whoever proposes gets the best possible stable match for their entire side (every proposer does at least as well—and some do strictly better)!**
3. **Strategy-Proof for Proposers:** No proposing student can ever get a better club by lying on their preference list! *(Fun quirk: the receiving side can sometimes manipulate by falsely rejecting early offers—which is why real-world school matches let students propose!)*

### Top Trading Cycles (TTC): Swapping Lockers & Saving Lives
What if students *already own* something—like dorm rooms or hallway lockers—and simply want to swap without cash? Clubs/lockers don't have preferences of their own, so Gale-Shapley doesn't apply.

Enter **Top Trading Cycles (TTC)** (credited to David Gale in a 1974 paper by Lloyd Shapley and Herbert Scarf)!

Suppose 4 students currently own Lockers A, B, C, and D:
- **Ryan (owns A)** wants **B** most.
- **Maya (owns B)** wants **C** most.
- **Leo (owns C)** wants **A** most.
- **Zoe (owns D)** wants **B** first, then **D** (her own).

```mermaid
flowchart LR
    R["Ryan (owns A)"] -->|"wants B"| M["Maya (owns B)"]
    M -->|"wants C"| L["Leo (owns C)"]
    L -->|"wants A"| R
    Z["Zoe (owns D)"] -->|"wants B"| M
```

**How TTC Runs:**
- **Round 1:** Every remaining student points to whoever currently owns their favorite *available* locker. Spot any closed loop (**cycle**)! Here: **Ryan $\to$ Maya $\to$ Leo $\to$ Ryan**!
  - Execute the 3-way swap: **Ryan gets B, Maya gets C, Leo gets A!** All three leave thrilled with their #1 choice!
- **Round 2:** Only **Zoe** (owning D) remains. Her #1 choice (B) already left, so she points to her favorite *remaining* locker: **D** (a self-loop!). Zoe keeps D!

**Why TTC is legendary:** It is **Pareto efficient**, **strategy-proof** (lying never helps!), and **core-stable** (no subgroup could do better trading privately). Today, Alvin Roth and medical teams use TTC-inspired chains to run **paired kidney exchanges**—letting incompatible donor-patient pairs form multi-family swap cycles that save thousands of lives every year!

---

### Pause & Try It, Ryan! #3: Blocking-Pair Detective
Look back at our 3-student, 3-club table in Section 3. Suppose a clumsy computer assigned:
- **Ryan $\leftrightarrow$ Chess**
- **Maya $\leftrightarrow$ Film**
- **Leo $\leftrightarrow$ Robotics**

Is this matching stable, or can you spot a **blocking pair** who would ditch their partners for each other?

<details>
<summary>Tap to reveal step-by-step answer</summary>

Check **Ryan** and **Robotics**!
- Ryan is currently with Chess (#2), and strictly prefers **Robotics (#1)** over Chess!
- Robotics is currently with Leo (#3), and strictly prefers **Ryan (#2)** over Leo (#3)!

**(Ryan, Robotics) is a blocking pair!** *(Bonus catch: **(Maya, Chess)** is ALSO a blocking pair—Maya prefers Chess #1 over Film #2, and Chess prefers Maya #2 over Ryan #3!)*

**Answer:** **Unstable!** Blocking pairs are **(Ryan, Robotics)** and **(Maya, Chess)**.
</details>

---

## 4. Social Choice & Voting Theory: Why Perfection Is Impossible!

### The Story: The 3-Friend Pizza Paradox
You, Maya, and Leo are ordering ONE large pizza to share, voting among **Pepperoni (P)**, **Mushroom (M)**, and **Cheese (C)**. Each friend has a completely logical, consistent ranking:

| Voter | 1st Choice | 2nd Choice | 3rd Choice |
| :--- | :---: | :---: | :---: |
| **Ryan** | Pepperoni (P) | Mushroom (M) | Cheese (C) |
| **Maya** | Mushroom (M) | Cheese (C) | Pepperoni (P) |
| **Leo** | Cheese (C) | Pepperoni (P) | Mushroom (M) |

Let's run fair head-to-head majority votes!
- **Pepperoni vs. Mushroom:** Ryan & Leo prefer `P` (2 votes to 1) $\implies$ **`P` beats `M`!**
- **Mushroom vs. Cheese:** Ryan & Maya prefer `M` (2 votes to 1) $\implies$ **`M` beats `C`!**
- **Cheese vs. Pepperoni:** Maya & Leo prefer `C` (2 votes to 1) $\implies$ **`C` beats `P`!**

```mermaid
flowchart LR
    P["Pepperoni (P)"] -->|"Beats 2 to 1"| M["Mushroom (M)"]
    M -->|"Beats 2 to 1"| C["Cheese (C)"]
    C -->|"Beats 2 to 1"| P
```

**Wait—WHAT?!** The group prefers `P > M > C > P`—a giant **Rock-Paper-Scissors voting loop!**

This is the **Condorcet Paradox** (discovered by the Marquis de Condorcet in 1785). Even when every single voter is 100% consistent, majority rule as a *group* can cycle endlessly! And worse, it creates **Agenda Control**: whoever picks the order of the voting bracket gets to rig which topping wins!

### Arrow's Impossibility Theorem (Kenneth Arrow, 1951)
Okay, head-to-head majority can cycle. Surely some genius can invent a *better* ranked-choice voting system (points, runoffs, anything!) for **3 or more options** that obeys basic fairness!

Nobel laureate **Kenneth Arrow** wrote down the bare-minimum fairness wishlist for any ranked voting rule (assuming **Unrestricted Domain**, meaning voters can submit any logical ranking they want):
1. **Unanimity (Pareto Efficiency):** If *every single voter* ranks A above B, the group must rank A above B.
2. **Independence of Irrelevant Alternatives (IIA):** Whether the group ranks A above B must depend *only* on how voters compare A vs. B—NOT on how they feel about some third option C! *(No "spoiler effect" flipping A and B!)*
3. **No Dictator:** No single person's ballot automatically dictates the group's ranking no matter how everyone else votes.

**Arrow's Impossibility Theorem:** With **3 or more alternatives**, **NO ranked voting rule in the mathematical universe can satisfy all three fairness rules at once!**

Every voting method you've ever heard of has to sacrifice something:
- Pairwise Majority can **cycle** (Condorcet Paradox).
- Borda Count (3 points for 1st, 2 for 2nd, 1 for 3rd) and Plurality violate **IIA** (a losing 3rd candidate can flip the winner between 1st and 2nd!).

> **Common Trap!**
> Arrow's Theorem does NOT say democracy is broken—it says **trade-offs are unavoidable when ranking 3+ choices!** Also note two boundaries: with only **2 choices**, simple majority satisfies ALL of Arrow's rules! And if you move beyond ranked lists to **score voting** (like rating options 0–10), Arrow's theorem no longer directly applies—though a different problem steps right in...

### Gibbard-Satterthwaite Theorem: Why Tactical Voting Can't Be Erased
What if you just want a voting rule where **lying on your ballot never helps you** (strategy-proofness)?

In the 1970s, philosopher **Allan Gibbard** and economist **Mark Satterthwaite** proved an equally staggering result:

> **Gibbard-Satterthwaite Theorem:** In any deterministic election with **3 or more candidates** where every candidate has a possible path to win, the voting rule is **EITHER a dictatorship OR manipulable** (there is ALWAYS some situation where a voter gets a better result by voting dishonestly!).

See it in 3 seconds with standard **Plurality Voting** (pick 1 favorite): suppose 40% of voters prefer `A > B > C`, 35% prefer `B > C > A`, and 25% prefer `C > B > A`.
- If everyone votes **honestly**: `A` wins with 40% (the `C` voters' *worst* nightmare!).
- If the `C` voters **lie tactically** and vote for `B` instead: `B` wins with $35\% + 25\% = 60\%$—making the `C` voters strictly happier!

That is why tactical ("strategic") voting shows up in school council elections, Oscars voting, and national elections alike!

---

### Pause & Try It, Ryan! #4: Rigging the Pizza Bracket (Agenda Control)
Go back to the Condorcet Pizza Paradox (`Ryan: P > M > C`, `Maya: M > C > P`, `Leo: C > P > M`). Suppose Ryan gets to design a 2-round knockout vote: *"First we vote between two toppings; then the winner faces the third topping!"* Which two toppings should Ryan put in **Round 1** so **Pepperoni (P)** is guaranteed to win?

<details>
<summary>Tap to reveal step-by-step answer</summary>

Work backward! We want **Pepperoni (P)** to win the Final. Who does `P` beat head-to-head?
- `P` beats `M` (2–1), while `C` beats `P` (2–1)!
- So Ryan needs **Mushroom (M)** to reach the Final (and eliminate Cheese `C` in Round 1!).

Check scheduling **Round 1: Mushroom vs. Cheese**:
- Round 1: `M` vs. `C` $\implies$ Ryan & Maya vote `M` (2–1), so **`M` advances and `C` is eliminated!**
- Final: `M` vs. `P` $\implies$ Ryan & Leo vote `P` (2–1), so **Pepperoni (`P`) WINS!**

**Answer:** Put **Mushroom vs. Cheese** in Round 1! Whoever controls the agenda controls the winner in a Condorcet cycle!
</details>

---

## 5. Fair Division & Cake-Cutting: Zero-Envy Algorithms

### 2 Players: "I Cut, You Choose" (Divide-and-Choose)
You and Maya are splitting a half-chocolate, half-vanilla birthday cake. You love frosting edges; Maya loves chocolate center—and neither of you trusts the other's knife!

- **Rule:** You cut the cake into 2 pieces that *you* value at exact 50/50. Maya picks whichever piece *she* likes better; you get the other.
- **Why it is BOTH Proportional ($\ge 50\%$ each) AND Envy-Free (zero jealousy!):**
  - You value both halves at 50%, so no matter which piece Maya takes, you are guaranteed exact 50% and zero envy!
  - Maya chooses her favorite of the two pieces, which *must* be worth at least 50% to her (if both were under 50%, they couldn't add to 100%!)—so Maya has zero envy too!

### $n$ Players: The Dubins-Spanier Moving Knife (Proportional)
What if **4 friends** (or $n$ friends) want to split a cake so everyone gets at least **$\frac{1}{n}$** in their own eyes?

In 1961, Lester Dubins and Edwin Spanier designed the **Moving Knife** protocol:
1. A referee slowly slides a knife across the cake from left to right.
2. The **very first person** who believes the growing slice on the left has reached **$\frac{1}{n}$** of the whole cake shouts **"STOP!"**, takes that slice, and leaves happily!
3. The knife keeps moving across the remaining cake for the remaining $n - 1$ players, repeating until the last person gets the leftover piece!

**Why every single player is guaranteed at least $\frac{1}{n}$:** When Player 1 shouts "STOP!", nobody else shouted yet—which means every remaining player believes Player 1's slice was worth **$\le \frac{1}{n}$**, leaving **at least $1 - \frac{1}{n} = \frac{n-1}{n}$** of the cake behind! After $n - 1$ players each take at most $\frac{1}{n}$ in the last player's eyes, the last player is still guaranteed at least $1 - \frac{n-1}{n} = \frac{1}{n}$!

> **Common Trap!**
> Wait—does the Moving Knife guarantee **zero envy** for 3 or more players? **NO!** Suppose Player 1 takes a $\frac{1}{3}$ slice and walks away. Later, Players 2 and 3 divide the remaining $\frac{2}{3}$ unevenly *in Player 1's eyes*—say Player 2 gets a slice Player 1 thinks is worth $50\%$ and Player 3 gets $17\%$. Player 1 still got $\frac{1}{3}$ (**Proportional**), yet Player 1 now envies Player 2's $50\%$ piece!

### 3 Players: Selfridge-Conway Envy-Free Cake Cutting!
Can 3 players (**Ryan, Maya, Leo**) divide a cake with **ZERO envy** in a finite number of cuts? Around 1960, mathematicians **John Selfridge and John Conway** discovered an astonishing **Trim-and-Freeze** trick!

**Phase 1 — The Main Cake:**
1. **Ryan cuts** the cake into 3 slices he values equally ($\frac{1}{3}, \frac{1}{3}, \frac{1}{3}$).
2. **Maya inspects** the 3 slices. If her top two slices are already tied, she does nothing! Otherwise, she **trims** a small sliver off her #1 favorite slice so that her #1 and #2 slices are now **exactly tied** in her eyes. *(Put the tiny **Trimmings** aside on a separate plate for Phase 2!)*
3. **Pick order:**
   - **Leo picks first** (he picks his favorite of the 3 $\implies$ zero envy!).
   - **Maya picks second**—with one special rule: *if Leo did NOT take the trimmed slice, Maya MUST take it!* Either way, since her top two were tied, Maya gets one of her tied #1 slices ($\implies$ zero envy!).
   - **Ryan gets the last slice.** Notice: at most ONE slice was trimmed, and either Leo or Maya took it—so Ryan is GUARANTEED one of his original untrimmed $\frac{1}{3}$ slices! Since the other untrimmed slice is $\frac{1}{3}$ and the trimmed slice is *even smaller*, Ryan has zero envy!

**Phase 2 — The Tiny Trimmings:**
Call whoever took the trimmed slice in Phase 1 the **Holder** (either Leo or Maya), and call the *other* of Leo/Maya the **Cutter**.
4. **Cutter divides** the Trimmings into 3 pieces they consider equal.
5. **Pick order for Trimmings:** **Holder $\to$ Ryan $\to$ Cutter**!

**The "Aha!" Proof That Nobody Envies Anyone:**
- **Holder** picked their #1 main slice AND picked 1st from Trimmings $\implies$ zero envy!
- **Cutter** got their #1 (or tied #1) main slice AND split the Trimmings into 3 equal shares $\implies$ zero envy!
- **Ryan** doesn't envy the Cutter (they got equal untrimmed main slices, and Ryan picked *before* the Cutter on Trimmings!). And why doesn't **Ryan** envy the Holder? Because even if the Holder swallowed **100% of the Trimmings**, the trimmed slice PLUS all the Trimmings only adds back up to **ONE original untrimmed slice**—which Ryan already considered equal to the untrimmed slice Ryan got in Phase 1!

Pure mathematical artistry—using nothing but clever rules! *(Fun frontier fact: finding a finite envy-free protocol for ANY number $n$ of players stayed an open puzzle for 56 years until computer scientists Haris Aziz and Simon Mackenzie finally cracked it in 2016!)*

---

## 6. Real-World Sightings

- **Google, Meta & Online Ad Auctions:** Every time you search online, milliseconds later a VCG-inspired or generalized second-price auction matches ads to slots and computes payments automatically!
- **Spectrum Auctions (5G & Cellphone Airwaves):** Governments raise billions of dollars selling radio-frequency licenses using multi-round auction mechanisms designed by Nobel-winning game theorists Paul Milgrom and Robert Wilson (2020) specifically to reduce the *Winner's Curse*!
- **Medical Residency & Public High-School Matching:** Every spring, over 40,000 new doctors across the U.S. are matched to hospitals—and over 70,000 New York City 8th-graders are matched to public high schools—using **Deferred Acceptance (Gale-Shapley)**!
- **Paired Kidney Exchange Programs:** Hospitals use **Top Trading Cycles** algorithms to link incompatible donor-patient families into life-saving swap loops.
- **Rent-Splitting Apps (Spliddit):** Websites like *Spliddit.org* run envy-free fair-division algorithms so college roommates can split rent and bedrooms with zero arguments!

---

## 7. Chapter Cheat-Card Summary

| Concept | Plain-English Meaning | Key Rule / Takeaway |
| :--- | :--- | :--- |
| **Mechanism Design & Revelation Principle** | Reverse game theory: invent rules for a desired outcome. | Any clever bluffing game can be matched by a **truth-telling** (Incentive Compatible) mechanism! |
| **Vickrey (2nd-Price) Auction** | Highest sealed bid wins, pays *second-highest* bid. | Bidding exact true value ($b = v$) is a **weakly dominant strategy**! |
| **Revenue Equivalence** | English, Dutch, 1st-Price, and Vickrey earn the same expected revenue (private independent values). | 2 uniform $[0,100]$ bidders $\implies 33\frac{1}{3}$ expected revenue in both 1st-Price ($b=v/2$) and Vickrey! |
| **Winner's Curse** | In common-value auctions, winning means you overestimated most. | Shade your bid downward to avoid overpaying! |
| **VCG Mechanism** | Multi-item / public-project truth-telling generalization of Vickrey. | Everyone pays the exact **harm** they impose on others! |
| **Gale-Shapley (Deferred Acceptance)** | Two-sided matching algorithm using tentative holds. | Always ends, **0 blocking pairs**, optimal & strategy-proof for **proposers**! |
| **Top Trading Cycles (TTC)** | Point-and-swap algorithm when players already own items. | Pareto efficient, core-stable, strategy-proof (used in kidney exchange!). |
| **Condorcet, Arrow & Gibbard-Satterthwaite** | Impossibility limits of 3+ candidate voting rules. | Pairwise voting can cycle; no ranked rule satisfies Pareto + IIA + No Dictator; tactical voting can't be eliminated! |
| **Cake Cutting** | Fair division with different tastes. | 2 players: Cut-and-Choose (envy-free). $n$ players: Moving Knife (proportional). 3 players: Selfridge-Conway (envy-free!). |

---

**Next Up:** So far, every player acted solo—competing in auctions, voting, or proposing alone. What happens when players can sign **binding team contracts** and have to decide how to split the loot fairly? Jump into **[Level 7: Teams, Coalitions & Sharing the Loot](./07-cooperative-games-and-coalitions.md)**, or try out the Vickrey Auction Simulator and Gale-Shapley Matcher live in Tab 5 of the **[Interactive Playground](./playground.html)**!
