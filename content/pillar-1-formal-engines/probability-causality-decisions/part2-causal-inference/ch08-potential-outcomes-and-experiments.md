# Chapter 8: Potential Outcomes and the Power of Experiments

> **The Big Question:** You can never live the same afternoon twice—once with a power nap and once without it—so how can a simple coin flip let scientists measure causal effects with laser precision?

**Estimated reading time:** ~15 minutes

**What You Need First:** Expected value and Linearity of Expectation from [Chapter 3](../part1-probability/ch03-random-variables-and-expectation.md), the Law of Large Numbers and $p$-values from [Chapter 5](../part1-probability/ch05-limit-laws-markov-and-information.md), and Causal DAGs from [Chapter 7](ch07-causal-graphs-and-d-separation.md).

---

## 1. The Split-Universe Afternoon

It is 3:30 PM, and you have a timed math-sprint quiz at 4:30 PM. You are debating whether to take a **20-minute power nap** ($T = 1$) or **stay awake** ($T = 0$).

Suppose you take the power nap and score **86** on the quiz. Did the nap help you?

To know for sure, you would need a time machine to rewind to 3:30 PM, keep yourself awake instead, and see what score you would have gotten in that alternate universe. Maybe you would have scored **82** without the nap (so the nap gave you $+4$ points!). Or maybe waking up groggy hurt you, and you would have scored **90** without it (meaning the nap cost you $-4$ points!).

In the real world, time only runs forward once. That single, stubborn fact of physics is the starting point for the **Neyman-Rubin Potential Outcomes framework**—the mathematical twin of Causal DAGs.

---

## 2. Potential Outcomes and the Fundamental Problem of Causal Inference

For every student $i$ in a study, imagine **two parallel outcomes** waiting to happen before any decision is made *(quick notation note: in experiments, scientists traditionally write $T$ for the **Treatment** and $X$ for background traits—playing the exact same roles as $X$ and $Z$ in Chapters 6–7)*:
- **$Y_i(1)$:** Student $i$'s quiz score **if they take the nap** ($T_i = 1$).
- **$Y_i(0)$:** Student $i$'s quiz score **if they stay awake** ($T_i = 0$).

We call $Y_i(1)$ and $Y_i(0)$ student $i$'s **potential outcomes**.

The true causal effect of the nap for student $i$—called the **Individual Treatment Effect (ITE)** and written with the Greek letter $\tau$ ("tau")—is simply the gap between their two parallel worlds:
$$\tau_i = Y_i(1) - Y_i(0)$$

Here is the catch, famously named by statistician Paul Holland the **Fundamental Problem of Causal Inference**:

> **For any individual $i$, we can observe AT MOST ONE of $Y_i(1)$ or $Y_i(0)$—never both!**

If student $i$ takes the nap ($T_i = 1$), we observe $Y_i = Y_i(1)$, and $Y_i(0)$ becomes a missing question mark (`?`). If student $i$ stays awake ($T_i = 0$), we observe $Y_i = Y_i(0)$, and $Y_i(1)$ becomes a missing question mark (`?`). We can summarize what we actually see in one neat formula:
$$Y_i = T_i \cdot Y_i(1) + (1 - T_i) \cdot Y_i(0)$$
*(Check it! Plug in $T_i = 1 \implies 1 \cdot Y_i(1) + 0 \cdot Y_i(0) = Y_i(1)$. Plug in $T_i = 0 \implies 0 \cdot Y_i(1) + 1 \cdot Y_i(0) = Y_i(0)$.)*

Because half the table is always invisible, **causal inference is fundamentally a missing-data problem!**

---

## 3. ATE, ATT, CATE, and Why Self-Selection Tricks Us

Even if we can never directly measure one student's personal $\tau_i$, we *can* aim to measure **average** causal effects across groups of students. Meet the four core causal targets (called **estimands**):

