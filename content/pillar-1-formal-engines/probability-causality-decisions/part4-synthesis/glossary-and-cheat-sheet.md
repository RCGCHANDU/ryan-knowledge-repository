# Glossary & One-Page Visual Cheat Sheets

> **How to use this reference:** Keep this file open whenever you read a chapter, solve a workbook problem, or analyze a real-world puzzle. Start with the **"Which Tool Do I Reach For?"** flowchart, scan the **One-Page Cheat Sheet** for the pillar you need, or jump straight into the **A–Z Plain-English Glossary**.

**Quick Jump:** [Decision Flowchart](#which-tool-do-i-reach-for) · [Cheat Sheet 1: Probability](#cheat-sheet-1-probability-theory-chapters-15) · [Cheat Sheet 2: Causal Inference](#cheat-sheet-2-causal-inference-chapters-610) · [Cheat Sheet 3: Decision Theory](#cheat-sheet-3-decision-theory-chapters-1114) · [Complete A–Z Glossary](#complete-a-to-z-glossary)

---

## Which Tool Do I Reach For?

When you meet a tricky real-world question, follow this map to pick the right mathematical tool in seconds:

```mermaid
flowchart TD
    Q["Start: What are you trying to figure out?"] --> B1{"Need to update beliefs or measure chance?"}
    Q --> B2{"Asking whether X actually CAUSES Y?"}
    Q --> B3{"Choosing an action with stakes or rivals?"}

    B1 -->|"Counting outcomes"| T1["Combinatorics & Axioms (Ch 1)"]
    B1 -->|"New clue or test result"| T2["Bayes' Theorem & Natural Frequencies (Ch 2)"]
    B1 -->|"Averages, spread, or named shapes"| T3["Expectation, Variance & Distributions (Ch 3-4)"]
    B1 -->|"Long-run behavior, states, or bits"| T4["LLN, CLT, Markov Chains & Entropy (Ch 5)"]

    B2 -->|"Can you randomize treatment?"| T5["Run an RCT or A/B Test (Ch 8)"]
    B2 -->|"Observational data only: draw a DAG!"| T6["Check d-Separation & Backdoor / IPW (Ch 7, 9)"]
    B2 -->|"Hidden confounders exist"| T7["Front-Door, IV, DiD, or RDD (Ch 9)"]
    B2 -->|"Asking 'What would have happened if...?'"| T8["SCM 3-Step Counterfactuals (Ch 10)"]

    B3 -->|"Single risky choice + risk aversion"| T9["Expected Utility & Decision Trees (Ch 11)"]
    B3 -->|"Should I buy info or explore first?"| T10["EVPI / EVSI, Bandits & MDPs (Ch 12)"]
    B3 -->|"Action correlates with state OR other players react"| T11["CDT vs. EDT & Game Theory (Ch 13)"]
    B3 -->|"Repeated bets, biases, or forecasting"| T12["Kelly Criterion, Biases & Brier Score (Ch 14)"]
```

---

## Cheat Sheet 1: Probability Theory (Chapters 1–5)

**Core Question:** *"What should I believe when the world is uncertain?"*

### 1. Axioms, Sets & Counting ([Ch 1](../part1-probability/ch01-uncertainty-and-counting.md))
- **Kolmogorov's 3 Axioms:** (1) $P(A) \ge 0$; (2) $P(\Omega) = 1$; (3) If $A$ and $B$ cannot both happen ($A \cap B = \emptyset$), then $P(A \cup B) = P(A) + P(B)$.
- **Complement:** $P(A^c) = 1 - P(A)$ *(often way easier for "at least one" problems!)*.
- **Inclusion–Exclusion:** $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.
- **Permutations (order matters):** $P(n, k) = \frac{n!}{(n - k)!}$.
- **Combinations (order does not matter):** $\binom{n}{k} = \frac{n!}{k!(n - k)!}$.

### 2. Conditioning & Updating Beliefs ([Ch 2](../part1-probability/ch02-conditional-and-bayes.md))
- **Conditional Probability:** $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ (for $P(B) > 0$).
- **Multiplication Rule:** $P(A \cap B) = P(A \mid B)\,P(B)$.
- **Independence:** $P(A \cap B) = P(A)\,P(B)$ (equivalently $P(A \mid B) = P(A)$). *Never confuse with mutually exclusive!*
- **Law of Total Probability:** $P(B) = P(B \mid A)P(A) + P(B \mid A^c)P(A^c)$.
- **Bayes' Theorem:**
  $$P(H \mid E) = \frac{P(E \mid H)\,P(H)}{P(E)} \qquad \text{and in Odds form:} \qquad \underbrace{\frac{P(H \mid E)}{P(H^c \mid E)}}_{\text{Posterior Odds}} = \underbrace{\frac{P(H)}{P(H^c)}}_{\text{Prior Odds}} \times \underbrace{\frac{P(E \mid H)}{P(E \mid H^c)}}_{\text{Bayes Factor}}$$

### 3. Random Variables, Expectation & Spread ([Ch 3](../part1-probability/ch03-random-variables-and-expectation.md))
- **Expected Value:** $\mathbb{E}[X] = \sum_x x\,P(X=x)$ (discrete).
- **Linearity of Expectation (ALWAYS true, even if $X, Y$ are dependent!):** $\mathbb{E}[aX + bY + c] = a\mathbb{E}[X] + b\mathbb{E}[Y] + c$.
- **Variance & Standard Deviation:** $\operatorname{Var}(X) = \mathbb{E}[(X - \mu)^2] = \mathbb{E}[X^2] - (\mathbb{E}[X])^2$, and $\sigma_X = \sqrt{\operatorname{Var}(X)}$.
- **Covariance & Correlation:** $\operatorname{Cov}(X, Y) = \mathbb{E}[XY] - \mathbb{E}[X]\mathbb{E}[Y]$, and $\rho_{X,Y} = \frac{\operatorname{Cov}(X, Y)}{\sigma_X \sigma_Y} \in [-1, 1]$.
- **Sum Variance:** $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\operatorname{Cov}(X, Y)$ *(if independent, covariance $= 0$)*.
- **Tower Property (Law of Total Expectation):** $\mathbb{E}[X] = \mathbb{E}[\mathbb{E}[X \mid Y]]$.

### 4. Essential Distributions Quick Table ([Ch 4](../part1-probability/ch04-essential-distributions.md))

| Distribution | Story (When to Use) | Mean $\mathbb{E}[X]$ | Variance $\operatorname{Var}(X)$ |
| :--- | :--- | :---: | :---: |
| **Bernoulli($p$)** | Single yes/no trial ($1$ or $0$) | $p$ | $p(1-p)$ |
| **Binomial($n, p$)** | Count of successes in $n$ independent trials | $np$ | $np(1-p)$ |
| **Geometric($p$)** | Trials needed up to (and including) the 1st success | $1/p$ | $(1-p)/p^2$ |
| **Hypergeometric($N, K, n$)** | Drawing $n$ items *without replacement* from $N$ ($K$ good) | $n\frac{K}{N}$ | $n\frac{K}{N}\frac{N-K}{N}\frac{N-n}{N-1}$ |
| **Poisson($\lambda$)** | Rare independent events occurring at avg rate $\lambda$ | $\lambda$ | $\lambda$ |
| **Continuous Uniform($a, b$)** | Equally likely anywhere between $a$ and $b$ | $(a+b)/2$ | $(b-a)^2/12$ |
| **Normal $\mathcal{N}(\mu, \sigma^2)$** | Bell curve from summing many small independent effects | $\mu$ | $\sigma^2$ |
| **Exponential($\lambda$)** | Waiting time until next Poisson event (memoryless!) | $1/\lambda$ | $1/\lambda^2$ |
| **Beta($\alpha, \beta$)** | Uncertainty about an unknown probability $p \in [0, 1]$ | $\frac{\alpha}{\alpha+\beta}$ | $\frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}$ |

