# Chapter 9: Finding Causes Without Experiments (Observational Identification)

> **The Big Question:** You can't randomly assign 1,000 teenagers to smoke for twenty years, or flip a coin to decide who gets emergency surgery—so how can scientists uncover true causal effects from *observational data* alone?

**Estimated reading time:** ~15 minutes

**What You Need First:** Conditional probability and the Law of Total Probability from [Chapter 2](../part1-probability/ch02-conditional-and-bayes.md), Simpson's Paradox and the Ladder of Causation from [Chapter 6](ch06-correlation-causation-and-ladder.md), d-Separation from [Chapter 7](ch07-causal-graphs-and-d-separation.md), and Potential Outcomes and ITT from [Chapter 8](ch08-potential-outcomes-and-experiments.md).

---

## 1. When You Can't Flip a Coin

Randomized Controlled Trials are the gold standard, yet most of the biggest questions in medicine, economics, education, and climate science **cannot** be tested with an RCT:
- You cannot ethically force half of a town to smoke cigarettes and ban the other half from smoking.
- You cannot randomly assign kids to grow up in rich vs. poor neighborhoods.
- You cannot randomly turn off the sun on half the planet to measure climate effects.

Instead, we have **observational data**—records of what people *actually* did in the messy real world. Turning Rung 1 observational data ($P(Y \mid X)$) into a Rung 2 causal effect ($P(Y \mid \operatorname{do}(X=x))$) is called **causal identification**.

Think of this chapter as your **Observational Detective's Field Guide**. Depending on what your causal graph looks like—and whether all confounders are measured or some stay hidden—you have a whole Swiss Army knife of strategies.

| Situation | Best Tool to Reach For |
| :--- | :--- |
| **All confounders $Z$ are measured** | Backdoor Adjustment (Standardization), Propensity Score Matching, or IPW |
| **Unmeasured confounder $U$, clean measured mediator $M$** | Front-Door Criterion |
| **Unmeasured confounder $U$, random "nudge" $Z$ into treatment** | Instrumental Variables (IV) & Wald Estimator |
| **Unmeasured confounder $U$, policy change over time** | Difference-in-Differences (DiD) |
| **Unmeasured confounder $U$, strict score cutoff** | Regression Discontinuity Design (RDD) |

Let's unlock every single one of these tools, starting with the math behind the $\operatorname{do}$-operator.

---

## 2. Pearl's $\operatorname{do}$-Operator and Graph Surgery

In Chapter 8, you saw that flipping a coin to assign treatment $X$ physically cuts all incoming arrows into $X$.

Judea Pearl realized you can simulate that exact same cut *mathematically* on any causal DAG! We call this **graph surgery**:
1. Start with your real-world causal DAG $G$.
2. To evaluate $P(Y \mid \operatorname{do}(X = x))$—meaning *"what happens if we force $X$ to equal $x$?"*—take a pair of scissors and **erase every arrow pointing INTO $X$**. Leave all arrows pointing *out of* $X$ intact!
3. Call this snipped diagram the **mutilated graph** $G_{\bar{X}}$.

```mermaid
flowchart LR
    subgraph G["Original Graph G (Observational)"]
        direction LR
        Z1["Severity (Z)"] --> X1["Treatment (X)"]
        Z1 --> Y1["Recovery (Y)"]
        X1 --> Y1
    end
    subgraph Gcut["After Graph Surgery: do(X = x)"]
        direction LR
        Z2["Severity (Z)"] --> Y2["Recovery (Y)"]
        X2["Treatment forced to x"] --> Y2
    end
```

In the mutilated graph $G_{\bar{X}}$, $Z$ no longer pushes people into Treatment A or Treatment B, so $P(Y \mid \operatorname{do}(X=x))$ is simply the ordinary probability of $Y$ inside that surgically altered world!

---

## 3. The Backdoor Criterion, Stratification, and Standardization

When can we compute $P(Y \mid \operatorname{do}(X=x))$ from ordinary observational data without running an experiment? Whenever we can measure a set of control variables $Z$ that passes Pearl's **Backdoor Criterion**:

A set of variables $Z$ satisfies the **Backdoor Criterion** relative to $(X, Y)$ if:
1. **No descendants of $X$:** Nothing in $Z$ is caused by $X$ (so we never accidentally control for mediators or post-treatment colliders!).
2. **All backdoor paths blocked:** $Z$ blocks every path between $X$ and $Y$ that begins with an arrow **pointing into $X$** (using Chapter 7's d-separation valve rules).

Once $Z$ satisfies the Backdoor Criterion, we unlock the **Backdoor Adjustment Formula** (also called **direct standardization** or the **g-formula**):

$$P(Y = y \mid \operatorname{do}(X = x)) = \sum_z P(Y = y \mid X = x, Z = z)\, P(Z = z)$$

Pause and stare at the **one tiny difference** between this causal formula and ordinary observational conditioning (the Law of Total Probability from Chapter 2):
- **Observing (Rung 1):** $P(Y = y \mid X = x) = \sum_z P(Y = y \mid X = x, Z = z)\, \mathbf{P(Z = z \mid X = x)}$ *(uses the skewed mix of $Z$ among people who chose $x$)*
- **Doing (Rung 2):** $P(Y = y \mid \operatorname{do}(X = x)) = \sum_z P(Y = y \mid X = x, Z = z)\, \mathbf{P(Z = z)}$ *(uses the overall population mix of $Z$!)*

In plain English: **Stratification** splits the data into clean subgroups of $Z$ (like Mild vs. Severe), and **Standardization** recombines those subgroup recovery rates using the **overall population proportions $P(Z = z)$**—as if we gave Treatment $x$ to *everyone* in the clinic!

### Worked Numerical Example: Solving Chapter 6's Knee-Sprain Paradox

Remember our 500 athletes from Chapter 6's Simpson's Paradox?
- **Mild Sprains ($Z = \text{Mild}$):** $50 + 200 = 250$ patients total $\implies P(Z = \text{Mild}) = \frac{250}{500} = \mathbf{0.50}$.
  - Treatment A recovery: $\frac{45}{50} = \mathbf{0.90}$. Treatment B recovery: $\frac{170}{200} = \mathbf{0.85}$.
- **Severe Sprains ($Z = \text{Severe}$):** $200 + 50 = 250$ patients total $\implies P(Z = \text{Severe}) = \frac{250}{500} = \mathbf{0.50}$.
  - Treatment A recovery: $\frac{120}{200} = \mathbf{0.60}$. Treatment B recovery: $\frac{25}{50} = \mathbf{0.50}$.

Here $Z = \{\text{Severity}\}$ is NOT a descendant of $X$ and blocks the only backdoor path ($X \leftarrow Z \to Y$), so it passes the Backdoor Criterion! Let's apply the Backdoor Adjustment Formula step by step:

1. **If we force EVERYONE to get Treatment A ($\operatorname{do}(X = A)$):**
   $$\begin{aligned}
   P(Y = 1 \mid \operatorname{do}(X = A)) &= P(Y=1 \mid A, \text{Mild})\,P(\text{Mild}) + P(Y=1 \mid A, \text{Severe})\,P(\text{Severe}) \\
   &= (0.90)(0.50) + (0.60)(0.50) \\
   &= 0.45 + 0.30 = \mathbf{0.750 \quad (75.0\%)}
   \end{aligned}$$

2. **If we force EVERYONE to get Treatment B ($\operatorname{do}(X = B)$):**
   $$\begin{aligned}
   P(Y = 1 \mid \operatorname{do}(X = B)) &= P(Y=1 \mid B, \text{Mild})\,P(\text{Mild}) + P(Y=1 \mid B, \text{Severe})\,P(\text{Severe}) \\
   &= (0.85)(0.50) + (0.50)(0.50) \\
   &= 0.425 + 0.250 = \mathbf{0.675 \quad (67.5\%)}
   \end{aligned}$$

3. **True Causal ATE (Treatment A minus Treatment B):**
   $$\text{ATE} = 75.0\% - 67.5\% = \mathbf{+7.5\text{ percentage points in favor of Treatment A!}}$$

Compare that to the naive observational difference from Chapter 6 ($66\% - 78\% = -12\%$). Backdoor Adjustment completely un-flipped the paradox and gave us the exact causal boost!

---

## 4. Propensity Scores, Matching, and Inverse Probability Weighting (IPW)

Stratification works effortlessly when there is just 1 confounder (Mild vs. Severe). But what if a hospital has **15 confounders**—age, height, weight, blood pressure, prior injuries, sleep, diet, and more? Splitting 15 binary variables creates $2^{15} = 32{,}768$ tiny boxes, most of which will be completely empty!

In 1983, Paul Rosenbaum and Donald Rubin proved a remarkable shortcut using the **Propensity Score**:
$$e(z) = P(X = 1 \mid Z = z)$$
In plain English, your propensity score is **your probability of receiving the treatment given all your measured confounders $Z$**. Rosenbaum and Rubin proved that **balancing on this single number $e(z)$ automatically balances ALL 15 confounders at once!** (Provided no confounders are unmeasured and Positivity holds: $0 < e(z) < 1$.)

Two favorite tools built on propensity scores are:
1. **Propensity Score Matching:** For each treated person, find an untreated "statistical twin" with nearly the exact same propensity score $e(z)$, and compare outcomes across matched pairs.
2. **Inverse Probability Weighting (IPW):** Instead of throwing away unmatched people, give every person a **weight** equal to the inverse of their chance of getting the treatment they actually got:
   - Treated person ($X = 1$): weight $w_i = \frac{1}{e(z_i)} = \frac{1}{P(X=1 \mid Z=z_i)}$
   - Untreated person ($X = 0$): weight $w_i = \frac{1}{1 - e(z_i)} = \frac{1}{P(X=0 \mid Z=z_i)}$

Why does dividing by probability work? Think of it as **making rare cases count for their missing twins!** If only 1 in 5 Mild patients ($20\%$) got Treatment A, then each Mild-A patient stands in for $\frac{1}{0.20} = 5$ people, building a balanced **pseudo-population** where Severity no longer predicts Treatment!

### Worked Numerical Example: IPW on the Exact Same 500 Knee-Sprain Patients

Let's verify that IPW gives the **EXACT SAME ANSWER** as Backdoor Adjustment!

First, compute each group's propensity score (probability of getting Treatment A vs. B):
- **Mild patients ($250$ total):** $50$ got A $\implies P(A \mid \text{Mild}) = \frac{50}{250} = 0.20$; $200$ got B $\implies P(B \mid \text{Mild}) = \frac{200}{250} = 0.80$.
- **Severe patients ($250$ total):** $200$ got A $\implies P(A \mid \text{Severe}) = \frac{200}{250} = 0.80$; $50$ got B $\implies P(B \mid \text{Severe}) = \frac{50}{250} = 0.20$.

Now compute the IPW weights and the weighted pseudo-population counts:

| Group | Real Patients | Real Recoveries | Prob. of Getting That Treatment | IPW Weight ($1 / p$) | Pseudo-Patients | Pseudo-Recoveries |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Mild, got A | $50$ | $45$ | $0.20$ | $1 / 0.20 = \mathbf{5.00}$ | $50 \times 5 = 250$ | $45 \times 5 = 225.0$ |
| Severe, got A | $200$ | $120$ | $0.80$ | $1 / 0.80 = \mathbf{1.25}$ | $200 \times 1.25 = 250$ | $120 \times 1.25 = 150.0$ |
| Mild, got B | $200$ | $170$ | $0.80$ | $1 / 0.80 = \mathbf{1.25}$ | $200 \times 1.25 = 250$ | $170 \times 1.25 = 212.5$ |
| Severe, got B | $50$ | $25$ | $0.20$ | $1 / 0.20 = \mathbf{5.00}$ | $50 \times 5 = 250$ | $25 \times 5 = 125.0$ |

Look at the Pseudo-Patients column: **250 Mild and 250 Severe in BOTH Treatment A and Treatment B!** Confounding is completely gone! Now divide pseudo-recoveries by pseudo-patients:
- **IPW Recovery Rate for Treatment A:** $\frac{225.0 + 150.0}{250 + 250} = \frac{375.0}{500} = \mathbf{75.0\%}$
- **IPW Recovery Rate for Treatment B:** $\frac{212.5 + 125.0}{250 + 250} = \frac{337.5}{500} = \mathbf{67.5\%}$
- **IPW Causal ATE:** $75.0\% - 67.5\% = \mathbf{+7.5\text{ percentage points!}}$

Identical to the third decimal place! *(Watch out though: if a propensity score is tiny—say $0.005$—the weight $\frac{1}{0.005} = 200$ makes a single person swing the entire average! That is why Positivity / Overlap from Chapter 8 is so vital for IPW.)*

---

## 5. The Front-Door Criterion: Slipping Past an Unmeasured Confounder

Now turn up the difficulty. What if there is an **UNMEASURED confounder $U$**—meaning the backdoor path $X \leftarrow U \to Y$ is **impossible to block**?

In the 1950s, tobacco companies argued: *"Maybe a hidden 'smoking gene' $U$ causes people to crave cigarettes ($X$) AND independently causes lung cancer ($Y$)! Since you can't measure the gene, you can't use Backdoor Adjustment!"*

Judea Pearl discovered an astonishing workaround called the **Front-Door Criterion**. Suppose Smoking ($X$) does not cause Lung Cancer ($Y$) directly by magic—it causes cancer **solely through Tar deposits in the lungs ($M$)**, and the hidden gene $U$ has **no direct arrow into Tar**:

```mermaid
flowchart LR
    U["Hidden Smoking Gene (U — Unmeasured!)"] -.-> X["Smoking (X)"]
    U -.-> Y["Lung Cancer (Y)"]
    X --> M["Tar in Lungs (M)"]
    M --> Y
```

Watch the magic of chaining two backdoor-free steps together:
1. **Step 1 ($X \to M$):** Does the hidden gene $U$ confound the effect of Smoking ($X$) on Tar ($M$)? Check the only non-causal path between $X$ and $M$: $X \leftarrow U \to Y \leftarrow M$. Wait—**$Y$ is a COLLIDER!** Because we do NOT condition on $Y$, that path is **already BLOCKED!** So $P(M = m \mid \operatorname{do}(X = x)) = P(M = m \mid X = x)$!
2. **Step 2 ($M \to Y$):** Now how do we find the causal effect of Tar ($M$) on Cancer ($Y$)? Look at the only backdoor path from $M$ to $Y$: $M \leftarrow X \leftarrow U \to Y$. We can **block it by conditioning on Smoking ($X$)**! So by the Backdoor Formula applied to $M \to Y$:
   $$P(Y = y \mid \operatorname{do}(M = m)) = \sum_{x'} P(Y = y \mid X = x', M = m)\, P(X = x')$$
   *(Why write $x'$—"x-prime"—instead of $x$? Because $x'$ is just a temporary summing variable that loops over EVERY smoking value, $0$ and $1$, keeping it separate from the specific intervention $x$ we are studying in Step 3!)*
3. **Step 3 (Chain them together!):** Multiply the chance of getting Tar level $m$ when forced to smoke ($x$) by the causal cancer risk of Tar level $m$, and sum over $m$:
   $$P(Y = y \mid \operatorname{do}(X = x)) = \sum_m P(M = m \mid X = x) \sum_{x'} P(Y = y \mid X = x', M = m)\, P(X = x')$$

### Worked Numerical Example: Defeating the Hidden Gene

Suppose in a population (with an unmeasured gene $U$ we can NEVER see!), we observe only Smoking ($X$), Tar ($M$), and Cancer ($Y$):
- Half the population smokes: $P(X = 1) = 0.50$, $P(X = 0) = 0.50$.
- Tar depends cleanly on smoking: $P(M = 1 \mid X = 1) = 0.90$ (so $P(M = 0 \mid X = 1) = 0.10$) and $P(M = 1 \mid X = 0) = 0.10$ (so $P(M = 0 \mid X = 0) = 0.90$).
- Observed cancer rates split by $(X, M)$ are:
  - $P(Y=1 \mid X=1, M=1) = 0.74$, $\quad P(Y=1 \mid X=0, M=1) = 0.56$
  - $P(Y=1 \mid X=1, M=0) = 0.34$, $\quad P(Y=1 \mid X=0, M=0) = 0.16$
- First, check what a naive analyst sees overall (using the Law of Total Probability):
  - Smokers: $P(Y=1 \mid X=1) = (0.90)(0.74) + (0.10)(0.34) = 0.666 + 0.034 = \mathbf{0.70}$
  - Non-smokers: $P(Y=1 \mid X=0) = (0.10)(0.56) + (0.90)(0.16) = 0.056 + 0.144 = \mathbf{0.20}$
  - Naive overall difference: $0.70 - 0.20 = \mathbf{+0.50}$, heavily inflated by the hidden gene $U$!

Now watch the Front-Door Formula wipe out the hidden gene $U$:

1. **Causal effect of Tar ($M$) on Cancer ($Y$), adjusting for $X$:**
   - For High Tar ($M = 1$):
     $$P(Y=1 \mid \operatorname{do}(M=1)) = (0.74)(0.50) + (0.56)(0.50) = 0.37 + 0.28 = \mathbf{0.65}$$
   - For Low Tar ($M = 0$):
     $$P(Y=1 \mid \operatorname{do}(M=0)) = (0.34)(0.50) + (0.16)(0.50) = 0.17 + 0.08 = \mathbf{0.25}$$

2. **Chain $X \to M$ with $\operatorname{do}(M) \to Y$:**
   - If forced to smoke ($\operatorname{do}(X = 1)$):
     $$P(Y=1 \mid \operatorname{do}(X=1)) = (0.90)(0.65) + (0.10)(0.25) = 0.585 + 0.025 = \mathbf{0.610}$$
   - If forced NOT to smoke ($\operatorname{do}(X = 0)$):
     $$P(Y=1 \mid \operatorname{do}(X=0)) = (0.10)(0.65) + (0.90)(0.25) = 0.065 + 0.225 = \mathbf{0.290}$$

3. **True Causal Effect of Smoking on Cancer:**
   $$\text{ATE} = 0.610 - 0.290 = \mathbf{+0.320 \quad (+32\text{ percentage points})}$$

Without ever laying eyes on the hidden gene $U$, Front-Door stripped away the $+0.18$ of confounding bias and extracted the exact $+0.32$ causal effect!

> **Pause & Predict #1:** Suppose the hidden gene $U$ ALSO caused people to clear tar out of their lungs slowly—adding an arrow $U \to M$ to the Smoking-Tar-Cancer graph. Would the Front-Door Criterion still work?
>
> <details>
> <summary>Check your thinking</summary>
>
> **NO!** If there were an arrow $U \to M$, then $X \leftarrow U \to M$ would become an unblocked backdoor path between Smoking ($X$) and Tar ($M$). Step 1 ($P(M \mid \operatorname{do}(X)) = P(M \mid X)$) would fail! Front-Door requires that ALL causal paths from $X$ to $Y$ pass through $M$, there is no unblocked backdoor path from $X$ to $M$, and $X$ blocks all backdoor paths from $M$ to $Y$.
>
> </details>

---

## 6. Natural Experiments: IV, Difference-in-Differences, and Regression Discontinuity

Even when there is an unmeasured confounder $U$ AND no clean Front-Door mediator, clever detectives hunt for **Natural Experiments**—real-world quirks (lotteries, policy changes, sudden cutoffs, weather shocks) where nature or institutions accidentally run a near-experiment for us!

Let's learn the **big three** quasi-experimental tools used across economics, medicine, and data science.

### Tool 1: Instrumental Variables (IV), the Wald Estimator, and LATE

Suppose we want the causal effect of attending an after-school **Coding Club ($X$)** on **Coding Test Scores ($Y$)**, where unmeasured **Motivation ($U$)** confounds both $X$ and $Y$.

Now suppose the school held a **random lottery ($Z$)** giving extra invitations ($Z = 1$) to half the students, while some uninvited students ($Z = 0$) still found a way to join on their own.

```mermaid
flowchart LR
    Z["Lottery Invite (Z — Instrument)"] --> X["Attends Club (X)"]
    X --> Y["Test Score (Y)"]
    U["Unmeasured Motivation (U)"] -.-> X
    U -.-> Y
```

A variable $Z$ is a valid **Instrumental Variable (IV)** if it satisfies **three strict rules**:
1. **Relevance:** $Z$ actually changes the probability of getting $X$ ($Z \to X$ is real and strong).
2. **Exclusion Restriction:** $Z$ affects $Y$ **ONLY** through $X$ (no direct arrow $Z \to Y$—just receiving a lottery slip without attending does nothing to your coding skills!).
3. **Independence (Exchangeability):** $Z$ shares no unmeasured confounders with $Y$ (random lottery!).

To estimate a clean causal effect, we add one gentle fourth rule—**Monotonicity ("No Defiers")**: getting invited never makes someone *refuse* to go when they otherwise would have gone. Under these rules, students fall into three groups: **Always-Takers** (attend no matter what), **Never-Takers** (skip no matter what), and **Compliers** (attend *if and only if* invited).

Because Always-Takers and Never-Takers don't change their behavior when $Z$ flips, the **entire** effect of the lottery $Z$ on test scores $Y$ comes purely from the **Compliers**! So the **Wald Estimator** divides the Intention-to-Treat score jump by the jump in attendance:

$$\text{LATE} = \frac{\mathbb{E}[Y \mid Z = 1] - \mathbb{E}[Y \mid Z = 0]}{P(X = 1 \mid Z = 1) - P(X = 1 \mid Z = 0)}$$

#### Worked Numerical Example: Computing LATE with the Wald Estimator

Suppose in our school lottery:
- **Invited group ($Z = 1$):** $80\%$ attend the Coding Club ($20\%$ Always-Takers + $60\%$ Compliers), and average test score is $\mathbf{80.0}$.
- **Control group ($Z = 0$):** $20\%$ still find a way to attend ($20\%$ Always-Takers), and average test score is $\mathbf{74.0}$.

Plug straight into the Wald Estimator:
- **Numerator (ITT effect on score):** $80.0 - 74.0 = \mathbf{+6.0\text{ points}}$.
- **Denominator (First-stage attendance jump = share of Compliers):** $0.80 - 0.20 = \mathbf{0.60}$.
- **Wald Estimate (LATE):**
  $$\text{LATE} = \frac{6.0}{0.60} = \mathbf{+10.0\text{ points!}}$$

Notice the name: **LATE** stands for **Local Average Treatment Effect**—it measures the exact causal effect *specifically for Compliers* (the $60\%$ of students whose attendance was nudged by the lottery), not necessarily for Always-Takers or Never-Takers!

### Tool 2: Difference-in-Differences (DiD) and Parallel Trends

Suppose **City A** launches a **Free School Breakfast Program** in Year 2, while neighboring **City B** does not. We can't just compare City A and City B in Year 2—maybe City B already had higher attendance to begin with! And we can't just compare City A before vs. after—maybe a milder winter boosted attendance everywhere in Year 2!

**Difference-in-Differences (DiD)** cancels out *both* permanent city differences AND shared year-to-year trends by taking a **difference of two differences**:

| Group | Year 1 (Before) | Year 2 (After) | Change Over Time ($\Delta$) |
| :--- | :---: | :---: | :---: |
| **City A (Treated in Year 2)** | $72$ | $82$ | $82 - 72 = \mathbf{+10}$ |
| **City B (Control — Never Treated)** | $76$ | $80$ | $80 - 76 = \mathbf{+4}$ |
| **Difference-in-Differences** | | | $10 - 4 = \mathbf{+6\text{ points!}}$ |

Step-by-step logic:
1. City B's attendance rose by $+4$ points from Year 1 to Year 2 *without* free breakfast (that captures the shared Year 2 weather/calendar trend!).
2. Under the **Parallel Trends Assumption**—assuming City A would also have risen by $+4$ points (from $72$ to $76$) if it had NOT launched free breakfast—we compare City A's actual score ($82$) against its counterfactual baseline ($76$):
   $$\text{DiD} = (82 - 72) - (80 - 76) = 10 - 4 = \mathbf{+6\text{ points}}$$

**The make-or-break assumption:** **Parallel Trends!** Notice City A and City B do NOT have to start at the same level ($72$ vs. $76$ is totally fine!), as long as their *trends* would have moved in parallel without treatment. Scientists always plot **pre-treatment years** (Years $-3, -2, -1$) to check whether both cities were already moving on parallel tracks before the policy began.

### Tool 3: Regression Discontinuity Design (RDD) — Sharp and Fuzzy

Suppose a middle school gives **free after-school math tutoring** to any student who scores **strictly below 70** on a fall placement exam. Students who score **70 or above** do not get tutoring.

Can you compare a student who scored 45 against a student who scored 95? Of course not—their starting math skill is totally different!

Now zoom right up to the **cutoff $c = 70$**. Compare students who scored **69** (barely got tutoring!) with students who scored **70** (barely missed tutoring!). On a 100-point quiz, scoring 69 vs. 70 is basically **random luck**—a single silly arithmetic slip or lucky guess! Right at the threshold, nature hands us a **local randomized experiment**!

```
Spring Math Score (Y)
  85 |                                 /
  80 |                         /      /
  76 |               * (70-)  /
  70 |              /| * (70+)   <-- Causal Jump = +6 points!
  65 |             / |
     +------------+--+------------------> Fall Placement Score (s)
                 60  70 (Cutoff)   85
```

1. **Sharp RDD:** Everyone strictly below $70$ gets tutoring ($P = 1$), and everyone at $70$ or above gets zero tutoring ($P = 0$).
   - Suppose below the cutoff, spring scores follow the trend line $Y_{\text{below}}(s) = 0.8s + 20$. Approaching $70$ from below ($70^-$): $0.8(70) + 20 = 56 + 20 = \mathbf{76.0}$.
   - Suppose above the cutoff, spring scores follow $Y_{\text{above}}(s) = 0.8s + 14$. Approaching $70$ from above ($70^+$): $0.8(70) + 14 = 56 + 14 = \mathbf{70.0}$.
   - **Sharp RDD Causal Effect right at the cutoff:** $76.0 - 70.0 = \mathbf{+6.0\text{ points!}}$

2. **Fuzzy RDD:** What if scoring below 70 doesn't *guarantee* tutoring—it just makes you *eligible*, jumping attendance probability from $15\%$ (above 70) to $75\%$ (below 70), a jump of $\Delta P = 0.75 - 0.15 = 0.60$?
   - Now crossing the cutoff acts just like an **Instrumental Variable**! If the observed jump in spring scores right at $70$ is $+3.6$ points, we divide by the jump in treatment probability (just like the Wald Estimator!):
     $$\text{Fuzzy RDD Effect} = \frac{+3.6}{0.75 - 0.15} = \frac{3.6}{0.60} = \mathbf{+6.0\text{ points!}}$$

> **Pause & Predict #2:** Look closely at the Tutoring RDD above (cutoff at $70$). Suppose kind-hearted teachers look at students who scored 68 or 69 and secretly bump their fall quiz up to a 70 so they feel better—OR nudge favorite 71-scorers down to 69 so they can get free tutoring. What happens to the RDD assumption right at the cutoff?
>
> <details>
> <summary>Check your thinking</summary>
>
> **It breaks RDD!** RDD relies on students just below 70 and just above 70 being essentially identical except for random exam noise. If teachers or students can **manipulate** which side of the cutoff they land on (called **bunching** or **sorting at the threshold**), the two sides are no longer comparable! (Data detectives check for this by plotting a histogram of scores—if there is a suspicious spike at 69 and a dip at 70, manipulation happened!)
>
> </details>

---

## 7. Pearl's Three Rules of do-Calculus (The Master Key)

Backdoor Adjustment, Front-Door Adjustment, and dozens of even trickier causal puzzles all look like separate clever tricks—until you realize they all spring from **one single three-rule engine**: Judea Pearl's **do-calculus**.

Think of do-calculus like algebra rules for removing $\operatorname{do}(\cdot)$ signs! Your goal is to start with a Rung 2 interventional expression $P(Y \mid \operatorname{do}(X))$ and rewrite it step by step until **zero $\operatorname{do}(\cdot)$ symbols remain**—leaving only Rung 1 observational probabilities you can measure directly from data!

In plain English, the three rules simply check d-separation on slightly snipped versions of your DAG:
1. **Rule 1 (Ignore irrelevant observations):** You can add or drop an observed variable $Z$ from inside $P(Y \mid \operatorname{do}(X), Z, W)$ whenever $Z$ is d-separated from $Y$ after snipping arrows into $X$.
2. **Rule 2 (Swap $\operatorname{do}$ for observing):** You can replace $\operatorname{do}(Z)$ with ordinary observation $Z$ whenever every backdoor path from $Z$ to $Y$ is blocked (so observing $Z$ behaves just like intervening on $Z$!).
3. **Rule 3 (Drop useless interventions):** You can delete $\operatorname{do}(Z)$ completely whenever $Z$ has no active causal path left to $Y$ (like trying to intervene on the barometer needle to change rain!).

> **Level-Up Math (Optional Deep Dive):** Let $G_{\bar{X}}$ denote graph $G$ with all incoming arrows to $X$ deleted, and $G_{\underline{Z}}$ denote $G$ with all outgoing arrows from $Z$ deleted. Pearl's three rules of **do-calculus** state:
> - **Rule 1 (Insertion/deletion of observations):**
>   $$P(y \mid \operatorname{do}(x), z, w) = P(y \mid \operatorname{do}(x), w) \quad \text{if } (Y \perp\!\!\!\perp Z \mid X, W)_{G_{\bar{X}}}$$
> - **Rule 2 (Action/observation exchange):**
>   $$P(y \mid \operatorname{do}(x), \operatorname{do}(z), w) = P(y \mid \operatorname{do}(x), z, w) \quad \text{if } (Y \perp\!\!\!\perp Z \mid X, W)_{G_{\bar{X}\underline{Z}}}$$
> - **Rule 3 (Insertion/deletion of actions):**
>   $$P(y \mid \operatorname{do}(x), \operatorname{do}(z), w) = P(y \mid \operatorname{do}(x), w) \quad \text{if } (Y \perp\!\!\!\perp Z \mid X, W)_{G_{\bar{X}\overline{Z(W)}}}$$
>   where $Z(W)$ is the set of nodes in $Z$ that are not ancestors of any node in $W$ in $G_{\bar{X}}$.
>
> **The Completeness Theorem (Huang & Valtorta; Shpitser & Pearl, 2006):** These three rules are **sound AND complete** for nonparametric causal identification in DAGs! That means if a causal effect $P(y \mid \operatorname{do}(x))$ *can* be computed from observational data plus your DAG without extra parametric assumptions, **some sequence of Rules 1–3 is guaranteed to derive the exact formula**. Conversely, if no sequence of Rules 1–3 can eliminate all $\operatorname{do}(\cdot)$ operators, then **it is mathematically proven to be impossible** to identify that effect from the DAG and observational data alone!

> **Pause & Predict #3:** Match each of the following three real-world scenarios to the best observational method (**Backdoor Adjustment**, **Instrumental Variables**, **Difference-in-Differences**, or **Regression Discontinuity**):
> 1. *A university grants a \$5,000 scholarship strictly to applicants with a GPA of $3.50$ or higher, and we want the scholarship's effect on graduation rates.*
> 2. *State X bans cell phones in classrooms in 2026 while neighboring State Y does not; we have test-score records for both states from 2023 to 2027.*
> 3. *A hospital records every variable that doctors use to choose between Drug A and Drug B (age, blood pressure, severity), and we want the overall causal effect of Drug A vs. Drug B.*
>
> <details>
> <summary>Check your thinking</summary>
>
> 1. **Regression Discontinuity Design (RDD):** Clean numerical cutoff at GPA $3.50$—compare students just above ($3.50$–$3.52$) vs. just below ($3.48$–$3.49$)!
> 2. **Difference-in-Differences (DiD):** Policy kicks in at a clear date in one state and not its neighbor, with multi-year pre-trends (2023–2025) to check Parallel Trends!
> 3. **Backdoor Adjustment (or Propensity Score / IPW):** Every confounder driving treatment choice is measured, so we can block all backdoor paths directly!
>
> </details>

---

## 8. Watch Out! Common Traps

1. **Trap: "Propensity Scores and IPW fix UNMEASURED confounders."**
   *Correction:* **NO!** Propensity Score Matching and IPW are simply clever computational ways to perform **Backdoor Adjustment**. If an important confounder $U$ is *not* in your dataset, Propensity Scores cannot balance it!
2. **Trap: "Using a 'Weak Instrument' in IV."**
   *Correction:* Look at the Wald Estimator denominator: $P(X=1 \mid Z=1) - P(X=1 \mid Z=0)$. If your instrument $Z$ barely nudges treatment (say a tiny $0.01$ difference!), dividing by $0.01$ blows up tiny sampling noise or tiny exclusion violations by a factor of $100\times$!
3. **Trap: "Assuming RDD or LATE applies to the ENTIRE population."**
   *Correction:* RDD estimates the causal effect *locally right at the cutoff* (students near score $70$, not students scoring $99$). Similarly, IV's LATE estimates the effect *specifically for Compliers*. Be honest about *who* your causal estimate describes!

---

## Chapter Takeaways

- **Graph surgery** models an intervention $\operatorname{do}(X=x)$ by erasing all arrows pointing into $X$.
- **Backdoor Adjustment (Standardization)** reweights subgroup outcomes by the overall population mix $P(Z=z)$, removing confounding whenever all backdoor paths can be blocked by measured non-descendants of $X$.
- **Propensity Scores ($e(z) = P(X=1 \mid Z=z)$)** compress many confounders into a single balancing score powering **Matching** and **Inverse Probability Weighting (IPW)**—which gives the exact same answer as Backdoor Adjustment.
- When confounders stay hidden ($U$), we can still identify causal effects using the **Front-Door Criterion** (via a clean mediator $M$), **Instrumental Variables** (Wald Estimator $\implies$ LATE for Compliers), **Difference-in-Differences** (under Parallel Trends), or **Sharp/Fuzzy Regression Discontinuity** (near a cutoff).
- **Pearl's 3 Rules of do-Calculus** are **complete**: they decide, once and for all, whether any causal effect can be extracted from a DAG and observational data.

**Next Up:** Everything in Chapters 8 and 9 lived on **Rung 2 (Doing)**—measuring average causal effects across groups. Now it is time to climb to the top of the Ladder of Causation: **Rung 3 (Imagining)**. In **Chapter 10 (Counterfactuals, Structural Models, and Causal Discovery)**, you will rewind time for a *single* individual, untangle direct vs. indirect causes, test algorithms for fairness, and learn how computers can discover causal arrows directly from raw data.