- **ITE** (Individual Treatment Effect): $\tau_i = Y_i(1) - Y_i(0)$ — the effect for one specific person.
- **ATE** (Average Treatment Effect): $\text{ATE} = \mathbb{E}[Y(1) - Y(0)] = \mathbb{E}[Y(1)] - \mathbb{E}[Y(0)]$ — the average effect across the **entire population**. *(Notice Linearity of Expectation from Chapter 3 makes the difference of averages equal the average of differences!)*
- **ATT** (Average Treatment Effect on the Treated): $\text{ATT} = \mathbb{E}[Y(1) - Y(0) \mid T = 1]$ — the average effect specifically among the people who **actually got the treatment**.
- **CATE** (Conditional Average Treatment Effect): $\text{CATE}(x) = \mathbb{E}[Y(1) - Y(0) \mid X = x]$ — the average effect for a specific **subgroup** (like sleep-deprived students vs. well-rested students).

### Worked Numerical Example: A "God's-Eye View" of 8 Students

Imagine we had X-ray vision into *both* parallel universes for 8 students before a math sprint. Four students came in **Well-Rested** (high baseline scores, small $+4$-point boost from napping) and four came in **Tired** (lower baseline scores, huge $+12$-point boost from napping).

In real life, students **choose for themselves** whether to nap ($T$). Naturally, tired students are much more likely to choose a nap!