- **Normal 68–95–99.7 Rule & z-Score:** $z = \frac{x - \mu}{\sigma}$; about $68\%$ lie within $\pm 1\sigma$, $95\%$ within $\pm 2\sigma$, $99.7\%$ within $\pm 3\sigma$.

### 5. Limit Laws, Markov Chains & Information ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Law of Large Numbers (LLN):** Sample mean $\bar{X}_n \to \mu$ as $n$ grows (never confuses with Gambler's Fallacy!).
- **Central Limit Theorem (CLT):** For large $n$, $\bar{X}_n \approx \mathcal{N}\!\left(\mu, \frac{\sigma^2}{n}\right)$, with **Standard Error** $\text{SE} = \frac{\sigma}{\sqrt{n}}$.
- **Markov Chain Stationary State:** $\pi P = \pi$ and $\sum_i \pi_i = 1$.
- **Shannon Entropy (bits):** $H(P) = -\sum_x P(x)\log_2 P(x)$. **KL Divergence:** $D_{\text{KL}}(P \| Q) = \sum_x P(x)\log_2\!\frac{P(x)}{Q(x)} \ge 0$.
- **Beta–Binomial Update:** Prior $\text{Beta}(\alpha, \beta)$ + $k$ successes & $n-k$ failures $\implies$ Posterior $\text{Beta}(\alpha + k, \beta + n - k)$.

---

## Cheat Sheet 2: Causal Inference (Chapters 6–10)

**Core Question:** *"What happens if I actively intervene—and what would have happened if I had done differently?"*

### 1. Pearl's 3-Rung Ladder of Causation ([Ch 6](../part2-causal-inference/ch06-correlation-causation-and-ladder.md))

| Rung | Name | Key Verb | Mathematical Form | Example Question |
| :---: | :--- | :--- | :---: | :--- |
| **1** | **Association** | *Seeing* | $P(Y \mid X = x)$ | What do grades look like among students who buy App X? |
| **2** | **Intervention** | *Doing* | $P(Y \mid \operatorname{do}(X = x))$ | What happens to grades if we *assign* everyone App X? |
| **3** | **Counterfactuals** | *Imagining* | $P(Y_{X=0} \mid X = 1, Y = 1)$ | Would Maya still have passed if she *hadn't* used App X? |

### 2. The Three DAG Junctions & Conditioning Valves ([Ch 7](../part2-causal-inference/ch07-causal-graphs-and-d-separation.md))

| Junction | Structure | Naturally (Not Controlled) | After Controlling for Middle Node $B$ | Control Rule |
| :--- | :---: | :---: | :---: | :--- |
| **Chain (Mediator)** | $A \to B \to C$ | **Open** (passes effect) | **Blocked** | **Do NOT control** if you want the *total* effect of $A$ on $C$! |
| **Fork (Confounder)** | $A \leftarrow B \to C$ | **Open** (spurious bias!) | **Blocked** | **DO control** to remove confounding! |
| **Collider** | $A \to B \leftarrow C$ | **Blocked** | **OPENED** (collider bias!) | **Do NOT control** for $B$ (or any descendant of $B$)! |

### 3. Potential Outcomes & RCTs ([Ch 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md))
- **Individual Effect:** $\text{ITE}_i = Y_i(1) - Y_i(0)$ *(Fundamental Problem: we only ever observe ONE of the two per person!)*.
- **Average Treatment Effect:** $\text{ATE} = \mathbb{E}[Y(1) - Y(0)]$. **ATT:** $\mathbb{E}[Y(1) - Y(0) \mid T = 1]$.
- **Naive Difference Trap:** $\mathbb{E}[Y \mid T=1] - \mathbb{E}[Y \mid T=0] = \text{ATT} + \underbrace{\big(\mathbb{E}[Y(0) \mid T=1] - \mathbb{E}[Y(0) \mid T=0]\big)}_{\text{Selection Bias}}$.
- **4 Core Assumptions:** Consistency, Positivity ($0 < P(T=1 \mid Z) < 1$), Exchangeability ($Y(1), Y(0) \perp\!\!\!\perp T \mid Z$), SUTVA (no spillover/interference).
- **Why RCTs Work:** Coin-flip assignment severs all incoming arrows into $T$, wiping out selection bias in expectation. With non-compliance, preserve randomization via **Intention-to-Treat (ITT)**.

### 4. Observational Identification Toolkit ([Ch 9](../part2-causal-inference/ch09-observational-identification.md))

| Method | When to Reach for It | Core Formula / Idea | Crucial Assumption |
| :--- | :--- | :--- | :--- |
| **Backdoor Adjustment** | All confounders $Z$ are observed | $P(y \mid \operatorname{do}(x)) = \sum_z P(y \mid x, z)\,P(z)$ | No unblocked backdoor paths; positivity |
| **IPW (Propensity Score)** | Re-weighting observational groups | Weight treated by $\frac{1}{e(z)}$, control by $\frac{1}{1-e(z)}$ | Same as Backdoor + accurate $e(z)=P(X=1\mid Z=z)$ |
| **Front-Door Criterion** | Unobserved confounder $U$, clean mediator $M$ | Chain effect $X \to M$ and $M \to Y$ adjusting for $X$ | $X$ affects $Y$ *only* through $M$; no $U \to M$ |
| **Instrumental Variable (IV)** | Unobserved confounder, random nudge $Z$ | Wald $\text{LATE} = \frac{\mathbb{E}[Y \mid Z=1] - \mathbb{E}[Y \mid Z=0]}{\mathbb{E}[X \mid Z=1] - \mathbb{E}[X \mid Z=0]}$ | Relevance, Exclusion ($Z \to Y$ only via $X$), Independence, Monotonicity (no defiers) |
| **Diff-in-Diff (DiD)** | Policy hits Group A after time $t$, not Group B | $(\bar{Y}_{A,\text{post}} - \bar{Y}_{A,\text{pre}}) - (\bar{Y}_{B,\text{post}} - \bar{Y}_{B,\text{pre}})$ | **Parallel trends** absent treatment |
| **Regression Discontinuity (RDD)** | Treatment triggered by a sharp score cutoff $c$ | Jump right at cutoff $c$: $\lim_{x \to c^+} \mathbb{E}[Y \mid x] - \lim_{x \to c^-} \mathbb{E}[Y \mid x]$ | No sorting/cheating right at cutoff $c$ |

