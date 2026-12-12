# Level 4: Playing Again & Again — Repeated Games and Evolution

> **Chapter Hero Card**
> - **Level:** 4 of 8 — *Time, Reputation & Survival of the Smartest*
> - **Reading Time:** ~22 minutes
> - **What You'll Unlock:** Why knowing the exact "last day" wrecks cooperation, how the *Shadow of the Future* fixes the Prisoner's Dilemma, the secret behind **Tit-for-Tat** and the **Folk Theorem**, and how animals, bacteria, and viral memes play game theory *without brains* (**Evolutionary Game Theory**)!
> - **Prerequisite Check:** You should feel comfortable with the Prisoner's Dilemma ([Level 1](./01-foundations-and-normal-form.md)), expected value & mixed strategies ([Level 2](./02-mixed-strategies-and-minimax.md)), and backward induction ([Level 3](./03-dynamic-games-and-trees.md)). Need a quick math refresher? Pop open [Ryan's Math Toolkit](./09-math-toolkit-glossary-and-challenges.md).

---

## 1. The 10-Day Cookie Deal & The Unraveling Paradox

### The Story
Imagine you and your locker neighbor, Sam, make a deal for the next **10 school days** before summer break. Every morning, you each secretly pack either a **Homemade Cookie (Cooperate)** or an **Empty Napkin (Defect)** to swap at lunch.

Here is the daily scoreboard in **yum-points** (Ryan, Sam):

| Ryan \ Sam | Cooperate (Cookie) | Defect (Empty Napkin) |
| :--- | :---: | :---: |
| **Cooperate (Cookie)** | **(3, 3)** *(Reward, $R$)* | **(0, 5)** *(Sucker $S$, Temptation $T$)* |
| **Defect (Empty Napkin)** | **(5, 0)** *(Temptation $T$, Sucker $S$)* | **(1, 1)** *(Punishment, $P$)* |

Wait—you recognize this scoreboard from [Level 1](./01-foundations-and-normal-form.md)! It is the classic **Prisoner's Dilemma** ($T = 5 > R = 3 > P = 1 > S = 0$).

In a *one-day* game, Defect strictly dominates Cooperate, so both players end up stuck at $(1, 1)$. Surely playing **10 days in a row** lets you and Sam build trust and earn $(3, 3)$ every day... right?

### Step-by-Step Walkthrough: Watching Cooperation Collapse
Let's use **backward induction** from [Level 3](./03-dynamic-games-and-trees.md) and jump straight to **Day 10 — the final day before summer break**.

```mermaid
flowchart RL
    D10["Day 10: No tomorrow, so both Defect"] --> D9["Day 9: Day 10 is fixed, so both Defect"]
    D9 --> D8["Day 8: Day 9 is fixed, so both Defect"]
    D8 --> D1["Days 7 to 1: Domino effect collapses every day to Defect"]
```

Let's walk through why the dominoes fall:
1. **Day 10 (The Last Day):** There is no Day 11! Sam cannot punish you tomorrow if you hand over an empty napkin today. Whatever happened on Days 1 through 9 is history, so Day 10 is just a one-shot Prisoner's Dilemma—both rational players **Defect**.
2. **Day 9:** Now think ahead to Day 10. You *already know* Sam is going to Defect on Day 10 no matter how nicely you behave on Day 9. So cooperating on Day 9 earns zero reward tomorrow—meaning both players **Defect on Day 9** too!
3. **Days 8, 7, 6, ... all the way to Day 1:** The exact same logic knocks over every single day in reverse, until **both players Defect on all 10 days!**

### Official Term & Why It Matters
This shocking collapse is called the **Backward-Induction Unraveling Paradox** in **Finitely Repeated Games**. Whenever a single-round ("stage") game has a *unique* Nash equilibrium and both players know the exact final round $T$, the *only* Subgame Perfect Nash Equilibrium (SPNE) is to play that one-shot Nash equilibrium in every single round.

