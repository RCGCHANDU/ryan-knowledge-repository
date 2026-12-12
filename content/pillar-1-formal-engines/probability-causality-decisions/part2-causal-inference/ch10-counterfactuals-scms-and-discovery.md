# Chapter 10: Counterfactuals, Structural Models, and Causal Discovery

> **The Big Question:** How can you rewind time to answer *"What would have happened to ME if I had made a different choice last night?"*—and how can computers discover causal arrows straight from raw data when nobody hands them a graph?

**Estimated reading time:** ~15 minutes

**What You Need First:** The Ladder of Causation from [Chapter 6](ch06-correlation-causation-and-ladder.md), d-Separation and colliders from [Chapter 7](ch07-causal-graphs-and-d-separation.md), Potential Outcomes from [Chapter 8](ch08-potential-outcomes-and-experiments.md), and Graph Surgery from [Chapter 9](ch09-observational-identification.md).

---

## 1. Maya's Morning Regret (Welcome to Rung 3)

Last night, Maya stayed up until midnight finishing a boss level in her favorite game instead of going to bed at 9:30 PM. This morning, she took a quick attention warm-up check (scoring **58** out of 100) and then took her history quiz, scoring **67**—missing her goal of **80**.

Sitting at lunch, Maya wonders: *"If I had shut off the console and gotten 8 hours of sleep last night, would I have broken 80 on that quiz?"*

Notice why even a million-student RCT (Rung 2) cannot directly answer Maya's question! An RCT tells us the *average* boost of sleep across all students. Maya isn't asking about an average stranger—she is asking about **herself, on this specific quiz, using the clues we ALREADY saw** (her actual focus of 58 and actual quiz score of 67)!

To climb to **Rung 3 (Imagining / Counterfactuals)** of Pearl's Ladder, we need to look *under the hood* of a Causal DAG at the mathematical engine running inside it: a **Structural Causal Model (SCM)**.

---

## 2. Structural Causal Models (SCMs): The Engine Under the DAG

A DAG tells you *which* variables listen to *which* other variables (the qualitative arrows). A **Structural Causal Model (SCM)** goes one level deeper and writes down the **exact recipe rules** nature uses to compute each variable!

Every SCM is built from three ingredients, written as $\mathcal{M} = (U, V, F)$:

1. **$U$ — Exogenous (Background) Variables:** All the outside, unmodeled factors unique to an individual or a specific moment—Maya's baseline energy, how well she already knew the chapter, or pure luck on the quiz questions.
2. **$V$ — Endogenous (Inside) Variables:** The main variables inside your causal story—Sleep ($X$), Morning Focus ($M$), and Quiz Score ($Y$).
3. **$F$ — Structural Equations:** One deterministic recipe rule for each variable in $V$, telling it how to compute its value from its parents in the graph and its own background noise $U$.

Here is the crucial twist: structural equations use a **one-way assignment arrow `:=`** (read *"is determined by"*) instead of an ordinary symmetric algebra `=` sign!
- In algebra, $y = 2x$ means the exact same thing as $x = y / 2$.
- In an SCM, $Y := 2X$ means **"nature sets $Y$ by doubling $X$."** Reaching in to change $X$ doubles $Y$, whereas reaching in to change $Y$ does **NOT** rewrite $X$!

Every SCM automatically draws a unique DAG: simply draw an arrow from each variable on the right-hand side of a recipe to the variable on the left-hand side!

---

## 3. Pearl's 3-Step Counterfactual Recipe: Abduction $\to$ Action $\to$ Prediction

Once you have an SCM, computing an individual counterfactual follows a remarkably clean **3-step time-machine recipe**:

1. **Step 1 — Abduction (Use clues to infer the hidden $U$):** Plug what *actually happened* into the structural equations to solve for this specific person's hidden background variables $U$. *(Think of a detective learning Maya's personal baseline from her actual scores!)*
2. **Step 2 — Action (Do graph surgery):** Replace the equation for the treatment variable $X$ with the imagined counterfactual choice ($X := x$), while **keeping $U$ completely frozen** (same Maya, same quiz, same day!).
3. **Step 3 — Prediction (Run the new world forward):** Plug the new $X = x$ and the frozen $U$ values into the remaining equations to compute the counterfactual outcome!