### 5. Counterfactuals & SCMs ([Ch 10](../part2-causal-inference/ch10-counterfactuals-scms-and-discovery.md))
- **Pearl's 3-Step Counterfactual Recipe:**
  1. **Abduction:** Use observed data $(x, y)$ to solve for the hidden noise variables $U$.
  2. **Action:** Replace the structural equation for $X$ with the counterfactual intervention $X \leftarrow x'$.
  3. **Prediction:** Compute the new outcome $Y_{x'}$ using the *same* $U$ from Step 1!
- **Necessity & Sufficiency:** Under exogeneity (no confounding, as in an RCT) + monotonicity, $\text{PN} = \frac{P(Y=1 \mid \operatorname{do}(1)) - P(Y=1 \mid \operatorname{do}(0))}{P(Y=1 \mid \operatorname{do}(1))}$ ("would $Y$ have vanished without $X$?").

---

## Cheat Sheet 3: Decision Theory (Chapters 11–14)

**Core Question:** *"Given my beliefs, causes, values, and other players—what action should I take?"*

### 1. Risk, Utility & Decision Trees ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md))
- **Decisions Under Complete Ignorance (No Probabilities):**
  - **Maximax:** Pick best-case upside (optimist).
  - **Maximin:** Maximize worst-case floor (cautious).
  - **Minimax Regret:** Minimize worst "I wish I had picked the other one!" gap.
  - **Laplace:** Treat all states as equally likely and maximize average payoff.
- **Expected Utility:** $\text{EU}(a) = \sum_{s} P(s)\,U(o(a, s))$ *(grounded in the 4 VNM axioms: Completeness, Transitivity, Continuity, Independence)*.
- **Risk Aversion (Concave $U$, e.g. $\sqrt{w}$ or $\ln w$):**
  - **Certainty Equivalent (CE):** Guaranteed amount with $U(\text{CE}) = \text{EU}(\text{gamble})$.
  - **Risk Premium:** $\text{RP} = \text{EMV} - \text{CE} > 0$ for risk-averse thinkers.
- **Decision Trees:** Solve from **right to left** (**backward induction / folding back**): average at chance nodes (circles), pick the max at decision nodes (squares).

### 2. Value of Information & Sequential Decisions ([Ch 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md))
- **EVPI:** $\text{EV}_{\text{with perfect info}} - \text{EV}_{\text{best choice without info}}$ *(absolute upper limit on what any test is worth!)*.
- **EVSI:** $\text{EV}_{\text{with noisy test (before cost)}} - \text{EV}_{\text{without test}}$ *(buy the test only if $\text{EVSI} > \text{cost}$; always $0 \le \text{EVSI} \le \text{EVPI}$)*.
- **Multi-Armed Bandits (Explore vs. Exploit):**
  - **$\epsilon$-greedy:** Explore randomly with probability $\epsilon$; exploit current best with $1 - \epsilon$.
  - **UCB1:** Pick arm maximizing $\hat{p}_i + \sqrt{\frac{2\ln N}{n_i}}$ *(matching Ch 12's $\hat{\mu}_i$ for observed mean and $t$ for total rounds $N$)*.
  - **Thompson Sampling:** Draw a random sample from each arm's Beta posterior and pick the highest sample.
- **Secretary Problem ($1/e$ Rule):** Inspect and reject the first $\approx n / e \approx 37\%$ of candidates, then pick the very next one who beats everyone seen so far (wins $\approx 37\%$ of the time!).
- **MDP Bellman Equation:** $V^*(s) = \max_{a} \Big[ R(s, a) + \gamma \sum_{s'} P(s' \mid s, a)\,V^*(s') \Big]$.

### 3. Causality in Decisions & Game Theory ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **EDT vs. CDT:**
  - **Evidential (EDT):** Maximizes $\sum_s P(s \mid a)\,U(a, s)$ *(treats your action as news about $s$—one-boxes in Newcomb, trips on Smoking Lesion)*.
  - **Causal (CDT):** Maximizes $\sum_s P(s \mid \operatorname{do}(a))\,U(a, s)$ *(only credits outcomes your action actually causes—solves Smoking Lesion cleanly!)*.
- **Classic 2×2 Strategic Games:**

| Game | Core Tension | Pure Nash Equilibria | Takeaway |
| :--- | :--- | :---: | :--- |
| **Prisoner's Dilemma** | Mutual cooperation beats mutual defection, yet Defect strictly dominates | `(Defect, Defect)` | Individual incentives can trap everyone in a worse outcome |
| **Stag Hunt** | High-reward risky teamwork vs. safe solo backup | `(Stag, Stag)` & `(Hare, Hare)` | Trust and coordination matter! |
| **Chicken** | Both swerve = okay; both charge = crash! | `(Charge, Swerve)` & `(Swerve, Charge)` | Credible commitment determines who blinks |
| **Matching Pennies** | Zero-sum hide-and-seek (no pure equilibrium) | **None** (Mixed NE: $50/50$) | Make your rival indifferent so they cannot exploit you |

- **Mixed-Strategy Nash Shortcut:** Choose your randomizing probability $p$ so your *opponent* gets the exact same expected payoff from every action they consider!
- **Vickrey (Second-Price) Auction:** Highest bidder wins and pays the *second-highest* bid $\implies$ bidding your exact true value is weakly dominant!

### 4. Real-World Biases, Growth & Calibration ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Prospect Theory:** Humans judge gains/losses relative to a *reference point*, feel losses roughly **$2\times$ stronger** than equal gains (*loss aversion*), and overweight tiny probabilities.
- **Kelly Criterion (Repeated Bets):**
  - Even-money odds ($+1$ / $-1$): $f^* = 2p - 1 = p - q$.
  - General odds ($+b$ gain / $-a$ loss): $f^* = \frac{p}{a} - \frac{q}{b}$.
  - *Rule of thumb:* Never bet past Full Kelly (overbetting destroys compound growth!). Many real-world thinkers use **Half-Kelly** ($\frac{1}{2}f^*$) for a much smoother ride.
- **Proper Scoring Rules (Honesty Minimizes Expected Loss):**
  - **Brier Score:** $(p - y)^2$, where $y \in \{0, 1\}$ ($0$ is perfect, $0.25$ is $50/50$ guessing).
  - **Log Loss:** $-\ln(p)$ in **nats** (as in Ch 14) or $-\log_2(p)$ in **bits** if $y=1$, and $-\ln(1-p)$ / $-\log_2(1-p)$ if $y=0$ *(both are strictly proper and differ only by a constant scale factor $\ln 2 \approx 0.693$)*.
- **Practical Debiasing Toolkit:** Ignore **sunk costs**, watch out for **anchoring/framing/planning fallacy**, run a **pre-mortem** (*"Imagine this failed—why?"*), use **Fermi estimation**, and check the **Pareto Frontier** when balancing multiple goals.

---

## Complete A-to-Z Glossary

### A

- **Abduction–Action–Prediction:** Judea Pearl's 3-step method for computing counterfactuals in a Structural Causal Model: (1) infer hidden noise $U$ from what happened (*Abduction*), (2) overwrite the equation for $X$ (*Action*), and (3) compute the resulting $Y$ (*Prediction*). ([Ch 10](../part2-causal-inference/ch10-counterfactuals-scms-and-discovery.md))
- **Absorbing State:** A state in a Markov Chain that you can never leave once you enter it ($P(s \to s) = 1$), such as "Game Over." ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Allais Paradox:** A famous choice experiment where people strongly prefer a $100\%$ sure prize over a tiny chance of getting zero, violating the VNM Independence Axiom of Expected Utility Theory. ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Ambiguity Aversion (Ellsberg Paradox):** The human tendency to prefer known odds (like a 50/50 urn) over unknown odds (an urn with an unknown mix of balls), even when both could be symmetric. ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Anchoring Bias:** Letting an arbitrary initial number (an "anchor," like a crossed-out retail price) pull your later estimates toward it. ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Availability Heuristic:** Judging how likely something is based on how easily dramatic examples pop into memory (such as shark attacks vs. everyday car rides). ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Average Treatment Effect (ATE, ATT, CATE):** The average causal difference $\mathbb{E}[Y(1) - Y(0)]$ across an entire population (**ATE**), across only the treated group (**ATT**), or within a specific subgroup $X=x$ (**CATE**). ([Ch 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md))

### B

- **Backdoor Criterion & Backdoor Adjustment:** A graphical rule for finding a set of variables $Z$ that blocks every non-causal ("backdoor") path between $X$ and $Y$ without opening colliders or blocking mediators—allowing you to compute $P(y \mid \operatorname{do}(x)) = \sum_z P(y \mid x, z)P(z)$ from observational data. ([Ch 9](../part2-causal-inference/ch09-observational-identification.md))
- **Backward Induction (Folding Back):** Solving a multi-step decision tree or sequential game starting from the final outcomes on the right and working backward to the first decision on the left. ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md), [Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Base Rate & Base-Rate Fallacy:** The **base rate** is how common something is in the population *before* seeing a clue ($P(H)$). The **base-rate fallacy** is forgetting that starting frequency and jumping straight to a test's accuracy instead. ([Ch 2](../part1-probability/ch02-conditional-and-bayes.md), [Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Bayes Factor:** The ratio $\frac{P(E \mid H)}{P(E \mid H^c)}$ measuring how much more likely the evidence $E$ is if $H$ is true than if $H$ is false; multiplying Prior Odds by the Bayes Factor gives Posterior Odds. ([Ch 2](../part1-probability/ch02-conditional-and-bayes.md))
- **Bayes' Theorem:** The mathematical rule for updating a belief when new evidence arrives: $P(H \mid E) = \frac{P(E \mid H)P(H)}{P(E)}$. ([Ch 2](../part1-probability/ch02-conditional-and-bayes.md))
- **Bellman Equation (Principle of Optimality):** The rule that the best long-run value of being in state $s$ equals the best immediate reward plus the discounted best future value of where you land next. ([Ch 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md))
- **Berkson's Paradox:** A sneaky form of collider/selection bias where two independent traits (like math talent and music talent) look *negatively* correlated once you look only inside an already-selected group (like students admitted for *either* math or music). ([Ch 6](../part2-causal-inference/ch06-correlation-causation-and-ladder.md), [Ch 7](../part2-causal-inference/ch07-causal-graphs-and-d-separation.md))
- **Bernoulli Distribution:** The simplest random variable: $1$ (success) with probability $p$, and $0$ (failure) with probability $1 - p$. ([Ch 4](../part1-probability/ch04-essential-distributions.md))
- **Beta Distribution & Beta–Binomial Updating:** A smooth probability curve over $[0, 1]$ used to represent uncertainty about an unknown probability $p$. Starting with $\text{Beta}(\alpha, \beta)$ and seeing $k$ successes and $m$ failures updates your belief cleanly to $\text{Beta}(\alpha + k, \beta + m)$. ([Ch 4](../part1-probability/ch04-essential-distributions.md), [Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Binomial Distribution:** Counts the total number of successes in $n$ independent yes/no trials, each having probability $p$. ([Ch 4](../part1-probability/ch04-essential-distributions.md))
- **Birthday Paradox:** The surprising fact that in a group of just 23 people, there is already a greater than $50\%$ chance that at least two share a birthday—because there are $\binom{23}{2} = 253$ pairs to compare! ([Ch 1](../part1-probability/ch01-uncertainty-and-counting.md))
- **Blinding & Placebo:** Experiment safeguards where participants (single-blind) or both participants and researchers (double-blind) do not know who got the real treatment versus an inactive look-alike (**placebo**), preventing expectation effects. ([Ch 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md))
- **Brier Score:** A proper scoring rule measuring forecast error via squared distance $(p - y)^2$ (where $y = 1$ if the event happened and $0$ if not); lower is better, and telling your honest probability minimizes your expected score. ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))

### C

- **Calibration:** How closely your stated probabilities match reality—when you say "70% sure" across many predictions, it should actually happen about $70\%$ of the time. ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Causal Decision Theory (CDT):** The decision rule that scores actions using *interventional* probabilities $P(s \mid \operatorname{do}(a))$, crediting only outcomes your action genuinely causes. ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Causal Discovery:** Algorithms (such as PC and FCI) that use patterns of conditional independence and asymmetry in data to narrow down which causal DAGs could have generated the data. ([Ch 10](../part2-causal-inference/ch10-counterfactuals-scms-and-discovery.md))
- **Central Limit Theorem (CLT):** One of probability's crown jewels: the average of many independent random trials follows a Normal (bell) curve as sample size grows, regardless of the original distribution's shape (as long as variance is finite). ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Certainty Equivalent (CE):** The guaranteed, risk-free dollar amount that feels *equally valuable* to you as playing a risky gamble ($U(\text{CE}) = \text{EU}(\text{gamble})$). ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md))
- **Chain ($A \to B \to C$):** A DAG path where $A$ influences $C$ through an intermediate **mediator** $B$; controlling for $B$ blocks the path. ([Ch 7](../part2-causal-inference/ch07-causal-graphs-and-d-separation.md))
- **Chebyshev's Inequality:** A universal guarantee that for *any* distribution with finite variance, at most $1/k^2$ of outcomes can land more than $k$ standard deviations away from the mean. ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Chi-Square ($\chi^2$) Distribution:** The distribution formed by summing squared standard Normal variables, commonly used to check whether observed counts differ significantly from expected counts. ([Ch 4](../part1-probability/ch04-essential-distributions.md))
- **Chicken (Game):** A 2×2 game where each player wants to look tough while hoping the other backs down, but mutual toughness produces a catastrophic crash. ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Collider ($A \to B \leftarrow C$) & Collider Bias:** A node $B$ with two arrows pointing *into* it. Naturally a collider **blocks** information flow between $A$ and $C$—but conditioning on $B$ (or a descendant of $B$) *opens* a fake correlation (**collider bias**)! ([Ch 7](../part2-causal-inference/ch07-causal-graphs-and-d-separation.md))
- **Combinations & Permutations:** **Combinations** $\binom{n}{k}$ count unordered groups (like picking 3 toppings); **permutations** $P(n, k)$ count ordered lineups (like 1st, 2nd, 3rd place). ([Ch 1](../part1-probability/ch01-uncertainty-and-counting.md))
- **Complement ($A^c$):** Everything in the sample space that is *not* in event $A$; $P(A^c) = 1 - P(A)$. ([Ch 1](../part1-probability/ch01-uncertainty-and-counting.md))
- **Conditional Probability ($P(A \mid B)$):** The probability of event $A$ after narrowing the universe down to only the worlds where event $B$ occurred. ([Ch 2](../part1-probability/ch02-conditional-and-bayes.md))
- **Confidence Interval vs. Credible Interval:** A **Frequentist 95% confidence interval** is a procedure that captures the fixed true parameter in 95% of repeated experiments; a **Bayesian 95% credible interval** directly says there is a 95% posterior probability that the parameter lies inside that range. ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Confounder (Confounding):** A hidden or measured common cause $Z$ that sends arrows into *both* treatment $X$ and outcome $Y$ ($X \leftarrow Z \to Y$), creating a spurious link between them. ([Ch 6](../part2-causal-inference/ch06-correlation-causation-and-ladder.md), [Ch 7](../part2-causal-inference/ch07-causal-graphs-and-d-separation.md))
- **Consistency Assumption:** If a person actually receives treatment $T = t$, their observed outcome $Y$ equals their potential outcome $Y(t)$ (no hidden multiple versions of the treatment). ([Ch 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md))
- **Correlation & Covariance:** **Covariance** measures whether two random variables tend to move together above/below their means; **Correlation** ($\rho \in [-1, 1]$) rescales covariance into a unit-free measure of straight-line association. ([Ch 3](../part1-probability/ch03-random-variables-and-expectation.md))
- **Counterfactual:** A Rung-3 "what if?" statement about what *would have happened* to a specific individual or event if something in the past had been changed. ([Ch 6](../part2-causal-inference/ch06-correlation-causation-and-ladder.md), [Ch 10](../part2-causal-inference/ch10-counterfactuals-scms-and-discovery.md))
- **Counterfactual Fairness:** A criterion saying a decision (like a school award or loan) is fair to an individual if it would remain the same in a counterfactual world where a protected attribute (like gender or background) were different. ([Ch 10](../part2-causal-inference/ch10-counterfactuals-scms-and-discovery.md))
- **Cross-Entropy:** The average number of bits needed to encode outcomes from true distribution $P$ when using a code built for guessed distribution $Q$; equals $H(P) + D_{\text{KL}}(P \| Q)$. ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Cumulative Distribution Function (CDF):** $F(x) = P(X \le x)$—the running total probability of landing at or below value $x$. ([Ch 3](../part1-probability/ch03-random-variables-and-expectation.md))

### D

- **d-Separation ("Directional Separation"):** The exact graphical test on a DAG for whether every path between $X$ and $Y$ is blocked given a set of conditioned nodes $Z$; if d-separated, $X$ and $Y$ are conditionally independent given $Z$. ([Ch 7](../part2-causal-inference/ch07-causal-graphs-and-d-separation.md))
- **Decision Tree:** A branching map of sequential choices (square nodes), uncertain chance events (circle nodes), and final payoffs, solved from right to left by backward induction. ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md))
- **Difference-in-Differences (DiD):** A quasi-experiment method comparing the before-vs.-after change in a treated group against the before-vs.-after change in a similar untreated group, relying on **parallel trends**. ([Ch 9](../part2-causal-inference/ch09-observational-identification.md))
- **Diminishing Marginal Utility:** The observation that each extra dollar (or slice of pizza) adds less happiness than the one before it—creating a concave utility curve and risk aversion. ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md))
- **Directed Acyclic Graph (DAG):** A causal map made of variables (nodes) connected by one-way arrows (directed edges) with no circular loops (acyclic). ([Ch 7](../part2-causal-inference/ch07-causal-graphs-and-d-separation.md))
- **Discount Factor ($\gamma \in [0, 1)$):** In sequential decisions (MDPs), the multiplier shrinking future rewards relative to rewards earned right now. ([Ch 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md))
- **do-Operator & do-Calculus:** Pearl's notation $P(Y \mid \operatorname{do}(X = x))$ represents intervening to force $X = x$ (snipping incoming arrows into $X$). **do-Calculus** is a complete set of 3 graphical rules for converting `do`-expressions into ordinary observational probabilities whenever identification is possible. ([Ch 9](../part2-causal-inference/ch09-observational-identification.md))
- **Dominant Strategy (Strict & Weak):** Action $A$ **strictly dominates** $B$ if $A$ earns a strictly higher payoff than $B$ no matter what the other player does; it **weakly dominates** $B$ if it is always at least as good and strictly better in at least one case. ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Dynamic Programming:** Breaking a large multi-step planning problem into overlapping smaller subproblems and solving them systematically via the Bellman equation. ([Ch 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md))