| Student | Energy Level ($X$) | $Y_i(0)$ *(No Nap)* | $Y_i(1)$ *(Nap)* | True ITE ($\tau_i$) | Chose Nap ($T_i$) | What We Actually Observe ($Y_i$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| Ava | Rested | 84 | 88 | $+4$ | 0 | **84** *(from $Y(0)$)* |
| Ben | Rested | 80 | 84 | $+4$ | 0 | **80** *(from $Y(0)$)* |
| Chloe | Rested | 86 | 90 | $+4$ | 0 | **86** *(from $Y(0)$)* |
| Devon | Rested | 82 | 86 | $+4$ | **1** | **86** *(from $Y(1)$)* |
| Eli | Tired | 64 | 76 | $+12$ | 0 | **64** *(from $Y(0)$)* |
| Farah | Tired | 60 | 72 | $+12$ | **1** | **72** *(from $Y(1)$)* |
| Gabe | Tired | 66 | 78 | $+12$ | **1** | **78** *(from $Y(1)$)* |
| Hana | Tired | 62 | 74 | $+12$ | **1** | **74** *(from $Y(1)$)* |

Let's compute every single causal target using our God's-eye table:
1. **True ATE (all 8 students):**
   $$\text{ATE} = \frac{4 + 4 + 4 + 4 + 12 + 12 + 12 + 12}{8} = \frac{64}{8} = \mathbf{+8.0\text{ points}}$$
2. **True CATE by subgroup:**
   - $\text{CATE}(\text{Rested}) = \frac{4 + 4 + 4 + 4}{4} = \mathbf{+4.0\text{ points}}$
   - $\text{CATE}(\text{Tired}) = \frac{12 + 12 + 12 + 12}{4} = \mathbf{+12.0\text{ points}}$
3. **True ATT (the 4 students who actually napped: Devon, Farah, Gabe, Hana):**
   $$\text{ATT} = \frac{4 + 12 + 12 + 12}{4} = \frac{40}{4} = \mathbf{+10.0\text{ points}}$$
   *(For completeness, the Average Treatment Effect on the Untreated is $\text{ATU} = \frac{4+4+4+12}{4} = +6.0$ points.)*

Now take OFF our X-ray goggles! Look ONLY at the **Observed ($Y_i$)** column—what a naive analyst sees without knowing the hidden potential outcomes:
- **Observed average of Nappers ($T = 1$):** Devon ($86$), Farah ($72$), Gabe ($78$), Hana ($74$):
  $$\mathbb{E}[Y \mid T = 1] = \frac{86 + 72 + 78 + 74}{4} = \frac{310}{4} = \mathbf{77.5}$$
- **Observed average of Non-Nappers ($T = 0$):** Ava ($84$), Ben ($80$), Chloe ($86$), Eli ($64$):
  $$\mathbb{E}[Y \mid T = 0] = \frac{84 + 80 + 86 + 64}{4} = \frac{314}{4} = \mathbf{78.5}$$
- **Naive Observed Difference:**
  $$77.5 - 78.5 = \mathbf{-1.0\text{ point!}}$$

Wait a second! Napping helped **EVERY SINGLE STUDENT** in the class by $+4$ to $+12$ points—not one student was harmed! Yet the naive comparison claims napping *hurt* scores by $-1.0$ point!

### Where Did the $-1.0$ Come From? The Selection Bias Equation

We can split the naive difference into two crystal-clear pieces by adding and subtracting $\mathbb{E}[Y(0) \mid T = 1]$ (what the nappers *would* have scored if they had stayed awake!):

$$\underbrace{\mathbb{E}[Y \mid T=1] - \mathbb{E}[Y \mid T=0]}_{\text{Naive Observed Difference}} = \underbrace{\mathbb{E}[Y(1) - Y(0) \mid T=1]}_{\text{ATT (True effect on Nappers)}} + \underbrace{\Big(\mathbb{E}[Y(0) \mid T=1] - \mathbb{E}[Y(0) \mid T=0]\Big)}_{\text{Selection Bias}}$$

Let's plug our 8-student numbers right into that formula!
- What would the 4 nappers (Devon, Farah, Gabe, Hana) have scored WITHOUT a nap?
  $$\mathbb{E}[Y(0) \mid T = 1] = \frac{82 + 60 + 66 + 62}{4} = \frac{270}{4} = 67.5$$
- What did the 4 non-nappers actually score WITHOUT a nap?
  $$\mathbb{E}[Y(0) \mid T = 0] = 78.5$$
- **Selection Bias:** $67.5 - 78.5 = \mathbf{-11.0\text{ points!}}$ *(Even without napping, the nap group started out $11$ points behind because $3$ of its $4$ members were exhausted!)*
- Put them together:
  $$\text{ATT} + \text{Selection Bias} = (+10.0) + (-11.0) = \mathbf{-1.0}$$

Exact match! The true $+10$-point nap boost was completely buried under $-11$ points of **selection bias**.

> **Pause & Predict #1:** Suppose a school evaluates a new Honors Reading Camp ($T=1$). Enthusiastic bookworms sign up eagerly for the camp, while reluctant readers stay home. Would the **Selection Bias** term $\mathbb{E}[Y(0) \mid T=1] - \mathbb{E}[Y(0) \mid T=0]$ be **positive** or **negative**? And would the naive difference make the camp look *better* or *worse* than it truly is?
>
> <details>
> <summary>Check your thinking</summary>
>
> The selection bias is **positive**! Even without attending the camp ($Y(0)$), enthusiastic bookworms would already score higher on reading tests than reluctant readers, so $\mathbb{E}[Y(0) \mid T=1] > \mathbb{E}[Y(0) \mid T=0]$. That positive selection bias gets *added* onto the true ATT, making the camp look **much better** than it actually is!
>
> </details>

---

## 4. The Four Core Assumptions Needed for Causal Truth

Before any study—experiment or observational—can legitimately estimate an ATE, four foundational assumptions have to hold. Think of them as the four legs of a table: if one leg snaps, your causal claim wobbles.

### 1. Consistency (No Hidden Versions of Treatment)
- **Plain English:** If student $i$ receives treatment $t$, the outcome we observe really is their potential outcome $Y_i(t)$.
- **What breaks it:** Calling two wildly different things by the same name "$T = 1$." If half the "nappers" took a quiet 20-minute nap and the other half took a loud 3-hour nap, there is no single well-defined $Y_i(1)$!

### 2. SUTVA — Stable Unit Treatment Value Assumption (No Interference)
- **Plain English:** One person's treatment does **not** spill over onto another person's outcome (plus Consistency above). Student $i$'s outcome depends ONLY on student $i$'s own treatment $T_i$, not on what their neighbor $T_j$ did.
- **What breaks it:** **Interference / spillover!** Examples:
  - *Vaccines:* If your entire classroom gets vaccinated, *your* chance of catching the flu drops even if you stay unvaccinated (herd immunity!).
  - *Social apps:* If half your friends get a new group-chat feature, your own app usage changes even if you are in the control group.

### 3. Positivity (Overlap)
- **Plain English:** Every type of person has a nonzero chance of getting treated *and* a nonzero chance of staying untreated:
  $$0 < P(T = 1 \mid X = x) < 1 \quad \text{for every subgroup } x.$$
- **What breaks it:** If 100% of Tired students napped and 0% of Tired students stayed awake, you have **zero data** on how Tired students perform without a nap! You can't compare treated vs. untreated in a subgroup where one side is empty.

### 4. Exchangeability (Ignorability / "Swappable Groups")
- **Plain English:** The treated and untreated groups are **swappable**—if we swapped who got the treatment, they would have the exact same average potential outcomes!
- **Math:** $(Y(1), Y(0)) \perp\!\!\!\perp T$ (unconditional exchangeability), or $(Y(1), Y(0)) \perp\!\!\!\perp T \mid X$ (conditional exchangeability given measured features $X$).
- **Why it is magic:** When $(Y(1), Y(0)) \perp\!\!\!\perp T$ holds, $\mathbb{E}[Y(0) \mid T=1] = \mathbb{E}[Y(0) \mid T=0]$ (so Selection Bias $= 0$!) AND $\mathbb{E}[Y(1) \mid T=1] = \mathbb{E}[Y(1)]$, meaning:
  $$\mathbb{E}[Y \mid T=1] - \mathbb{E}[Y \mid T=0] = \mathbb{E}[Y(1)] - \mathbb{E}[Y(0)] = \mathbf{\text{ATE}!}$$

> **Level-Up Math (Optional Deep Dive):** Here is the exact 3-line proof that **Consistency + Positivity + Unconditional Exchangeability** identify the ATE from observed data:
> $$\begin{aligned}
> \mathbb{E}[Y \mid T=1] - \mathbb{E}[Y \mid T=0]
> &= \mathbb{E}[Y(1) \mid T=1] - \mathbb{E}[Y(0) \mid T=0] && \text{(by Consistency)} \\
> &= \mathbb{E}[Y(1)] - \mathbb{E}[Y(0)] && \text{(by Exchangeability: } Y(t) \perp\!\!\!\perp T\text{)} \\
> &= \mathbb{E}[Y(1) - Y(0)] = \text{ATE}. && \text{(by Linearity of Expectation)}
> \end{aligned}$$
> Positivity ($0 < P(T=1) < 1$) guarantees both conditional expectations $\mathbb{E}[Y \mid T=1]$ and $\mathbb{E}[Y \mid T=0]$ are well-defined (no dividing by zero!).

---

## 5. Why Randomized Controlled Trials (RCTs) Cut Incoming Arrows

How on earth do you guarantee **Exchangeability** when you can't even *see* all the hidden confounders (tiredness, motivation, genetics, secret study habits)?

**Flip a coin!**

In a **Randomized Controlled Trial (RCT)**—or an **A/B Test** in apps, websites, and video games—a random coin flip (or random number generator) decides who gets Treatment ($T = 1$, Group A) and who gets Control ($T = 0$, Group B).

Look at what randomization does to our Causal DAG from Chapter 7:

```mermaid
flowchart LR
    subgraph Obs["Observational Study (Confounded)"]
        direction LR
        U1["Tiredness / Motivation (U)"] --> T1["Nap (T)"]
        U1 --> Y1["Quiz Score (Y)"]
        T1 --> Y1
    end
    subgraph RCT["Randomized Controlled Trial (Arrows Snipped!)"]
        direction LR
        C["Fair Coin Flip"] --> T2["Nap (T)"]
        U2["Tiredness / Motivation (U)"] --> Y2["Quiz Score (Y)"]
        T2 --> Y2
    end
```

**Randomization physically cuts EVERY incoming arrow into $T$!**

Tiredness cannot influence a fair coin. Motivation cannot influence a fair coin. Even confounders scientists *haven't even heard of yet* cannot influence a fair coin!

By Chapter 5's Law of Large Numbers, when you randomly split a large group of students into Treatment and Control:
- Both groups end up with nearly the same mix of tired and rested students, fast and slow readers, high and low motivation.
- Selection Bias drops to **zero in expectation**!
- The simple difference in averages between Group A and Group B directly estimates the **ATE**!

*(Careful note on small samples: Flipping a coin for only 8 students could still accidentally put 3 tired kids in one group by pure luck! That is why real RCTs use large sample sizes—or **stratified randomization**, where you flip coins separately inside the Rested group and the Tired group to guarantee balance!)*

---

## 6. Real-World Experiment Pitfalls: Placebos, Non-Compliance, and $p$-Hacking

Even with a fair coin flip, human experiments can still go sideways in three famous ways.

### Pitfall 1: The Placebo Effect and Blinding

Suppose you test a new "Focus Vitamin" against nothing at all. Students who swallow a bright blue pill *expect* to feel sharper—and that expectation alone can genuinely improve alertness and test scores! That is the **placebo effect**. Even worse, if the teacher grading open-ended essays *knows* which students took the vitamin, they might subconsciously grade them slightly more generously.

The fix is **blinding**:
- **Single-blind:** Participants do not know whether they got the real treatment or a look-alike sugar pill (**placebo**).
- **Double-blind:** *Neither* the participants *nor* the doctors/graders evaluating the outcomes know who got which until the study ends!

### Pitfall 2: Non-Compliance and Intention-to-Treat (ITT)

You can randomly assign people to a treatment, **but you cannot always force them to follow through!** Suppose our school runs an RCT for a new after-school **Coding Club**:
- **100 students** are randomly **Invited ($Z = 1$)**.
- **100 students** are randomly placed in **Control ($Z = 0$)** (not invited).

Assume the Coding Club truly boosts *everyone's* coding test score by **$+10$ points**. However, students come in two hidden motivation types:
- **60% Compliers** (eager students who attend if invited): baseline score $Y(0) = 75$, with club $Y(1) = 85$.
- **40% Never-Takers** (busy/less motivated students who skip even if invited): baseline score $Y(0) = 60$, with club $Y(1) = 70$.

Because assignment $Z$ was random, both the Invited group (100 students) and the Control group (100 students) contain **60 Compliers** and **40 Never-Takers**:
- **Invited Group ($Z = 1$):** The 60 Compliers attend and score **85**; the 40 Never-Takers skip and score **60**.
  - Group average: $\frac{60(85) + 40(60)}{100} = \frac{5{,}100 + 2{,}400}{100} = \mathbf{75.0}$
- **Control Group ($Z = 0$):** Nobody attends. The 60 Compliers score **75**; the 40 Never-Takers score **60**.
  - Group average: $\frac{60(75) + 40(60)}{100} = \frac{4{,}500 + 2{,}400}{100} = \mathbf{69.0}$

Now look at the three ways analysts try to measure the club's effect—and see which two are **catastrophically biased**:

1. **Per-Protocol Analysis (TRAP!):** *"Let's drop the 40 skippers from the Invited group and compare the 60 who actually attended against the 100 in Control!"*
   $$85.0 - 69.0 = \mathbf{+16.0\text{ points!}}$$
   Whoa—we know the true effect is only $+10$! Why did it jump to $+16$? Because we threw out the low-scoring Never-Takers from the Invited group, **but kept them in the Control group!** We broke randomization!

2. **As-Treated Analysis (EVEN WORSE TRAP!):** *"Let's move the 40 skippers over into the Control group since they didn't attend!"*
   - New Control average (140 students): $\frac{60(75) + 40(60) + 40(60)}{140} = \frac{9{,}300}{140} \approx 66.43$.
   - As-Treated difference: $85.0 - 66.43 = \mathbf{+18.57\text{ points!}}$
   Double disaster! Now the Control group is packed with *twice as many* Never-Takers!

3. **Intention-to-Treat (ITT) — The Gold Standard Rule ("Analyze as Randomized!"):**
   Keep *everyone* in the exact group the coin originally assigned them to:
   $$\text{ITT} = \mathbb{E}[Y \mid Z = 1] - \mathbb{E}[Y \mid Z = 0] = 75.0 - 69.0 = \mathbf{+6.0\text{ points}}$$
   ITT is **100% unbiased** for the causal effect of *offering* the Coding Club! Notice that $+6.0$ is smaller than $+10.0$ because 40% of invited students didn't attend ($0.60 \times 10 = 6.0$)—it is *diluted* toward zero, never falsely inflated! *(And in Chapter 9, you'll learn a neat trick called the **Wald Estimator** that divides $6.0$ by the $0.60$ attendance rate to recover the exact $+10.0$ effect for Compliers!)*

