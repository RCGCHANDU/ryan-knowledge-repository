# Mastery Workbook & Worked Solutions

> **How to use this workbook without getting overwhelmed:** You do **not** need to finish all 33 problems in one sitting! Try 2 or 3 problems right after you finish a part. Grab scratch paper, write down your own attempt *first*, and then click **`Step-by-Step Solution`** to check every step of your reasoning. Stuck on a formula? Peek at the [Glossary & Visual Cheat Sheets](glossary-and-cheat-sheet.md).

**Difficulty Legend:**
- **`[Warm-Up]`** — Core concepts, clean numbers, great for building confidence.
- **`[Thinker]`** — Classic twists, multi-step reasoning, or paradox-busting.
- **`[Boss Level]`** — Deep synthesis problems that tie multiple tools together.

**Quick Jump:** [Part I: Probability (1–10)](#part-i-probability-theory-problems-110) · [Part II: Causal Inference (11–20)](#part-ii-causal-inference-problems-1120) · [Part III: Decision Theory (21–30)](#part-iii-decision-theory-problems-2130) · [Part IV: Grand Synthesis Capstones (31–33)](#part-iv-grand-synthesis-capstones-problems-3133)

---

## Part I: Probability Theory (Problems 1–10)

### Problem 1 `[Warm-Up]` — School Clubs & Inclusion–Exclusion
*Review: [Chapter 1](../part1-probability/ch01-uncertainty-and-counting.md)*

At Ryan's middle school, there are **$120$** seventh graders. **$45$** are in the Coding Club ($C$), **$35$** are in the Robotics Club ($R$), and **$15$** are in *both* clubs. If you pick one seventh grader completely at random:
1. What is the probability they are in **at least one** of the two clubs ($P(C \cup R)$)?
2. What is the probability they are in **neither** club ($P((C \cup R)^c)$)?

<details><summary>Step-by-Step Solution</summary>

1. **Use the Inclusion–Exclusion Principle** so we do not double-count the $15$ students who belong to both clubs:
   $$|C \cup R| = |C| + |R| - |C \cap R| = 45 + 35 - 15 = 65\text{ students}$$
   Dividing by all $120$ students:
   $$P(C \cup R) = \frac{65}{120} = \frac{13}{24} \approx 0.5417 \quad (54.17\%)$$

2. **Use the Complement Rule** to find "neither club":
   $$P((C \cup R)^c) = 1 - P(C \cup R) = 1 - \frac{13}{24} = \frac{11}{24} \approx 0.4583 \quad (45.83\%)$$
   *(Check: $120 - 65 = 55$ students in neither club, and $55/120 = 11/24$.)*

</details>

---

### Problem 2 `[Warm-Up]` — Science Team Lineups & Shared Birth Months
*Review: [Chapter 1](../part1-probability/ch01-uncertainty-and-counting.md)*

1. A teacher chooses **$3$ students** from a group of **$8$ volunteers** for a science competition. How many different teams are possible if:
   - (a) all three teammates share the same general role (order does **not** matter)?
   - (b) the three students are assigned three distinct roles: Captain, Scribe, and Presenter (order **does** matter)?
2. Suppose **$4$ friends** meet at camp (assuming all $12$ birth months are equally likely and independent). What is the exact probability that **at least two** of the $4$ friends share the same birth month?

<details><summary>Step-by-Step Solution</summary>

1. **Combinations vs. Permutations:**
   - (a) Order does not matter $\implies$ **Combinations**:
     $$\binom{8}{3} = \frac{8!}{3!\,5!} = \frac{8 \times 7 \times 6}{3 \times 2 \times 1} = \mathbf{56\text{ teams}}$$
   - (b) Order matters $\implies$ **Permutations**:
     $$P(8, 3) = 8 \times 7 \times 6 = \mathbf{336\text{ role assignments}}$$
     *(Notice $336 = 56 \times 3!$, because each unordered team of 3 can be assigned to the 3 roles in $3! = 6$ ways!)*

2. **Birthday-Paradox Complement Trick:**
   It is much easier to compute $P(\text{all 4 have DIFFERENT birth months})$ first:
   - Friend 1 can have any of the $12$ months: $\frac{12}{12}$.
   - Friend 2 must avoid Friend 1's month: $\frac{11}{12}$.
   - Friend 3 must avoid the first two: $\frac{10}{12}$.
   - Friend 4 must avoid the first three: $\frac{9}{12}$.
   $$P(\text{all different}) = \frac{12 \times 11 \times 10 \times 9}{12^4} = \frac{11{,}880}{20{,}736} = \frac{55}{96} \approx 0.5729$$
   Now take the complement:
   $$P(\text{at least one shared month}) = 1 - \frac{55}{96} = \frac{41}{96} \approx \mathbf{0.4271} \quad (42.71\%)$$

</details>

---

### Problem 3 `[Thinker]` — The Bike-Locker Sensor (Bayes' Theorem Two Ways)
*Review: [Chapter 2](../part1-probability/ch02-conditional-and-bayes.md)*

A school installs smart lock sensors on bike racks to alert students if someone tampers with a lock.
- On a typical day, **$2\%$** of parked bikes actually experience tampering ($T$).
- When tampering really happens, the sensor triggers an alert ($A$) **$95\%$** of the time: $P(A \mid T) = 0.95$.
- When no tampering happens ($T^c$), wind or bumping still triggers a false alarm **$5\%$** of the time: $P(A \mid T^c) = 0.05$.

Your phone buzzes with an alert ($A$). Compute **$P(T \mid A)$** using **both** (1) a $1{,}000$-bike natural frequency table and (2) the Odds & Bayes Factor method.

<details><summary>Step-by-Step Solution</summary>

1. **Natural Frequencies (out of $1{,}000$ parked bikes):**
   - Bikes actually tampered with ($2\%$): $1{,}000 \times 0.02 = 20$ bikes.
     - True alerts: $20 \times 0.95 = \mathbf{19}$
     - Missed tampering: $20 \times 0.05 = 1$
   - Bikes *not* tampered with ($98\%$): $1{,}000 \times 0.98 = 980$ bikes.
     - False alarms: $980 \times 0.05 = \mathbf{49}$
     - Quiet (correct): $980 \times 0.95 = 931$
   - Total alerts $= 19 + 49 = 68$.
   $$P(T \mid A) = \frac{19}{68} \approx \mathbf{0.2794} \quad (27.94\%)$$

2. **Odds & Bayes Factor Check:**
   - Prior odds $= \frac{P(T)}{P(T^c)} = \frac{0.02}{0.98} = \frac{1}{49}$.
   - Bayes Factor $= \frac{P(A \mid T)}{P(A \mid T^c)} = \frac{0.95}{0.05} = 19$.
   - Posterior odds $= \frac{1}{49} \times 19 = \frac{19}{49}$.
   - Convert odds $19 : 49$ back to probability: $\frac{19}{19 + 49} = \frac{19}{68} \approx \mathbf{27.94\%}$!

*(Base-rate lesson: even with a $95\%$-accurate sensor, more than $72\%$ of alerts are false alarms because real tampering is rare!)*

</details>

---

### Problem 4 `[Thinker]` — Independence vs. Mutually Exclusive
*Review: [Chapter 2](../part1-probability/ch02-conditional-and-bayes.md)*

You roll two fair 6-sided dice (one red, one blue). Define two events:
- $A$: "The red die lands on an even number ($\{2, 4, 6\}$)."
- $B$: "The sum of the two dice is $7$."

1. Are $A$ and $B$ **independent**? Prove your answer with exact probabilities.
2. Suppose two *different* events $C$ and $D$ both have positive probabilities ($P(C) > 0$, $P(D) > 0$) and are **mutually exclusive** ($C \cap D = \emptyset$). Can $C$ and $D$ ever be independent? Explain in two clean sentences.

<details><summary>Step-by-Step Solution</summary>

1. **Test for Independence ($P(A \cap B) \stackrel{?}{=} P(A)P(B)$):**
   There are $6 \times 6 = 36$ equally likely ordered pairs `(red, blue)`.
   - $P(A) = \frac{18}{36} = \frac{1}{2}$ (red die is $2, 4,$ or $6$).
   - The pairs summing to $7$ are $\{(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)\}$, so $P(B) = \frac{6}{36} = \frac{1}{6}$.
   - The overlap $A \cap B$ ("red is even AND sum is 7") is $\{(2,5), (4,3), (6,1)\}$, so $P(A \cap B) = \frac{3}{36} = \frac{1}{12}$.
   - Multiply: $P(A)P(B) = \frac{1}{2} \times \frac{1}{6} = \frac{1}{12} = P(A \cap B)$!
   - **Verdict:** **Yes, $A$ and $B$ are independent!** Knowing the red die is even does not change the $1/6$ chance that the sum equals $7$.

2. **Can mutually exclusive non-empty events be independent?**
   **Never!** If $C$ and $D$ are mutually exclusive, $P(C \cap D) = 0$; yet since $P(C) > 0$ and $P(D) > 0$, their product $P(C)P(D) > 0 \ne 0$. Intuitively, if $C$ happens, you become $100\%$ sure $D$ *did not* happen—maximum possible dependence!

</details>

---

### Problem 5 `[Warm-Up]` — Arcade Spinner Spread & The Backpack Mix-Up
*Review: [Chapter 3](../part1-probability/ch03-random-variables-and-expectation.md)*

1. An arcade spinner has 5 equal wedges: three say **$0$ points**, one says **$5$ points**, and one says **$10$ points**. Let $X$ be your score on one spin. Compute **$\mathbb{E}[X]$**, **$\operatorname{Var}(X)$**, and **$\sigma_X$**.
2. Five friends toss their identical backpacks into a pile, and later each friend grabs one backpack completely at random (without replacement). What is the **expected number of friends** who end up holding their *own* backpack?

<details><summary>Step-by-Step Solution</summary>

1. **Spinner Mean, Variance, and Standard Deviation:**
   Probabilities: $P(X=0) = \frac{3}{5} = 0.6$, $P(X=5) = \frac{1}{5} = 0.2$, $P(X=10) = \frac{1}{5} = 0.2$.
   - Expected Value:
     $$\mathbb{E}[X] = 0(0.6) + 5(0.2) + 10(0.2) = 0 + 1 + 2 = \mathbf{3\text{ points}}$$
   - Variance (using $\mathbb{E}[(X - \mu)^2]$):
     $$\operatorname{Var}(X) = 0.6(0 - 3)^2 + 0.2(5 - 3)^2 + 0.2(10 - 3)^2 = 0.6(9) + 0.2(4) + 0.2(49) = 5.4 + 0.8 + 9.8 = \mathbf{16}$$
     *(Shortcut check: $\mathbb{E}[X^2] = 0(0.6) + 25(0.2) + 100(0.2) = 25$, so $\operatorname{Var}(X) = 25 - 3^2 = 16$.)*
   - Standard Deviation:
     $$\sigma_X = \sqrt{16} = \mathbf{4\text{ points}}$$

2. **Backpack Mix-Up (Linearity of Expectation Magic!):**
   Define indicator random variables $I_1, I_2, I_3, I_4, I_5$, where $I_k = 1$ if Friend $k$ grabs their own backpack and $0$ otherwise.
   - Total matches: $M = I_1 + I_2 + I_3 + I_4 + I_5$.
   - By symmetry, each friend has a $\frac{1}{5}$ chance of grabbing their own bag, so $\mathbb{E}[I_k] = \frac{1}{5}$.
   - Even though the $I_k$'s are **dependent** (if 4 people grab their own bags, the 5th must too!), **Linearity of Expectation always holds**:
     $$\mathbb{E}[M] = \mathbb{E}[I_1] + \mathbb{E}[I_2] + \mathbb{E}[I_3] + \mathbb{E}[I_4] + \mathbb{E}[I_5] = 5 \times \frac{1}{5} = \mathbf{1\text{ friend}}$$
   *(Fun fact: this answer is $1$ whether there are $5$ friends or $5{,}000$ friends!)*

</details>

---

### Problem 6 `[Thinker]` — Die-Then-Coins & Measuring Covariance
*Review: [Chapter 3](../part1-probability/ch03-random-variables-and-expectation.md)*

1. You roll one fair 6-sided die to get a number $D \in \{1, 2, 3, 4, 5, 6\}$, and then you flip $D$ fair coins. Let $H$ be the total number of heads. Use the **Law of Total Expectation** to find $\mathbb{E}[H]$.
2. A mini experiment has just **3 equally likely** pairs of values $(X, Y)$: $(1, 2)$, $(2, 5)$, and $(3, 5)$. Compute **$\operatorname{Cov}(X, Y)$** and the correlation **$\rho_{X, Y}$**.

<details><summary>Step-by-Step Solution</summary>

1. **Law of Total Expectation (Tower Property):**
   - Given that you rolled $D = d$, flipping $d$ fair coins yields an expected $\mathbb{E}[H \mid D = d] = 0.5\,d$ heads.
   - Therefore $\mathbb{E}[H \mid D] = 0.5\,D$.
   - Now take the expectation over $D$ (for a fair 6-sided die, $\mathbb{E}[D] = \frac{1+2+3+4+5+6}{6} = 3.5$):
     $$\mathbb{E}[H] = \mathbb{E}\big[\mathbb{E}[H \mid D]\big] = \mathbb{E}[0.5\,D] = 0.5 \times 3.5 = \mathbf{1.75\text{ heads}}$$

2. **Covariance and Correlation:**
   - Means:
     $$\mathbb{E}[X] = \frac{1 + 2 + 3}{3} = 2, \qquad \mathbb{E}[Y] = \frac{2 + 5 + 5}{3} = 4$$
   - Mean of product:
     $$\mathbb{E}[XY] = \frac{(1)(2) + (2)(5) + (3)(5)}{3} = \frac{2 + 10 + 15}{3} = \frac{27}{3} = 9$$
   - Covariance:
     $$\operatorname{Cov}(X, Y) = \mathbb{E}[XY] - \mathbb{E}[X]\mathbb{E}[Y] = 9 - (2)(4) = \mathbf{1}$$
   - Variances:
     $$\operatorname{Var}(X) = \frac{(1-2)^2 + (2-2)^2 + (3-2)^2}{3} = \frac{2}{3}, \qquad \operatorname{Var}(Y) = \frac{(2-4)^2 + (5-4)^2 + (5-4)^2}{3} = \frac{6}{3} = 2$$
   - Correlation:
     $$\rho_{X, Y} = \frac{\operatorname{Cov}(X, Y)}{\sqrt{\operatorname{Var}(X)\,\operatorname{Var}(Y)}} = \frac{1}{\sqrt{\frac{2}{3} \times 2}} = \frac{1}{\sqrt{\frac{4}{3}}} = \frac{\sqrt{3}}{2} \approx \mathbf{0.8660}$$

</details>

---

### Problem 7 `[Thinker]` — Free-Throw Streaks (Binomial & Geometric)
*Review: [Chapter 4](../part1-probability/ch04-essential-distributions.md)*

A basketball player makes each free throw independently with probability **$p = 0.70$**.
1. **Binomial:** If she shoots **$4$ free throws**, what is the exact probability she makes **at least $3$** of them?
2. **Geometric:** If she keeps shooting until she makes her **very first basket**, (a) what is the probability her first make happens on **shot #3**? (b) How many shots does she expect to take in total?

<details><summary>Step-by-Step Solution</summary>

1. **Binomial ($n = 4, p = 0.70$):**
   "At least $3$" means $X = 3$ or $X = 4$:
   - $P(X = 3) = \binom{4}{3}(0.70)^3(0.30)^1 = 4 \times 0.343 \times 0.30 = 0.4116$
   - $P(X = 4) = \binom{4}{4}(0.70)^4(0.30)^0 = 1 \times 0.2401 = 0.2401$
   - Sum:
     $$P(X \ge 3) = 0.4116 + 0.2401 = \mathbf{0.6517} \quad (65.17\%)$$

2. **Geometric ($p = 0.70$):**
   - (a) First make on shot #3 means *Miss, Miss, Make*:
     $$P(T = 3) = (0.30)^2(0.70) = 0.09 \times 0.70 = \mathbf{0.0630} \quad (6.30\%)$$
   - (b) Expected trials until first success:
     $$\mathbb{E}[T] = \frac{1}{p} = \frac{1}{0.70} = \frac{10}{7} \approx \mathbf{1.43\text{ shots}}$$

</details>

---

### Problem 8 `[Thinker]` — Library Book-Drop (Poisson) & Quiz Bell Curve (Normal)
*Review: [Chapter 4](../part1-probability/ch04-essential-distributions.md)*

1. **Poisson:** Books arrive independently at a school library return bin at an average rate of **$\lambda = 3$ books per hour**. Compute $P(X = 0)$ and $P(X \ge 2)$ during a random 1-hour period (use $e^{-3} \approx 0.0498$).
2. **Normal:** District science quiz scores follow $\mathcal{N}(75, 8^2)$ (mean $\mu = 75$, standard deviation $\sigma = 8$). Ryan scores **$91$**. What is his **z-score**, and using the **68–95–99.7 rule**, roughly what percentage of students scored *higher* than Ryan?

<details><summary>Step-by-Step Solution</summary>

1. **Poisson ($\lambda = 3$):**
   Recall $P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}$.
   - $P(X = 0) = \frac{3^0 e^{-3}}{0!} = e^{-3} \approx \mathbf{0.0498}$ ($4.98\%$).
   - $P(X = 1) = \frac{3^1 e^{-3}}{1!} = 3e^{-3} \approx 0.1494$ ($14.94\%$).
   - Using the complement:
     $$P(X \ge 2) = 1 - P(X = 0) - P(X = 1) = 1 - 4e^{-3} \approx 1 - 0.1991 = \mathbf{0.8009} \quad (80.09\%)$$