### E

- **Ellsberg Paradox:** See *Ambiguity Aversion*. ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Entropy (Shannon Entropy):** The average amount of surprise—measured in **bits** (yes/no questions)—carried by a random outcome: $H(P) = -\sum_x P(x)\log_2 P(x)$. ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Epsilon-Greedy ($\epsilon$-greedy):** A simple bandit strategy that explores a random arm a small fraction $\epsilon$ of the time and exploits the best-looking arm the rest of the time. ([Ch 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md))
- **Event & Sample Space ($\Omega$):** The **sample space** $\Omega$ is the complete set of all possible outcomes of an experiment; an **event** is any subset of $\Omega$. ([Ch 1](../part1-probability/ch01-uncertainty-and-counting.md))
- **Evidential Decision Theory (EDT):** The decision rule that scores actions using ordinary conditional probabilities $P(s \mid a)$, effectively asking *"What good news would it be if I observed myself choosing $a$?"* ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **E-Value (Sensitivity Analysis):** Measures how strong an *unmeasured* confounder would need to be to explain away an observed causal estimate—helping you stress-test observational findings. ([Ch 10](../part2-causal-inference/ch10-counterfactuals-scms-and-discovery.md))
- **Exchangeability (Ignorability):** The condition that the treated and untreated groups would have had the same average outcomes if they had swapped assignments (either unconditionally as in an RCT, or conditionally given confounders $Z$). ([Ch 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md))
- **Expected Monetary Value (EMV):** The probability-weighted average dollar payoff of a choice—useful for small stakes, but blind to risk aversion and ruin on big stakes. ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md))
- **Expected Utility (EU):** The probability-weighted average *utility* (personal value) of an action's possible outcomes. ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md))
- **Expected Value ($\mathbb{E}[X]$):** The long-run average or "center of mass" of a random variable. ([Ch 3](../part1-probability/ch03-random-variables-and-expectation.md))
- **Expected Value of Perfect Information (EVPI):** The maximum you should ever pay to learn the hidden state with $100\%$ certainty before deciding. ([Ch 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md))
- **Expected Value of Sample Information (EVSI):** How much a real, imperfect test or survey increases your expected payoff (before subtracting the test's cost). ([Ch 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md))
- **Exponential Distribution:** Continuous waiting time until the next random Poisson event; uniquely **memoryless** (waiting 10 minutes already does not make the bus any more likely to arrive in the next minute!). ([Ch 4](../part1-probability/ch04-essential-distributions.md))
- **Extensive-Form Game:** A game drawn as a tree showing exact turn order, moves, and information over time (unlike simultaneous payoff matrices). ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))