> **Pause & Predict #2:** In the Coding Club example above, suppose the club actually had **ZERO effect** ($0$ points for everyone—Compliers score 75 either way, Never-Takers score 60 either way). What would **ITT** report, and what would the broken **Per-Protocol** analysis report?
>
> <details>
> <summary>Check your thinking</summary>
>
> - **ITT:** Invited average $= \frac{60(75) + 40(60)}{100} = 69.0$; Control average $= 69.0$. So $\text{ITT} = 69.0 - 69.0 = \mathbf{0.0}$! Completely honest!
> - **Per-Protocol (dropping the 40 skippers):** Attended average $= 75.0$; Control average $= 69.0$. Difference $= 75.0 - 69.0 = \mathbf{+6.0\text{ points!}}$ Per-Protocol invents a fake $+6$-point miracle for a totally useless club!
>
> </details>

### Pitfall 3: Multiple Testing (The "20 Jelly Beans" / $p$-Hacking Trap)

Suppose a game studio runs an A/B test on **20 completely pointless tweaks** to their mobile game—changing a background pixel, nudging a font size, tinting a menu icon—where **NONE** of the 20 tweaks truly changes player retention.

For each tweak, they use the standard $p < 0.05$ significance cutoff from Chapter 5, written as $\alpha = 0.05$ ("alpha"): that means even when a tweak truly does nothing, there is a $5\%$ chance of a **false alarm** (officially called a **Type I error**—claiming an effect is real when it isn't).

What is the probability of getting **at least one** false "statistically significant winner!" across 20 independent tests?

Use the complement rule from Chapter 1!
- Chance a single useless test stays quiet (no false alarm): $1 - 0.05 = 0.95$.
- Chance **all 20** independent useless tests stay quiet:
  $$0.95^{20} \approx 0.3585 \quad (35.85\%)$$
- Chance of **at least one** false alarm:
  $$P(\text{at least 1 false positive}) = 1 - 0.95^{20} \approx 1 - 0.3585 = \mathbf{0.6415 \quad (64.15\%!)}$$

Almost **two-thirds of the time**, testing 20 useless ideas will hand you a fake "statistically significant" winner purely by chance! If you then celebrate that single lucky winner and hide the 19 losers, you have committed **$p$-hacking** (also called **data dredging**).

**How honest experimenters prevent this:**
1. **Pre-registration:** Write down your primary outcome and test plan *before* peeking at the data.
2. **Bonferroni Correction:** If you run $m$ tests, tighten your significance threshold to $\alpha_{\text{new}} = \frac{\alpha}{m}$. For $m = 20$ tests at $\alpha = 0.05$, require $p < \frac{0.05}{20} = \mathbf{0.0025}$ instead of $0.05$!
3. **Replication:** Re-run any surprising winner on a fresh batch of users before trusting it.

> **Pause & Predict #3:** A tech blog tests whether a new checkout button increases sales across 10 different age brackets, 10 different cities, and 10 different days (testing 100 subgroups total) and triumphantly publishes the ONE subgroup that got $p = 0.03$: *"Green buttons boost Tuesday sales in Seattle for 13-year-olds!"* What went wrong?
>
> <details>
> <summary>Check your thinking</summary>
>
> Classic **multiple-testing / $p$-hacking**! Out of 100 independent subgroups with zero real effect, you *expect* around $100 \times 0.05 = 5$ subgroups to stumble below $p = 0.05$ purely by random luck! With a Bonferroni threshold of $\frac{0.05}{100} = 0.0005$, a $p$-value of $0.03$ isn't remotely convincing.
>
> </details>

---

## 7. Watch Out! Common Traps

1. **Trap: "ATE and ATT are always the same number."**
   *Correction:* Look back at our 8-student nap table: $\text{ATE} = +8.0$, while $\text{ATT} = +10.0$! Whenever different people benefit differently (heterogeneous treatment effects) AND the people who benefit more are more likely to get treated, $\text{ATT} \neq \text{ATE}$.
2. **Trap: "An RCT is automatically flawless just because we flipped a coin."**
   *Correction:* Randomization eliminates *confounding at baseline*, but experiments can still be wrecked by **SUTVA spillover** (treated friends helping control friends), **dropout/attrition**, **non-compliance analyzed via Per-Protocol**, **unblinded placebo bias**, or **multiple-testing $p$-hacking**.
3. **Trap: "Peeking at an A/B test every hour and stopping the instant $p < 0.05$."**
   *Correction:* Continuous peeking is just disguised multiple testing! Even if A and B are identical, random walks wander across $p < 0.05$ surprisingly often if you check 50 times in a row. Always pick your sample size in advance (or use specialized sequential-testing methods).

---

## Chapter Takeaways

- **Potential Outcomes** $Y_i(1)$ and $Y_i(0)$ define causal effects cleanly ($\tau_i = Y_i(1) - Y_i(0)$), while the **Fundamental Problem of Causal Inference** reminds us we only ever observe one outcome per person.
- Key group targets are **ATE** ($\mathbb{E}[Y(1) - Y(0)]$), **ATT** ($\mathbb{E}[Y(1) - Y(0) \mid T=1]$), and **CATE** ($\mathbb{E}[Y(1) - Y(0) \mid X=x]$).
- A naive observed difference equals $\text{ATT} + \text{Selection Bias}$, which can flip even the sign of a real effect.
- Clean identification relies on four pillars: **Consistency**, **SUTVA (No Interference)**, **Positivity**, and **Exchangeability**.
- **RCTs and A/B tests** snip all incoming arrows into $T$, enforcing Exchangeability—provided you guard against **placebo bias** (use blinding), **non-compliance** (use Intention-to-Treat), and **multiple testing** (use pre-registration and Bonferroni correction).

**Next Up:** Coin flips are magical when you *can* run an experiment—but what about questions where experiments are impossible, illegal, or unethical, like whether smoking causes cancer or whether a city-wide minimum wage raises employment? In **Chapter 9 (Finding Causes Without Experiments)**, you will unlock the powerhouse observational methods—Backdoor Adjustment, Propensity Scores, Front-Door, Instrumental Variables, Difference-in-Differences, and Regression Discontinuity—that pull causal truth right out of non-experimental data.