### Worked Numerical Example: Rewinding Maya's Quiz

Suppose Maya's sleep-and-quiz world follows this simple SCM (all scores on a 0–100 scale):
- **Sleep ($X$):** $X := U_X$ *(where $X = 1$ means 8+ hours of sleep, $X = 0$ means stayed up late)*
- **Morning Focus ($M$):** $M := 50 + 20X + U_M$ *(good sleep boosts morning focus by $+20$ points)*
- **History Quiz Score ($Y$):** $Y := 30 + 0.5M + 4X + U_Y$ *(each focus point adds $0.5$ to the quiz, AND sleep directly strengthens overnight memory for an extra $+4$ points!)*

```mermaid
flowchart LR
    X["Good Sleep (X)"] --> M["Morning Focus (M)"]
    M --> Y["History Quiz Score (Y)"]
    X --> Y
```

**What actually happened to Maya:**
She stayed up late ($X = 0$), got Morning Focus $M = 58$, and scored $Y = 67$ on the quiz.

**Counterfactual Question:** What would Maya's quiz score have been if she had gotten 8+ hours of sleep ($X = 1$)? Let's run the 3 steps!

- **Step 1: Abduction (Solve for Maya's hidden $U_M$ and $U_Y$)**
  - From Maya's actual Morning Focus ($M = 58$ when $X = 0$):
    $$58 = 50 + 20(0) + U_M \implies U_M = 58 - 50 = \mathbf{8}$$
    *(Aha! Maya naturally had $+8$ points more baseline focus than average!)*
  - From Maya's actual Quiz Score ($Y = 67$ when $X = 0$ and $M = 58$):
    $$67 = 30 + 0.5(58) + 4(0) + U_Y$$
    $$67 = 30 + 29 + U_Y \implies 67 = 59 + U_Y \implies U_Y = 67 - 59 = \mathbf{8}$$
    *(Maya also knew $+8$ points more history than average!)*

- **Step 2: Action (Perform graph surgery: set $X := 1$)**
  Keep $U_M = 8$ and $U_Y = 8$ locked in place, and overwrite $X := 1$.

- **Step 3: Prediction (Run the equations forward!)**
  - Counterfactual Morning Focus:
    $$M_{X=1} = 50 + 20(1) + 8 = 50 + 20 + 8 = \mathbf{78}$$
  - Counterfactual History Quiz Score:
    $$Y_{X=1} = 30 + 0.5(78) + 4(1) + 8 = 30 + 39 + 4 + 8 = \mathbf{81}$$

**Answer:** If Maya had gone to bed on time, she would have scored **81**—clearing her goal of 80! Getting 8+ hours of sleep would have gained her $81 - 67 = \mathbf{+14\text{ points}}$.

> **Pause & Predict #1:** Using the EXACT same SCM ($M := 50 + 20X + U_M$ and $Y := 30 + 0.5M + 4X + U_Y$), suppose Maya's friend Noah **DID** get 8+ hours of sleep ($X = 1$), had Morning Focus $M = 64$, and scored $Y = 76$ on the quiz. Run Abduction $\to$ Action $\to$ Prediction to find out what Noah would have scored if he had stayed up late ($X = 0$)!
>
> <details>
> <summary>Check your thinking</summary>
>
> 1. **Abduction:**
>    - From $64 = 50 + 20(1) + U_M \implies 64 = 70 + U_M \implies U_M = -6$.
>    - From $76 = 30 + 0.5(64) + 4(1) + U_Y \implies 76 = 30 + 32 + 4 + U_Y = 66 + U_Y \implies U_Y = 10$.
> 2. **Action:** Set $X := 0$, keeping $U_M = -6$ and $U_Y = 10$.
> 3. **Prediction:**
>    - $M_{X=0} = 50 + 20(0) + (-6) = 44$.
>    - $Y_{X=0} = 30 + 0.5(44) + 4(0) + 10 = 30 + 22 + 0 + 10 = \mathbf{62}$!
> Staying up late would have dropped Noah's score from 76 down to **62** (a $-14$-point loss!).
>
> </details>

---

## 4. Probabilities of Necessity and Sufficiency (PN, PS, PNS)

In medicine, law, and everyday blame, we often deal with **yes/no** events: *Did taking this pill ($X=1$) cure my headache ($Y=1$)? Did texting while driving ($X=1$) cause the crash ($Y=1$)?*

Judea Pearl defined **three crisp counterfactual probabilities** that capture "credit" and "blame":

1. **Probability of Necessity ($\text{PN}$)** — *"Was $X$ necessary for $Y$?" ("But-for" causation)*
   $$\text{PN} = P(Y_{X=0} = 0 \mid X = 1, Y = 1)$$
   *Plain English:* Given that $X$ happened AND $Y$ happened, what is the chance $Y$ would **NOT** have happened without $X$? *(In a courtroom, lawyers ask: "But for the defendant's mistake, would the injury have occurred?" Usually $\text{PN} > 50\%$ is the legal "more likely than not" standard!)*

2. **Probability of Sufficiency ($\text{PS}$)** — *"Would $X$ have been enough to cause $Y$?"*
   $$\text{PS} = P(Y_{X=1} = 1 \mid X = 0, Y = 0)$$
   *Plain English:* Given that $X$ did NOT happen and $Y$ did NOT happen, what is the chance that turning on $X$ would have **made $Y$ happen**?

3. **Probability of Necessity and Sufficiency ($\text{PNS}$)** — *"Does $Y$ happen IF AND ONLY IF $X$ happens?"*
   $$\text{PNS} = P(Y_{X=1} = 1,\; Y_{X=0} = 0)$$
   *Plain English:* What fraction of the entire population are "switchers" who get $Y=1$ when given $X=1$, AND get $Y=0$ when given $X=0$?

### Why Rung 3 Truly Beats Rung 2: A Mind-Bending Example

Suppose an RCT tests an herbal tea ($X$) for curing hiccups ($Y$). In the experiment, **50% recover with the tea** ($P(Y=1 \mid \operatorname{do}(X=1)) = 0.50$) and **50% recover without the tea** ($P(Y=1 \mid \operatorname{do}(X=0)) = 0.50$). So $\text{ATE} = 0.50 - 0.50 = \mathbf{0}$!

Now compare two totally different worlds that BOTH produce that *exact same RCT result*:
- **World A (Totally Harmless Water):** The tea does nothing to anyone. $50\%$ of people are "Always-Recover" ($Y(1)=1, Y(0)=1$) and $50\%$ are "Never-Recover" ($Y(1)=0, Y(0)=0$). Here $\text{PNS} = \mathbf{0}$ and $\text{PN} = \mathbf{0}$!
- **World B (Wild Biological Split):** $50\%$ of people are "Helped" ($Y(1)=1, Y(0)=0$—the tea cures them!), while the other $50\%$ are "Harmed" ($Y(1)=0, Y(0)=1$—the tea *triggers* hiccups in people who otherwise would have stopped!). Still $50\%$ recover with tea and $50\%$ without ($\text{ATE} = 0$!), **YET** here $\text{PNS} = \mathbf{0.50}$ and for anyone who drank tea and recovered, $\text{PN} = \mathbf{100\%}$!

That proves why **Rung 3 cannot be answered by Rung 2 experiments alone**—you need extra structural knowledge (like **Monotonicity**: knowing a medicine never *harms* anyone, $Y_i(1) \ge Y_i(0)$)!

#### Worked Numerical Example: Computing PN, PS, and PNS Under Monotonicity

Suppose an RCT tests a safe headache pill ($X$) that **never makes headaches worse** (Monotonicity: $0\%$ Harmed!). The population splits into three types:
- **$20\%$ Always-Recover:** $Y(1) = 1, Y(0) = 1$ *(headache fades on its own either way)*
- **$50\%$ Helped (Switchers):** $Y(1) = 1, Y(0) = 0$ *(cured if and only if they take the pill)*
- **$30\%$ Never-Recover:** $Y(1) = 0, Y(0) = 0$ *(stubborn headache even with the pill)*

Check the RCT probabilities: $P(Y=1 \mid \operatorname{do}(X=1)) = 0.20 + 0.50 = 0.70$, and $P(Y=1 \mid \operatorname{do}(X=0)) = 0.20$.

Now compute all three Rung 3 probabilities (since $X$ was randomized, treatment is independent of type):
1. **$\text{PNS}$** (share of Switchers):
   $$\text{PNS} = 0.50 = \mathbf{50.0\%}$$
   *(Notice that under Monotonicity, $\text{PNS} = P(Y=1 \mid \operatorname{do}(X=1)) - P(Y=1 \mid \operatorname{do}(X=0)) = 0.70 - 0.20 = 0.50$!)*
2. **$\text{PN}$** (Leo took the pill and his headache vanished—what's the chance the pill actually did it?):
   Out of the $70\%$ who recover with the pill ($20\%$ Always-Recover + $50\%$ Helped), only the $50\%$ Helped would *not* have recovered without it:
   $$\text{PN} = \frac{0.50}{0.70} = \frac{5}{7} \approx \mathbf{71.4\%}$$
3. **$\text{PS}$** (Sam skipped the pill and still has a headache—what's the chance taking the pill would have cured Sam?):
   Out of the $80\%$ who still have headaches without the pill ($50\%$ Helped + $30\%$ Never-Recover), the $50\%$ Helped would have been cured:
   $$\text{PS} = \frac{0.50}{0.80} = \frac{5}{8} = \mathbf{62.5\%}$$

---

## 5. Mediation Analysis and Counterfactual Fairness

Counterfactuals also let us split a cause into *how* it works—and check whether algorithms treat people fairly!

### Mediation Analysis: Direct vs. Indirect Effects

Look back at Maya's Sleep ($X$) $\to$ Morning Focus ($M$) $\to$ Quiz Score ($Y$) model, which also had a direct arrow $X \to Y$ (overnight memory consolidation). Getting good sleep gave Maya a **Total Effect (TE)** of $+14$ points. How much of that $+14$ came **directly** from overnight memory consolidation, and how much traveled **indirectly** through sharper Morning Focus?

Using nested counterfactuals $Y_{x, M_{x'}}$ (*"Maya's score if sleep is set to $x$, while Morning Focus is set to whatever level it naturally would have reached under sleep $x'$."*):
- **Natural Direct Effect (NDE):** Flip sleep from $0$ to $1$, while holding Morning Focus frozen at its no-sleep level ($M_0 = 58$):
  $$Y_{1, M_0} = 30 + 0.5(58) + 4(1) + 8 = 30 + 29 + 4 + 8 = 71$$
  $$\text{NDE} = Y_{1, M_0} - Y_{0, M_0} = 71 - 67 = \mathbf{+4\text{ points}}$$
- **Natural Indirect Effect (NIE):** Keep sleep fixed at $1$, and let Morning Focus rise from its no-sleep level ($M_0 = 58$) to its good-sleep level ($M_1 = 78$):
  $$\text{NIE} = Y_{1, M_1} - Y_{1, M_0} = 81 - 71 = \mathbf{+10\text{ points}}$$

Check the sum: **$+4\text{ (direct)} + 10\text{ (indirect through focus)} = +14\text{ points (Total Effect)!}$**

> **Level-Up Math (Optional Deep Dive):** In general (even for nonlinear models with $X \times M$ interactions), the Total Effect $\text{TE} = \mathbb{E}[Y_{1, M_1} - Y_{0, M_0}]$ decomposes cleanly by adding and subtracting $\mathbb{E}[Y_{1, M_0}]$:
> $$\text{TE} = \underbrace{\mathbb{E}[Y_{1, M_0} - Y_{0, M_0}]}_{\text{Pure Natural Direct Effect (NDE}_0\text{)}} + \underbrace{\mathbb{E}[Y_{1, M_1} - Y_{1, M_0}]}_{\text{Total Natural Indirect Effect (NIE}_1\text{)}}.$$
> In linear SCMs with no $X \times M$ interaction, $\text{NDE}_0 = \text{NDE}_1$ and $\text{NIE}_0 = \text{NIE}_1$, so the direct and indirect shares simply add up to the Total Effect.

### Counterfactual Fairness

Suppose a coding academy uses an AI algorithm to decide who gets a scholarship ($\hat{Y}$). To be "fair," the engineers delete the applicant's demographic group ($A$) from the spreadsheet—a strategy called **"fairness through unawareness."**

Does deleting column $A$ guarantee fairness? **Often NO!** If historical unfairness links $A$ to neighborhood ZIP code or access to pricey private prep courses ($X$), then $A \to X \to \hat{Y}$ still carries $A$'s influence right into the AI's decision through **proxies**!

**Counterfactual Fairness** (introduced by Matt Kusner and colleagues) tests fairness at Rung 3: an algorithm's prediction $\hat{Y}$ is **counterfactually fair** if, for any individual given everything we observed about them, **the algorithm's decision would stay the same in the counterfactual world where only their protected attribute $A$ had been different!**

> **Level-Up Math (Optional Deep Dive):** A predictor $\hat{Y}$ is **counterfactually fair** with respect to protected attribute $A$ if for every observed context $(X = x, A = a)$ and any alternative value $a'$:
> $$P(\hat{Y}_{A \leftarrow a} = y \mid X = x, A = a) = P(\hat{Y}_{A \leftarrow a'} = y \mid X = x, A = a).$$
> A sufficient condition is to build $\hat{Y}$ using ONLY variables that are **not descendants of $A$** in the causal DAG (or, in path-specific fairness, blocking only unfair causal pathways from $A$ to $\hat{Y}$ while allowing legitimate job-relevant pathways).

---

## 6. Sensitivity Analysis: How Strong Would a Hidden Confounder Have to Be?

Be brutally honest for a moment: back in Chapter 9, Backdoor Adjustment relied on assuming *"no important confounders are left unmeasured."* In the real world, you can almost never be 100% certain nothing was missed!

Instead of throwing up their hands, sharp causal thinkers run a **Sensitivity Analysis**: *"Okay, suppose a hidden confounder $U$ really DOES exist—how ridiculously strong would $U$ have to be to wipe out my result completely?"*

The favorite quick-check tool is the **E-Value** (introduced by Tyler VanderWeele and Peng Ding in 2017). Suppose an observational study finds a **Risk Ratio ($\text{RR} \ge 1$)**—for example, $\text{RR} = 2.0$ means the treated group had *twice* the risk of the untreated group. The **E-Value** is the minimum risk-ratio strength that a hidden confounder $U$ would need to have with **BOTH** the treatment $X$ **AND** the outcome $Y$ to explain away the observed effect completely:

$$E = \text{RR} + \sqrt{\text{RR}(\text{RR} - 1)}$$

Let's plug in three real-world risk ratios and watch what happens:
1. **Weak observational finding ($\text{RR} = 1.2$, a $20\%$ bump):**
   $$E = 1.2 + \sqrt{1.2 \times 0.2} = 1.2 + \sqrt{0.24} \approx 1.2 + 0.49 = \mathbf{1.69}$$
   *Verdict: Fragile!* An unmeasured lifestyle habit (like slightly better diet or exercise) easily differs by $1.7\times$ between groups and can easily raise health risks by $1.7\times$. Don't bet the farm on $\text{RR} = 1.2$!
2. **Moderate finding ($\text{RR} = 2.0$, double the risk):**
   $$E = 2.0 + \sqrt{2.0 \times 1.0} = 2.0 + \sqrt{2} \approx 2.0 + 1.41 = \mathbf{3.41}$$
   *Verdict: Moderately sturdy*—a hidden confounder would need a hefty $3.4\times$ link with *both* $X$ and $Y$.
3. **Heavy smoking and lung cancer ($\text{RR} = 9.0$, nine times the risk!):**
   $$E = 9.0 + \sqrt{9.0 \times 8.0} = 9.0 + \sqrt{72} \approx 9.0 + 8.49 = \mathbf{17.49}$$
   *Verdict: Bulletproof!* For a secret "smoking gene" to explain away $\text{RR} = 9.0$, that gene would have to be **$17.5\times$ more common** in smokers AND increase lung cancer risk by **$17.5\times$**! No realistic hidden confounder is that extreme—which is the famous argument biostatistician Jerome Cornfield used in 1959 to settle the smoking-and-cancer debate!

> **Pause & Predict #2:** A viral headline claims *"Drinking 3 cups of iced tea a day raises headache risk by $15\%$ ($\text{RR} = 1.15$, E-value $\approx 1.57$)."* Why should you stay skeptical even if the study tracked $50{,}000$ people with $p < 0.001$?
>
> <details>
> <summary>Check your thinking</summary>
>
> Because a huge sample size ($50{,}000$ people) only shrinks random noise ($p$-value)—it does **NOT** shrink confounding! An E-value of $1.57$ means any modest unmeasured confounder (like stress, dehydration, or poor sleep) linked by just $1.57\times$ to both heavy iced-tea drinking and headaches can completely wipe out the entire headline!
>
> </details>

---

## 7. Causal Discovery: Learning Arrows Straight from Data

One last big question: throughout Part II, we drew our DAGs using scientific knowledge and common sense. **Can an algorithm discover causal arrows automatically from raw data?**

Sometimes **YES**—and sometimes only **PARTIALLY**! Here is how **Causal Discovery** works at its core.

### Constraint-Based Discovery: The PC and FCI Algorithms

The classic **PC Algorithm** (named after Peter Spirtes and Clark Glymour) works like a detective running d-separation *in reverse*:

1. **Step 1 — Build the Skeleton:** Start with every variable connected to every other variable by an undirected line (`A — B`). Run statistical tests for conditional independence: whenever you find $A \perp\!\!\!\perp B \mid Z$ for some subset $Z$, **erase the line** between $A$ and $B$! Whatever lines survive form the **skeleton** of the graph.
2. **Step 2 — Spot Colliders (V-Structures!):** Look for any unshielded triple $A - B - C$ where $A$ and $C$ have *no direct line* between them. Remember Chapter 7's golden asymmetry!
   - Check the separating set $S$ from Step 1 that made $A$ and $C$ independent ($A \perp\!\!\!\perp C \mid S$—which can mean marginally independent with $S = \emptyset$, or independent given some other variables $S$ in larger graphs). If **$B$ is NOT in $S$ ($B \notin S$)**—meaning $A$ and $C$ are already independent *without* conditioning on $B$, whereas conditioning on $B$ opens the path—then $B$ **MUST be a collider!** Orient the arrows head-on: $A \to B \leftarrow C$!
3. **Step 3 — Propagate Forced Arrows:** Once colliders are locked in, orient any remaining lines that *have* to point one way to avoid creating new fake colliders or illegal cycles (known as Meek's orientation rules).

*(What if unmeasured confounders $U$ might be lurking? The **FCI Algorithm**—Fast Causal Inference—extends PC to handle hidden confounders! Whenever an association could be explained by an unmeasured common cause, FCI draws a bi-directed arrow $A \leftrightarrow B$ instead of pretending one directly causes the other.)*

### Markov Equivalence Classes: Why Observational Data Hits a Speed Limit

Now test the PC algorithm on just three variables with skeleton $A - B - C$. Suppose data shows $A$ and $C$ are correlated marginally, and become independent once you condition on $B$ ($A \perp\!\!\!\perp C \mid B$).

Which of these three DAGs produced that data?

```
Graph 1 (Chain):          A ---> B ---> C
Graph 2 (Reverse Chain):  A <--- B <--- C
Graph 3 (Fork):           A <--- B ---> C
```

Check d-separation on all three: **ALL THREE** produce the EXACT SAME conditional independence ($A \perp\!\!\!\perp C \mid B$, and no others)!

A group of DAGs that imply the exact same set of conditional independencies is called a **Markov Equivalence Class**. Pure conditional-independence tests can identify the collider $A \to B \leftarrow C$ uniquely, **but they can NEVER tell Chains, Reverse Chains, and Forks apart!**

### Three Ways to Break Ties Inside a Markov Equivalence Class

When observational conditional independence leaves an arrow's direction ambiguous ($A - B$), three extra sources of information can break the tie:

1. **Interventions (Experiments):** Reach in and wiggle $A$ ($\operatorname{do}(A)$). If $B$ moves, it's $A \to B$; if $B$ stays frozen, it's $B \to A$ (or a confounder)!
2. **Time Ordering:** If $A$ always occurs on Monday and $B$ occurs on Wednesday, $B \to A$ is physically impossible!
3. **Functional / Noise Asymmetry (Additive Noise Models & LiNGAM):** Here is one of modern causal discovery's coolest ideas! Suppose the true physical law is a curved equation $Y := X^2 + U_Y$ where background noise $U_Y$ is completely independent of $X$ (or a linear equation $Y := aX + U_Y$ where $U_Y$ is **non-Gaussian**—meaning *not* shaped like a Normal bell curve—as in **LiNGAM**). If you try to fit the equation in the **right** direction ($X \to Y$), the leftover **residuals** (the prediction errors between actual data points and the fitted curve) stay cleanly independent of $X$. If you try to fit it **backward** ($Y \to X$), the leftover residuals warp in size depending on $Y$—they are **NOT** independent of $Y$! The clean direction exposes nature's arrow!

> **Pause & Predict #3:** Suppose you collect observational data on three variables $A$, $B$, and $C$. Conditional independence tests reveal:
> - $A \perp\!\!\!\perp C$ (marginally independent without conditioning on anything!),
> - $A \not\perp\!\!\!\perp C \mid B$ (dependent once you condition on $B$!),
> - $A$ is dependent on $B$, and $C$ is dependent on $B$.
>
> Assuming no hidden confounders, can the PC algorithm determine the **EXACT** direction of BOTH arrows—or are the arrows stuck in a Markov Equivalence Class?
>
> <details>
> <summary>Check your thinking</summary>
>
> **It determines the EXACT direction of BOTH arrows uniquely!** Because $A$ and $C$ are marginally independent ($A \perp\!\!\!\perp C$) yet become dependent when conditioning on $B$, $B$ **MUST** be a collider: **$A \to B \leftarrow C$**! Only a collider has that unique signature—neither a Chain nor a Fork can produce $A \perp\!\!\!\perp C$ marginally while opening when conditioning on $B$.
>
> </details>

---

## 8. Watch Out! Common Traps

1. **Trap: "Using an ordinary RCT to claim a 100% certain individual counterfactual."**
   *Correction:* Remember our World A vs. World B hiccups puzzle! An RCT measures **Rung 2** averages ($\text{ATE}$), which can hide opposite individual responses underneath. Computing **Rung 3** quantities like $\text{PN}$ or individual counterfactuals requires structural assumptions (an SCM, or monotonicity).
2. **Trap: "Thinking Causal Discovery software finds guaranteed truth with zero human thinking."**
   *Correction:* PC and FCI rely on noisy finite-sample statistical tests and strong assumptions (like Faithfulness, and for PC, *no hidden confounders*). Worse, they often return an entire **Markov Equivalence Class** of unresolved arrows. Treat discovery algorithms as smart hypothesis-generators—not magic oracles!
3. **Trap: "Deleting a sensitive feature makes an algorithm fair."**
   *Correction:* Deleting column $A$ ignores indirect paths $A \to \text{Proxy} \to \hat{Y}$. True counterfactual fairness requires checking the full causal graph, not just hiding a spreadsheet column!

---

## Chapter Takeaways

- **Structural Causal Models (SCMs)** $\mathcal{M} = (U, V, F)$ pair background noise $U$ with one-way causal assignment recipes $F$, powering **Rung 3 (Imagining / Counterfactuals)**.
- **Pearl's 3-Step Counterfactual Recipe**—**Abduction** (infer $U$ from observed facts) $\to$ **Action** (modify $X$'s equation, keeping $U$ frozen) $\to$ **Prediction** (compute the alternate outcome)—lets us rewind history for a single individual.
- **PN, PS, and PNS** formalize legal and medical causation ("but-for" necessity vs. sufficiency) and prove why Rung 3 goes strictly beyond Rung 2 experiments.
- **Mediation Analysis** splits total causal effects into **Natural Direct (NDE)** and **Natural Indirect (NIE)** pathways, while **Counterfactual Fairness** guards decisions against hidden proxies for protected attributes.
- **Sensitivity Analysis (E-values)** quantifies how strong an unmeasured confounder would need to be to erase an observational finding.
- **Causal Discovery (PC/FCI)** uses conditional independencies to build a skeleton and orient colliders ($A \to B \leftarrow C$), while **interventions, time order, and functional asymmetry** break ties inside Markov Equivalence Classes.

---

## Bridge to Part III: Decision Theory

You have now conquered both **Probability** (Part I: *"What should I believe given uncertainty and clues?"*) and **Causal Inference** (Part II: *"What actually changes in the world if I intervene?"*). One final question completes the unified thinking engine: *once you know the probabilities and causal consequences of every possible action, how do you weigh risks, trade-offs, and payoffs to choose the wisest move?* Turn to **Part III — Chapter 11 (Utility and Expected Utility)** to transform causal knowledge into razor-sharp decisions!