### F

- **Factorial ($n!$):** The product $n \times (n-1) \times \dots \times 1$ (with $0! = 1$), counting the ways to arrange $n$ distinct objects in a line. ([Ch 1](../part1-probability/ch01-uncertainty-and-counting.md))
- **Fermi Estimation:** Getting a surprisingly accurate ballpark estimate of an unknown number by breaking it into sensible multiplicative pieces and keeping errors balanced. ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Fork ($A \leftarrow B \to C$):** A DAG structure where a common cause $B$ drives both $A$ and $C$, making them correlated even if neither causes the other; conditioning on $B$ blocks the spurious path. ([Ch 7](../part2-causal-inference/ch07-causal-graphs-and-d-separation.md))
- **Framing Effect:** Changing a person's decision simply by rewording the exact same facts—such as "90% survival rate" vs. "10% mortality rate." ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Front-Door Criterion:** A clever causal identification method that recovers the effect of $X$ on $Y$ even with an *unobserved* confounder $U$, by stepping through a clean, unconfounded mediator $M$ ($X \to M \to Y$). ([Ch 9](../part2-causal-inference/ch09-observational-identification.md))
- **Functional / Updateless Decision Theory (FDT / UDT):** Modern decision theories that ask *"What decision algorithm would I want to commit to?"*—explaining why one-boxing can win against a near-perfect predictor in Newcomb's Problem without falling for the Smoking Lesion trap. ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Fundamental Problem of Causal Inference:** For any single person at one moment in time, we can observe either $Y_i(1)$ or $Y_i(0)$, never both—so causal inference is fundamentally a missing-data problem. ([Ch 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md))

### G

