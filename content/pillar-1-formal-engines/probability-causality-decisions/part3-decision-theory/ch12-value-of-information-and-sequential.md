# Chapter 12: The Value of Information and Sequential Decisions — When to Look, When to Explore, and When to Stop

> **The Big Question:** How much should you pay for a weather forecast that isn't even 100% accurate—and how do you balance trying new things against sticking with what already works?

- **Reading time:** ~15 minutes
- **What you need first:** Bayes' Theorem (Chapter 2), Expected Value (Chapter 3), Beta distributions & Markov Chains (Chapters 4–5), and Decision Trees with backward induction (Chapter 11).

---

## 1. The Outdoor Movie Night Dilemma

Your school club is hosting a Friday **Movie Night** fundraiser, and by 3:00 PM you must choose where to set up the projector:

- **Set Up Outdoors (on the soccer field):** Huge crowd! If the sky stays **Clear**, you earn **\$400** net profit. If it **Rains**, you cancel mid-movie, refund tickets, and cover equipment rentals for a net loss of **-\$100**.
- **Set Up Indoors (in the gym):** Smaller crowd, zero weather risk. Guaranteed **\$150** net profit whether it is Clear or Rainy.

Right now, the regional forecast gives a **60% chance of Clear** ($P(\text{Clear}) = 0.6$) and a **40% chance of Rain** ($P(\text{Rain}) = 0.4$).

| Your Action ($a \in \mathcal{A}$) | Clear ($P = 0.6$) | Rain ($P = 0.4$) | Prior EMV |
| :--- | :---: | :---: | :---: |
| **Outdoors** | \$400 | -\$100 | $0.6(400) + 0.4(-100) = 240 - 40 = 200$ (**\$200**) |
| **Indoors** | \$150 | \$150 | $0.6(150) + 0.4(150) = 90 + 60 = 150$ (**\$150**) |

Without any extra clues, **Outdoors** wins with an expected profit of **\$200**.

Now imagine a local meteorologist offers to rent you a **high-tech storm sensor** for the afternoon. Before you ask the price, stop and ask the deeper question: **How much is information actually worth?**

---

## 2. Expected Value of Perfect Information (EVPI)

Before pricing a real, imperfect sensor, start with a thought experiment: **What if you had a magical crystal ball that predicted Friday night's weather with 100% perfection?**

Let's trace what happens *before* you look into the crystal ball:
- With probability **0.6**, the crystal ball says **"Clear."** You cheerfully set up **Outdoors** and earn **\$400**.
- With probability **0.4**, the crystal ball says **"Rain."** You immediately switch to **Indoors** and earn **\$150** (dodging the -\$100 disaster!).

Your expected profit *with* perfect information is:

$$\text{EV}_{\text{PI}} = 0.6(400) + 0.4(150) = 240 + 60 = 300 \text{ dollars}$$

Compare that to your best expected profit *without* the crystal ball (**\$200**). The difference is the **Expected Value of Perfect Information (EVPI)**:

$$\text{EVPI} = \text{EV}_{\text{PI}} - \text{EMV}_{\text{prior}} = 300 - 200 = 100 \text{ dollars}$$

This single number gives you an instant superpower: **no test, survey, or weather sensor in the universe is worth more than \$100** for this decision! If someone tries to rent you a weather service for \$120, you can say "no thanks" without even asking how accurate it is.

Notice *why* information has value: **information only has value if it can change your decision.**

> **Pause & Predict 1:** Suppose the school gym were tiny, so setting up **Indoors** only earned **-\$120** (a guaranteed loss worse than even getting rained out Outdoors at -\$100!). What would the **EVPI** of a crystal ball be in that case?
>
> <details>
> <summary>Check your thinking</summary>
>
> **\$0!** If Clear gives \$400 Outdoors vs. -\$120 Indoors, you pick **Outdoors**. If Rain gives -\$100 Outdoors vs. -\$120 Indoors, you *still* pick **Outdoors**! Because you would take the exact same action no matter what the crystal ball says, knowing the weather in advance doesn't change your payoff at all: $\text{EV}_{\text{PI}} = \text{EMV}_{\text{prior}} = 200$, so $\text{EVPI} = 200 - 200 = 0$.
>
> </details>

---

## 3. Expected Value of Sample Information (EVSI): Bayes Meets Decision Trees

Real sensors are never 100% accurate. Suppose the storm sensor you can rent has **80% accuracy** in either weather condition:
- If the night will truly be Clear, it signals `"Clear"` 80% of the time and falsely signals `"Rain"` 20% of the time:
  $$P(\text{"Clear"} \mid \text{Clear}) = 0.80, \qquad P(\text{"Rain"} \mid \text{Clear}) = 0.20$$
