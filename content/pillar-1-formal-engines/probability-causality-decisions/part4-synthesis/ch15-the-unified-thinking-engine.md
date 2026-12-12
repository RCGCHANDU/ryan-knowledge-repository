# Chapter 15: The Unified Thinking Engine

> **The Big Question:** How do Probability, Causal Inference, and Decision Theory snap together into a single way of thinking about real life—and what does it look like when you run the entire machine from start to finish?

- **Reading Time:** ~16 minutes
- **What You Need First:** The core ideas from Parts I–III: Bayes' Theorem ([Ch 2](../part1-probability/ch02-conditional-and-bayes.md)), Simpson's Paradox & Backdoor Adjustment ([Ch 6](../part2-causal-inference/ch06-correlation-causation-and-ladder.md), [Ch 9](../part2-causal-inference/ch09-observational-identification.md)), Expected Utility, Value of Information & Bandits ([Ch 11](../part3-decision-theory/ch11-utility-and-expected-utility.md), [Ch 12](../part3-decision-theory/ch12-value-of-information-and-sequential.md)), Game Theory ([Ch 13](../part3-decision-theory/ch13-causal-vs-evidential-and-games.md)), and Sunk Costs & Kelly Sizing ([Ch 14](../part3-decision-theory/ch14-real-world-decisions-and-calibration.md)). If any term feels rusty, keep the [Glossary & Cheat Sheets](glossary-and-cheat-sheet.md) open beside you!

---

## One Question Is Never Enough

Imagine you are deciding whether to carry a heavy rain jacket on a day-long field trip. Without even realizing it, your brain asks three distinct questions in rapid succession:

1. **Beliefs (Probability):** *"How likely is it to rain today, given those gray clouds and the 40% forecast?"*
2. **Causes (Causal Inference):** *"If I bring the jacket, will it actually keep me dry—or is it a windbreaker that soaks right through? And will carrying it slow me down on the hike?"*
3. **Values & Choices (Decision Theory):** *"How much do I hate being soaked versus carrying extra weight? Should I check the live radar before leaving the house?"*

Notice something remarkable: **if you drop any single one of those three gears, your thinking breaks.**

- Drop **Probability**, and you treat a 1% chance like a 50% chance (or ignore a warning sign completely).
- Drop **Causal Inference**, and you mistake mere correlation for cause-and-effect—like thinking umbrellas *cause* rain, or thinking an expensive study app raises grades just because straight-A students buy it.
- Drop **Decision Theory**, and you know the exact odds and causes, yet still freeze up—or fall into traps like sunk costs, overbetting, or starting a lose-lose price war.

Over the past fourteen chapters, you built each gear separately. In this chapter, we bolt them together into **one unified loop** and test-drive the complete engine on three realistic capstone problems—from medical testing, to a school science-fair app, to running a real stall at a weekend market.

---

## The Unified Thinking Loop

Every thoughtful decision under uncertainty follows the same four-step cycle:

```mermaid
flowchart TD
    S1["1. Observe and Update Beliefs (Part I: Probability)"] -->|"Posterior P(s | evidence)"| S2["2. Predict Effects of Intervening (Part II: Causal Inference)"]
    S2 -->|"Causal prediction P(o | s, do(a))"| S3["3. Weigh Values, Risk, and Strategy (Part III: Decision Theory)"]
    S3 -->|"Best action a* or buy info first (EVSI)"| S4["4. Act in the World and Collect Feedback"]
    S4 -->|"New evidence updates future beliefs"| S1
```

Each pillar answers one clean question:

| Gear | Field | Core Question | Key Mathematical Object |
| :---: | :--- | :--- | :--- |
| **1** | **Probability** | *"What should I believe right now?"* | Posterior probability $P(s \mid e)$ |
| **2** | **Causal Inference** | *"What happens if I actually do action $a$?"* | Interventional probability $P(o \mid s, \operatorname{do}(a))$ |
| **3** | **Decision Theory** | *"Given what I care about, what should I do?"* | Expected Utility $\text{EU}(a)$, EVSI, Nash Equilibrium |