- **Gambler's Fallacy:** The mistaken belief that after five heads in a row on a fair coin, tails is somehow "due" next (independent coins have no memory!). ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Gamma Distribution:** Continuous distribution modeling the total waiting time until $k$ independent Poisson events happen (generalizes the Exponential distribution). ([Ch 4](../part1-probability/ch04-essential-distributions.md))
- **Geometric Distribution:** Counts how many independent trials (with success probability $p$) it takes to get the very first success. ([Ch 4](../part1-probability/ch04-essential-distributions.md))
- **Good Controls vs. Bad Controls:** **Good controls** block confounders (forks) without opening colliders; **bad controls** block mediators (overcontrol bias) or condition on colliders/descendants of colliders (creating fake bias!). ([Ch 7](../part2-causal-inference/ch07-causal-graphs-and-d-separation.md))
- **Graph Surgery:** Deleting all arrows pointing *into* $X$ in a causal DAG to represent the intervention $\operatorname{do}(X = x)$. ([Ch 9](../part2-causal-inference/ch09-observational-identification.md))

### H

- **Hypergeometric Distribution:** Counts successes when drawing $n$ items **without replacement** from a finite jar of $N$ items containing $K$ successes. ([Ch 4](../part1-probability/ch04-essential-distributions.md))

### I

- **Inclusion–Exclusion Principle:** To count or find the probability of $A \cup B$, add $A$ and $B$ and subtract their overlap $A \cap B$ so you never double-count. ([Ch 1](../part1-probability/ch01-uncertainty-and-counting.md))
- **Independence (Statistical):** Knowing event $B$ happened gives zero information about event $A$: $P(A \mid B) = P(A)$, or $P(A \cap B) = P(A)P(B)$. ([Ch 2](../part1-probability/ch02-conditional-and-bayes.md))
- **Individual Treatment Effect (ITE):** $Y_i(1) - Y_i(0)$—how much treatment changes the outcome for one specific individual $i$. ([Ch 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md))
- **Instrumental Variable (IV):** An outside variable $Z$ that nudges treatment $X$ (relevance), shares no confounders with $Y$ (independence), and affects $Y$ *only* through $X$ (exclusion)—allowing causal estimation despite hidden confounders. ([Ch 9](../part2-causal-inference/ch09-observational-identification.md))
- **Intention-to-Treat (ITT):** Analyzing an RCT strictly by *who was randomly assigned* to treatment vs. control—even if some people did not comply—so randomization stays unbroken. ([Ch 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md))
- **Inverse Probability Weighting (IPW):** Re-balancing observational data by weighting each treated person by $1/e(z)$ and each untreated person by $1/(1-e(z))$ to build a fair "pseudo-population" free of measured confounding. ([Ch 9](../part2-causal-inference/ch09-observational-identification.md))
- **Iterated Elimination of Dominated Strategies:** Simplifying a game matrix by repeatedly crossing out strictly dominated actions that no rational player would ever pick. ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))

### J

- **Joint, Marginal, and Conditional Distributions:** A **joint** distribution $P(X, Y)$ tracks two variables together; summing out one variable gives its **marginal** $P(X)$; slicing at a fixed value gives the **conditional** $P(Y \mid X = x)$. ([Ch 4](../part1-probability/ch04-essential-distributions.md))

### K

- **Kelly Criterion:** The exact fraction $f^*$ of your bankroll to risk on a repeated favorable bet to maximize long-run compound (geometric) growth without risking ruin. ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **KL Divergence (Kullback–Leibler):** $D_{\text{KL}}(P \| Q) \ge 0$ measures the extra surprise (in bits) you suffer when reality follows $P$ but your model believes $Q$. ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Kolmogorov's Axioms:** The three bedrock rules (non-negativity, total probability $= 1$, additivity of disjoint events) from which all of probability theory flows. ([Ch 1](../part1-probability/ch01-uncertainty-and-counting.md))

### L

- **Ladder of Causation:** Judea Pearl's 3-level hierarchy distinguishing **Seeing** (association), **Doing** (intervention), and **Imagining** (counterfactuals). ([Ch 6](../part2-causal-inference/ch06-correlation-causation-and-ladder.md))
- **Laplace Criterion:** Under complete ignorance (no probabilities), treat every state of nature as equally likely and pick the action with the highest simple average payoff. ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md))
- **Law of Large Numbers (LLN):** As you repeat an independent random experiment more and more times, the observed average converges toward the true expected value $\mu$. ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Law of Total Expectation & Law of Total Variance:** Rules for finding overall mean and variance by breaking a problem into scenarios: $\mathbb{E}[X] = \mathbb{E}[\mathbb{E}[X \mid Y]]$, and $\operatorname{Var}(X) = \mathbb{E}[\operatorname{Var}(X \mid Y)] + \operatorname{Var}(\mathbb{E}[X \mid Y])$. ([Ch 3](../part1-probability/ch03-random-variables-and-expectation.md))
- **Law of Total Probability:** Splitting an event's probability across mutually exclusive scenarios: $P(B) = \sum_i P(B \mid A_i)P(A_i)$. ([Ch 2](../part1-probability/ch02-conditional-and-bayes.md))
- **Linearity of Expectation:** $\mathbb{E}[X + Y] = \mathbb{E}[X] + \mathbb{E}[Y]$—works **always**, even when $X$ and $Y$ are tangled and dependent! ([Ch 3](../part1-probability/ch03-random-variables-and-expectation.md))
- **Local Average Treatment Effect (LATE):** The causal effect estimated by an Instrumental Variable—specifically measuring the average effect for **compliers** (people whose treatment changes because of the instrument). ([Ch 9](../part2-causal-inference/ch09-observational-identification.md))
- **Log Score (Log Loss):** A proper scoring rule that heavily punishes confident wrong predictions—measured in **nats** via $-\ln(p)$ (as in Ch 14) or in **bits** via $-\log_2(p)$ (closely linked to Shannon entropy; both are strictly proper and differ only by a constant scale factor). ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Loss Aversion:** Kahneman & Tversky's finding that losing \$50 typically stings roughly twice as hard as gaining \$50 feels good. ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **LOTUS (Law of the Unconscious Statistician):** To find $\mathbb{E}[g(X)]$, simply sum $g(x)P(X=x)$ without needing to derive the separate distribution of $g(X)$ first. ([Ch 3](../part1-probability/ch03-random-variables-and-expectation.md))

### M