- If the night will truly be Rainy, it signals `"Rain"` 80% of the time and falsely signals `"Clear"` 20% of the time:
  $$P(\text{"Rain"} \mid \text{Rain}) = 0.80, \qquad P(\text{"Clear"} \mid \text{Rain}) = 0.20$$

How much is *this imperfect sensor* worth? That amount is called the **Expected Value of Sample Information (EVSI)**—and finding it is a gorgeous team-up between **Bayes' Theorem** (Chapter 2) and **Decision Tree backward induction** (Chapter 11).

Let's work through every single step cleanly!

### Step 1: Find how often the sensor gives each signal (Law of Total Probability)
- Probability the sensor signals `"Clear"`:
  $$P(\text{"Clear"}) = P(\text{"Clear"} \mid \text{Clear}) P(\text{Clear}) + P(\text{"Clear"} \mid \text{Rain}) P(\text{Rain})$$
  $$P(\text{"Clear"}) = (0.80)(0.60) + (0.20)(0.40) = 0.48 + 0.08 = 0.56$$
- Probability the sensor signals `"Rain"`:
  $$P(\text{"Rain"}) = P(\text{"Rain"} \mid \text{Clear}) P(\text{Clear}) + P(\text{"Rain"} \mid \text{Rain}) P(\text{Rain})$$
  $$P(\text{"Rain"}) = (0.20)(0.60) + (0.80)(0.40) = 0.12 + 0.32 = 0.44$$
*(Sanity check: $0.56 + 0.44 = 1.00$!)*

### Step 2: Update your beliefs after seeing each signal (Bayes' Theorem)
- **If the sensor signals `"Clear"`:**
  $$P(\text{Clear} \mid \text{"Clear"}) = \frac{0.48}{0.56} = \frac{6}{7} \approx 0.8571, \qquad P(\text{Rain} \mid \text{"Clear"}) = \frac{0.08}{0.56} = \frac{1}{7} \approx 0.1429$$
- **If the sensor signals `"Rain"`:**
  $$P(\text{Clear} \mid \text{"Rain"}) = \frac{0.12}{0.44} = \frac{3}{11} \approx 0.2727, \qquad P(\text{Rain} \mid \text{"Rain"}) = \frac{0.32}{0.44} = \frac{8}{11} \approx 0.7273$$

*(Tip: Keep exact fractions like $6/7$ and $3/11$ until the very end—watch what happens in Step 4!)*

### Step 3: Draw the Decision Tree & choose the best move after each signal

```mermaid
flowchart LR
    S0(("Rent Sensor")) -->|"Signal Clear (0.56)"| D1["Choose Venue"]
    S0 -->|"Signal Rain (0.44)"| D2["Choose Venue"]
    D1 -->|"Outdoors"| C1(("Weather"))
    D1 -->|"Indoors"| T1["+$150"]
    C1 -->|"Clear (6/7)"| T2["+$400"]
    C1 -->|"Rain (1/7)"| T3["-$100"]
    D2 -->|"Outdoors"| C2(("Weather"))
    D2 -->|"Indoors"| T4["+$150"]
    C2 -->|"Clear (3/11)"| T5["+$400"]
    C2 -->|"Rain (8/11)"| T6["-$100"]
```

- **After signal `"Clear"`:**
  - $\text{EMV}(\text{Outdoors} \mid \text{"Clear"}) = \frac{6}{7}(400) + \frac{1}{7}(-100) = \frac{2400 - 100}{7} = \frac{2300}{7} \approx 328.57$ dollars.
  - $\text{EMV}(\text{Indoors} \mid \text{"Clear"}) = 150$ dollars.
  - **Best move:** Choose **Outdoors** (worth $\frac{2300}{7}$ dollars).
- **After signal `"Rain"`:**
  - $\text{EMV}(\text{Outdoors} \mid \text{"Rain"}) = \frac{3}{11}(400) + \frac{8}{11}(-100) = \frac{1200 - 800}{11} = \frac{400}{11} \approx 36.36$ dollars.
  - $\text{EMV}(\text{Indoors} \mid \text{"Rain"}) = 150$ dollars.
  - **Best move:** Choose **Indoors** (worth $150$ dollars).

### Step 4: Fold back to the root and subtract the baseline!
Now average those two optimal branches by the probabilities of seeing `"Clear"` (0.56) and `"Rain"` (0.44):