2. **Normal z-Score and 68–95–99.7 Rule:**
   - z-score:
     $$z = \frac{91 - 75}{8} = \frac{16}{8} = \mathbf{+2.0}$$
   - Ryan scored exactly **$2$ standard deviations above the mean**.
   - By the 68–95–99.7 rule, about **$95\%$** of scores fall between $-2\sigma$ and $+2\sigma$, leaving $5\%$ split evenly across the two outer tails.
   - Therefore, roughly **$\frac{5\%}{2} = \mathbf{2.5\%}$** of students scored above $91$ *(the exact Normal tail probability is $2.28\%$)*.

</details>

---

### Problem 9 `[Boss Level]` — Central Limit Theorem & Beta–Binomial Updating
*Review: [Chapter 5](../part1-probability/ch05-limit-laws-markov-and-information.md)*

1. **Central Limit Theorem:** In a video game, scores on individual runs have mean **$\mu = 50$** and standard deviation **$\sigma = 16$** (even though the score shape is skewed). You play **$n = 64$** independent runs and compute your average score $\bar{X}_{64}$.
   - What is the **Standard Error** of $\bar{X}_{64}$?
   - Approximately what is $P(\bar{X}_{64} > 54)$?
2. **Bayesian Beta–Binomial Update:** You find a mysterious bent coin and start with a completely flat uniform prior over its heads probability: $p \sim \text{Beta}(1, 1)$. You flip it $10$ times and observe **$7$ heads and $3$ tails**. What is your exact **posterior Beta distribution**, and what is your **updated posterior mean** estimate for $p$?

<details><summary>Step-by-Step Solution</summary>

1. **Central Limit Theorem:**
   - Standard Error of the sample mean:
     $$\text{SE} = \frac{\sigma}{\sqrt{n}} = \frac{16}{\sqrt{64}} = \frac{16}{8} = \mathbf{2}$$
   - By the CLT, $\bar{X}_{64} \approx \mathcal{N}(50, 2^2)$.
   - Convert $54$ to a z-score:
     $$z = \frac{54 - 50}{2} = +2.0$$
   - Using the 68–95–99.7 rule, $P(\bar{X}_{64} > 54) \approx \mathbf{2.5\%}$ *(exact Normal tail: $2.28\%$)*.