In real life, this explains the **"end-game effect."** Employees sometimes slack off during their final two weeks before leaving a job, and politicians in their final term (who can't run again) often vote differently than politicians who still face re-election!

> **Common Trap!**
> Does *every* finitely repeated game unravel to bad behavior? **No!** Unraveling happens because the Prisoner's Dilemma has only **one** Nash equilibrium in a single round. If a stage game has *two* Nash equilibria—one nice and one harsh—players can still cooperate early by agreeing: *"If we both behave, we play the nice equilibrium on the last day; if anyone cheats, we switch to the harsh one on the last day!"*

---

## 2. The Shadow of the Future & Your Pizza-Slice Math Bridge

### The Story
How do we stop those dominoes from falling? **Remove the known finish line!**

Suppose you and Sam don't know which day is the last day of the deal. Maybe after every lunch, you roll a 10-sided die: if it lands on 1 through 9 (90% chance), you play again tomorrow; if it lands on 10 (10% chance), the game ends forever.

Suddenly, **there is never a guaranteed "last day."** Every single day, tomorrow casts a shadow over today's decision—a force political scientist Robert Axelrod famously called the **Shadow of the Future**.

### Two Ways to Understand the Discount Factor $\delta$
Game theorists capture the Shadow of the Future with one Greek letter: **$\delta$** (pronounced *DEL-ta*), a number strictly between $0$ and $1$ ($0 < \delta < 1$).

You can think of $\delta$ in **two completely equivalent ways**:

| Interpretation | What $\delta = 0.8$ Means | When $\delta$ Is High (e.g., $0.95$) | When $\delta$ Is Low (e.g., $0.2$) |
| :--- | :--- | :--- | :--- |
| **1. Patience** | 1 point tomorrow feels worth $0.8$ points today (and $0.8^2 = 0.64$ points two days from now). | You care deeply about future rewards. | You only care about grabbing points *right now*. |
| **2. Continuation Chance** | After each round, there is an $80\%$ chance we play another round and a $20\%$ chance the game ends. | We will likely interact many more times. | This relationship is probably ending very soon. |

Both interpretations produce the **exact same math**! Receiving $x$ points in Round $t$ (starting at Round $0$ today) has a present value of $x \cdot \delta^t$:
- Today (Round 0): $x$
- Tomorrow (Round 1): $x\delta$
- Two days from now (Round 2): $x\delta^2$
- And so on forever!

### Gentle Math Bridge: The Infinite Pizza-Slice Sum
Wait—how can you add up *infinitely many* rounds without getting infinity? Let's test it with a giant square pizza when $\delta = \frac{1}{2}$!

Suppose today you get **1 whole pizza**, tomorrow you get **$\frac{1}{2}$ a pizza**, the day after **$\frac{1}{4}$**, then **$\frac{1}{8}$**, then **$\frac{1}{16}$**, forever:

```text
+---------------+---------------+
|               |       1/2     |
|               +-------+-------+
|     1 whole   |  1/4  |  1/8  |
|     pizza     |       +---+---+
|               |       |1/16|..|
+---------------+-------+---+---+
  Total area approaches EXACTLY 2 pizzas!
```

Every new slice fills exactly *half* of the remaining empty space in the second pizza box, so the infinite sum gets closer and closer to **2**:
$$1 + \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \dots = 2$$

Now let's discover the magic shortcut for **any** $\delta$ between $0$ and $1$ using just 3 lines of algebra you already know!

Let $S$ stand for the infinite sum:
$$S = 1 + \delta + \delta^2 + \delta^3 + \dots$$

**Step 1:** Multiply both sides by $\delta$:
$$\delta S = \delta + \delta^2 + \delta^3 + \delta^4 + \dots$$

**Step 2:** Subtract the second line from the first line—watch almost every term cancel out!
$$S - \delta S = 1$$

**Step 3:** Factor out $S$ on the left and divide by $(1 - \delta)$:
$$S(1 - \delta) = 1 \implies S = \frac{1}{1 - \delta}$$

Let's double-check with our pizza ($\delta = \frac{1}{2}$):
$$S = \frac{1}{1 - \frac{1}{2}} = \frac{1}{\frac{1}{2}} = 2$$

It matches! And two super handy versions follow right away:
- Earning $x$ points **every round starting today**: $x + x\delta + x\delta^2 + \dots = \frac{x}{1 - \delta}$
- Earning $x$ points **every round starting tomorrow**: $x\delta + x\delta^2 + x\delta^3 + \dots = \frac{x\delta}{1 - \delta}$

---

## 3. Grim Trigger, Tit-for-Tat & Winning the Repeated Game

Now let's put our infinite-sum superpower to work on the Cookie Deal Prisoner's Dilemma ($R = 3, T = 5, P = 1, S = 0$).

### Famous Repeated-Game Strategies
In a repeated game, a **strategy** isn't just "Cooperate" or "Defect"—it is a complete **rulebook** telling you what to do in every round based on the entire history so far:

| Strategy | Plain-English Rulebook | Personality |
| :--- | :--- | :--- |
| **Always Cooperate (ALLC)** | Pack a cookie every single day, no matter what. | Sweet, but an easy target for cheaters. |
| **Always Defect (ALLD)** | Pack an empty napkin every single day. | Safe from getting suckered, stuck at $(1,1)$ against itself. |
| **Grim Trigger** | Start with Cooperate. If your partner *ever* Defects even once, switch to Defect **forever**. | Strict, unforgiving bodyguard. |
| **Tit-for-Tat (TFT)** | Cooperate on Round 1. On every round after that, copy whatever your partner did last round. | Fair mirror: nice, firm, and forgiving. |
| **Generous Tit-for-Tat (GTFT)** | Like TFT, except if your partner Defects, you still forgive and Cooperate a small % of the time (say 10%–30%). | Smart noise-handler. |
| **Win-Stay, Lose-Shift (Pavlov)** | If last round felt like a "Win" ($R=3$ or $T=5$), repeat your move. If it felt like a "Loss" ($P=1$ or $S=0$), switch moves! | Fast self-corrector after accidents. |

### Exact Math Walkthrough: When Does Grim Trigger Keep Everyone Honest?
Here is how **Grim Trigger** works as a tiny two-state machine:

```mermaid
stateDiagram-v2
    [*] --> CooperateState: Start nice - Play C
    CooperateState --> CooperateState: Partner played C - Keep playing C
    CooperateState --> DefectForever: Partner played D - Trigger pulled
    DefectForever --> DefectForever: Play D forever - No forgiveness
```

Suppose Sam plays **Grim Trigger** in our Cookie Deal ($R=3, T=5, P=1, S=0$). You are deciding whether to Cooperate forever or pull a sneaky betrayal today.

Let's compare your total discounted payoffs:

1. **Path A — Cooperate Forever:**
   You earn $3$ today, $3\delta$ tomorrow, $3\delta^2$ the next day, and so on:
   $$V_{\text{coop}} = 3 + 3\delta + 3\delta^2 + \dots = \frac{3}{1 - \delta}$$

2. **Path B — Cheat Today, Face Grim Trigger Tomorrow:**
   Today you betray Sam and grab the Temptation payoff of $5$. Tomorrow, Sam flips permanently to Defect! Your best move from tomorrow onward is to also Defect and collect $1$ per round:
   $$V_{\text{defect}} = 5 + 1\delta + 1\delta^2 + \dots = 5 + \frac{\delta}{1 - \delta}$$

3. **When Is Cooperating Better?**
   We need $V_{\text{coop}} \ge V_{\text{defect}}$:
   $$\frac{3}{1 - \delta} \ge 5 + \frac{\delta}{1 - \delta}$$
   Multiply every term by $(1 - \delta)$ (allowed because $1 - \delta > 0$):
   $$3 \ge 5(1 - \delta) + \delta$$
   $$3 \ge 5 - 5\delta + \delta$$
   $$3 \ge 5 - 4\delta$$
   Add $4\delta$ to both sides and subtract $3$ from both sides:
   $$4\delta \ge 2 \implies \delta \ge \frac{2}{4} = \frac{1}{2} = 0.5$$

**Result!** As long as $\delta \ge 0.5$ (meaning at least a 50% chance you'll play again tomorrow), **both players playing Grim Trigger is a Subgame Perfect Nash Equilibrium!**

Wait—why is the punishment *credible* (Subgame Perfect)? Because if someone ever cheats and triggers the punishment phase, both players play **Always Defect** forever—and Always Defect vs. Always Defect *is* a Nash equilibrium! Nobody has to hurt themselves to carry out the threat.

Even better, doing the exact same algebra with letters $R, T, P$ gives the universal **Grim Trigger Threshold Formula**:
$$\delta \ge \frac{T - R}{T - P}$$
Check our numbers: $\frac{5 - 3}{5 - 1} = \frac{2}{4} = \frac{1}{2}$. Notice the intuitive meaning too: cheating gains $(T - R)$ once today, while staying honest earns $(R - P)$ extra every future round, so cooperation holds whenever $\text{one-shot temptation} \le \text{future loss}$, i.e., $T - R \le \frac{\delta}{1-\delta}(R - P)$!

---

### Pause & Try It, Ryan! #1: Raising the Temptation
Suppose Sam brings giant double-fudge cookies, changing the daily payoffs to $R = 4$, $T = 6$, $P = 1$, and $S = 0$. What is the smallest discount factor $\delta$ that still keeps **Grim Trigger** cooperation alive?

<details>
<summary>Tap to reveal step-by-step answer</summary>

Let's solve it both ways to be 100% sure!

**Method 1 (Full Infinite Sum):**
- Cooperate forever: $V_{\text{coop}} = \frac{4}{1 - \delta}$
- Defect once, then get Punishment $1$ forever: $V_{\text{defect}} = 6 + \frac{1\delta}{1 - \delta}$
- Set $V_{\text{coop}} \ge V_{\text{defect}}$ and multiply by $(1 - \delta)$:
  $$4 \ge 6(1 - \delta) + \delta$$
  $$4 \ge 6 - 5\delta$$
  $$5\delta \ge 2 \implies \delta \ge \frac{2}{5} = 0.4$$

**Method 2 (Shortcut Formula):**
$$\delta \ge \frac{T - R}{T - P} = \frac{6 - 4}{6 - 1} = \frac{2}{5} = 0.4$$

**Answer:** Cooperation holds as long as **$\delta \ge 0.4$** (at least a 40% chance of playing again tomorrow). Notice that because the Reward $R$ rose to 4 while Punishment stayed 1, staying friendly is worth even more—making cooperation *easier* to sustain than before!
</details>

---

### Robert Axelrod's Computer Tournaments & The Magic of Tit-for-Tat
In 1980, political scientist **Robert Axelrod** ran a famous experiment. He invited game theorists, economists, and computer programmers from around the world to submit computer programs to battle in a round-robin Iterated Prisoner's Dilemma tournament.

People sent in super complicated strategies full of sneaky traps and probability calculators. Yet the winner of **both** tournaments was the shortest, simplest 4-line program in the whole contest, submitted by mathematician **Anatol Rapoport**: **Tit-for-Tat (TFT)**.

Why did such a simple strategy crush the geniuses? Axelrod discovered four winning traits:
1. **Nice:** TFT *never* defects first. Against other nice programs, it immediately locks into mutual $(3, 3)$ bliss.
2. **Retaliatory:** If a bully defects, TFT hits back on the very next round—so bullies cannot farm it for easy $5$s.
3. **Forgiving:** The instant a bully stops defecting and plays Cooperate, TFT immediately forgives and returns to Cooperate (unlike Grim Trigger, which holds a grudge forever!).
4. **Clear:** TFT is so easy to read that clever opponents quickly realize, *"Trying to trick this bot backfires—my best move is to cooperate!"*

> **Common Trap!**
> Did Tit-for-Tat win by *beating* its opponents one-on-one? **Never!** Think about it: because TFT always starts with Cooperate and only copies what its opponent did last round, TFT can *never* score more points than its opponent in a single head-to-head match—at best it ties! TFT won the overall tournament because life isn't zero-sum: by earning tons of $(3,3)$ points with friendly players while refusing to be a doormat against nasty ones, it finished with the highest **total score**!

### Noise, Accidents & Pavlov (Win-Stay, Lose-Shift)
Real life has **noise**—misread texts, lost packages, or accidental clicks. What happens if two Tit-for-Tat players are happily cooperating, and on Round 1 Player B accidentally clicks **Defect**?

Watch the tragic **echo loop**:
- Round 1: A plays `C`, B accidentally plays `D` $\implies (C, D)$
- Round 2: A retaliates with `D`, B copies A's old `C` $\implies (D, C)$
- Round 3: A copies B's old `C`, B retaliates with `D` $\implies (C, D)$
- Round 4: $(D, C)$ ... trapped in a bitter back-and-forth forever!

Two clever upgrades fix noisy mistakes:
- **Generous Tit-for-Tat (GTFT):** Copies `C`, and after an opponent's `D`, occasionally forgives anyway (say 20% of the time) to break the echo cycle!
- **Win-Stay, Lose-Shift (Pavlov):** Treats $R=3$ and $T=5$ as a **Win** (repeat your move) and $P=1$ and $S=0$ as a **Loss** (flip your move).

---

### Pause & Try It, Ryan! #2: Recovering from a Glitch
Suppose two **Pavlov** players are playing our Cookie Deal ($R=3, T=5, P=1, S=0$). On Round 1, Player A plays `C`, and Player B accidentally glitches and plays `D`. Trace Rounds 1, 2, and 3! How fast do two Pavlov players heal the friendship?

<details>
<summary>Tap to reveal step-by-step answer</summary>

Let's track each player's move, score, and Win/Lose reaction:

- **Round 1:** Moves are **(C, D)**.
  - Player A gets $S = 0$ (**Lose** $\implies$ A will **Switch** to `D`).
  - Player B gets $T = 5$ (**Win** $\implies$ B will **Stay** at `D`).
- **Round 2:** Moves are **(D, D)**.
  - Player A gets $P = 1$ (**Lose** $\implies$ A will **Switch** to `C`).
  - Player B gets $P = 1$ (**Lose** $\implies$ B will **Switch** to `C`).
- **Round 3:** Moves are **(C, C)**!
  - Both get $R = 3$ (**Win** $\implies$ both **Stay** at `C` forever!).

**Answer:** Two Pavlov players completely repair an accidental mistake in just **2 rounds** (by Round 3 they are locked back into $(C, C)$)! *(Trade-off to keep in mind: unlike TFT, Pavlov gets exploited every other round against Always Defect because after losing on $(D,D)$, Pavlov tries switching back to `C`!)*
</details>

---

## 4. The Folk Theorem & Community Reputation

### Why Almost Any Good Deal Can Survive
Grim Trigger sustained $(3, 3)$ in our Cookie Deal. Wait—what if Ryan and Sam wanted an *uneven* deal, like taking turns: Ryan gets $(5, 0)$ on odd days and Sam gets $(0, 5)$ on even days, or cooperating two days and letting Sam take a bonus cookie on day three?

Plot all four stage-game payoff pairs on a graph, and connect the corners into a polygon (the **Feasible Payoff Set**). Now draw two dotted lines at $(1, 1)$—each player's **minimax safety floor** (since either player can *always* guarantee at least $1$ per round by playing Defect):

```text
Sam's Avg Payoff
  5 o (0,5)
    |\ \
  4 | \ :*\             <-- Folk Theorem Zone (*) extends up to (1, 4.33)!
    |  \:****\
  3 |   :*******o (3,3)
    |   :********\
  2 |   :**********\
    |   :***********\
  1 +---o------------+---- Minimax floor for Sam (y = 1), hits (4.33, 1)
    |   : (1,1)        \
  0 +---+---+---+---+---o--> Ryan's Avg Payoff
    0   1   2   3   4   5 (5,0)
        ^
        Minimax floor for Ryan (x = 1)
```

### Official Term: The Folk Theorem
In the 1950s, game theorists realized a stunning fact—so widely shared before anyone formally published it that it got named after folk songs:

> **The Folk Theorem (Intuitive Version):** In an infinitely repeated game, if players are patient enough ($\delta$ is close enough to $1$), **almost any feasible average payoff pair where every player earns strictly more than their minimax safety level** can be supported as a Subgame Perfect Nash Equilibrium!

Think about what that means: the Shadow of the Future doesn't just unlock *one* cooperative outcome—it unlocks an entire region of mutually beneficial agreements, enforced by the threat of returning to punishment if anyone breaks the deal.

> **Common Trap!**
> The Folk Theorem does **not** guarantee that people *will* cooperate! Even when $\delta = 0.99$, **Always Defect vs. Always Defect** is *still* an equilibrium (earning $(1,1)$ forever). Repeating a game makes cooperation *possible*, not automatic—which is why shared norms, communication, and culture matter so much!

### Reputation, Indirect Reciprocity & Gossip
Wait—what if you buy a used video game from a stranger online whom you'll *never* meet again? There is no repeated game between you two, so why doesn't the seller mail you an empty box?

Because of **Indirect Reciprocity** and **Community Enforcement**!
- **Direct Reciprocity:** "I help *you*, so *you* help me tomorrow."
- **Indirect Reciprocity:** "I treat *you* honestly, you give me a 5-star review, so *a total stranger* trusts me tomorrow!"

Star ratings on eBay and Airbnb, credit scores, restaurant reviews, and even old-fashioned neighborhood gossip all turn one-shot meetings with strangers into a **community-wide repeated game**. You might never see *this* buyer again, yet the Shadow of the Future still watches over you!

---

## 5. Evolutionary Game Theory: Game Theory Without Brains!

### The Story: Fighting Over Berries
So far, every player in our academy has been a thinking human (or a computer program). In the 1970s, biologist **John Maynard Smith** asked a radical question: *What if players don't think at all?*

A sparrow, a spider, a bacterium, or a viral TikTok format doesn't solve equations. Instead, strategies are wired into genes (or copied by imitation): **strategies that earn higher payoffs leave more offspring (or copies), and weaker strategies die out.**

Meet the classic nature puzzle: **The Hawk-Dove Game**.
Two birds spot a patch of juicy berries worth **$V$** fitness points (energy to raise chicks). Each bird is genetically wired to be one of two types:
- **Hawk (H):** Always attacks fiercely until it wins the berries or gets hurt.
- **Dove (D):** Puffs its feathers politely; if it meets another Dove, they split the berries peacefully; if it meets a Hawk, it flies away safely with $0$ berries and $0$ injuries.

When two Hawks collide, they have a 50% chance of winning the berries ($V$) and a 50% chance of getting injured and losing $C$ fitness points—giving an expected payoff of $\frac{V - C}{2}$.

Here is **Row Bird's** expected fitness payoff against **Column Bird**:

| Your Type \ Opponent | Hawk (H) | Dove (D) |
| :--- | :---: | :---: |
| **Hawk (H)** | $\dfrac{V - C}{2}$ | $V$ |
| **Dove (D)** | $0$ | $\dfrac{V}{2}$ |

### Official Term: Evolutionarily Stable Strategy (ESS)
A strategy (pure or mixed) is an **Evolutionarily Stable Strategy (ESS)** if, once the entire population adopts it, **no tiny group of mutants playing a different strategy can invade and outbreed the residents**.

Formally, a resident strategy $S^*$ resists a mutant $M$ if:
1. $S^*$ does strictly better against itself than the mutant does against $S^*$; **OR**
2. If they tie against $S^*$, then $S^*$ does strictly better against the mutant $M$ than the mutant does against *itself*!

Every ESS is a symmetric Nash equilibrium—with an extra layer of evolutionary toughness against invaders!

### Step-by-Step Derivation: Two Worlds of Hawk-Dove

#### Case 1: Big Prize, Tiny Scratch ($V > C$)
Suppose the berries are worth **$V = 6$** and a fight bruise only costs **$C = 4$**. Plugging in:
- Hawk vs. Hawk $= \frac{6 - 4}{2} = 1$
- Hawk vs. Dove $= 6$
- Dove vs. Hawk $= 0$
- Dove vs. Dove $= \frac{6}{2} = 3$

Check a population of **100% Hawks**: a resident Hawk earns $1$, while a lone mutant Dove earns $0 < 1$. The mutant Dove dies out immediately!
Check 100% Doves: a resident Dove earns $3$, while a mutant Hawk swoops in and earns $6 > 3$. Hawks take over!

**Verdict when $V > C$:** **Pure Hawk ($100\%$ Hawks) is the unique ESS!** Notice how tragic this is: everyone earns $1$ instead of the peaceful Dove score of $3$, yet evolution *forces* fighting because nice Doves get crushed by mutant Hawks.

#### Case 2: Deadly Fight, Modest Prize ($V < C$)
Now suppose berries are worth **$V = 4$**, while a sharp beak injury costs **$C = 10$**:

| Your Type \ Opponent | Hawk (H) | Dove (D) |
| :--- | :---: | :---: |
| **Hawk (H)** | **$-3$** | **$4$** |
| **Dove (D)** | **$0$** | **$2$** |

- Can **100% Doves** survive? No! Doves get $2$, while a single mutant Hawk grabs $4 > 2$. Hawks invade!
- Can **100% Hawks** survive? No! Hawks shred each other for $-3$, while a single mutant Dove retreats safely for $0 > -3$. Doves invade!

So nature settles at a **Mixed ESS**: a steady balance where fraction **$p$** of the birds are Hawks and **$(1 - p)$** are Doves!

At that balance point, Hawks and Doves must earn the **exact same average fitness** (just like the Indifference Principle from [Level 2](./02-mixed-strategies-and-minimax.md)):
$$E(\text{Hawk}) = p\left(\frac{V - C}{2}\right) + (1 - p)V$$
$$E(\text{Dove}) = p(0) + (1 - p)\left(\frac{V}{2}\right)$$

Set them equal and solve for $p$:
$$p\left(\frac{V - C}{2}\right) + (1 - p)V = (1 - p)\frac{V}{2}$$

Subtract $(1 - p)\frac{V}{2}$ from both sides:
$$p\left(\frac{V - C}{2}\right) + (1 - p)\frac{V}{2} = 0$$

Multiply the whole equation by $2$ to clear the fractions:
$$pV - pC + V - pV = 0$$

Look how cleanly $pV$ and $-pV$ cancel out!
$$V - pC = 0 \implies p^* = \frac{V}{C}$$

Plug in $V = 4$ and $C = 10$:
$$p^* = \frac{4}{10} = 0.40 \quad (40\% \text{ Hawks}, \ 60\% \text{ Doves})$$

Let's verify both payoffs at $p = 0.4$:
- $E(\text{Hawk}) = 0.4(-3) + 0.6(4) = -1.2 + 2.4 = \mathbf{1.2}$
- $E(\text{Dove}) = 0.4(0) + 0.6(2) = \mathbf{1.2}$

And why is $40\%$ **evolutionarily stable**?
- If Hawks temporarily overshoot to $50\%$: $E(\text{Hawk}) = 0.5(-3) + 0.5(4) = 0.5$, while $E(\text{Dove}) = 0.5(2) = 1.0$. Doves outbreed Hawks and pull the population right back down to $40\%$!
- If Hawks dip to $30\%$: $E(\text{Hawk}) = 0.3(-3) + 0.7(4) = 1.9$, while $E(\text{Dove}) = 0.7(2) = 1.4$. Hawks outbreed Doves and push back up to $40\%$!

**Combined Universal Formula:** In Hawk-Dove, the ESS fraction of Hawks is always:
$$p^* = \min\!\left(1, \frac{V}{C}\right)$$

### Replicator Dynamics: How Populations Actually Move
Evolution doesn't teleport straight to $40\%$—it moves generation by generation according to **Replicator Dynamics**:

$$\text{Change in Strategy Share} = \text{Current Share} \times (\text{Strategy Fitness} - \text{Population Average Fitness})$$

In plain English: **beat the crowd average, and your share grows; trail the crowd average, and your share shrinks!**

Let's check a concrete generation when $V = 4, C = 10$, and the forest starts with only **$20\%$ Hawks** and **$80\%$ Doves**:
- Hawk fitness: $0.2(-3) + 0.8(4) = -0.6 + 3.2 = \mathbf{2.6}$
- Dove fitness: $0.2(0) + 0.8(2) = \mathbf{1.6}$
- Population average fitness: $0.2(2.6) + 0.8(1.6) = 0.52 + 1.28 = \mathbf{1.80}$

Because Hawks score $2.6 > 1.80$ (above average!), their population share grows next generation. Doves score $1.6 < 1.80$ (below average!), so their share shrinks—moving steadily toward $40\%$ Hawks and $60\%$ Doves! *(You can watch this curve animate live in Tab 4 of the [Interactive Playground](./playground.html)!)*

### Rock-Paper-Scissors in Real Side-Blotched Lizards!
Does evolution *always* settle down to one calm ESS? Not when three strategies chase each other in a circle!

In 1996, biologists **Barry Sinervo and Curt Lively** discovered something unbelievable in California's **side-blotched lizards** (*Uta stansburiana*). Male lizards come in three genetic throat colors—and they play real-life **Rock-Paper-Scissors**:

```mermaid
flowchart LR
    O["Orange-Throat (Ultra-Aggressive Hawk)"] -->|"Steals big territories"| B["Blue-Throat (Loyal Mate-Guarder)"]
    B -->|"Guards tightly and spots sneaks"| Y["Yellow-Striped (Sneaky Mimic)"]
    Y -->|"Sneaks into Orange's giant undefended turf"| O
```

- When **Blue** lizards are common, aggressive **Orange** males take over by stealing their territories.
- When **Orange** males are everywhere, their territories are too big to watch—so sneaky **Yellow** males slip in and boom!
- When **Yellow** sneaks are everywhere, loyal **Blue** guards easily spot them and reclaim the population!

Instead of one permanent winner, all three colors rise and fall in waves roughly every 6 years—proof that evolutionary game theory is happening right out in the wild!

---

### Pause & Try It, Ryan! #3: Winter in the Hawk-Dove Forest
Winter hits the bird forest! Berries become worth **$V = 6$**, and fighting in freezing weather becomes super dangerous, costing **$C = 15$**.
1. What is the ESS percentage of Hawks and Doves?
2. Suddenly a warm spring makes berries so precious that $V = 16$ while $C$ stays $15$. What happens to the Doves?

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. **Winter ($V = 6, C = 15$):**
   Since $V < C$, we have a mixed ESS:
   $$p^* = \frac{V}{C} = \frac{6}{15} = \frac{2}{5} = 40\% \text{ Hawks and } 60\% \text{ Doves!}$$
   *Double-check:* Hawk vs. Hawk $= \frac{6 - 15}{2} = -4.5$; Dove vs. Dove $= \frac{6}{2} = 3$.
   - $E(\text{Hawk}) = 0.4(-4.5) + 0.6(6) = -1.8 + 3.6 = 1.8$
   - $E(\text{Dove}) = 0.4(0) + 0.6(3) = 1.8$
   Exact tie!

2. **Spring ($V = 16, C = 15$):**
   Now $V > C$! Even when two Hawks fight, each averages $\frac{16 - 15}{2} = +0.5 > 0$ (better than Dove's $0$ against a Hawk). So $p^* = \min(1, 16/15) = 1$: **100% Pure Hawk takes over and Doves go extinct!**
</details>

---

### Pause & Try It, Ryan! #4: Designing Against Unraveling
A neighborhood bakery wants regulars to keep treating staff kindly and returning reusable glass milk bottles. They notice that whenever they announce *"Our bottle-return program ends permanently this Friday!"*, almost nobody returns bottles during that final week. Using what you learned in Section 1 and Section 2, explain **why** this happens and suggest **one rule tweak** to fix it.

<details>
<summary>Tap to reveal step-by-step answer</summary>

**Why it happens:** Announcing an exact final day turns a repeated trust game into a **finitely repeated game with a known end date**! Once Friday is known to be the last day, there is no future reward for returning Friday's bottle (so customers keep it), which unravels backward through Thursday and Wednesday!

**How to fix it:**
- **Option 1 (Restore the Shadow of the Future):** Don't set a hard shutoff with zero follow-up—roll balances over into a new program or keep a random/ongoing bonus raffle for returners.
- **Option 2 (Change the final-day payoffs!):** Charge a refundable bottle deposit (say 2 dollars per bottle) so returning the bottle is profitable *even on the very last day*, breaking the one-shot Prisoner's Dilemma itself!
</details>

---

## 6. Real-World Sightings

- **Trench Truces in World War I ("Live and Let Live"):** Opposite infantry units stuck facing each other for months spontaneously evolved a real-world Tit-for-Tat truce—deliberately aiming artillery away from breakfast times and retaliating immediately only if the other side broke the peace. When commanders rotated units frequently (shrinking $\delta$!), the truces vanished!
- **Online Marketplaces (eBay, Etsy, Uber):** Buyer and seller star ratings create *indirect reciprocity*, turning millions of one-time trades between strangers into a massive reputation game.
- **Animal Horns & Antlers:** Why do bighorn sheep and deer push antlers in ritualized shoving matches instead of goring each other to death? Because when fight cost $C$ is huge compared to prize $V$, evolution favors Dove-like display rituals over lethal all-out Hawk fights!
- **Viral Memes & Social Media Algorithms:** Content formats compete for viewer attention via *cultural replicator dynamics*—formats scoring above-average watch time get copied rapidly until the feed saturates and a new format invades!

---

## 7. Chapter Cheat-Card Summary

| Concept | Plain-English Meaning | Key Formula / Rule |
| :--- | :--- | :--- |
| **Backward-Induction Unraveling** | Known final day collapses cooperation in a finitely repeated Prisoner's Dilemma back to Day 1. | Unique stage-game Nash $\implies$ unique SPNE repeats it every round. |
| **Discount Factor ($\delta$)** | Patience OR chance the game continues next round ($0 < \delta < 1$). | Infinite sum: $1 + \delta + \delta^2 + \dots = \dfrac{1}{1 - \delta}$ |
| **Grim Trigger Threshold** | Cooperate until betrayed, then Defect forever. Holds if $\delta$ is high enough. | $\delta \ge \dfrac{T - R}{T - P}$ |
| **Tit-for-Tat (TFT)** | Cooperate first, then copy opponent's last move. | Nice, Retaliatory, Forgiving, Clear (watch out for noise!). |
| **Pavlov (WSLS)** | Repeat after a Win ($R, T$); switch after a Loss ($P, S$). | Self-corrects accidental noise in 2 rounds! |
| **Folk Theorem** | High $\delta$ lets almost any mutually profitable payoff above minimax be an SPNE. | Cooperation becomes *possible*, not guaranteed. |
| **ESS (Hawk-Dove)** | Population strategy that resists invasion by any tiny mutant group. | Pure Hawk if $V > C$; Mixed $p^* = \dfrac{V}{C}$ if $V < C$. |
| **Replicator Dynamics** | Strategies scoring above average grow; below average shrink. | Can converge to ESS *or* cycle (Rock-Paper-Scissors lizards!). |

---

**Next Up:** What if you don't even know whether your opponent is a Hawk or a Dove—or whether that shiny used bike is secretly broken? Grab your detective hat and jump into **[Level 5: Secrets, Lies & Detective Work](./05-secrets-signals-and-bayes.md)**, or test Tit-for-Tat and Hawk-Dove live in the **[Interactive Playground](./playground.html)**!