> **Level-Up Math (Optional Deep Dive):** The Master Equation of Rational Action
>
> All three parts of this entire curriculum combine into a single line of mathematics—**Causal Expected Utility conditioned on updated evidence $e$**:
>
> $$\text{EU}(a \mid e) = \sum_{s \in \mathcal{S}} \underbrace{P(s \mid e)}_{\text{Part I: Bayes}} \sum_{o \in \mathcal{O}} \underbrace{P(o \mid s, \operatorname{do}(a))}_{\text{Part II: Causality}} \, \underbrace{U(o)}_{\text{Part III: Utility}}$$
>
> Look closely at the three pieces multiplied together:
> 1. $P(s \mid e)$ updates your belief about the hidden state of the world $s$ after observing evidence $e$ (Bayes' Theorem).
> 2. $P(o \mid s, \operatorname{do}(a))$ predicts the probability of each outcome $o$ when you *intervene* with action $a$ inside state $s$ (Causal Inference, not raw correlation!).
> 3. $U(o)$ scores how much you genuinely value outcome $o$, including risk aversion and costs (Decision Theory).
>
> Then you pick the action $a^*$ with the highest $\text{EU}(a \mid e)$—or, if a test or experiment has $\text{EVSI} > \text{cost}$, your best first action is to gather more evidence and run the loop again!

Now let's watch this engine solve three full, end-to-end case studies with real numbers.

---

## Capstone Case Study 1: Medical Diagnosis & Treatment

### The Story: Cobalt Flu and the Second Test

A winter virus called **Cobalt Flu** is circulating in Ryan's school district. Students who come into the clinic with a fever and sore throat either have **Cobalt Flu** ($F = 1$) or an **ordinary cold** ($F = 0$).

The clinic stocks an antiviral medicine called **Z-Clear** ($X = 1$ means take Z-Clear; $X = 0$ means rest at home). Z-Clear can speed up recovery if you truly have Cobalt Flu—but it causes an upset stomach and fatigue, so you definitely do not want to take it for an ordinary cold.

Ryan wakes up with a fever, visits the clinic, and gets a **positive** result on Rapid Test A ($T_1 = +$). Should he take Z-Clear, just rest, or pay for a slower, more accurate second test?

Let's run all three gears.

---

### Gear 1 (Probability): What Should Ryan Believe After Rapid Test A?

First, never ignore the **base rate** (Ch 2)! Among students visiting the clinic with fever and sore throat this week:

- **Base rate (prior):** $P(F = 1) = 0.20$ ($20\%$ have Cobalt Flu), so $P(F = 0) = 0.80$ ($80\%$ have an ordinary cold).
- **Rapid Test A accuracy:**
  - Sensitivity (True Positive Rate): $P(T_1 = + \mid F = 1) = 0.85$
  - False Positive Rate: $P(T_1 = + \mid F = 0) = 0.10$

Let's trace $1{,}000$ clinic students using **natural frequencies**:

| True Condition | Students (out of 1,000) | Test A Positive ($T_1 = +$) | Test A Negative ($T_1 = -$) |
| :--- | :---: | :---: | :---: |
| **Cobalt Flu ($F = 1$)** | $200$ | $200 \times 0.85 = \mathbf{170}$ | $200 \times 0.15 = 30$ |
| **Ordinary Cold ($F = 0$)** | $800$ | $800 \times 0.10 = \mathbf{80}$ | $800 \times 0.90 = 720$ |
| **Total** | **$1{,}000$** | **$250$** | **$750$** |

Out of the $250$ students who test positive on Rapid Test A, $170$ actually have Cobalt Flu:

$$P(F = 1 \mid T_1 = +) = \frac{170}{250} = \frac{17}{25} = 0.68 \quad (68\%)$$

We can double-check with the **Odds & Bayes Factor** shortcut:
- Prior odds $= \frac{0.20}{0.80} = \frac{1}{4} = 0.25$
- Bayes Factor $= \frac{0.85}{0.10} = 8.5$
- Posterior odds $= 0.25 \times 8.5 = 2.125 = \frac{17}{8}$
- Converting back to probability: $\frac{17}{17 + 8} = \frac{17}{25} = 0.68$.

So after Test A, Ryan's updated belief is **$68\%$ Cobalt Flu** and **$32\%$ Ordinary Cold**—definitely not $85\%$!

---

### Gear 2 (Causal Inference): Does Z-Clear Actually Help?

Before taking Z-Clear, Ryan's family checks a retrospective study of $1{,}000$ past confirmed Cobalt Flu patients ($F = 1$), measuring whether each patient achieved **quick recovery within 3 days** ($Y = 1$).

At first glance, the hospital's summary numbers look alarming:
- Took Z-Clear ($X = 1$): $240$ out of $400$ recovered quickly (**$60.0\%$**).
- Rested ($X = 0$): $370$ out of $600$ recovered quickly (**$61.7\%$**).

Wait—does Z-Clear *hurt* patients?! Before jumping to conclusions, Ryan asks a causal question: **was there a confounder?**

Yes! In the hospital study, doctors checked each patient's **initial viral load** ($Z$: Low vs. High). Doctors mostly prescribed Z-Clear to **High viral-load** patients (who were already much sicker), while letting **Low viral-load** patients rest!

```mermaid
flowchart LR
    Z["Initial Viral Load (Z)"] --> X["Take Z-Clear (X)"]
    Z --> Y["Quick Recovery (Y)"]
    X --> Y
```

Here is the full stratified hospital table for confirmed Cobalt Flu patients ($60\%$ started with Low viral load, $40\%$ with High viral load):

| Initial Viral Load ($Z$) | Share of Patients $P(Z)$ | Took Z-Clear ($X = 1$) | Rested ($X = 0$) | Causal Lift Within Group |
| :--- | :---: | :---: | :---: | :---: |
| **Low ($Z = \text{Low}$)** | $60\%$ ($600$) | $90 / 100 = \mathbf{90\%}$ | $350 / 500 = \mathbf{70\%}$ | $+20$ percentage points |
| **High ($Z = \text{High}$)** | $40\%$ ($400$) | $150 / 300 = \mathbf{50\%}$ | $20 / 100 = \mathbf{20\%}$ | $+30$ percentage points |
| **Naive Combined Total** | $100\%$ ($1{,}000$) | $240 / 400 = \mathbf{60.0\%}$ | $370 / 600 = \mathbf{61.7\%}$ | **$-1.7$ points (Illusion!)** |

Classic **Simpson's Paradox**! Z-Clear boosts quick recovery in *both* Low-load and High-load patients.

Ryan's outpatient clinic does not measure viral load $Z$ on Day 1, so from his perspective $P(Z = \text{Low}) = 0.60$ and $P(Z = \text{High}) = 0.40$. To predict what happens if Ryan *intervenes* to take Z-Clear ($\operatorname{do}(X = 1)$) versus rest ($\operatorname{do}(X = 0)$), we apply **Backdoor Adjustment** (Ch 9), snipping the $Z \to X$ arrow:

$$P(Y = 1 \mid F = 1, \operatorname{do}(X = 1)) = (0.60)(0.90) + (0.40)(0.50) = 0.54 + 0.20 = \mathbf{0.74} \quad (74\%)$$

$$P(Y = 1 \mid F = 1, \operatorname{do}(X = 0)) = (0.60)(0.70) + (0.40)(0.20) = 0.42 + 0.08 = \mathbf{0.50} \quad (50\%)$$

The true causal **Average Treatment Effect (ATE)** on Cobalt Flu patients is $74\% - 50\% = \mathbf{+24\text{ percentage points}}$—not $-1.7$!

And what if Ryan actually just has an **Ordinary Cold** ($F = 0$)? Z-Clear does not fight cold viruses at all: $80\%$ of cold patients recover quickly whether they take Z-Clear or rest.

---

### Gear 3 (Decision Theory): Expected Utility, EVPI, and EVSI for a Second Test

Now we attach **utility points** (a $0$ to $100$ "comfort & school-week" score) to the outcomes:
- Quick recovery ($Y = 1$): **$+100$ utility points**
- Slow recovery ($Y = 0$, missing a week of school): **$0$ utility points**
- Taking Z-Clear ($X = 1$): **$-15$ utility points** (nausea, fatigue, and medicine cost)

Using our **causal** recovery probabilities from Gear 2, we build the exact payoff table:

| Action | If Cobalt Flu ($F = 1$, prob $0.68$) | If Ordinary Cold ($F = 0$, prob $0.32$) |
| :--- | :---: | :---: |
| **Take Z-Clear ($\operatorname{do}(X=1)$)** | $0.74(100) - 15 = \mathbf{59}$ | $0.80(100) - 15 = \mathbf{65}$ |
| **Rest ($\operatorname{do}(X=0)$)** | $0.50(100) = \mathbf{50}$ | $0.80(100) = \mathbf{80}$ |

Let's compute the **Expected Utility** of each action right now (given $T_1 = +$):

$$\text{EU}(\text{Z-Clear} \mid T_1 = +) = 0.68(59) + 0.32(65) = 40.12 + 20.80 = \mathbf{60.92}$$

$$\text{EU}(\text{Rest} \mid T_1 = +) = 0.68(50) + 0.32(80) = 34.00 + 25.60 = \mathbf{59.60}$$

Right now, **Take Z-Clear** wins—but by only **$1.32$ utility points**! To see how close the tipping point is, set the two expected utilities equal: $59p + 65(1 - p) = 50p + 80(1 - p) \implies 9p = 15(1 - p) \implies 24p = 15 \implies p^* = \frac{15}{24} = 0.625$ ($62.5\%$). Since $68\%$ is barely above $62.5\%$, the decision is right on a knife-edge!

Whenever a decision is close and uncertainty is high, ask a **Value of Information** question (Ch 12):

1. **First, what is EVPI (the absolute ceiling on what *any* test could be worth)?**
   If an all-knowing oracle told Ryan his true diagnosis before he acted:
   - With probability $0.68$, it's Cobalt Flu $\to$ take Z-Clear ($59$).
   - With probability $0.32$, it's an Ordinary Cold $\to$ rest ($80$).
   $$\text{EU}_{\text{perfect}} = 0.68(59) + 0.32(80) = 40.12 + 25.60 = 65.72$$
   $$\text{EVPI} = 65.72 - 60.92 = \mathbf{4.80\text{ utility points}}$$
   Any test that costs more than $4.80$ utility points in hassle/wait time is immediately ruled out!

2. **Now evaluate a real Second Test ($T_2$, a 2-hour PCR swab):**
   - Cost of hassle and waiting: **$2.50$ utility points**.
   - Accuracy (conditionally independent of Test A given $F$):
     - Sensitivity: $P(T_2 = + \mid F = 1) = 0.90$
     - False Positive Rate: $P(T_2 = + \mid F = 0) = 0.05$

> **Pause & Predict:** Before reading the calculation below, guess whether Test 2 is worth its $2.50$-point cost. Hint: Could a negative result on Test 2 flip Ryan's optimal decision from "Take Z-Clear" back to "Rest"?
>
> <details><summary>Check your thinking</summary>
>
> **Yes!** Right now Ryan is at $68\%$ Cobalt Flu, barely above the $62.5\%$ threshold. A negative result on a PCR test with $90\%$ sensitivity and only a $5\%$ false-alarm rate ($95\%$ specific) will crash his probability of Cobalt Flu way below $62.5\%$, saving him from unnecessary side effects. Whenever a test has a real chance of *changing your action*, its EVSI is positive—let's compute whether it beats $2.50$!
>
> </details>

Let's fold back the **EVSI** tree starting from our current belief ($P(F=1) = 0.68$, $P(F=0) = 0.32$):

- **Branch 1: Test 2 comes back Positive ($T_2 = +$)**
  - $P(F = 1, T_2 = +) = 0.68 \times 0.90 = 0.612$
  - $P(F = 0, T_2 = +) = 0.32 \times 0.05 = 0.016$
  - Total probability of $T_2 = +$: $P(T_2 = +) = 0.612 + 0.016 = \mathbf{0.628}$
  - Updated posterior: $P(F = 1 \mid T_1 = +, T_2 = +) = \frac{0.612}{0.628} \approx \mathbf{97.45\%}$
  - Since $97.45\%$ is well above $62.5\%$, Ryan definitely chooses **Take Z-Clear**.
  - Expected utility on this branch: $\frac{0.612}{0.628}(59) + \frac{0.016}{0.628}(65) = \frac{37.148}{0.628} \approx 59.1529$.
  - Weighted contribution to total EU ($P(T_2 = +)$ cancels the denominator exactly!): $0.628 \times \frac{37.148}{0.628} = 0.612(59) + 0.016(65) = 36.108 + 1.040 = \mathbf{37.148}$.

- **Branch 2: Test 2 comes back Negative ($T_2 = -$)**
  - $P(F = 1, T_2 = -) = 0.68 \times 0.10 = 0.068$
  - $P(F = 0, T_2 = -) = 0.32 \times 0.95 = 0.304$
  - Total probability of $T_2 = -$: $P(T_2 = -) = 0.068 + 0.304 = \mathbf{0.372}$
  - Updated posterior: $P(F = 1 \mid T_1 = +, T_2 = -) = \frac{0.068}{0.372} \approx \mathbf{18.28\%}$
  - Since $18.28\%$ is well below $62.5\%$, Ryan switches his decision to **Rest**!
  - Expected utility on this branch: $\frac{0.068}{0.372}(50) + \frac{0.304}{0.372}(80) = \frac{27.720}{0.372} \approx 74.5161$.
  - Weighted contribution to total EU: $0.372 \times \frac{27.720}{0.372} = 0.068(50) + 0.304(80) = 3.400 + 24.320 = \mathbf{27.720}$.

- **Combine both branches:**
  $$\text{EU}_{\text{with } T_2\text{ (before cost)}} = 37.148 + 27.720 = \mathbf{64.868}$$
  $$\text{EVSI} = 64.868 - 60.920 = \mathbf{3.948\text{ utility points}}$$

Sanity check: $0 < \text{EVSI}\,(3.948) \le \text{EVPI}\,(4.80)$. Now subtract the $2.50$ cost of taking Test 2:

$$\text{Net Gain} = 3.948 - 2.50 = \mathbf{+1.448\text{ utility points}}$$

**Final Engine Verdict:** **Run the PCR swab ($T_2$)!** If $T_2$ is positive, take Z-Clear; if $T_2$ is negative, skip the medicine and rest. Notice how every single gear mattered: Bayes prevented treating an $85\%$-sensitive test as an $85\%$ certainty; Backdoor Adjustment rescued a genuinely helpful medicine from Simpson's Paradox; and EVSI proved a second test was worth waiting for.

---

## Capstone Case Study 2: School Science Fair App Experiment

### The Story: The WordSpark Flashcard Redesign

Ryan and his coding club built a free vocabulary flashcard app called **WordSpark** for the school science fair. Their original design is **Version A** (*Clean Classic*). Over the past month, the team poured **30 hours** into designing a flashy animated **Version B** (*Neon Gamified Mode*).

Their goal is clear: maximize the fraction of students who **finish their 20-card daily study session** ($Y = 1$). Let's run the Unified Thinking Engine on their launch!

---

### Gear 2 First (Causal Inference): Catching Broken Randomization & Simpson's Paradox

During Week 1, the club rolled out Version B mainly on **school Chromebooks** (big screens in quiet study hall) and left Version A mostly on **phones** (tiny screens on noisy bus rides). After $1{,}000$ sessions, the dashboard showed:
- Version A overall completion rate: **$56\%$** ($280/500$)
- Version B overall completion rate: **$69\%$** ($345/500$)

The club was ready to celebrate—until Ryan split the table by **Device ($D$)** to check for confounding ($T \leftarrow D \to Y$):

| Device ($D$) | Share of Sessions | Version A (Classic) | Version B (Neon) | Winner on This Device |
| :--- | :---: | :---: | :---: | :--- |
| **Chromebook** | $50\%$ ($500$) | $80 / 100 = \mathbf{80\%}$ | $300 / 400 = \mathbf{75\%}$ | **Version A ($+5\%$)** |
| **Phone** | $50\%$ ($500$) | $200 / 400 = \mathbf{50\%}$ | $45 / 100 = \mathbf{45\%}$ | **Version A ($+5\%$)** |
| **Combined (Naive)** | $100\%$ ($1{,}000$) | $280 / 500 = \mathbf{56\%}$ | $345 / 500 = \mathbf{69\%}$ | **Version B ($+13\%$ — Illusion!)** |

Another **Simpson's Paradox**! Version B actually *hurt* completion by $5$ percentage points on Chromebooks AND by $5$ percentage points on Phones. Its $69\%$ overall score was pure device confounding. Using Backdoor Adjustment for the $50/50$ student device mix:

$$P(Y = 1 \mid \operatorname{do}(A)) = 0.50(0.80) + 0.50(0.50) = \mathbf{65\%}$$
$$P(Y = 1 \mid \operatorname{do}(B)) = 0.50(0.75) + 0.50(0.45) = \mathbf{60\%}$$

**Causal Fix:** The club repairs their code to run a **true randomized A/B/C test**—assigning each student at random (severing the $D \to T$ arrow completely!). And inspired by why students disliked the noisy neon animations, they add a brand-new **Version C** (*Focus Mode with a calm progress bar*).

---

### Gears 1 & 3 (Probability + Sequential Decisions): Multi-Armed Bandit Exploration

During Week 2, the club does not want to waste lots of student sessions on a weaker design, so instead of keeping fixed equal splits forever, they use a **Multi-Armed Bandit** algorithm (**UCB1**, Upper Confidence Bound, from Ch 12):

$$\text{UCB}_i = \underbrace{\hat{p}_i}_{\text{Exploit: current average}} + \underbrace{\sqrt{\frac{2 \ln N}{n_i}}}_{\text{Explore: uncertainty bonus}}$$

After $N = 100$ randomized sessions (using natural logarithm $\ln$, base $e \approx 2.718$: $\ln 100 \approx 4.6052$, so $2 \ln 100 \approx 9.2103$), here are the live results:

| Design | Sessions Tried ($n_i$) | Finished ($s_i$) | Observed Rate ($\hat{p}_i$) | Exploration Bonus $\sqrt{2\ln(100)/n_i}$ | UCB1 Score | Bayesian Posterior (from $\text{Beta}(1,1)$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Version A** | $50$ | $33$ | $0.660$ | $\sqrt{9.2103 / 50} \approx 0.429$ | **$1.089$** | $\text{Beta}(34, 18)$, mean $65.4\%$ |
| **Version B** | $40$ | $24$ | $0.600$ | $\sqrt{9.2103 / 40} \approx 0.480$ | **$1.080$** | $\text{Beta}(25, 17)$, mean $59.5\%$ |
| **Version C** | $10$ | $6$ | $0.600$ | $\sqrt{9.2103 / 10} \approx 0.960$ | **$1.560$** | $\text{Beta}(7, 5)$, mean $58.3\%$ |

> **Pause & Predict:** Look at the table at $N = 100$. Version A has the highest completion rate ($66\%$), while Version C is tied for last ($60\%$). Why does UCB1 tell the club to assign Student #101 to **Version C** instead of Version A?
>
> <details><summary>Check your thinking</summary>
>
> Because $n_C = 10$ is a tiny sample! Out of 10 tries, getting 6 finishes could easily happen even if Version C's *true* completion rate is $75\%$ or $80\%$ (its $\text{Beta}(7, 5)$ belief curve is still very wide). Version A has $n_A = 50$, so we already know its true rate is close to $66\%$. Exploring Version C has high upside information value—if C is secretly great, discovering that early pays off for hundreds of future students!
>
> </details>

The club follows UCB1 for another $100$ randomized sessions ($N = 200$ total). As Version C gets tested more, its true strength emerges clearly:
- **Version C (Focus Mode):** $46 / 60 \approx \mathbf{76.7\%}$
- **Version A (Classic):** $53 / 80 = \mathbf{66.25\%}$
- **Version B (Neon):** $36 / 60 = \mathbf{60.0\%}$

---

### Gear 3 Finale (Decision Theory): Beating the Sunk-Cost Fallacy

The night before the science fair, a teammate hesitates: *"Wait—we spent **30 whole hours** animating Version B! If we showcase Version C, those 30 hours were wasted. Shouldn't we launch Version B?"*

This is the classic **Sunk-Cost Fallacy** (Ch 14). Let's test it with causal forward-looking reasoning for the **$300$ visitors** expected at the fair:

| Action at the Science Fair | Past Hours Already Spent | Expected Completed Sessions (out of 300) |
| :--- | :---: | :---: |
| $\operatorname{do}(\text{Ship Version B})$ | $30$ hours (unchangeable!) | $300 \times \frac{36}{60} = \mathbf{180}$ sessions |
| $\operatorname{do}(\text{Ship Version C})$ | $30$ hours (unchangeable!) | $300 \times \frac{46}{60} = \mathbf{230}$ sessions |

No button on Earth can rewind time and refund those 30 hours. Every choice starts from *right now*. Shipping Version C delivers **$+50$ more completed study sessions**—and gives the club an unforgettable science-fair presentation about how they caught Simpson's Paradox, ran a randomized bandit experiment, and let evidence beat ego!

---

## Capstone Case Study 3: Everyday Life & Strategy Decision

### The Story: The Saturday Makers' Market Stall

Ryan has saved **\$100** and reserved a booth at his town's Saturday Makers' Market. He has two big decisions:

1. **Inventory Choice:** How should he split his \$100 between **Cold Lemonade** and **Hot Cocoa** when Saturday's weather is uncertain?
2. **Pricing Strategy:** Right across the aisle, another student (**Maya**) is setting up a drink stall too. Should Ryan price drinks at **\$3 (Fair Price)** or slash to **\$2 (Discount)** to steal customers?

Let's fire up all three gears!

---

### Gear 1 (Probability): Calibrated Weather Beliefs

The local weather service forecasts **$P(\text{Sunny}) = 0.60$** and **$P(\text{Rainy}) = 0.40$**. Ryan has tracked this forecast service for months (checking its **calibration**, Ch 14): when it predicts a $60\%$ chance of sunshine, roughly $6$ out of $10$ Saturdays really are sunny. So he trusts $0.60 / 0.40$ as honest probabilities.

Here are the returns for every **\$1** invested in inventory (assuming drinks sell at \$3):
- **Cold Lemonade:** Returns **\$2.00** per dollar if Sunny (doubles your money!), but only **\$0.20** per dollar if Rainy ($80\%$ is lost to melted ice and leftover lemons).
- **Hot Cocoa:** Returns **\$1.80** per dollar if Rainy, and **\$0.80** per dollar if Sunny (people still buy a little, and dry cocoa mix keeps well).

---

### Gear 2 (Causal Inference): Direct Effects vs. Unintended Causal Side Effects

Before touching pricing or inventory, Ryan sketches a quick **causal DAG** of slashing his price from \$3 to \$2:

```mermaid
flowchart LR
    P["Ryan Cuts Price to 2 Dollars"] -->|"Direct Effect (+)"| C["More Cups Sold Today"]
    C --> R["Ryan's Profit Over the Summer"]
    P -->|"Causal Side Effect (-)"| M["Maya Retaliates at 2 Dollars"]
    M --> R
    W["Weather (Sunny vs. Rainy)"] --> R
```

If you only stare at the top arrow (`Cut Price -> More Cups Sold`), discounting looks brilliant. Drawing the DAG forces Ryan to notice the **second causal pathway**: cutting prices triggers retaliation from Maya on future Saturdays, crushing profits for both stalls! We will calculate that exact game-theory trap right after solving the inventory sizing problem.

---

### Gear 3A (Decision Theory): Risk Aversion, Kelly Intuition, and Diversification

First, how should Ryan invest his **\$100** for Saturday? Suppose Ryan is moderately **risk-averse**—losing \$80 hurts far more than winning \$80 feels good—which we capture with the concave utility curve $U(w) = \sqrt{w}$ (Ch 11).

Let's compare four concrete plans across **Expected Monetary Value (EMV)**, **Certainty Equivalent (CE)** under $U(w) = \sqrt{w}$, and **Compound (Geometric) Growth Factor** per Saturday if he repeats the market every week (Kelly intuition, Ch 14: raising the sunny multiplier to $0.60$ and the rainy multiplier to $0.40$ gives the typical per-week multiplier—above $1$ compounds your savings upward, while below $1$ shrinks your savings toward zero!):

1. **Plan 1 — All-In Lemonade (\$100 Lemonade):**
   - Sunny ($0.60$): $\$100 \times 2.00 = \$200$. Rainy ($0.40$): $\$100 \times 0.20 = \$20$.
   - $\text{EMV} = 0.60(\$200) + 0.40(\$20) = \$120 + \$8 = \mathbf{\$128.00}$.
   - $\text{EU} = 0.60\sqrt{200} + 0.40\sqrt{20} \approx 0.60(14.14214) + 0.40(4.47214) \approx 8.48528 + 1.78885 \approx 10.2741$.
   - $\text{CE} = (10.2741)^2 \approx \mathbf{\$105.56}$ (Risk Premium $= \$128.00 - \$105.56 = \$22.44$!).
   - Compound growth factor per week: $2.00^{0.60} \times 0.20^{0.40} \approx \mathbf{0.7962}$ (**loses $20.4\%$ per week over time!**).

2. **Plan 2 — All-In Hot Cocoa (\$100 Cocoa):**
   - Sunny ($0.60$): $\$80$. Rainy ($0.40$): $\$180$.
   - $\text{EMV} = 0.60(\$80) + 0.40(\$180) = \$48 + \$72 = \mathbf{\$120.00}$.
   - $\text{EU} = 0.60\sqrt{80} + 0.40\sqrt{180} \approx 0.60(8.9443) + 0.40(13.4164) = 10.7331 \implies \text{CE} \approx \mathbf{\$115.20}$.
   - Compound growth factor: $0.80^{0.60} \times 1.80^{0.40} \approx \mathbf{1.1065}$ ($+10.7\%$ per week).

3. **Plan 3 — Kelly Lemonade + Safe Cash (\$35 Lemonade, \$65 Cash):**
   - If Ryan only sold Lemonade, the exact Kelly fraction ($f^* = 0.35$; see Level-Up Math below) tells him to invest **\$35** and keep **\$65** safely in cash!
   - Sunny ($0.60$): $\$65 + \$35(2.00) = \$135$. Rainy ($0.40$): $\$65 + \$35(0.20) = \$72$.
   - $\text{EMV} = 0.60(\$135) + 0.40(\$72) = \$81.00 + \$28.80 = \mathbf{\$109.80}$.
   - $\text{EU} = 0.60\sqrt{135} + 0.40\sqrt{72} \approx 10.3655 \implies \text{CE} \approx \mathbf{\$107.44}$.
   - Compound growth factor: $1.35^{0.60} \times 0.72^{0.40} \approx \mathbf{1.0499}$ ($+5.0\%$ per week—turns All-In Lemonade's disaster into steady growth!).

4. **Plan 4 — Diversified 50/50 Mix (\$50 Lemonade + \$50 Hot Cocoa):**
   - Sunny ($0.60$): $\$50(2.00) + \$50(0.80) = \$100 + \$40 = \mathbf{\$140}$.
   - Rainy ($0.40$): $\$50(0.20) + \$50(1.80) = \$10 + \$90 = \mathbf{\$100}$ (**zero loss even in pouring rain!**).
   - $\text{EMV} = 0.60(\$140) + 0.40(\$100) = \$84 + \$40 = \mathbf{\$124.00}$.
   - $\text{EU} = 0.60\sqrt{140} + 0.40\sqrt{100} \approx 0.60(11.8322) + 0.40(10.0000) = 11.0993$.
   - $\text{CE} = (11.0993)^2 \approx \mathbf{\$123.19}$ (Risk Premium shrinks to just **\$0.81**!).
   - Compound growth factor: $1.40^{0.60} \times 1.00^{0.40} \approx \mathbf{1.2237}$ (**$+22.4\%$ compounded per week!**).

Look at all four plans side by side:

| Strategy | Sunny ($60\%$) | Rainy ($40\%$) | EMV | Certainty Equiv. ($\sqrt{w}$) | Compound Growth / Week |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. All-In Lemonade** | \$200 | \$20 | **\$128.00** | \$105.56 | $0.796\times$ (shrinks!) |
| **2. All-In Hot Cocoa** | \$80 | \$180 | \$120.00 | \$115.20 | $1.107\times$ ($+10.7\%$) |
| **3. Kelly Lem + Cash (35/65)** | \$135 | \$72 | \$109.80 | \$107.44 | $1.050\times$ ($+5.0\%$) |
| **4. Diversified 50/50 Mix** | \$140 | \$100 | \$124.00 | **\$123.19** | **$1.224\times$ ($+22.4\%$)** |

Look at what just happened! **Plan 1 (All-In Lemonade)** has the highest arithmetic Expected Monetary Value (\$128), yet it is a **bankruptcy trap** over repeated weeks ($0.796\times$ per week—after 10 typical weeks, $\$100 \times 0.796^{10} \approx \$10$!). Meanwhile, **Plan 4 (50/50 Lemonade + Cocoa)** gives up only \$4 of EMV to eliminate downside crashes completely, winning on *both* Certainty Equivalent (\$123.19) and compound growth ($+22.4\%$ per week)!

> **Level-Up Math (Optional Deep Dive):** Why Diversification Beats Kelly-Plus-Cash
>
> For a single risky bet that wins fraction $b$ with probability $p$ and loses fraction $a$ with probability $q = 1 - p$, maximizing expected log-wealth $\mathbb{E}[\ln(1 + fR)] = p\ln(1 + bf) + q\ln(1 - af)$ gives the generalized **Kelly Criterion**:
>
> $$f^* = \frac{p}{a} - \frac{q}{b}$$
>
> For Lemonade ($p = 0.60$, $q = 0.40$, gain $b = 1.00$, loss $a = 0.80$):
> $$f^* = \frac{0.60}{0.80} - \frac{0.40}{1.00} = 0.75 - 0.40 = \mathbf{0.35}$$
>
> Why does the 50/50 Lemonade + Cocoa mix beat Kelly-plus-Cash so dramatically ($1.224\times$ vs. $1.050\times$)? Because Lemonade and Hot Cocoa are **negatively correlated** across weather states! Whenever one crashes, the other booms, collapsing variance without letting cash sit idle earning $0\%$. (Even cooler: maximizing $0.6\ln(0.8 + 1.2x) + 0.4\ln(1.8 - 1.6x)$ shows the theoretical log-optimal mix is $x^* = \frac{49}{120} \approx 40.8\%$ Lemonade / $59.2\%$ Cocoa, yielding $1.231\times$—and the simple 50/50 split captures almost all of that magic with zero risk of dropping below \$100!)

---

### Gear 3B (Decision Theory): Strategic Interaction with Maya

Now Ryan faces Maya's stall across the walkway. Both can charge **Fair Price (\$3)** or **Discount (\$2)**. Here is the expected Saturday profit matrix `(Ryan, Maya)`:

| Ryan \ Maya | Maya: Fair Price (\$3) | Maya: Discount (\$2) |
| :--- | :---: | :---: |
| **Ryan: Fair Price (\$3)** | **(\$30, \$30)** | (\$10, \$40) |
| **Ryan: Discount (\$2)** | (\$40, \$10) | **(\$18, \$18)** |

> **Pause & Predict:** If this market only ever happened *once* (a one-shot game), what is the unique Nash Equilibrium? What changes if Ryan and Maya run stalls side by side for **10 Saturdays in a row**?
>
> <details><summary>Check your thinking</summary>
>
> In a **one-shot game**, `Discount (\$2)` **strictly dominates** `Fair Price (\$3)` for both players: if Maya picks Fair, $\$40 > \$30$; if Maya picks Discount, $\$18 > \$10$. So the unique Nash Equilibrium is **(\$18, \$18)**—a textbook **Prisoner's Dilemma** (Ch 13)!
>
> Over **10 repeated Saturdays**, however, the causal side-effect arrow (`Ryan Cuts Price -> Maya Retaliates`) activates! Starting a price war gains $+\$10$ on Week 1 ($\$40$ vs. $\$30$), then loses $-\$12$ every remaining week ($\$18$ vs. $\$30$ for 9 weeks $= -\$108$), a net disaster of $-\$98$! Sustaining mutual Fair Pricing earns $\$300$ instead of $\$180$—and even better, Ryan can change the game entirely by talking to Maya before opening so she sells savory snacks while he sells Lemonade + Cocoa, turning a rival into a complement!
>
> </details>

**Final Engine Verdict for Case Study 3:** Use the calibrated $60/40$ forecast, diversify \$50/\$50 into Lemonade + Hot Cocoa to eliminate rain wipeouts while growing wealth fast, and refuse to start a short-sighted price war with Maya!

---

## Watch Out! Three Traps When Combining the Three Fields

Even people who know Probability, Causality, and Decision Theory separately still stumble when combining them:

1. **Garbage-In Decision Theory ("Precise Math on Wrong Inputs"):**
   Running a sleek Expected Utility calculation using a *confounded* correlation (like Z-Clear's naive $-1.7\%$ or WordSpark Version B's naive $+13\%$) gives you a razor-sharp **wrong answer**. Always verify Gear 1 (calibrated probabilities) and Gear 2 (`do`-operator causality) *before* optimizing Gear 3!
2. **Ignoring Value of Information (Deciding Too Early—or Too Late):**
   People often jump straight to choosing Action A vs. Action B without asking: *"Is there a cheap test whose EVSI beats its cost?"* Equally, paying for a test whose answer could never change your action has $\text{EVSI} = 0$—pure procrastination!
3. **Analysis Paralysis on Low-Stakes Choices:**
   Do not build a 12-node causal DAG and compute Kelly fractions to decide what flavor of ice cream to eat! One of the smartest meta-decisions in Decision Theory is **cost of thinking**: save the full engine for high-stakes, repeated, or surprising decisions, and use fast rules of thumb for everything small.

---

## Chapter Takeaways

- **One Loop, Three Gears:** Probability tells you what to believe ($P(s \mid e)$), Causal Inference tells you what changes when you intervene ($P(o \mid s, \operatorname{do}(a))$), and Decision Theory tells you what action best serves your values ($\text{EU}(a)$, EVSI, Kelly sizing, and game strategy).
- **Check Causality Before Optimizing:** A dazzling A/B headline or raw hospital statistic can be flipped completely upside down by a hidden confounder (Simpson's Paradox).
- **Never Let Past Sunk Costs Steer Future Actions:** Only the future causal consequences of $\operatorname{do}(a)$ belong in your decision table.
- **Survival and Growth Beat Raw Averages:** Expected Monetary Value ignores risk of ruin; concave utility, Kelly sizing, and negative-correlation diversification protect your downside while growing faster over time.
- **When Other Minds Are Playing, Map Their Incentives:** Your actions cause *other people* to react—sometimes the wisest move is changing the game rather than winning a destructive race to the bottom.

---

## Where to Go Next: Your Joyful Roadmap Forward

Finishing Chapter 15 is not the end of your journey—it is the moment you earn your driver's license for thinking clearly. Here are fun, zero-pressure ways to keep building this superpower:

### Step 1: Lock In What You Learned Right Here
- Keep the **[A–Z Glossary & One-Page Visual Cheat Sheets](glossary-and-cheat-sheet.md)** handy whenever you want a 30-second refresher.
- Try a few problems a week from the **[33-Problem Mastery Workbook](mastery-workbook-and-solutions.md)**—start with the `[Warm-Up]` questions, then challenge yourself on `[Thinker]` and `[Boss Level]` problems.
- Play inside **[interactive/index.html](../interactive/index.html)**—try to beat Thompson Sampling in the Multi-Armed Bandit lab, break Simpson's Paradox with the sliders, and see if you can score 20+/24 on the Mastery Quiz!

### Step 2: Four Fun Real-World Projects You Can Try This Month
1. **Start a Calibration Prediction Log:** Each week, write down 5 testable predictions about everyday life (weather, sports games, how long a homework assignment will take, whether your favorite team wins) with a probability like `65%` or `80%`. Score yourself with the **Brier Score** (Ch 14) after a month and watch your intuition sharpen!
2. **Run a Mini Randomized Experiment:** Curious whether studying with instrumental music vs. silence helps you remember vocabulary better? Flip a coin each evening for two weeks to assign the condition at random, record your quiz score the next morning, and compute the difference!
3. **Simulate Paradoxes in Code:** In Python (or JavaScript/Scratch), write a 20-line Monte Carlo simulation of the Birthday Paradox, Monty Hall, the Secretary Problem, or Full-Kelly vs. 2×-Kelly coin flipping. Watching a thousand simulated futures unfold in half a second turns abstract formulas into intuition.
4. **Play "Spot the Confounder" with Headlines:** Whenever you see a headline like *"Students who eat X get higher grades!"* or *"Gamers who use Y win more!"*, sketch a 3-node DAG on scratch paper and ask: *Could a Fork, Selection Bias, or Reverse Causality explain this?*

### Step 3: Great Books & Courses When You Feel Curious Later
- **Accessible, Story-Driven Reads (Great Right Now or in High School):**
  - *The Book of Why* by Judea Pearl & Dana Mackenzie — The full story of Causal Diagrams and the Ladder of Causation in plain English.
  - *Thinking, Fast and Slow* by Daniel Kahneman — Prospect Theory, cognitive biases, and why human intuition makes systematic errors.
  - *Superforecasting* by Philip Tetlock & Dan Gardner — How ordinary people learn to calibrate probabilities and beat pundits.
  - *The Art of Strategy* by Avinash Dixit & Barry Nalebuff — Game theory through sports, movies, auctions, and everyday dilemmas.
  - *Fortune's Formula* by William Poundstone — The thrilling real-life history of Claude Shannon, John Kelly, and information theory.
- **When You Are Ready for University-Level Depth (Later in High School / College):**
  - *Introduction to Probability* by Joseph Blitzstein & Jessica Hwang (Harvard Stat 110 — famous for clear stories before formulas).
  - *Causal Inference: The Mixtape* by Scott Cunningham or *The Effect* by Nick Huntington-Klein (practical, readable observational causal inference).
  - *Reinforcement Learning: An Introduction* by Richard Sutton & Andrew Barto (bandits, MDPs, and sequential decision-making).

You now carry a toolkit that scientists, doctors, engineers, economists, and game designers rely on every single day. Stay curious, draw the arrows before you jump to conclusions, update your beliefs when evidence surprises you—and enjoy the adventure of thinking clearly!