2. **Beta–Binomial Update:**
   - Prior: $\text{Beta}(\alpha = 1, \beta = 1)$.
   - Data: $k = 7$ heads, $n - k = 3$ tails.
   - Posterior: $\text{Beta}(\alpha + k,\; \beta + n - k) = \mathbf{\text{Beta}(8, 4)}$.
   - Posterior mean:
     $$\mathbb{E}[p \mid \text{data}] = \frac{\alpha'}{\alpha' + \beta'} = \frac{8}{8 + 4} = \frac{8}{12} = \frac{2}{3} \approx \mathbf{66.67\%}$$
   *(Notice how Bayesian updating gently pulls the raw $7/10 = 70\%$ sample rate slightly toward $50\%$ because of the uniform prior—protecting against overreacting to small samples!)*

</details>

---

### Problem 10 `[Boss Level]` — Weather Markov Chain & Shannon Entropy
*Review: [Chapter 5](../part1-probability/ch05-limit-laws-markov-and-information.md)*

1. **Markov Chain Stationary Distribution:** On an island, every day is either **Sunny ($S$)** or **Rainy ($R$)**:
   - If today is Sunny, tomorrow is Sunny with probability $0.8$ and Rainy with probability $0.2$.
   - If today is Rainy, tomorrow is Sunny with probability $0.4$ and Rainy with probability $0.6$.
   Find the exact long-run **stationary distribution** $(\pi_S, \pi_R)$.
2. **Information Theory:** Compare a fair coin $Q = (0.50, 0.50)$ with a biased coin $P = (0.75, 0.25)$.
   - Compute the **Shannon Entropy** $H(P)$ in bits (use $\log_2(0.75) \approx -0.41504$ and $\log_2(0.25) = -2$).
   - Compute the **KL Divergence** $D_{\text{KL}}(P \| Q)$ measuring the extra bits wasted per flip if you use a fair-coin code (1 bit per flip) on the biased coin.

<details><summary>Step-by-Step Solution</summary>

1. **Stationary Distribution ($\pi P = \pi$):**
   In steady state, the probability of landing on Sunny tomorrow must equal $\pi_S$:
   $$\pi_S = 0.8\,\pi_S + 0.4\,\pi_R$$
   Subtract $0.8\,\pi_S$ from both sides:
   $$0.2\,\pi_S = 0.4\,\pi_R \implies \pi_S = 2\,\pi_R$$
   Since $\pi_S + \pi_R = 1$:
   $$2\pi_R + \pi_R = 1 \implies 3\pi_R = 1 \implies \pi_R = \mathbf{\frac{1}{3}}, \qquad \pi_S = \mathbf{\frac{2}{3}}$$
   *(Check: $0.8(\frac{2}{3}) + 0.4(\frac{1}{3}) = \frac{1.6 + 0.4}{3} = \frac{2}{3}$. Exact!)*

2. **Shannon Entropy and KL Divergence:**
   - Fair coin entropy: $H(Q) = -\big(0.5\log_2(0.5) + 0.5\log_2(0.5)\big) = 1.0000\text{ bit}$.
   - Biased coin entropy:
     $$H(P) = -\big(0.75\log_2(0.75) + 0.25\log_2(0.25)\big) \approx -\big(0.75(-0.41504) + 0.25(-2)\big) = -(-0.31128 - 0.50000) \approx \mathbf{0.8113\text{ bits}}$$
     *(Less surprise than a fair coin because Heads happens $75\%$ of the time!)*
   - KL Divergence $D_{\text{KL}}(P \| Q)$:
     $$D_{\text{KL}}(P \| Q) = 0.75\log_2\!\left(\frac{0.75}{0.50}\right) + 0.25\log_2\!\left(\frac{0.25}{0.50}\right) = 0.75\log_2(1.5) + 0.25\log_2(0.5)$$
     Since $\log_2(1.5) \approx 0.58496$ and $\log_2(0.5) = -1$:
     $$D_{\text{KL}}(P \| Q) \approx 0.75(0.58496) + 0.25(-1) = 0.43872 - 0.25000 \approx \mathbf{0.1887\text{ bits}}$$
   - *(Notice the gorgeous check: Cross-Entropy $= H(P) + D_{\text{KL}}(P \| Q) = 0.8113 + 0.1887 = 1.0000\text{ bit}$—exactly the 1 bit per flip spent by the fair-coin code!)*

</details>

---

## Part II: Causal Inference (Problems 11–20)

### Problem 11 `[Warm-Up]` — Climbing the Ladder & Spotting the Confounder
*Review: [Chapter 6](../part2-causal-inference/ch06-correlation-causation-and-ladder.md)*

1. Classify each of the following three questions onto Judea Pearl's **3-Rung Ladder of Causation** (*Rung 1: Seeing*, *Rung 2: Doing*, or *Rung 3: Imagining*):
   - (a) *"What happens to average test scores if our school gives every student a free math-flashcard app?"*
   - (b) *"Maya used the flashcard app and got an A; would she still have gotten an A if she had NOT used it?"*
   - (c) *"Among students who currently own the flashcard app, what percentage got an A?"*
2. City records show a strong positive correlation: **the more fire trucks sent to a house fire, the larger the dollar damage to the house.** Does sending fire trucks *cause* damage? Identify the true **confounder** and draw the 3-node Fork.

<details><summary>Step-by-Step Solution</summary>

1. **Ladder of Causation:**
   - (a) **Rung 2 — Doing (Intervention):** $P(\text{Score} \mid \operatorname{do}(\text{App} = 1))$. We are actively changing the world.
   - (b) **Rung 3 — Imagining (Counterfactual):** $P(\text{A}_{\text{App}=0} \mid \text{App}=1, \text{A})$. We are rewinding history for one specific person.
   - (c) **Rung 1 — Seeing (Association):** $P(\text{A} \mid \text{App} = 1)$. Pure passive observation of existing data.

2. **Fire Trucks & Damage:**
   No—fire trucks fight damage, they don't cause it! The hidden **confounder** is the **Initial Size of the Fire ($Z$)**. Bigger fires cause *both* more fire trucks to be dispatched AND much larger damage:
   $$\text{Fire Trucks } (X) \;\longleftarrow\; \text{Size of Fire } (Z) \;\longrightarrow\; \text{Dollar Damage } (Y)$$

</details>

---

### Problem 12 `[Thinker]` — Simpson's Paradox at Basketball Camp
*Review: [Chapter 6](../part2-causal-inference/ch06-correlation-causation-and-ladder.md)*

A summer basketball camp tracks free-throw shooting percentages for **$200$ players**, half of whom attended an optional **Free-Throw Clinic ($T=1$)** and half who did not ($T=0$):

| Skill Group ($Z$) | Attended Clinic ($T = 1$) | No Clinic ($T = 0$) |
| :--- | :---: | :---: |
| **Beginners** ($100$ players) | $48 / 80$ made | $10 / 20$ made |
| **Varsity** ($100$ players) | $18 / 20$ made | $64 / 80$ made |

1. Compute the Clinic vs. No-Clinic shooting percentage inside **Beginners** and inside **Varsity**. Who wins in each group?
2. Now combine all $200$ players into a single total for Clinic vs. No-Clinic. What happens—and *why*?

<details><summary>Step-by-Step Solution</summary>

1. **Inside Each Skill Group:**
   - **Beginners:** Clinic $= \frac{48}{80} = \mathbf{60\%}$; No Clinic $= \frac{10}{20} = \mathbf{50\%}$. **Clinic wins by $+10$ percentage points!**
   - **Varsity:** Clinic $= \frac{18}{20} = \mathbf{90\%}$; No Clinic $= \frac{64}{80} = \mathbf{80\%}$. **Clinic ALSO wins by $+10$ percentage points!**

2. **Combined Totals (The Reversal!):**
   - **Clinic overall:** $\frac{48 + 18}{80 + 20} = \frac{66}{100} = \mathbf{66\%}$.
   - **No Clinic overall:** $\frac{10 + 64}{20 + 80} = \frac{74}{100} = \mathbf{74\%}$.
   - **Reversal:** Overall, the Clinic looks **$8$ percentage points WORSE** ($66\%$ vs. $74\%$), even though it helped every single subgroup by $+10\%$!
   - **Why (Confounding):** Skill Level ($Z$) is a confounder ($T \leftarrow Z \to Y$). Beginners signed up for the clinic at $4\times$ the rate of Varsity players ($80$ vs. $20$), dragging the Clinic's raw combined average down toward Beginner accuracy while the No-Clinic average was mostly Varsity shooters!

</details>

---

### Problem 13 `[Warm-Up]` — Good Controls vs. Bad Controls on a DAG
*Review: [Chapter 7](../part2-causal-inference/ch07-causal-graphs-and-d-separation.md)*

Consider this causal DAG where we want to estimate the **total causal effect** of **Extra Sleep ($X$)** on **Exam Score ($Y$)**:

```mermaid
flowchart LR
    Z["Prior Study Habits (Z)"] --> X["Extra Sleep (X)"]
    Z --> Y["Exam Score (Y)"]
    X --> M["Morning Alertness (M)"]
    M --> Y
    X --> C["Happy Mood After Exam (C)"]
    Y --> C
```

1. List all three paths connecting $X$ and $Y$, and name the junction type at each middle node ($Z$, $M$, and $C$).
2. For each of the three nodes ($Z$, $M$, $C$), state clearly whether you **SHOULD** or **MUST NOT** control for it when estimating the total effect of $X$ on $Y$—and why.

<details><summary>Step-by-Step Solution</summary>

1. **The Three Paths Between $X$ and $Y$:**
   - $X \leftarrow Z \to Y$: **Fork** (backdoor confounding path).
   - $X \to M \to Y$: **Chain** (causal pathway through mediator $M$).
   - $X \to C \leftarrow Y$: **Collider** (blocked naturally!).

2. **Control Verdict:**
   - **Control for $Z$ (GOOD control):** $Z$ is a confounder at a Fork. Conditioning on $Z$ closes the spurious backdoor path $X \leftarrow Z \to Y$.
   - **Do NOT control for $M$ (BAD control — Overcontrol Bias):** $M$ is a mediator on the causal Chain $X \to M \to Y$. Controlling for Morning Alertness would block the very causal mechanism by which Extra Sleep helps your Exam Score!
   - **Do NOT control for $C$ (BAD control — Collider Bias):** $C$ is a Collider ($X \to C \leftarrow Y$). It is *already blocked* when left alone; controlling for it would **open** a fake non-causal correlation between $X$ and $Y$!

</details>

---

### Problem 14 `[Thinker]` — Berkson's Paradox & M-Bias
*Review: [Chapter 6](../part2-causal-inference/ch06-correlation-causation-and-ladder.md), [Chapter 7](../part2-causal-inference/ch07-causal-graphs-and-d-separation.md)*

1. **Berkson's Paradox (Numerical Proof):** In a school of **$400$ students**, half have **High Math** ($M=1$) and half have **High Music** ($U=1$), and the two talents are completely **independent**—so exactly **$100$ students** fall into each of the 4 combinations `(High/Low Math, High/Low Music)`. An Honors Camp admits every student who has **High Math OR High Music (or both)**.
   - Compute $P(\text{High Music} \mid \text{High Math})$ and $P(\text{High Music} \mid \text{Low Math})$ across the **whole school**.
   - Now compute those exact same two conditional probabilities **only among the $300$ admitted students**. What illusion just appeared?
2. **M-Bias Check:** Suppose a DAG has two unmeasured variables $U_1, U_2$ and one observed pre-treatment variable $M$:
   $$X \leftarrow U_1 \to M \leftarrow U_2 \to Y \qquad (\text{plus } X \to Y)$$
   Should you control for $M$ because it happened *before* $X$?

<details><summary>Step-by-Step Solution</summary>

1. **Berkson's Paradox Calculations:**
   - **Whole School ($400$ students):**
     - Among the $200$ High-Math students, $100$ have High Music $\implies P(\text{High Music} \mid \text{High Math}) = \frac{100}{200} = \mathbf{50\%}$.
     - Among the $200$ Low-Math students, $100$ have High Music $\implies P(\text{High Music} \mid \text{Low Math}) = \frac{100}{200} = \mathbf{50\%}$.
     - Perfectly independent!
   - **Admitted Honors Camp Students ($300$ students — excludes the $100$ Low-Math, Low-Music students):**
     - Among the $200$ admitted High-Math students, $100$ have High Music $\implies P(\text{High Music} \mid \text{High Math, Admitted}) = \frac{100}{200} = \mathbf{50\%}$.
     - Among the $100$ admitted Low-Math students, **all $100$** must have High Music (otherwise they wouldn't have gotten in!) $\implies P(\text{High Music} \mid \text{Low Math, Admitted}) = \frac{100}{100} = \mathbf{100\%}$!
   - **Illusion:** Conditioning on the collider **Admitted** ($M \to \text{Admitted} \leftarrow U$) created a massive fake *negative* correlation between Math and Music!

2. **M-Bias Verdict:**
   **No! Do NOT control for $M$!** Even though $M$ occurred before $X$, $M$ is a **Collider** on the path $X \leftarrow U_1 \to M \leftarrow U_2 \to Y$. Leaving $M$ unconditioned keeps that backdoor path safely **blocked** (zero bias!). Controlling for $M$ opens the collider and injects fresh confounding bias!

</details>

---

### Problem 15 `[Warm-Up]` — Potential Outcomes, ATE, ATT & Selection Bias
*Review: [Chapter 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md)*

Suppose we have godlike knowledge of both potential test scores—$Y_i(1)$ with extra tutoring and $Y_i(0)$ without—for **$6$ students**:

| Student | $Y_i(0)$ (No Tutoring) | $Y_i(1)$ (Tutoring) | Actually Signed Up? ($T_i$) |
| :---: | :---: | :---: | :---: |
| 1 | $70$ | $78$ | $0$ |
| 2 | $72$ | $80$ | $0$ |
| 3 | $74$ | $82$ | $0$ |
| 4 | $82$ | $86$ | $1$ |
| 5 | $86$ | $90$ | $1$ |
| 6 | $90$ | $94$ | $1$ |

1. Compute each student's **Individual Treatment Effect ($\text{ITE}_i$)**, the true **ATE** across all 6 students, and the **ATT** (average effect among the 3 students who actually took tutoring).
2. In real life, we only observe $Y_i(1)$ for Students 4–6 and $Y_i(0)$ for Students 1–3. Compute the **naive observed difference** $\bar{Y}_{T=1} - \bar{Y}_{T=0}$, and verify the exact identity $\text{Naive Difference} = \text{ATT} + \text{Selection Bias}$!

<details><summary>Step-by-Step Solution</summary>

1. **ITEs, ATE, and ATT:**
   - $\text{ITE}_i = Y_i(1) - Y_i(0)$:
     - Students 1, 2, 3: $78-70 = \mathbf{+8}$, $80-72 = \mathbf{+8}$, $82-74 = \mathbf{+8}$.
     - Students 4, 5, 6: $86-82 = \mathbf{+4}$, $90-86 = \mathbf{+4}$, $94-90 = \mathbf{+4}$.
   - **ATE (all 6 students):**
     $$\text{ATE} = \frac{8 + 8 + 8 + 4 + 4 + 4}{6} = \frac{36}{6} = \mathbf{+6\text{ points}}$$
   - **ATT (only treated Students 4, 5, 6):**
     $$\text{ATT} = \frac{4 + 4 + 4}{3} = \mathbf{+4\text{ points}}$$

2. **Naive Observed Difference & Selection Bias Decomposition:**
   - Observed mean for treated ($T=1$, Students 4–6): $\frac{86 + 90 + 94}{3} = 90$.
   - Observed mean for untreated ($T=0$, Students 1–3): $\frac{70 + 72 + 74}{3} = 72$.
   - **Naive Difference:** $90 - 72 = \mathbf{+18\text{ points}}$ *(massively exaggerated!)*.
   - **Selection Bias:** $\mathbb{E}[Y(0) \mid T=1] - \mathbb{E}[Y(0) \mid T=0] = \frac{82 + 86 + 90}{3} - \frac{70 + 72 + 74}{3} = 86 - 72 = \mathbf{+14\text{ points}}$ *(because already-high scorers signed up!)*.
   - **Exact Check:** $\text{ATT}\,(+4) + \text{Selection Bias}\,(+14) = \mathbf{+18} = \text{Naive Difference}$!

</details>

---

### Problem 16 `[Thinker]` — RCT Non-Compliance & Intention-to-Treat (ITT)
*Review: [Chapter 8](../part2-causal-inference/ch08-potential-outcomes-and-experiments.md)*

A school runs a randomized experiment offering a Saturday Math Workshop: **$200$ students** are randomly invited ($Z = 1$) and **$200$ students** are placed in the Control group ($Z = 0$).
- Among the $200$ invited students, only **$75\%$ ($150$ students)** actually attend; the other $50$ skip it.
- None of the Control students can attend ($0\%$ attendance).
- At the end of the term, the average test score of all $200$ invited students is **$83$**, and the average score of all $200$ Control students is **$77$**.

1. Compute the **Intention-to-Treat (ITT)** causal effect of being invited to the workshop.
2. A student suggests: *"Why not delete the $50$ no-shows from the invited group and compare the $150$ attendees directly against the $200$ Control students?"* Explain why that breaks the experiment!

<details><summary>Step-by-Step Solution</summary>

1. **Intention-to-Treat (ITT) Effect:**
   Compare the entire randomly assigned group $Z = 1$ against the entire Control group $Z = 0$ without dropping anyone:
   $$\text{ITT} = \bar{Y}_{Z=1} - \bar{Y}_{Z=0} = 83 - 77 = \mathbf{+6\text{ points}}$$
   *(Bonus preview from Ch 9: assuming the invitation only affects scores through actual attendance, the Wald/IV causal effect on compliers is $\text{LATE} = \frac{6}{0.75} = +8\text{ points}$!)*

2. **Why dropping the $50$ no-shows breaks randomization:**
   The $150$ students who chose to show up on a Saturday morning are probably more motivated than the $50$ who skipped—whereas the Control group still contains *both* motivated and unmotivated students! Dropping no-shows compares "motivated-only" against "everyone," re-introducing **selection bias** and destroying the balance randomization worked so hard to create!

</details>

---

### Problem 17 `[Thinker]` — Backdoor Adjustment from Scratch
*Review: [Chapter 9](../part2-causal-inference/ch09-observational-identification.md)*

Suppose a binary confounder $Z$ ($Z \to X$, $Z \to Y$, $X \to Y$) splits $1{,}000$ students into $400$ with $Z = 0$ ($P(Z=0)=0.40$) and $600$ with $Z = 1$ ($P(Z=1)=0.60$). Here are the observed success counts ($Y = 1$):
- When **$Z = 0$** ($400$ students):
  - Treated ($X = 1$): $80 / 100$ succeeded ($80\%$).
  - Untreated ($X = 0$): $180 / 300$ succeeded ($60\%$).
- When **$Z = 1$** ($600$ students):
  - Treated ($X = 1$): $160 / 400$ succeeded ($40\%$).
  - Untreated ($X = 0$): $40 / 200$ succeeded ($20\%$).

1. Compute the **naive observational difference** $P(Y=1 \mid X=1) - P(Y=1 \mid X=0)$.
2. Compute the true causal effect **$P(Y=1 \mid \operatorname{do}(X=1)) - P(Y=1 \mid \operatorname{do}(X=0))$** using the **Backdoor Adjustment formula**.

<details><summary>Step-by-Step Solution</summary>

1. **Naive Observational Difference (Ignoring $Z$):**
   - Total treated ($X=1$): $100 + 400 = 500$ students; successes $= 80 + 160 = 240 \implies P(Y=1 \mid X=1) = \frac{240}{500} = \mathbf{48\%}$.
   - Total untreated ($X=0$): $300 + 200 = 500$ students; successes $= 180 + 40 = 220 \implies P(Y=1 \mid X=0) = \frac{220}{500} = \mathbf{44\%}$.
   - Naive difference $= 48\% - 44\% = \mathbf{+4\text{ percentage points}}$.

2. **Backdoor Adjustment ($P(Y=1 \mid \operatorname{do}(X=x)) = \sum_z P(Y=1 \mid X=x, Z=z)\,P(Z=z)$):**
   - For $\operatorname{do}(X = 1)$:
     $$P(Y=1 \mid \operatorname{do}(X=1)) = (0.80)(0.40) + (0.40)(0.60) = 0.32 + 0.24 = \mathbf{0.56} \quad (56\%)$$
   - For $\operatorname{do}(X = 0)$:
     $$P(Y=1 \mid \operatorname{do}(X=0)) = (0.60)(0.40) + (0.20)(0.60) = 0.24 + 0.12 = \mathbf{0.36} \quad (36\%)$$
   - **True Causal ATE:** $56\% - 36\% = \mathbf{+20\text{ percentage points}}$—five times larger than the confounded $+4\%$ estimate!

</details>

---

### Problem 18 `[Thinker]` — Instrumental Variables (Wald Estimator) & Difference-in-Differences
*Review: [Chapter 9](../part2-causal-inference/ch09-observational-identification.md)*

1. **Instrumental Variable (Wald Estimator):** A district runs a random lottery ($Z \in \{0, 1\}$) for free summer STEM camp ($X$).
   - Among lottery winners ($Z=1$), $65\%$ attend camp and average fall science score is $82$.
   - Among lottery non-winners ($Z=0$), $25\%$ attend anyway (paying out of pocket) and average score is $74$.
   Assuming $Z$ satisfies **Relevance**, **Independence**, **Exclusion**, and **Monotonicity** (no defiers—winning the lottery never makes someone *skip* camp who otherwise would have gone), compute the **Local Average Treatment Effect (LATE)** of attending camp for compliers.
2. **Difference-in-Differences (DiD):** School A launches a free hot breakfast program in October; School B (a very similar nearby school) does not.
   - School A average math score rises from **$70$** (September) to **$79$** (December).
   - School B average math score rises from **$68$** (September) to **$72$** (December).
   Compute the **DiD causal estimate** and name the single key assumption required for it to be valid.

<details><summary>Step-by-Step Solution</summary>

1. **IV Wald Estimator:**
   - Effect of lottery on score (numerator / ITT): $\mathbb{E}[Y \mid Z=1] - \mathbb{E}[Y \mid Z=0] = 82 - 74 = +8\text{ points}$.
   - Effect of lottery on attendance (denominator / First Stage): $\mathbb{E}[X \mid Z=1] - \mathbb{E}[X \mid Z=0] = 0.65 - 0.25 = 0.40$.
   - Wald Estimator:
     $$\text{LATE} = \frac{8}{0.40} = \mathbf{+20\text{ points}}$$
   *(Why divide by $0.40$? Because the $+8$-point average boost was produced entirely by the $40\%$ of students whose attendance actually changed due to winning the lottery!)*

2. **Difference-in-Differences (DiD):**
   - Change in School A (treated): $79 - 70 = +9\text{ points}$.
   - Change in School B (comparison): $72 - 68 = +4\text{ points}$ *(captures normal fall learning growth)*.
   - DiD Estimate:
     $$\text{DiD} = (+9) - (+4) = \mathbf{+5\text{ points}}$$
   - **Crucial Assumption:** **Parallel Trends**—absent the breakfast program, School A's scores would have grown by the same $+4$ points as School B's.

</details>

---

### Problem 19 `[Boss Level]` — Inverse Probability Weighting (IPW) & Sharp RDD
*Review: [Chapter 9](../part2-causal-inference/ch09-observational-identification.md)*

1. **IPW Pseudo-Population:** In an observational study of **$200$ students** split evenly between Easy tasks ($Z=0$, $100$ students) and Hard tasks ($Z=1$, $100$ students):
   - For $Z=0$: propensity score $e(0) = P(X=1 \mid Z=0) = 0.20$ ($20$ treated with mean score $90$; $80$ untreated with mean score $80$).
   - For $Z=1$: propensity score $e(1) = P(X=1 \mid Z=1) = 0.80$ ($80$ treated with mean score $70$; $20$ untreated with mean score $60$).
   Compute (a) the naive difference, and (b) the **IPW-estimated ATE** using weights $1/e(z)$ for treated students and $1/(1-e(z))$ for untreated students.
2. **Sharp Regression Discontinuity (RDD):** Students scoring strictly below **$70$** on a pretest automatically receive an extra study coach; students scoring **$70$ or above** do not. On the final exam, fitted trend lines approach **$74$** from the left ($x \to 70^-$) and **$68$** from the right ($x \to 70^+$). What is the local causal effect of the coach at the cutoff, and what kind of human behavior could ruin this RDD?

<details><summary>Step-by-Step Solution</summary>

1. **IPW vs. Naive:**
   - (a) **Naive Difference:**
     - Treated mean ($100$ students): $\frac{20(90) + 80(70)}{100} = \frac{1{,}800 + 5{,}600}{100} = 74$.
     - Untreated mean ($100$ students): $\frac{80(80) + 20(60)}{100} = \frac{6{,}400 + 1{,}200}{100} = 76$.
     - Naive difference $= 74 - 76 = \mathbf{-2\text{ points}}$ *(wrong sign due to confounding!)*.
   - (b) **IPW Reweighting:**
     - **Treated pseudo-population** (weight $= 1/e(z)$):
       - $Z=0$: $20$ treated students each get weight $1/0.20 = 5 \implies 20 \times 5 = 100$ pseudo-students at score $90$.
       - $Z=1$: $80$ treated students each get weight $1/0.80 = 1.25 \implies 80 \times 1.25 = 100$ pseudo-students at score $70$.
       - IPW $\mathbb{E}[Y(1)] = \frac{100(90) + 100(70)}{200} = \mathbf{80}$.
     - **Untreated pseudo-population** (weight $= 1/(1 - e(z))$):
       - $Z=0$: $80$ untreated students each get weight $1/0.80 = 1.25 \implies 80 \times 1.25 = 100$ pseudo-students at score $80$.
       - $Z=1$: $20$ untreated students each get weight $1/0.20 = 5 \implies 20 \times 5 = 100$ pseudo-students at score $60$.
       - IPW $\mathbb{E}[Y(0)] = \frac{100(80) + 100(60)}{200} = \mathbf{70}$.
     - **IPW ATE:** $80 - 70 = \mathbf{+10\text{ points}}$! *(Matches Backdoor Adjustment $0.5(90-80) + 0.5(70-60) = +10$ identically!)*

2. **Sharp RDD:**
   - Students right below $70$ got the coach (limit $74$); nearly identical students right above $70$ did not (limit $68$).
   - Local causal effect of the coach at the cutoff $= 74 - 68 = \mathbf{+6\text{ points}}$.
   - **Key Threat:** **Manipulation / sorting around the cutoff**—for example, if motivated students deliberately missed a pretest question to drop from $71$ to $69$ just to get the coach, then the two sides of $70$ are no longer comparable!

</details>

---

### Problem 20 `[Boss Level]` — 3-Step SCM Counterfactuals & Probability of Necessity
*Review: [Chapter 10](../part2-causal-inference/ch10-counterfactuals-scms-and-discovery.md)*

1. **3-Step Counterfactuals:** A Structural Causal Model (SCM) has one-way structural assignments:
   $$X := U_X, \qquad M := 2X + U_M, \qquad Y := 3M + 4X + U_Y$$
   We observe one real student with **$X = 1$, $M = 5$, and $Y = 22$**. Using Pearl's 3-step recipe (**Abduction $\to$ Action $\to$ Prediction**), compute the exact counterfactual **$Y_{X = 0}$** (what $Y$ *would have been* for this exact student had we intervened to set $X = 0$).
2. **Probability of Necessity (PN):** For a medicine $X$ and recovery $Y$, randomized trials show $P(Y = 1 \mid \operatorname{do}(X = 1)) = 0.80$ and $P(Y = 1 \mid \operatorname{do}(X = 0)) = 0.20$. Assuming no confounding (as in an RCT) and **monotonicity** (the medicine never *prevents* a patient from recovering who otherwise would have recovered), if a patient took the medicine ($X=1$) and recovered ($Y=1$), what is the **Probability of Necessity** $\text{PN} = P(Y_{X=0} = 0 \mid X = 1, Y = 1)$?

<details><summary>Step-by-Step Solution</summary>

1. **Pearl's 3-Step Counterfactual Recipe:**
   - **Step 1 (Abduction — solve for hidden noise $U$ from observed data):**
     - $U_X = X = 1$
     - $5 = 2(1) + U_M \implies U_M = \mathbf{3}$
     - $22 = 3(5) + 4(1) + U_Y = 15 + 4 + U_Y \implies U_Y = \mathbf{3}$
   - **Step 2 (Action — replace the $X$ equation with $X \leftarrow 0$, keeping $U_M = 3, U_Y = 3$):**
     - $X = 0$
   - **Step 3 (Prediction — run the equations forward):**
     - $M_{X=0} = 2(0) + 3 = 3$
     - $Y_{X=0} = 3(3) + 4(0) + 3 = 9 + 0 + 3 = \mathbf{12}$
   - *(Notice the student's individual causal gain from $X=1$ was $22 - 12 = +10$: a direct gain of $+4$ plus an indirect gain via $M$ of $3 \times 2 = +6$!)*

2. **Probability of Necessity (PN):**
   With no confounding (as in an RCT) and monotonicity ($Y(1) \ge Y(0)$ for everyone), the fraction of people who recover *only* because of the medicine is $P(Y(1)=1, Y(0)=0) = P(Y(1)=1) - P(Y(0)=1) = 0.80 - 0.20 = 0.60$.
   Conditioning on the $0.80$ who recovered under treatment:
   $$\text{PN} = \frac{P(Y=1 \mid \operatorname{do}(X=1)) - P(Y=1 \mid \operatorname{do}(X=0))}{P(Y=1 \mid \operatorname{do}(X=1))} = \frac{0.80 - 0.20}{0.80} = \frac{0.60}{0.80} = \mathbf{0.75} \quad (75\%)$$
   *(Interpretation: There is a $75\%$ chance this specific recovered patient would NOT have recovered without the medicine!)*

</details>

---

## Part III: Decision Theory (Problems 21–30)

### Problem 21 `[Warm-Up]` — Choosing a Weekend Trip Under Complete Ignorance
*Review: [Chapter 11](../part3-decision-theory/ch11-utility-and-expected-utility.md)*

Your family is choosing between 3 Saturday trips without any weather forecast (complete ignorance!). Here are your "fun points" under each possible weather state:

| Trip Choice | Sunny | Cloudy | Rainy |
| :--- | :---: | :---: | :---: |
| **Beach** | $90$ | $40$ | $10$ |
| **Forest Hike** | $70$ | $75$ | $30$ |
| **Science Museum** | $50$ | $55$ | $60$ |

Which trip do you pick under each of the four ignorance rules: **(1) Maximax**, **(2) Maximin**, **(3) Laplace**, and **(4) Minimax Regret**?

<details><summary>Step-by-Step Solution</summary>

1. **Maximax (best of the best):**
   Row maximums: Beach $= \mathbf{90}$, Hike $= 75$, Museum $= 60 \implies$ **Beach**.
2. **Maximin (best worst-case floor):**
   Row minimums: Beach $= 10$, Hike $= 30$, Museum $= \mathbf{50} \implies$ **Science Museum**.
3. **Laplace (equal weights $\frac{1}{3}$ each):**
   - Beach: $(90 + 40 + 10)/3 = 46.67$
   - Hike: $(70 + 75 + 30)/3 = \mathbf{58.33}$
   - Museum: $(50 + 55 + 60)/3 = 55.00$
   $\implies$ **Forest Hike**.
4. **Minimax Regret:**
   Column maximums are: Sunny $= 90$, Cloudy $= 75$, Rainy $= 60$. Subtract each cell from its column max to build the **Regret Table**:
   - Beach regrets: $[90-90,\; 75-40,\; 60-10] = [0,\; 35,\; 50] \implies$ Max regret $= 50$.
   - Hike regrets: $[90-70,\; 75-75,\; 60-30] = [20,\; 0,\; 30] \implies$ Max regret $= \mathbf{30}$.
   - Museum regrets: $[90-50,\; 75-55,\; 60-60] = [40,\; 20,\; 0] \implies$ Max regret $= 40$.
   Minimizing maximum regret picks **Forest Hike** (worst regret $30$).

</details>

---

### Problem 22 `[Warm-Up]` — Risk Aversion, Certainty Equivalent & Risk Premium
*Review: [Chapter 11](../part3-decision-theory/ch11-utility-and-expected-utility.md)*

Suppose Ryan's utility for wealth is **$U(w) = \sqrt{w}$** (a concave, risk-averse curve). He is offered a fair coin-flip prize that pays **\$100** on Tails ($50\%$) and **\$400** on Heads ($50\%$). Compute:
1. The **Expected Monetary Value (EMV)** of the gamble.
2. Ryan's **Expected Utility ($\text{EU}$)**.
3. Ryan's **Certainty Equivalent (CE)** and **Risk Premium (RP)**.

<details><summary>Step-by-Step Solution</summary>

1. **Expected Monetary Value:**
   $$\text{EMV} = 0.50(\$100) + 0.50(\$400) = \$50 + \$200 = \mathbf{\$250}$$

2. **Expected Utility:**
   $$\text{EU} = 0.50\sqrt{100} + 0.50\sqrt{400} = 0.50(10) + 0.50(20) = 5 + 10 = \mathbf{15\text{ utility units}}$$

3. **Certainty Equivalent & Risk Premium:**
   Find the guaranteed dollar amount $\text{CE}$ such that $U(\text{CE}) = 15$:
   $$\sqrt{\text{CE}} = 15 \implies \text{CE} = 15^2 = \mathbf{\$225}$$
   $$\text{Risk Premium} = \text{EMV} - \text{CE} = \$250 - \$225 = \mathbf{\$25}$$
   *(Meaning Ryan would gladly accept \$225 cash for sure rather than face the risky \$100-or-\$400 coin flip—giving up \$25 in average dollars to eliminate the uncertainty!)*

</details>

---

### Problem 23 `[Thinker]` — Folding Back a Spirit-Week T-Shirt Decision Tree
*Review: [Chapter 11](../part3-decision-theory/ch11-utility-and-expected-utility.md)*

Your student council can order either **$50$** or **$100$** Spirit-Week T-shirts at **\$6 each** (so ordering $50$ costs \$300; ordering $100$ costs \$600).
- **High Demand** ($40\%$ chance): up to $100$ students buy shirts at **\$12 each**.
- **Low Demand** ($60\%$ chance): only $40$ students buy shirts at **\$12 each**.
- **Stage-2 Choice (if shirts are left over):** You can either **Hold** them (earning \$0 extra) OR run a Friday **Clearance Sale** at **\$4 per shirt**, where up to **$40$** bargain hunters will buy any remaining shirts.

1. Fold back the decision tree from right to left to find the optimal Stage-1 order ($50$ vs. $100$) and its expected profit.
2. What would the optimal Stage-1 order have been *without* the Clearance Sale option?

<details><summary>Step-by-Step Solution</summary>

1. **Fold Back With the Clearance Option:**
   - **Branch A — Order $50$ shirts (Cost = \$300):**
     - *High Demand ($0.40$):* Sell all $50$ at \$12 = \$600 revenue $\implies$ Profit $= \$600 - \$300 = \mathbf{+\$300}$.
     - *Low Demand ($0.60$):* Sell $40$ at \$12 = \$480 revenue, $10$ left over.
       - Hold: Profit $= \$480 - \$300 = +\$180$.
       - Clearance (sell all $10$ at \$4 = +\$40): Profit $= \$520 - \$300 = \mathbf{+\$220}$. *(Best Stage-2 move: Clearance!)*
     - Expected Profit of Order $50$:
       $$\text{EV}(50) = 0.40(\$300) + 0.60(\$220) = \$120 + \$132 = \mathbf{\$252}$$

   - **Branch B — Order $100$ shirts (Cost = \$600):**
     - *High Demand ($0.40$):* Sell all $100$ at \$12 = \$1,200 revenue $\implies$ Profit $= \$1{,}200 - \$600 = \mathbf{+\$600}$.
     - *Low Demand ($0.60$):* Sell $40$ at \$12 = \$480 revenue, $60$ left over.
       - Hold: Profit $= \$480 - \$600 = -\$120$.
       - Clearance (sell up to $40$ shirts at \$4 = +\$160): Total revenue $\$640 \implies$ Profit $= \$640 - \$600 = \mathbf{+\$40}$. *(Best Stage-2 move: Clearance!)*
     - Expected Profit of Order $100$:
       $$\text{EV}(100) = 0.40(\$600) + 0.60(\$40) = \$240 + \$24 = \mathbf{\$264}$$
   - **Optimal Choice:** **Order $100$ shirts** (expected profit **\$264** vs. \$252), and run the Clearance Sale if demand is low!

2. **Without the Clearance Option:**
   - $\text{EV}_{\text{no clear}}(50) = 0.40(\$300) + 0.60(\$180) = \$120 + \$108 = \mathbf{\$228}$.
   - $\text{EV}_{\text{no clear}}(100) = 0.40(\$600) + 0.60(-\$120) = \$240 - \$72 = \mathbf{\$168}$.
   - Without the backup plan, **Order $50$** wins easily! Having a flexible Stage-2 fallback completely flips the smartest Stage-1 move.

</details>

---

### Problem 24 `[Thinker]` — EVPI & EVSI for a Science-Kit Booth
*Review: [Chapter 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md)*

Ryan can either **Open a Science-Kit Booth** or **Skip** it (net profit **\$0**).
- If market demand is **High** (prior $0.50$), the booth makes **+\$60** net profit.
- If market demand is **Low** (prior $0.50$), the booth loses **-\$40** net.

1. Find the best action without extra information and compute **EVPI**.
2. Before deciding, Ryan can pay **\$5** to run a quick student survey ($S \in \{\text{Good}, \text{Bad}\}$) that is **$80\%$ accurate** in both states: $P(\text{Good} \mid \text{High}) = 0.80$ and $P(\text{Bad} \mid \text{Low}) = 0.80$. Compute exact **EVSI** and determine whether buying the \$5 survey is worth it!

<details><summary>Step-by-Step Solution</summary>

1. **Baseline & EVPI:**
   - $\text{EV}(\text{Booth}) = 0.50(+\$60) + 0.50(-\$40) = \$30 - \$20 = \mathbf{+\$10}$; $\text{EV}(\text{Skip}) = \$0$.
   - Best action with no info: **Open Booth (\$10)**.
   - With perfect information: open if High ($+\$60$), skip if Low ($\$0$) $\implies \text{EV}_{\text{perfect}} = 0.50(\$60) + 0.50(\$0) = \$30$.
   - $\text{EVPI} = \$30 - \$10 = \mathbf{\$20}$.

2. **EVSI via Bayes + Decision Tree:**
   - **Probability of Survey Signals:**
     - $P(\text{High}, \text{Good}) = 0.50(0.80) = 0.40$; $P(\text{Low}, \text{Good}) = 0.50(0.20) = 0.10 \implies P(\text{Good}) = \mathbf{0.50}$.
     - $P(\text{High}, \text{Bad}) = 0.50(0.20) = 0.10$; $P(\text{Low}, \text{Bad}) = 0.50(0.80) = 0.40 \implies P(\text{Bad}) = \mathbf{0.50}$.
   - **If Survey = Good:**
     - Posterior $P(\text{High} \mid \text{Good}) = \frac{0.40}{0.50} = 0.80$ (and $P(\text{Low} \mid \text{Good}) = 0.20$).
     - $\text{EV}(\text{Booth} \mid \text{Good}) = 0.80(\$60) + 0.20(-\$40) = \$48 - \$8 = \mathbf{+\$40} > \$0 \implies$ **Open Booth**.
   - **If Survey = Bad:**
     - Posterior $P(\text{High} \mid \text{Bad}) = \frac{0.10}{0.50} = 0.20$ (and $P(\text{Low} \mid \text{Bad}) = 0.80$).
     - $\text{EV}(\text{Booth} \mid \text{Bad}) = 0.20(\$60) + 0.80(-\$40) = \$12 - \$32 = -\$20 < \$0 \implies$ **Skip (\$0)**.
   - **Combine & Compute EVSI:**
     $$\text{EV}_{\text{with survey (before cost)}} = 0.50(\$40) + 0.50(\$0) = \$20$$
     $$\text{EVSI} = \$20 - \$10 = \mathbf{\$10}$$
   - Since $\text{EVSI}\;(\$10) > \text{Survey Cost}\;(\$5)$, **YES—buy the survey!** Your expected net gain increases by **+\$5** (from \$10 to \$15).

</details>

---

### Problem 25 `[Thinker]` — Multi-Armed Bandits (UCB1) & The Secretary Problem
*Review: [Chapter 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md)*

1. **UCB1 Bandit:** You are testing 3 math-practice apps to maximize quiz success rate. After **$N = 50$** total sessions ($\ln 50 \approx 3.9120$, so $2\ln 50 \approx 7.8240$):
   - **App 1:** $25$ tries, $18$ successes ($\hat{p}_1 = 0.72$).
   - **App 2:** $20$ tries, $13$ successes ($\hat{p}_2 = 0.65$).
   - **App 3:** $5$ tries, $3$ successes ($\hat{p}_3 = 0.60$).
   Compute each app's **UCB1 score** $\hat{p}_i + \sqrt{\frac{2\ln N}{n_i}}$ and state which app UCB1 chooses for session #51.
2. **Optimal Stopping (Secretary Problem):** You walk down a one-way row of **$n = 20$** craft-fair booths looking for the single coolest gift—once you pass a booth, you cannot go back! Using the **$1/e \approx 36.8\%$** rule, how many booths should you inspect without buying before picking the next booth that beats every booth seen so far?

<details><summary>Step-by-Step Solution</summary>

1. **UCB1 Scores ($2\ln 50 \approx 7.8240$):**
   - **App 1:** $0.72 + \sqrt{\frac{7.8240}{25}} = 0.72 + \sqrt{0.3130} \approx 0.72 + 0.559 = \mathbf{1.279}$
   - **App 2:** $0.65 + \sqrt{\frac{7.8240}{20}} = 0.65 + \sqrt{0.3912} \approx 0.65 + 0.625 = \mathbf{1.275}$
   - **App 3:** $0.60 + \sqrt{\frac{7.8240}{5}} = 0.60 + \sqrt{1.5648} \approx 0.60 + 1.251 = \mathbf{1.851}$
   - **Choice:** UCB1 picks **App 3**! Even though its observed average ($60\%$) is currently lowest, its tiny sample size ($n_3 = 5$) gives it a massive uncertainty bonus—worth exploring before writing it off.

2. **Secretary Problem ($n = 20$):**
   $$\frac{n}{e} \approx \frac{20}{2.7183} \approx 7.36 \implies \mathbf{7\text{ booths}}$$
   Inspect (and pass on) the **first $7$ booths** to set your quality benchmark, then buy from the very first booth among booths #8–#20 that is strictly better than the best of the first $7$!

</details>

---

### Problem 26 `[Boss Level]` — Solving a 2-State MDP with Bellman's Equations
*Review: [Chapter 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md)*

Consider a 2-state homework-and-rest Markov Decision Process with states **Rested ($R$)** and **Tired ($T$)** and discount factor **$\gamma = 0.5$**. Under Ryan's steady daily routine (a fixed policy):
- When **Rested ($R$)**, he studies: earns immediate reward **+9**, and tomorrow is Rested with probability $0.4$ or Tired with probability $0.6$.
- When **Tired ($T$)**, he rests early: earns immediate reward **+3**, and tomorrow is Rested with probability $0.8$ or Tired with probability $0.2$.

Write down the two **Bellman equations** for $V(R)$ and $V(T)$ and solve them for their exact values!

<details><summary>Step-by-Step Solution</summary>

1. **Write the Two Bellman Equations ($V(s) = R(s) + \gamma \sum_{s'} P(s' \mid s)V(s')$):**
   $$V(R) = 9 + 0.5\big(0.4\,V(R) + 0.6\,V(T)\big) = 9 + 0.2\,V(R) + 0.3\,V(T)$$
   $$V(T) = 3 + 0.5\big(0.8\,V(R) + 0.2\,V(T)\big) = 3 + 0.4\,V(R) + 0.1\,V(T)$$

2. **Collect Variables on the Left:**
   - Equation (1): $0.8\,V(R) - 0.3\,V(T) = 9$
   - Equation (2): $-0.4\,V(R) + 0.9\,V(T) = 3$

3. **Solve the $2 \times 2$ System:**
   Multiply Equation (2) by $2$:
   $$-0.8\,V(R) + 1.8\,V(T) = 6$$
   Add this to Equation (1) so $V(R)$ cancels cleanly:
   $$1.5\,V(T) = 15 \implies V(T) = \mathbf{10}$$
   Substitute $V(T) = 10$ back into Equation (1):
   $$0.8\,V(R) - 0.3(10) = 9 \implies 0.8\,V(R) = 12 \implies V(R) = \mathbf{15}$$

4. **Quick Verification:**
   - $V(R) = 9 + 0.5(0.4 \times 15 + 0.6 \times 10) = 9 + 0.5(6 + 6) = 9 + 6 = 15$ ✓
   - $V(T) = 3 + 0.5(0.8 \times 15 + 0.2 \times 10) = 3 + 0.5(12 + 2) = 3 + 7 = 10$ ✓

</details>

---

### Problem 27 `[Thinker]` — EDT vs. CDT: Smoking Lesion & Newcomb's Problem
*Review: [Chapter 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md)*

1. **The Smoking Lesion:** Suppose a hypothetical gene $G$ ($P(G=1) = 0.50$) causes *both* a painful lung disease (utility **$-100$**) and a craving to smoke: $P(\text{Smoke} \mid G=1) = 0.80$ and $P(\text{Smoke} \mid G=0) = 0.20$. Smoking itself gives **$+10$** enjoyment and—in this hypothetical puzzle—causes **zero** disease directly.
   Compute the score of **Smoke** vs. **Don't Smoke** under **Evidential Decision Theory (EDT)** and under **Causal Decision Theory (CDT)**. Why do they disagree?
2. **Newcomb's Problem:** Box A contains **\$1,000** transparently. Box B contains **\$1,000,000** if a **$90\%$-accurate** predictor predicted you would take *only* Box B (one-box), and **\$0** if it predicted you would take *both* boxes (two-box). Compute the EDT expected payoff of One-Box vs. Two-Box, and explain why CDT still recommends Two-Box!

<details><summary>Step-by-Step Solution</summary>

1. **Smoking Lesion Calculations:**
   First find $P(G=1 \mid \text{Smoke})$ and $P(G=1 \mid \text{No Smoke})$ by symmetry (or Bayes):
   - $P(G=1 \mid \text{Smoke}) = \frac{0.5(0.8)}{0.5(0.8) + 0.5(0.2)} = 0.80$.
   - $P(G=1 \mid \text{No Smoke}) = \frac{0.5(0.2)}{0.5(0.2) + 0.5(0.8)} = 0.20$.
   - **EDT** (uses observational $P(G \mid a)$):
     - $\text{EU}_{\text{EDT}}(\text{Smoke}) = 0.80(-100 + 10) + 0.20(0 + 10) = -72 + 2 = \mathbf{-70}$
     - $\text{EU}_{\text{EDT}}(\text{No Smoke}) = 0.20(-100) + 0.80(0) = \mathbf{-20}$
     - EDT picks **Don't Smoke** ($-20 > -70$), foolishly acting as if refusing a cigarette can rewrite your DNA!
   - **CDT** (uses interventional $P(G \mid \operatorname{do}(a)) = P(G) = 0.50$, since your choice cannot change your past gene!):
     - $\text{EU}_{\text{CDT}}(\text{Smoke}) = 0.50(-90) + 0.50(+10) = -45 + 5 = \mathbf{-40}$
     - $\text{EU}_{\text{CDT}}(\text{No Smoke}) = 0.50(-100) + 0.50(0) = \mathbf{-50}$
     - CDT picks **Smoke** ($-40 > -50$), cleanly grabbing the $+10$ enjoyment without confusing correlation with causation!

2. **Newcomb's Problem ($90\%$ Predictor):**
   - **EDT:**
     - $\text{EU}_{\text{EDT}}(\text{One-Box}) = 0.90(\$1{,}000{,}000) + 0.10(\$0) = \mathbf{\$900{,}000}$
     - $\text{EU}_{\text{EDT}}(\text{Two-Box}) = 0.10(\$1{,}001{,}000) + 0.90(\$1{,}000) = \$100{,}100 + \$900 = \mathbf{\$101{,}000}$
     - EDT takes **One-Box** (\$900k vs. \$101k).
   - **CDT:** The predictor already placed (or didn't place) the \$1,000,000 yesterday. Whatever probability $p$ you assign to Box B being full right now, taking **Two-Box** gives $\$1{,}000{,}000p + \$1{,}000$, strictly dominating **One-Box** ($\$1{,}000{,}000p$) by **+\$1,000**!

</details>

---

### Problem 28 `[Boss Level]` — Soccer Penalty Kick Mixed-Strategy Nash Equilibrium
*Review: [Chapter 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md)*

In a soccer penalty kick, the **Kicker** chooses **Left** or **Right** at the exact same instant the **Goalie** dives **Left** or **Right**. The table shows the Kicker's probability of scoring a goal (a zero-sum game: Kicker wants to *maximize* goal probability; Goalie wants to *minimize* it):

| Kicker \ Goalie | Goalie Dives Left | Goalie Dives Right |
| :--- | :---: | :---: |
| **Kick Left** | $0.50$ | $0.90$ |
| **Kick Right** | $0.80$ | $0.20$ |

1. Prove there is **no pure-strategy Nash Equilibrium**.
2. Solve for the exact **Mixed-Strategy Nash Equilibrium**—what probability $p$ should the Kicker aim Left, what probability $q$ should the Goalie dive Left, and what is the equilibrium **goal probability**?

<details><summary>Step-by-Step Solution</summary>

1. **No Pure-Strategy Nash Equilibrium:**
   Check every single cell for a best-response cycle:
   - At `(Kick Left, Dive Left)` ($0.50$): Kicker switches to Right ($0.80 > 0.50$).
   - At `(Kick Right, Dive Left)` ($0.80$): Goalie switches to Right ($0.20 < 0.80$).
   - At `(Kick Right, Dive Right)` ($0.20$): Kicker switches to Left ($0.90 > 0.20$).
   - At `(Kick Left, Dive Right)` ($0.90$): Goalie switches to Left ($0.50 < 0.90$).
   Every pure cell has a player eager to switch, so no pure Nash Equilibrium exists!

2. **Mixed-Strategy Nash Equilibrium (Indifference Principle):**
   - **Find Goalie's mix $q = P(\text{Dive Left})$** that makes the Kicker indifferent between Kick Left and Kick Right:
     $$0.50q + 0.90(1 - q) = 0.80q + 0.20(1 - q)$$
     $$0.90 - 0.40q = 0.20 + 0.60q \implies 0.70 = 1.00q \implies q = \mathbf{0.70}$$
     So Goalie dives **Left $70\%$** and **Right $30\%$**.
   - **Find Kicker's mix $p = P(\text{Kick Left})$** that makes the Goalie indifferent between Dive Left and Dive Right:
     $$0.50p + 0.80(1 - p) = 0.90p + 0.20(1 - p)$$
     $$0.80 - 0.30p = 0.20 + 0.70p \implies 0.60 = 1.00p \implies p = \mathbf{0.60}$$
     So Kicker aims **Left $60\%$** and **Right $40\%$**.
   - **Equilibrium Goal Probability:**
     $$0.50(0.70) + 0.90(0.30) = 0.35 + 0.27 = \mathbf{0.62} \quad (62\%)$$
     *(Check from Goalie's side: $0.50(0.60) + 0.80(0.40) = 0.30 + 0.32 = 0.62$. Exact match!)*

</details>

---

### Problem 29 `[Thinker]` — Prospect Theory, Loss Aversion & Sunk Costs
*Review: [Chapter 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md)*

1. **Loss Aversion:** Suppose a person's simplified Prospect Theory value function around their current wealth (reference point $0$) is $v(x) = x$ for gains ($x \ge 0$) and $v(x) = 2.25x$ for losses ($x < 0$).
   - Evaluate a fair $50/50$ coin flip that wins **+\$100** or loses **-\$60**. Compute both its **EMV** and its **Prospect Theory value**. Would this person accept the bet?
   - What is the **minimum winning prize $X$** needed for this loss-averse person to accept a $50/50$ risk of losing \$60?
2. **Sunk-Cost Check:** You paid **\$25** last month for a non-refundable movie ticket. On the evening of the movie, a freezing rainstorm hits and you discover you actually hate the movie's reviews—staying home in warm pajamas feels much better! Your friend says: *"You MUST go—otherwise you waste \$25!"* What is the flaw in your friend's logic?

<details><summary>Step-by-Step Solution</summary>

1. **Prospect Theory Calculations:**
   - **EMV:** $0.50(+\$100) + 0.50(-\$60) = \$50 - \$30 = \mathbf{+\$20}$ *(looks clearly profitable!)*.
   - **Prospect Theory Value:**
     $$V = 0.50\,v(+100) + 0.50\,v(-60) = 0.50(100) + 0.50\big(2.25 \times (-60)\big) = 50 - 67.5 = \mathbf{-17.5 < 0}$$
     **They reject the bet!** Even with $+\$20$ EMV, the pain of losing \$60 outweighs the joy of winning \$100.
   - **Breakeven Prize $X$:**
     $$0.50X - 67.5 \ge 0 \implies 0.50X \ge 67.5 \implies X \ge \mathbf{\$135}$$
     Because of $2.25\times$ loss aversion, they need at least $2.25 \times \$60 = \$135$ upside just to break even emotionally!

2. **Sunk-Cost Fallacy:**
   The \$25 is **already gone** whether you trudge through freezing rain OR stay cozy at home! Going to a miserable movie does *not* bring back the \$25—it just piles a miserable evening on top of an already-spent \$25. Rational choices compare only your two available *futures*: `(−\$25 + cozy night)` beats `(−\$25 + freezing miserable movie)`!

</details>

---

### Problem 30 `[Boss Level]` — Kelly Criterion Growth & Proper Scoring Rules
*Review: [Chapter 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md)*

1. **Kelly Criterion:** You start with **\$100** and play a repeated game with a biased coin that wins **$+100\%$** of whatever you wager ($p = 0.60$) and loses **$-100\%$** of your wager ($q = 0.40$).
   - What is the exact **Full Kelly fraction** $f^*$?
   - Suppose over **$10$ flips**, you get the exact expected mix of **$6$ wins and $4$ losses**. Compute your ending bankroll under **Half-Kelly ($10\%$)**, **Full Kelly ($20\%$)**, and **Overbetting ($50\%$)**!
2. **Brier Score & Log Loss (Why Honesty Wins):** A rain event has a true probability of **$0.70$**.
   - **Alex** honestly forecasts **$q = 0.70$**.
   - **Blake** tries to look decisive and overconfidently forecasts **$q = 0.95$**.
   Compute each forecaster's **expected Brier score** $0.70(1 - q)^2 + 0.30(0 - q)^2$ *(lower is better!)* and verify who wins.

<details><summary>Step-by-Step Solution</summary>

1. **Kelly Criterion & Compounding:**
   - Even-money Kelly formula:
     $$f^* = 2p - 1 = p - q = 0.60 - 0.40 = \mathbf{0.20} \quad (20\%)$$
   - Final bankroll after $6$ wins and $4$ losses: $W = \$100 \cdot (1 + f)^6 (1 - f)^4$ (notice multiplication order doesn't matter!):
     - **Half-Kelly ($f = 0.10$):** $\$100 \times (1.10)^6 \times (0.90)^4 = \$100 \times 1.771561 \times 0.6561 \approx \mathbf{\$116.23}$
     - **Full Kelly ($f = 0.20$):** $\$100 \times (1.20)^6 \times (0.80)^4 = \$100 \times 2.985984 \times 0.4096 \approx \mathbf{\$122.31}$ *(highest growth!)*
     - **Overbetting ($f = 0.50$):** $\$100 \times (1.50)^6 \times (0.50)^4 = \$100 \times 11.390625 \times 0.0625 \approx \mathbf{\$71.19}$ *(LOSES money even while winning $60\%$ of the flips!)*

2. **Expected Brier Score Comparison:**
   - **Alex (honest $q = 0.70$):**
     $$\mathbb{E}[\text{Brier}_{\text{Alex}}] = 0.70(1 - 0.70)^2 + 0.30(0.70)^2 = 0.70(0.09) + 0.30(0.49) = 0.063 + 0.147 = \mathbf{0.2100}$$
   - **Blake (overconfident $q = 0.95$):**
     $$\mathbb{E}[\text{Brier}_{\text{Blake}}] = 0.70(1 - 0.95)^2 + 0.30(0.95)^2 = 0.70(0.0025) + 0.30(0.9025) = 0.00175 + 0.27075 = \mathbf{0.2725}$$
   - **Verdict:** **Alex beats Blake handily ($0.2100 < 0.2725$)!** *(On Log Loss too: Alex averages $0.8813$ bits vs. Blake's terrible $1.3484$ bits—proper scoring rules always reward calibrated honesty!)*

</details>

---

## Part IV: Grand Synthesis Capstones (Problems 31–33)

These final three problems combine **Probability + Causal Inference + Decision Theory** into complete real-world puzzles!

### Problem 31 `[Boss Level]` — The Mystery Tutoring App
*Integrates: Bayes ([Ch 2](../part1-probability/ch02-conditional-and-bayes.md)) + Backdoor Confounding ([Ch 9](../part2-causal-inference/ch09-observational-identification.md)) + Causal Expected Value ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md), [Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))*

A tutoring app ("GradeRocket") advertises: *"80% of our users earn an A in math, compared to just 40% of non-users!"* Ryan digs into the data of **$1{,}000$ students** and splits them by **Prior Math GPA** ($Z$: $500$ High-GPA students and $500$ Regular-GPA students):

| Prior GPA ($Z$) | Used App ($X = 1$) | Did Not Use App ($X = 0$) |
| :--- | :---: | :---: |
| **High GPA** ($500$) | $360 / 400$ got A ($90\%$) | $80 / 100$ got A ($80\%$) |
| **Regular GPA** ($500$) | $40 / 100$ got A ($40\%$) | $120 / 400$ got A ($30\%$) |

1. **Probability (Bayes):** If you pick a random student from this school and learn they **got an A**, what is $P(\text{Used App} \mid \text{Got A})$?
2. **Causality (Backdoor Adjustment):** Check the app's naive headline ($80\%$ vs. $40\%$), then compute the **true causal Average Treatment Effect** $P(\text{A} \mid \operatorname{do}(\text{App})) - P(\text{A} \mid \operatorname{do}(\text{No App}))$.
3. **Decision Theory:** GradeRocket costs **\$30**, and getting an A wins a **\$200** math contest prize. Compare the expected net profit of buying GradeRocket if you mistakenly use the **naive correlation** versus using the **true causal effect**. Should a risk-neutral student buy it?

<details><summary>Step-by-Step Solution</summary>

1. **Probability (Bayes via Counts):**
   - Total App users who got an A: $360 + 40 = 400$ (out of $500 \implies 80\%$).
   - Total Non-users who got an A: $80 + 120 = 200$ (out of $500 \implies 40\%$).
   - Total students who got an A: $400 + 200 = 600$.
   $$P(\text{App} \mid \text{A}) = \frac{400}{600} = \frac{2}{3} \approx \mathbf{66.67\%}$$

2. **Causality (Backdoor Adjustment for $50\%$ High GPA / $50\%$ Regular GPA):**
   - Naive difference: $80\% - 40\% = +40$ percentage points *(heavily inflated because High-GPA students bought the app $4\times$ more often!)*.
   - Backdoor Adjustment:
     $$P(\text{A} \mid \operatorname{do}(\text{App})) = 0.50(0.90) + 0.50(0.40) = 0.45 + 0.20 = \mathbf{0.65} \quad (65\%)$$
     $$P(\text{A} \mid \operatorname{do}(\text{No App})) = 0.50(0.80) + 0.50(0.30) = 0.40 + 0.15 = \mathbf{0.55} \quad (55\%)$$
   - **True Causal Lift (ATE):** $65\% - 55\% = \mathbf{+10\text{ percentage points}}$ (in fact, $+10\%$ in *both* subgroups!).

3. **Decision Theory (Naive vs. Causal Expected Value):**
   - **Naive (WRONG!):** $0.40 \times \$200 - \$30 = \$80 - \$30 = +\$50$ *(looks like an easy buy!)*.
   - **Causal (RIGHT!):** $0.10 \times \$200 - \$30 = \$20 - \$30 = \mathbf{-\$10}$!
   - **Decision:** **Do NOT buy GradeRocket!** Its true causal lift only adds \$20 of expected prize value for a \$30 price tag—losing \$10 on average.

</details>

---

### Problem 32 `[Boss Level]` — The Robotics Battery Upgrade
*Integrates: Confounding ([Ch 6](../part2-causal-inference/ch06-correlation-causation-and-ladder.md)) + Bayes & EVSI ([Ch 2](../part1-probability/ch02-conditional-and-bayes.md), [Ch 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md)) + Sunk Costs ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md))*

Ryan's robotics club already spent **\$45** on **Battery A**. Before the tournament, they consider buying **Battery B** for **\$25**:
- A club member reports Battery B lasted $20\%$ longer in a practice trial—*but* Battery B ran on a flat hallway while Battery A climbed steep competition ramps!
- Ignoring that confounded test, the club estimates a **$40\%$ prior** that Battery B is truly **High-Power** (giving **+\$60** extra expected tournament prize value over Battery A, so net gain $\$60 - \$25 = +\$35$) and a **$60\%$ prior** that it is a **Dud** (giving **\$0** extra prize value, so net gain $-\$25$).
- Keeping Battery A yields **\$0** extra relative gain.

Before buying Battery B, they can pay **\$6** to rent a standardized **Ramp Bench Test** ($P(\text{Pass} \mid \text{High-Power}) = 0.90$, $P(\text{Pass} \mid \text{Dud}) = 0.15$).
1. **Causality:** Why was the hallway comparison invalid?
2. **Probability & EVSI:** Without testing, should they Buy B or Keep A? Then compute **EVPI** and **EVSI** for the Ramp Bench Test. Should they pay **\$6** to run the test?
3. **Sunk-Cost Check:** How does the **\$45** already spent on Battery A affect your answer?

<details><summary>Step-by-Step Solution</summary>

1. **Causal Flaw:**
   **Confounding by Terrain ($Z$: Flat Hallway vs. Steep Ramp)!** Terrain affects battery drain enormously, so comparing Battery B on flat ground against Battery A on ramps mixes battery quality with floor difficulty. A fair comparison requires testing both on identical ramps.

2. **Baseline Decision, EVPI, and EVSI:**
   - **Without Testing:**
     $$\text{EV}(\text{Buy B}) = 0.40(+\$35) + 0.60(-\$25) = \$14 - \$15 = -\$1$$
     $$\text{EV}(\text{Keep A}) = \$0 \implies \textbf{Keep A (\$0)}$$
   - **EVPI:** With perfect info, buy B only when High-Power ($0.40 \times \$35 = \$14$), keep A when Dud ($0.60 \times \$0 = \$0$) $\implies \text{EVPI} = \$14 - \$0 = \mathbf{\$14}$.
   - **Ramp Bench Test (Bayes Update):**
     - $P(\text{HP}, \text{Pass}) = 0.40(0.90) = 0.36$; $P(\text{Dud}, \text{Pass}) = 0.60(0.15) = 0.09 \implies P(\text{Pass}) = \mathbf{0.45}$.
     - Posterior given Pass: $P(\text{HP} \mid \text{Pass}) = \frac{0.36}{0.45} = \mathbf{0.80}$ (and $P(\text{Dud} \mid \text{Pass}) = 0.20$).
       - $\text{EV}(\text{Buy B} \mid \text{Pass}) = 0.80(+\$35) + 0.20(-\$25) = \$28 - \$5 = \mathbf{+\$23} \implies$ **Buy B!**
     - $P(\text{HP}, \text{Fail}) = 0.40(0.10) = 0.04$; $P(\text{Dud}, \text{Fail}) = 0.60(0.85) = 0.51 \implies P(\text{Fail}) = \mathbf{0.55}$.
     - Posterior given Fail: $P(\text{HP} \mid \text{Fail}) = \frac{4}{55} \approx 7.27\%$, so $\text{EV}(\text{Buy B} \mid \text{Fail}) < 0 \implies$ **Keep A (\$0)**.
   - **EVSI:**
     $$\text{EV}_{\text{with test (before cost)}} = 0.45(\$23) + 0.55(\$0) = \mathbf{\$10.35}$$
     $$\text{EVSI} = \$10.35 - \$0 = \mathbf{\$10.35}$$
   - Since $\text{EVSI}\;(\$10.35) > \text{Test Cost}\;(\$6.00)$, **YES—run the Ramp Bench Test!** Expected net gain $= \$10.35 - \$6.00 = \mathbf{+\$4.35}$.

3. **Sunk Cost:**
   **Zero effect!** The \$45 paid for Battery A is already spent regardless of whether they Keep A, Buy B, or run the test—so it cancels out of every comparison.

</details>

---

### Problem 33 `[Boss Level]` — The Science Olympiad Trivia Showdown
*Integrates: Calibration & Brier Score ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md)) + Kelly Sizing ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md)) + Causal Trade-offs ([Ch 7](../part2-causal-inference/ch07-causal-graphs-and-d-separation.md)) + Game Theory ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md))*