$$\text{EV}_{\text{SI}} = 0.56 \times \frac{2300}{7} + 0.44 \times 150$$

Watch the fraction cancel cleanly ($0.56 / 7 = 0.08$):

$$\text{EV}_{\text{SI}} = (0.08 \times 2300) + 66 = 184 + 66 = 250 \text{ dollars}$$

Finally, subtract what you already got *without* the sensor (**\$200**):

$$\text{EVSI} = \text{EV}_{\text{SI}} - \text{EMV}_{\text{prior}} = 250 - 200 = 50 \text{ dollars}$$

**Verdict:** The 80%-accurate sensor is worth up to **\$50**! If the meteorologist rents it for \$30, grab it (you gain \$20 in net expected value). If they ask for \$60, skip it and set up Outdoors on your original forecast. Notice also that $\text{EVSI} / \text{EVPI} = 50 / 100 = 50\%$—this sensor captures exactly half the value of a perfect crystal ball.

> **Level-Up Math (Optional Deep Dive): Formal EVPI, EVSI, and Why Free Info Never Hurts**
>
> For actions $a \in \mathcal{A}$, states $s \in \mathcal{S}$, utility $U(a, s)$, and an informative signal $Z$ with likelihood $P(z \mid s)$:
>
> $$\text{EVPI} = \sum_{s \in \mathcal{S}} P(s)\, \max_{a \in \mathcal{A}} U(a, s) \;-\; \max_{a \in \mathcal{A}} \sum_{s \in \mathcal{S}} P(s)\, U(a, s)$$
>
> $$\text{EVSI} = \sum_{z} P(z)\, \max_{a \in \mathcal{A}} \left[ \sum_{s \in \mathcal{S}} P(s \mid z)\, U(a, s) \right] \;-\; \max_{a \in \mathcal{A}} \sum_{s \in \mathcal{S}} P(s)\, U(a, s)$$
>
> Because the function $f(q) = \max_a \sum_s q(s) U(a, s)$ is **convex** in the belief vector $q$, **Jensen's Inequality** proves that $0 \le \text{EVSI} \le \text{EVPI}$ always holds for a single rational expected-utility maximizer! In plain English: **free information can never make a lone rational decision-maker worse off** (at worst, you can ignore it and keep your old action). *(Foreshadowing for Chapter 13: in multi-player games, **public** information can occasionally hurt you because your opponent sees it too!)*

---

## 4. Multi-Armed Bandits: Explore vs. Exploit

So far, you paid for information once and made one decision. What if **every choice you make both earns a reward AND teaches you something**?

Imagine you just moved to a new neighborhood with **three pizza shops**: Mario's, Luna's, and Star Slice. On Friday #1 you try Mario's—it's solid, an **8 out of 10**. Next Friday, you face one of the deepest dilemmas in computer science and everyday life:

- **Exploit:** Go back to Mario's. You already know it's an 8/10!
- **Explore:** Try Luna's or Star Slice. It might be a soggy 4/10... or it might be a legendary 10/10 that makes the next 50 Fridays way better!

Mathematicians call this the **Multi-Armed Bandit** problem—named after imagining a row of slot machines ("one-armed bandits"), each with an unknown payout rate, where you want to maximize your total score over $T$ pulls. Your performance is measured by **cumulative regret**: the total reward you *missed out on* compared to an all-knowing player who pulled the single best arm from turn 1.

Here are the three classic algorithms that tame the Explore-vs.-Exploit trade-off:

### Strategy 1: $\epsilon$-Greedy (Epsilon-Greedy)
Pick a small exploration probability like $\epsilon = 0.10$ (10%):
- **90% of the time ($1 - \epsilon$):** Pull whichever arm currently has the highest average reward (**exploit**).
- **10% of the time ($\epsilon$):** Pick an arm at random (**explore**).

*Strength:* Dead simple to code and surprisingly effective.
*Weakness:* Even after 10,000 turns—when you are 99.99% sure Mario's is terrible—plain $\epsilon$-greedy still wastes 10% of its turns exploring bad arms (unless you shrink $\epsilon$ over time).

### Strategy 2: Upper Confidence Bound (UCB1) — "Optimism in the Face of Uncertainty"
Instead of exploring *blindly* at random, explore **intelligently**: give every arm a bonus for how uncertain you are about it!

At turn $t$, if arm $i$ has been tried $n_i$ times with average reward $\hat{\mu}_i$, **UCB1** scores each arm by:

$$\text{UCB}_i(t) = \underbrace{\hat{\mu}_i}_{\text{what it averaged so far}} \;+\; \underbrace{\sqrt{\frac{2 \ln t}{n_i}}}_{\text{uncertainty bonus}}$$

*(Here $\ln t$ is the **natural logarithm**, base $e \approx 2.718$—the smooth cousin of Chapter 5's $\log_2$ that grows very slowly as turn number $t$ increases.)*

Pick the arm with the **highest UCB score**! Notice the beauty of that square root:
- If you've barely tried Arm B ($n_B$ is small), its uncertainty bonus is **huge** $\to$ UCB tries it!
- As you pull an arm more ($n_i$ grows), its bonus shrinks $\to$ it only gets pulled again if its *actual average* $\hat{\mu}_i$ is genuinely high!

#### Worked UCB1 Example (Turn $t = 10$)
Suppose you are testing two study apps (`App A` and `App B`) on practice quizzes scored from $0$ to $1$. So far you have completed $t = 10$ quizzes ($\ln(10) \approx 2.3026$, so $2\ln(10) \approx 4.6052$):
- **App A:** tried $n_A = 8$ times, average score $\hat{\mu}_A = 0.75$.
- **App B:** tried $n_B = 2$ times, average score $\hat{\mu}_B = 0.50$.

A purely greedy chooser picks App A ($0.75 > 0.50$). What does UCB1 do?
- **App A:**
  $$\text{UCB}_A(10) = 0.75 + \sqrt{\frac{2\ln 10}{8}} \approx 0.75 + \sqrt{0.5756} \approx 0.75 + 0.7587 = 1.5087$$
- **App B:**
  $$\text{UCB}_B(10) = 0.50 + \sqrt{\frac{2\ln 10}{2}} \approx 0.50 + \sqrt{2.3026} \approx 0.50 + 1.5174 = 2.0174$$

Because $2.0174 > 1.5087$, **UCB1 picks App B**! Even though App B's two early quizzes averaged only $0.50$, two tries is too tiny a sample to rule it out—its optimistic upper bound might still beat App A!

### Strategy 3: Thompson Sampling (Bayesian Bandits!)
Remember the **Beta distribution** $\text{Beta}(\alpha, \beta)$ from Chapters 4 and 5? It represents your belief about an unknown probability after observing successes and failures!

**Thompson Sampling** turns Bayesian updating into an effortless bandit algorithm:
1. Keep a Beta belief curve $\text{Beta}(\alpha_i, \beta_i)$ for each arm (starting at $\text{Beta}(1, 1)$ = uniform ignorance).
2. On each turn, **draw one random sample** $\tilde{p}_i$ from each arm's Beta curve.
3. Pull whichever arm drew the **highest sample**!
4. Observe win or loss, and update *only* that arm's Beta curve ($\alpha_i + 1$ for a win, $\beta_i + 1$ for a loss).

Why is this magic? An untested arm has a **wide** Beta curve, so it naturally draws high samples sometimes (exploring!). A well-tested winning arm has a **tall, narrow** curve near its true high rate, so it wins almost every draw (exploiting!).

| Algorithm | How It Explores | Main Advantage | Main Catch |
| :--- | :--- | :--- | :--- |
| **$\epsilon$-Greedy** | Random arm with prob $\epsilon$ | Easiest to build | Wastes pulls on obviously bad arms |
| **UCB1** | Adds uncertainty bonus $\sqrt{\frac{2\ln t}{n_i}}$ | Deterministic; strong worst-case guarantees | Sensitive to reward scale (assumes rewards in $[0,1]$) |
| **Thompson Sampling** | Random sample from posterior $\text{Beta}(\alpha_i, \beta_i)$ | Often lowest real-world regret; naturally Bayesian | Needs a prior/likelihood model |

> **Pause & Predict 2 (The Time-Horizon Rule):** Think back to the three neighborhood pizza shops. Suppose you are **moving away tomorrow**—you only have **one** Friday night left in town! Should you explore a brand-new shop you've never tried, or exploit Mario's (your proven 8/10)? What if you just moved in and have **100 Fridays** ahead?
>
> <details>
> <summary>Check your thinking</summary>
>
> - **1 Friday left:** **Exploit!** Information you gather tonight has *zero future turns* left to pay off. Enjoy your guaranteed 8/10 at Mario's!
> - **100 Fridays left:** **Explore early!** Spending a few early nights testing Luna's and Star Slice could uncover a 10/10 shop that improves the next 95 Fridays.
>
> **Life rule:** Explore early when your time horizon is long; exploit later when time is short!
>
> </details>

---

## 5. Optimal Stopping and The Secretary Problem (The 37% Rule)

Sometimes you don't get to keep switching back and forth like pizza shops—once you pass up an option, **it is gone forever**.

Imagine you are captain of the school trivia team and need to pick **one** teammate from **$n$ candidates** who walk into the room one by one in random order:
- You interview each candidate and can rank them against everyone you've seen so far.
- Immediately after each interview, you must either **pick them** (game over!) or **pass** (they leave and you can *never* call them back!).
- Your sole goal: **maximize the probability of picking the single #1 best candidate** out of all $n$.

This classic puzzle is called **The Secretary Problem** (or the **Optimal Stopping Problem**).

How should you play? If you pick immediately, you are guessing blind ($1/n$ chance). If you wait until the very end, the #1 star probably walked out hours ago!

The optimal strategy has a crisp **Look-then-Leap** rule:
1. **Look Phase:** Automatically skip the first **$r$** candidates—no matter how impressive they seem—just to establish a **benchmark** (the best candidate seen in the first $r$).
2. **Leap Phase:** Starting at candidate $r + 1$, immediately pick the **very first candidate who beats everyone in the Look Phase**! (If nobody beats the benchmark, you are forced to take the last candidate $n$.)

### Complete Worked Case: $n = 3$ Candidates
Let Rank `1` = Best, Rank `2` = Middle, Rank `3` = Worst. There are $3! = 6$ equally likely arrival orders. Let's test **$r = 1$** (skip candidate #1 to set a benchmark, then leap on the next person who beats #1):

| Arrival Order | Candidate #1 (Benchmark) | Candidate #2 | Candidate #3 | Who Do You Pick? | Got #1 Best? |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `1, 2, 3` | 1 (skip!) | 2 (worse) | 3 (forced) | **3** | No |
| `1, 3, 2` | 1 (skip!) | 3 (worse) | 2 (forced) | **2** | No |
| `2, 1, 3` | 2 (skip!) | **1** (beats 2 $\to$ LEAP!) | — | **1** | **Yes!** |
| `2, 3, 1` | 2 (skip!) | 3 (worse) | 1 (forced) | **1** | **Yes!** |
| `3, 1, 2` | 3 (skip!) | **1** (beats 3 $\to$ LEAP!) | — | **1** | **Yes!** |
| `3, 2, 1` | 3 (skip!) | **2** (beats 3 $\to$ LEAP!) | — | **2** | No |

Look at that tally:
- With $r = 0$ (always pick the first person): you win only $2/6 = 33.3\%$.
- With $r = 1$ (skip 1, then leap): you win **$3/6 = 50.0\%$**!
- With $r = 2$ (skip 2, stuck with #3): you win only $2/6 = 33.3\%$.

### The Astonishing $1/e \approx 37\%$ Limit
What happens when there are $n = 10$, $n = 100$, or $n = 1{,}000{,}000$ candidates? Look at the optimal Look-Phase size $r^*$ and win probability:

| Total Candidates ($n$) | Optimal Skip ($r^*$) | Fraction Skipped ($r^*/n$) | Probability of Picking #1 Best |
| :---: | :---: | :---: | :---: |
| 3 | 1 | $33.3\%$ | $50.00\%$ |
| 4 | 1 | $25.0\%$ | $45.83\%$ |
| 10 | 3 | $30.0\%$ | $39.87\%$ |
| 100 | 37 | $37.0\%$ | $37.10\%$ |
| $n \to \infty$ | $n / e$ | **$1/e \approx 36.8\%$** | **$1/e \approx 36.8\%$** |

Even with **one million candidates**, skipping the first **37%** and leaping on the next benchmark-beater gives you a **36.8% chance** of nabbing the single #1 needle in a million-piece haystack!

> **Level-Up Math (Optional Deep Dive): Why Does $1/e$ Appear?**
>
> For a given Look Phase of size $r \ge 1$, you win with the #1 best candidate arriving at position $k \in \{r+1, \dots, n\}$ if and only if two independent events happen:
> 1. Candidate #1 arrives at position $k$ (probability $1/n$), AND
> 2. Among the first $k - 1$ candidates, the *best* one appeared inside the Look Phase $\{1, \dots, r\}$ (so nobody between $r+1$ and $k-1$ tricked you into leaping early!). By symmetry, that probability is $\frac{r}{k-1}$.
>
> Summing over all $k$ from $r+1$ to $n$:
> $$P(\text{win}) = \sum_{k=r+1}^{n} \frac{1}{n} \cdot \frac{r}{k-1} = \frac{r}{n} \sum_{k=r+1}^{n} \frac{1}{k-1}$$
>
> Let $x = r/n \in (0, 1)$. For large $n$, the harmonic sum approximates $\int_x^1 \frac{1}{t}\,dt = \ln(1/x) = -\ln x$, giving:
> $$P(\text{win}) \approx -x \ln x$$
>
> Taking the derivative with respect to $x$ and setting it to zero: $-\ln x - 1 = 0 \implies \ln x = -1 \implies x^* = e^{-1} = 1/e \approx 0.3679$, and plugging $x^* = 1/e$ back in gives $P(\text{win}) \approx -\frac{1}{e}(-1) = 1/e \approx 36.79\%$!

---

## 6. Sequential Decisions: MDPs, Bellman's Principle, and Dynamic Programming

In Chapter 5, you met **Markov Chains**—systems that hop randomly from state to state where the next state depends *only* on where you are right now (not on ancient history).

Now add **your steering wheel** and **a scoreboard**! When you can choose actions that steer the transition probabilities *and* collect rewards along the way, you have a **Markov Decision Process (MDP)**.

An MDP has five simple ingredients:
1. **States ($s \in \mathcal{S}$):** Where you currently are (e.g., rover battery level, board position).
2. **Actions ($a \in \mathcal{A}$):** Moves you can take in state $s$.
3. **Transition Probabilities ($P(s' \mid s, a)$):** The chance of landing in next state $s'$ when you take action $a$ in state $s$.
4. **Rewards ($R(s, a)$):** Immediate points earned right now.
5. **Discount Factor ($\gamma$ ("gamma"), with $\gamma \in [0, 1)$):** How much you value a point *next* turn compared to a point *today*. For example, $\gamma = 0.8$ means 10 points next turn feels like $0.8 \times 10 = 8$ points today, and 10 points two turns from now feels like $0.8^2 \times 10 = 6.4$ points today. (Why discount? Because the future is uncertain—the game might end—and mathematically $\gamma < 1$ keeps infinite sums of future rewards finite!)

Your goal in an MDP is to find an optimal **policy** $\pi^*(s)$ ("pi" for "policy"—not $3.14$ and not Chapter 5's stationary distribution $\pi$!): a complete playbook telling you the best action to take in every single state.

### Bellman's Principle of Optimality & Dynamic Programming
How do we find the best multi-step plan without checking millions of separate paths?

In the 1950s, mathematician Richard Bellman noticed a wonderfully common-sense truth called **Bellman's Principle of Optimality**:

> *An optimal path from Start to Goal has the property that wherever your first step lands you, the rest of the path from that middle spot to the Goal must ALSO be optimal.*

That single insight unlocks **Dynamic Programming**: **solve backward from the end and save each state's best value so you never compute it twice!**

Let's see it in action on a quick **3-Step Treasure Map** (collect as many coins as possible from `Start` to `Goal`):

```mermaid
flowchart LR
    S["Start"] -->|"+2"| F["Forest"]
    S -->|"+5"| B["Bridge"]
    F -->|"+8"| C["Cave"]
    F -->|"+3"| T["Tower"]
    B -->|"+2"| C
    B -->|"+4"| T
    C -->|"+6"| G["Goal (0)"]
    T -->|"+1"| G
```

Notice what a **short-sighted (greedy)** explorer does: at `Start`, grab `+5` (`Bridge` beats `+2` `Forest`); at `Bridge`, grab `+4` (`Tower` beats `+2` `Cave`); finish with $5 + 4 + 1 = 10$ coins.

Now watch **Dynamic Programming** work backward from `Goal` ($V(\text{Goal}) = 0$):
1. **One step from Goal:**
   - $V(\text{Cave}) = 6 + 0 = 6$
   - $V(\text{Tower}) = 1 + 0 = 1$
2. **Two steps from Goal** (reusing $V(\text{Cave}) = 6$ and $V(\text{Tower}) = 1$!):
   - $V(\text{Forest}) = \max(8 + 6,\; 3 + 1) = \max(14,\; 4) = 14$ (go to `Cave`)
   - $V(\text{Bridge}) = \max(2 + 6,\; 4 + 1) = \max(8,\; 5) = 8$ (go to `Cave`)
3. **At Start:**
   - $V(\text{Start}) = \max(2 + 14,\; 5 + 8) = \max(16,\; 13) = 16$ (go to `Forest`!)

Optimal path: `Start` $\to$ `Forest` $\to$ `Cave` $\to$ `Goal` = **$2 + 8 + 6 = 16$ coins**—beating the greedy explorer by 6 coins!

### Worked Infinite-Horizon MDP: The Mars Science Rover
Now let's combine *random transitions* AND *infinite turns* with discount factor $\gamma = 0.8$!

Your Mars Rover has two battery states: **Charged ($C$)** and **Low Battery ($L$)**.
- In **Charged ($C$)**, you have two actions:
  - **Cruise:** Collect **+12** science points; **75%** chance battery stays $C$, **25%** chance it drops to $L$.
  - **Dash:** Collect **+15** science points (tempting!); **25%** chance battery stays $C$, **75%** chance it drops to $L$.
- In **Low Battery ($L$)**, you have only one action:
  - **Recharge:** Collect **0** points; **100%** chance battery returns to $C$.

Should a patient rover ($\gamma = 0.8$) **Dash** for the bigger immediate +15 reward, or **Cruise** for +12? Let's compute the exact long-term value $V(C)$ and $V(L)$ of each policy using the Bellman relation:

$$\text{Value now} = \text{Immediate Reward} + \gamma \times (\text{Expected Value next turn})$$

In both policies, Recharge in state $L$ gives:
$$V(L) = 0 + 0.8\, V(C) = 0.8\, V(C)$$

Now test **Policy 1: Always Cruise in $C$**:
$$V_{\text{Cruise}}(C) = 12 + 0.8 \Big(0.75\, V_{\text{Cruise}}(C) + 0.25\, V_{\text{Cruise}}(L)\Big)$$
Substitute $V_{\text{Cruise}}(L) = 0.8\, V_{\text{Cruise}}(C)$:
$$V_{\text{Cruise}}(C) = 12 + 0.8 \Big(0.75 + 0.25(0.8)\Big) V_{\text{Cruise}}(C) = 12 + 0.8(0.95)\, V_{\text{Cruise}}(C) = 12 + 0.76\, V_{\text{Cruise}}(C)$$
Subtract $0.76\, V_{\text{Cruise}}(C)$ from both sides:
$$0.24\, V_{\text{Cruise}}(C) = 12 \implies V_{\text{Cruise}}(C) = \frac{12}{0.24} = 50, \qquad V_{\text{Cruise}}(L) = 0.8(50) = 40$$

Now test **Policy 2: Always Dash in $C$**:
$$V_{\text{Dash}}(C) = 15 + 0.8 \Big(0.25 + 0.75(0.8)\Big) V_{\text{Dash}}(C) = 15 + 0.8(0.85)\, V_{\text{Dash}}(C) = 15 + 0.68\, V_{\text{Dash}}(C)$$
Subtract $0.68\, V_{\text{Dash}}(C)$ from both sides:
$$0.32\, V_{\text{Dash}}(C) = 15 \implies V_{\text{Dash}}(C) = \frac{15}{0.32} = 46.875, \qquad V_{\text{Dash}}(L) = 0.8(46.875) = 37.5$$

**Result:** **Always Cruise ($V^*(C) = 50$)** beats **Always Dash ($46.875$)**! Even though `Dash` scores 3 extra points right now, draining the battery forces you to spend too many future turns earning 0 points while recharging.

Let's verify this satisfies **Bellman's Optimality Equation** at $V^*(C) = 50, V^*(L) = 40$:
- Value of `Cruise` for 1 step then optimal: $12 + 0.8\big(0.75(50) + 0.25(40)\big) = 12 + 0.8(37.5 + 10) = 12 + 38 = 50$.
- Value of `Dash` for 1 step then optimal: $15 + 0.8\big(0.25(50) + 0.75(40)\big) = 15 + 0.8(12.5 + 30) = 15 + 34 = 49 < 50$.

`Cruise` is unbeatable—not just compared to always dashing, but compared to *any* clever mix of cruising and dashing!

> **Level-Up Math (Optional Deep Dive): The Bellman Optimality Equation**
>
> For any infinite-horizon discounted MDP $(\mathcal{S}, \mathcal{A}, P, R, \gamma)$ with $0 \le \gamma < 1$, the optimal value function $V^*(s)$—defined as the maximum expected discounted total reward starting from state $s$—is the **unique** solution to the **Bellman Optimality Equation**:
>
> $$V^*(s) = \max_{a \in \mathcal{A}} \left[ R(s, a) + \gamma \sum_{s' \in \mathcal{S}} P(s' \mid s, a)\, V^*(s') \right]$$
>
> For large MDPs (like robotics or board games), computers solve this automatically via **Value Iteration** (repeatedly applying the right-hand side until values stop moving) or **Policy Iteration** (alternating policy evaluation and greedy improvement). Because $\gamma < 1$, the Bellman operator is a **contraction mapping**, guaranteeing convergence to $V^*$ from any starting guess!

> **Pause & Predict 3 (What If a Dust Storm Is Coming?):** Suppose a Martian dust storm might shut down your rover soon, so your discount factor drops from $\gamma = 0.8$ (patient) to **$\gamma = 0.5$** (impatient—future turns matter half as much!). Using the same rewards (`Cruise` $+12$, 75% stay $C$; `Dash` $+15$, 25% stay $C$; `Recharge` $0$, 100% $\to C$), does `Cruise` still beat `Dash`, or does the optimal strategy flip?
>
> <details>
> <summary>Check your thinking</summary>
>
> With $\gamma = 0.5$, we have $V(L) = 0.5\, V(C)$:
> - **Always Cruise:**
>   $$V_{\text{Cruise}}(C) = 12 + 0.5\big(0.75 + 0.25(0.5)\big) V_{\text{Cruise}}(C) = 12 + 0.5(0.875) V_{\text{Cruise}}(C) = 12 + 0.4375\, V_{\text{Cruise}}(C)$$
>   $$0.5625\, V_{\text{Cruise}}(C) = 12 \implies V_{\text{Cruise}}(C) = \frac{12}{0.5625} \approx 21.33$$
> - **Always Dash:**
>   $$V_{\text{Dash}}(C) = 15 + 0.5\big(0.25 + 0.75(0.5)\big) V_{\text{Dash}}(C) = 15 + 0.5(0.625) V_{\text{Dash}}(C) = 15 + 0.3125\, V_{\text{Dash}}(C)$$
>   $$0.6875\, V_{\text{Dash}}(C) = 15 \implies V_{\text{Dash}}(C) = \frac{15}{0.6875} \approx 21.82$$
>
> **It flips to Dash ($21.82 > 21.33$)!** When the future is heavily discounted, grabbing immediate points beats conserving battery for turns that might never arrive.
>
> </details>

---

## 7. Watch Out! Common Traps

1. **Forgetting to subtract the baseline in EVPI and EVSI:** In our Movie Night problem, $\text{EV}_{\text{SI}}$ was \$250, *not* the EVSI! You already made \$200 without the sensor, so the sensor's *added* value is $\text{EVSI} = 250 - 200 = 50$ dollars. Paying \$200 for that sensor would be a huge mistake!
2. **Paying for information that won't change your mind:** Always ask before running a test or buying a report: *"What result would actually make me switch actions?"* If the answer is "none," the information's decision value is \$0.
3. **Misapplying the 37% Secretary Rule:** The $1/e$ rule assumes (a) you can never recall rejected candidates, (b) candidates arrive in random order, and (c) you care *only* about landing the single #1 best (getting #2 counts as total failure!). If getting #2 or #3 is almost as good as #1, you should leap much *earlier* than 37%.
4. **Being greedy in sequential problems:** Picking the highest immediate reward on turn 1 (`Bridge +5` or `Dash +15`) can put you in a terrible state on turn 2. Always evaluate **immediate reward + discounted future value**.

---

## Chapter Takeaways

- **EVPI** caps the maximum amount any perfect forecast is worth; **EVSI** uses **Bayes' Theorem + Decision Trees** to value a realistic, imperfect signal—and information only has value when it can change your choice.
- **Multi-Armed Bandits** capture the **Explore vs. Exploit** dilemma, tackled by **$\epsilon$-greedy**, **UCB1** (optimism under uncertainty), and **Thompson Sampling** (sampling from Beta posteriors).
- In **Optimal Stopping (The Secretary Problem)**, skipping the first **$1/e \approx 37\%$** to build a benchmark and leaping on the next record-breaker gives a **$37\%$** chance of picking the #1 best out of any pool size.
- **Markov Decision Processes (MDPs)** model multi-step choices under randomness using states, actions, transitions, rewards, and discount factor $\gamma$.
- **Bellman's Principle of Optimality** and **Dynamic Programming** solve sequential problems cleanly by working backward and balancing immediate rewards against future state values.

**Next up (Chapter 13):** In every problem so far, Nature rolled neutral dice and your action cleanly caused your payoff. What happens when your action is *correlated* with a hidden state without causing it—or when the "world" is another sharp thinker trying to outguess you? Next, we unite Part II's **Causal Inference** with Decision Theory and step into **Game Theory**!