- **MAP & MLE:** **Maximum Likelihood Estimation (MLE)** picks the parameter value that makes observed data most probable; **Maximum A Posteriori (MAP)** combines data likelihood with a prior belief to pick the single most probable posterior value. ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Markov Chain:** A memoryless step-by-step random process where tomorrow's transition probabilities depend *only* on today's state, not on older history. ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Markov Decision Process (MDP):** A Markov Chain with a player in the driver's seat—choosing actions at each state to earn immediate rewards while steering future transition probabilities. ([Ch 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md))
- **Markov Equivalence Class:** The set of different causal DAGs that imply the exact same conditional independencies in observational data (meaning experiments or extra assumptions are needed to tell them apart). ([Ch 10](../part2-causal-inference/ch10-counterfactuals-scms-and-discovery.md))
- **Markov's Inequality:** For any non-negative random variable $X$ and $a > 0$, $P(X \ge a) \le \mathbb{E}[X]/a$. ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Matching & Propensity Score:** Pairing treated and untreated individuals with similar background traits—or matching on their single **propensity score** $e(z) = P(X = 1 \mid Z = z)$—to mimic a randomized experiment. ([Ch 9](../part2-causal-inference/ch09-observational-identification.md))
- **Maximax, Maximin & Minimax Regret:** Decision rules for complete ignorance (no probabilities): choose the highest possible upside (**Maximax**), the safest worst-case floor (**Maximin**), or the smallest worst-case regret (**Minimax Regret**). ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md))
- **M-Bias:** A classic "bad control" trap shaped like an M ($X \leftarrow U_1 \to M \leftarrow U_2 \to Y$) where controlling for pre-treatment collider $M$ actually *creates* confounding bias where none existed! ([Ch 7](../part2-causal-inference/ch07-causal-graphs-and-d-separation.md))
- **Mediation (Direct vs. Indirect Effect):** Splitting a treatment's total effect into the **direct effect** ($X \to Y$) and the **indirect effect** flowing through a mediator ($X \to M \to Y$). ([Ch 7](../part2-causal-inference/ch07-causal-graphs-and-d-separation.md), [Ch 10](../part2-causal-inference/ch10-counterfactuals-scms-and-discovery.md))
- **Memorylessness:** The special property of Geometric and Exponential waiting times: how long you have already waited gives zero clue about how much longer you still have to wait. ([Ch 4](../part1-probability/ch04-essential-distributions.md))
- **Mixed-Strategy Nash Equilibrium:** A strategic equilibrium where players deliberately randomize their actions with exact probabilities so no player can improve by changing strategy. ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Monte Carlo Simulation:** Estimating tricky probabilities or expected values by running thousands of simulated random trials on a computer. ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Monty Hall Problem:** A famous game-show puzzle where switching doors after the host knowingly reveals a goat doubles your winning chance from $1/3$ to $2/3$. ([Ch 2](../part1-probability/ch02-conditional-and-bayes.md))
- **Multi-Armed Bandit:** A repeated choice problem balancing **exploration** (trying uncertain options to learn) against **exploitation** (picking the option that currently looks best). ([Ch 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md))
- **Multiple-Testing Pitfall:** Running dozens of statistical tests until one randomly looks "significant" by pure chance (p-hacking / jelly-bean fallacy). ([Ch 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md))
- **Mutually Exclusive (Disjoint) Events:** Two events that can *never* happen at the same time ($A \cap B = \emptyset$). If both have positive probability, they are *strongly dependent*, never independent! ([Ch 1](../part1-probability/ch01-uncertainty-and-counting.md), [Ch 2](../part1-probability/ch02-conditional-and-bayes.md))

### N

- **Nash Equilibrium:** A set of strategies (one per player) where nobody can improve their payoff by changing their own move alone. ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Natural Experiment:** A real-world event (like a school lottery, weather shock, or sudden policy boundary) that assigns treatment almost as if by random coin flip. ([Ch 9](../part2-causal-inference/ch09-observational-identification.md))
- **Natural Frequencies:** Solving Bayes' Theorem using concrete whole counts out of $1{,}000$ people rather than abstract decimals—drastically cutting human errors. ([Ch 2](../part1-probability/ch02-conditional-and-bayes.md))
- **Negative Binomial Distribution:** Counts the number of trials needed to achieve $r$ total successes (generalizes the Geometric distribution). ([Ch 4](../part1-probability/ch04-essential-distributions.md))
- **Newcomb's Problem:** A famous thought experiment involving a super-accurate predictor and two boxes, revealing the philosophical clash between Evidential Decision Theory (one-box) and Causal Decision Theory (two-box). ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Non-Compliance:** When participants in a randomized experiment do not follow the group they were assigned to (handled cleanly with ITT and Instrumental Variables). ([Ch 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md))
- **Normal (Gaussian) Distribution:** The symmetric bell curve $\mathcal{N}(\mu, \sigma^2)$ governing averages and sums of many small independent random influences. ([Ch 4](../part1-probability/ch04-essential-distributions.md))

### O

- **Odds:** An alternative way to write probability as $\frac{p}{1 - p}$ ("wins to losses"), making Bayesian updates a single multiplication by the Bayes Factor. ([Ch 2](../part1-probability/ch02-conditional-and-bayes.md))
- **Optimal Stopping:** Deciding the best moment to stop searching and lock in a choice (such as the Secretary Problem). ([Ch 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md))
- **Overcontrol Bias:** Accidentally controlling for a *mediator* ($M$ on $X \to M \to Y$), which blocks part of the true causal effect you wanted to measure. ([Ch 7](../part2-causal-inference/ch07-causal-graphs-and-d-separation.md))

### P

- **Parallel Trends Assumption:** The key Difference-in-Differences requirement that, absent the treatment, the treated and comparison groups would have followed the same average trajectory over time. ([Ch 9](../part2-causal-inference/ch09-observational-identification.md))
- **Pareto Frontier:** The set of options where you cannot improve one goal (like cost) without hurting another goal (like quality)—helping eliminate clearly inferior choices. ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Pascal's Triangle:** A number triangle where every entry is the sum of the two above it, listing all combination values $\binom{n}{k}$. ([Ch 1](../part1-probability/ch01-uncertainty-and-counting.md))
- **Payoff Matrix:** A grid showing each player's payoff for every combination of simultaneous strategies in a game. ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Planning Fallacy:** Our chronic habit of underestimating how long tasks will take, even when our own past projects ran late. ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Poisson Distribution:** Models the count of rare, independent events happening in a fixed interval of time or space at average rate $\lambda$. ([Ch 4](../part1-probability/ch04-essential-distributions.md))
- **Positivity (Overlap) Assumption:** Every subgroup $Z = z$ must have a nonzero chance of receiving *both* treatment and control ($0 < P(T=1 \mid Z=z) < 1$) so comparisons are valid. ([Ch 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md))
- **Potential Outcomes ($Y_i(1), Y_i(0)$):** The two parallel-universe outcomes for individual $i$: $Y_i(1)$ if treated and $Y_i(0)$ if untreated. ([Ch 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md))
- **Pre-Mortem:** A debiasing technique where, *before* starting a project, you imagine it has already failed a month from now and brainstorm every reason why. ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Prisoner's Dilemma:** A classic 2×2 game where each player's selfishly dominant choice leads to a mutually worse outcome than if both had cooperated. ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Probabilities of Necessity & Sufficiency (PN, PS, PNS):** Counterfactual probabilities asking whether $X$ was *necessary* for $Y$ to happen (**PN**), *sufficient* to cause $Y$ (**PS**), or both (**PNS**). ([Ch 10](../part2-causal-inference/ch10-counterfactuals-scms-and-discovery.md))
- **Probability Density Function (PDF) & Probability Mass Function (PMF):** **PMF** gives exact probabilities $P(X = x)$ for discrete outcomes; **PDF** gives a continuous curve whose *area* over an interval equals probability (making $P(X = \text{exact point}) = 0$). ([Ch 3](../part1-probability/ch03-random-variables-and-expectation.md))
- **Proper Scoring Rule:** A grading formula for probabilistic forecasts (like Brier Score or Log Loss) designed so you earn the best expected score by reporting your *true, honest* probabilities. ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Prosecutor's Fallacy:** Confusing $P(\text{Evidence} \mid \text{Innocent})$ with $P(\text{Innocent} \mid \text{Evidence})$—ignoring the base rate and flipping the conditional! ([Ch 2](../part1-probability/ch02-conditional-and-bayes.md))
- **Prospect Theory:** Kahneman & Tversky's psychological model describing how real people actually make risky choices using reference points, loss aversion, and distorted probability weights. ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **p-Value:** The probability of seeing results at least as extreme as your data *assuming the null hypothesis (no effect) is true*—it is **not** the probability that the null hypothesis is true! ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))

### R