Ryan's team is competing in a Science Olympiad Trivia Showdown with **$100$ points** on the scoreboard. Run the full Unified Thinking Engine across three stages of the match:

1. **Calibration & Kelly Wagering:** On a repeated-style bonus wagering round, Ryan's *true calibrated probability* of answering correctly is **$p = 0.75$** (winning $+w$ if right, losing $-w$ if wrong).
   - Compare the expected **Brier Score** of reporting an honest $0.75$ versus a cocky $0.95$.
   - What is the **Full Kelly wager fraction** $f^*$ (out of $100$ points), and what is its per-round **geometric growth factor** compared to going All-In ($100\%$)?
2. **Causal Trade-Off on the Buzzer:** Buzzing early has *two* causal effects: it boosts your chance of beating the opponent to the buzzer from **$0.40$ to $0.80$**, *but* cutting off the question reduces your accuracy from **$0.80$ to $0.60$**. Correct buzzes earn **+$10$ points**, wrong buzzes lose **-$5$ points**, and getting beat to the buzzer earns **$0$**. Compute the expected points of **Wait ($\operatorname{do}(\text{Early}=0)$)** vs. **Buzz Early ($\operatorname{do}(\text{Early}=1)$)**.
3. **Strategic 2×2 Buzzer Game:** When *both* teams can simultaneously decide to **Wait** or **Buzz Early**, expected points per question are:
   - `(Wait, Wait) = (3.5, 3.5)` · `(Early, Wait) = (4.0, 1.0)` · `(Wait, Early) = (1.0, 4.0)` · `(Early, Early) = (2.0, 2.0)`.
   Identify the game type and find its unique **Nash Equilibrium**.