- **Random Variable ($X$):** A rule that assigns a number to every outcome of a random experiment (like the sum of two dice). ([Ch 3](../part1-probability/ch03-random-variables-and-expectation.md))
- **Randomized Controlled Trial (RCT) & A/B Test:** Assigning participants to treatment or control at random (like a coin flip), eliminating confounding on average so the difference in outcomes measures the true causal effect. ([Ch 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md))
- **Regression Discontinuity Design (RDD):** Estimating a local causal effect right at a strict eligibility cutoff (such as scoring below $70$ to receive tutoring) by comparing people barely above and barely below the line. ([Ch 9](../part2-causal-inference/ch09-observational-identification.md))
- **Regression to the Mean:** After an unusually extreme performance (lucky high or unlucky low), the next measurement naturally drifts closer to the true average—without any magic cause! ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **Reverse Causality:** Mistaking $Y \to X$ for $X \to Y$ (for example, thinking extra police cause high crime when high crime actually prompts cities to hire more police). ([Ch 6](../part2-causal-inference/ch06-correlation-causation-and-ladder.md))
- **Risk Aversion / Neutrality / Seeking:** Preferring a sure amount over a gamble with the same average (**risk-averse**, concave $U$); caring only about EMV (**risk-neutral**, linear $U$); or preferring the gamble (**risk-seeking**, convex $U$). ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md))
- **Risk Premium:** $\text{EMV} - \text{CE}$—the extra average dollars you are willing to give up to avoid taking a gamble's risk. ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md))

### S

- **Sample Space ($\Omega$):** See *Event & Sample Space*. ([Ch 1](../part1-probability/ch01-uncertainty-and-counting.md))
- **Savage's Subjective Expected Utility:** An extension of VNM showing that consistent choices naturally imply both personal utility values *and* coherent personal probabilities, even when objective dice odds don't exist. ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md))
- **Schelling Focal Point:** A conspicuous default choice that people naturally coordinate on without communicating (like meeting at noon at the school front gate). ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Secretary Problem ($1/e$ Rule):** An optimal stopping puzzle showing that when interviewing $n$ ranked options one by one with no going back, observing the first $\approx 37\%$ ($n/e$) to set a benchmark and then picking the next record-breaker maximizes your chance of landing the #1 option. ([Ch 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md))
- **Selection Bias:** Bias created when the way people enter your dataset depends on treatment, outcome, or a collider—making your sample unrepresentative of the whole population. ([Ch 6](../part2-causal-inference/ch06-correlation-causation-and-ladder.md))
- **Simpson's Paradox:** A dramatic statistical reversal where a trend that appears inside *every* subgroup flips completely in the opposite direction when all groups are combined (usually due to an unbalanced confounder). ([Ch 6](../part2-causal-inference/ch06-correlation-causation-and-ladder.md))
- **Smoking Lesion Problem:** A causal-decision thought experiment where a hidden gene causes both smoking and disease while smoking itself causes pleasure and no disease—showing why EDT makes a foolish choice while CDT gets it right. ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Spurious Correlation:** Two variables that move together purely by coincidence or through a hidden confounder (like ice-cream sales and swimming accidents driven by summer heat). ([Ch 6](../part2-causal-inference/ch06-correlation-causation-and-ladder.md))
- **Stag Hunt:** A 2×2 coordination game where cooperating catches a big prize (Stag) only if both players commit, while playing solo guarantees a modest backup (Hare). ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Standard Deviation ($\sigma_X$) & Variance ($\operatorname{Var}(X)$):** Measures of how spread out a random variable is around its mean; variance averages squared deviations, and standard deviation ($\sqrt{\operatorname{Var}(X)}$) brings it back into original units. ([Ch 3](../part1-probability/ch03-random-variables-and-expectation.md))
- **Stationary Distribution ($\pi$):** The long-run equilibrium percentages a Markov Chain settles into, satisfying $\pi P = \pi$. ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))
- **St. Petersburg Paradox:** A coin-flip game with *infinite* expected dollar value that almost no human would pay even \$25 to play—proving money does not equal utility! ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md))
- **Structural Causal Model (SCM):** A formal mathematical blueprint of cause-and-effect consisting of hidden background noise $U$, observed variables $V$, and exact structural equations $F$ showing how each variable is computed from its parents. ([Ch 10](../part2-causal-inference/ch10-counterfactuals-scms-and-discovery.md))
- **Subgame Perfect Equilibrium:** A Nash equilibrium in a sequential game that remains rational at *every* future branch—eliminating empty, non-credible threats. ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Sunk-Cost Fallacy:** Sticking with a bad choice just because you already spent time, money, or effort on it—even though past costs cannot be recovered by any future action. ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))
- **Survivorship Bias:** Drawing conclusions only from the winners who "survived" a filter while forgetting all the invisible failures (like studying bullet holes only on returning airplanes). ([Ch 6](../part2-causal-inference/ch06-correlation-causation-and-ladder.md))
- **SUTVA (Stable Unit Treatment Value Assumption):** Assumes one person's treatment does not spill over and change another person's outcome (no interference), and treatment means the same thing for everyone. ([Ch 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md))

### T

- **Thompson Sampling:** A Bayesian bandit algorithm that randomly draws a plausible success rate from each arm's Beta posterior and plays the arm with the highest draw—naturally balancing exploration and exploitation. ([Ch 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md))
- **Tragedy of the Commons:** A multiplayer dilemma where individuals overusing a shared resource (like fish in a lake or clean air) act in their private short-term interest and accidentally ruin the resource for everyone. ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Transition Matrix ($P$):** The square grid of probabilities in a Markov Chain where entry $P_{ij}$ gives the chance of stepping from state $i$ to state $j$. ([Ch 5](../part1-probability/ch05-limit-laws-markov-and-information.md))

### U

- **Uniform Distribution:** Every outcome in a finite list (Discrete Uniform, like a fair die) or every equal-width interval on $[a, b]$ (Continuous Uniform) has the exact same probability. ([Ch 4](../part1-probability/ch04-essential-distributions.md))
- **Union ($\cup$) & Intersection ($\cap$):** $A \cup B$ means "$A$ OR $B$ (or both)"; $A \cap B$ means "$A$ AND $B$ both happen." ([Ch 1](../part1-probability/ch01-uncertainty-and-counting.md))
- **Upper Confidence Bound (UCB):** A bandit strategy guided by *"optimism under uncertainty"*—adding an exploration bonus $\sqrt{\frac{2\ln N}{n_i}}$ to each arm's observed average. ([Ch 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md))
- **Utility Function ($U(o)$):** A numeric score reflecting how much you genuinely value outcome $o$ (accounting for risk, happiness, time, and trade-offs, not just raw dollars). ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md))

### V

- **Variance ($\operatorname{Var}(X)$):** See *Standard Deviation & Variance*. ([Ch 3](../part1-probability/ch03-random-variables-and-expectation.md))
- **Vickrey (Second-Price) Auction:** A sealed-bid auction where the highest bidder wins and pays the *second-highest* bid—making truthful bidding your best strategy. ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))
- **Von Neumann–Morgenstern (VNM) Axioms:** Four common-sense consistency rules (Completeness, Transitivity, Continuity, Independence) guaranteeing that a rational person's preferences can be represented by maximizing Expected Utility. ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md))

### W

- **Wald Estimator:** The simplest Instrumental Variable formula for a binary instrument $Z$: dividing the instrument's effect on $Y$ by its effect on treatment $X$ to recover LATE. ([Ch 9](../part2-causal-inference/ch09-observational-identification.md))

### Z

- **z-Score:** $z = \frac{x - \mu}{\sigma}$—tells you exactly how many standard deviations a value $x$ sits above or below the mean $\mu$. ([Ch 4](../part1-probability/ch04-essential-distributions.md))

---

Ready to test these tools on real puzzles? Head to the **[33-Problem Mastery Workbook & Worked Solutions](mastery-workbook-and-solutions.md)** or jump back to the **[Table of Contents](../README.md)**!