<details><summary>Step-by-Step Solution</summary>

1. **Calibration & Kelly Wagering:**
   - **Expected Brier Score** (true $p = 0.75$):
     - Honest ($q = 0.75$): $0.75(0.25)^2 + 0.25(0.75)^2 = 0.046875 + 0.140625 = \mathbf{0.1875}$.
     - Overconfident ($q = 0.95$): $0.75(0.05)^2 + 0.25(0.95)^2 = 0.001875 + 0.225625 = \mathbf{0.2275}$.
     - Honesty wins cleanly ($0.1875 < 0.2275$)!
   - **Kelly Fraction:** $f^* = 2p - 1 = 2(0.75) - 1 = \mathbf{0.50}$ (**wager $50$ points**, keeping $50$ safe!).
     - Under Full Kelly ($50\%$): win $\to 1.50\times$, lose $\to 0.50\times$. Geometric growth factor $= (1.50)^{0.75}(0.50)^{0.25} \approx \mathbf{1.1398}$ ($+14.0\%$ compounded per round!).
     - Under All-In ($100\%$): win $\to 2.00\times$, lose $\to 0.00\times$. Geometric growth factor $= (2.00)^{0.75}(0.00)^{0.25} = \mathbf{0}$ (instant elimination the first time you miss!).

2. **Causal Trade-Off on the Buzzer:**
   - **Wait ($\operatorname{do}(\text{Early} = 0)$):**
     $$\mathbb{E}[\text{Points} \mid \operatorname{do}(\text{Wait})] = 0.40 \times \big[0.80(+10) + 0.20(-5)\big] = 0.40 \times (8 - 1) = 0.40 \times 7 = \mathbf{+2.80\text{ points}}$$
   - **Buzz Early ($\operatorname{do}(\text{Early} = 1)$):**
     $$\mathbb{E}[\text{Points} \mid \operatorname{do}(\text{Early})] = 0.80 \times \big[0.60(+10) + 0.40(-5)\big] = 0.80 \times (6 - 2) = 0.80 \times 4 = \mathbf{+3.20\text{ points}}$$
   - **Verdict:** Buzzing Early wins by **$+0.40$ points per question**—the extra buzzer speed more than offsets the drop in accuracy!

3. **Strategic 2×2 Buzzer Game:**
   - Check dominance for Team 1:
     - If Opponent Waits: Early ($4.0$) $>$ Wait ($3.5$).
     - If Opponent Buzzes Early: Early ($2.0$) $>$ Wait ($1.0$).
   - **Buzz Early strictly dominates Wait** for *both* teams!
   - **Game Type:** Classic **Prisoner's Dilemma**!
   - **Unique Nash Equilibrium:** **`(Early, Early)` with payoffs `(2.0, 2.0)`**—worse for both teams than mutual patience `(3.5, 3.5)`, yet unavoidable in a one-shot buzzer race!

</details>

---

Congratulations on working through the Mastery Workbook! Want to test your speed interactively? Launch the **24-Question Interactive Mastery Quiz** inside **[interactive/index.html](../interactive/index.html)**, or jump back to **[Chapter 15: The Unified Thinking Engine](ch15-the-unified-thinking-engine.md)** or the **[Table of Contents](../README.md)**.
