# Thinking Clearly Under Uncertainty

### A Complete, Zero-Overwhelm Guide to Probability, Causal Inference, and Decision Theory — Built for Ryan

Welcome, Ryan.

Every day, you make choices without seeing the whole picture. Should you bring an umbrella when the forecast says 40%? Does a new study technique actually raise your grades, or do already-organized students just happen to use it? When you play a strategy game, invest your allowance, or design a science-fair experiment, how do you make the smartest move *before* you know how things will turn out?

Three connected branches of mathematics were invented to answer those exact questions:

1. **Probability Theory (Part I):** *"What should I believe?"* — The mathematics of uncertainty, evidence, and updating your mind cleanly when new facts arrive.
2. **Causal Inference (Part II):** *"What happens if I intervene?"* — The science of separating real cause-and-effect from clever look-alike correlations, and imagining "what would have happened if...?"
3. **Decision Theory (Part III):** *"What should I do?"* — The art of combining beliefs, cause-and-effect, and what you actually care about to pick wise actions—even when other smart people are making moves against you.
4. **The Grand Synthesis (Part IV):** Putting all three gears together into one **Unified Thinking Engine**, backed by a plain-English glossary, one-page visual cheat sheets, and a 33-problem mastery workbook.

You do **not** need calculus, college statistics, or fancy prerequisites to read this curriculum. If you know arithmetic, fractions, percentages, simple algebra (like solving $2x + 3 = 11$), and how to read a graph, you have everything you need to go all the way from basic coin flips to Pearl's causal graphs, Bayesian updating, game theory, and expected utility.

---

## How the Three Fields Form One Unified Engine

These are not three separate school subjects. They are three gears in the exact same machine:

```mermaid
flowchart LR
    W["Real World: Messy Data and Observations"] --> P["Part I: Probability Theory (What should I believe?)"]
    P -->|"Updated beliefs P(s | data)"| C["Part II: Causal Inference (What happens if I intervene?)"]
    C -->|"Causal predictions P(outcome | do(action))"| D["Part III: Decision Theory (What should I do?)"]
    D -->|"Best action a* maximizing Expected Utility"| A["Take Action in the Real World"]
    A -->|"New results and feedback"| W
```

- **Probability without Causality** tells you what tends to happen *together*, not what happens if you *change* something.
- **Causality without Probability** cannot measure uncertainty when the world is noisy or incomplete.
- **Probability and Causality without Decision Theory** give you accurate maps of reality, but never tell you which road is worth taking when stakes, costs, and trade-offs collide.

Together, they form a superpower for thinking clearly about almost anything.

---

## How to Use This Guide Without Getting Overwhelmed

This curriculum covers real, serious ideas—many of which students normally do not meet until university. The secret to enjoying all of it without ever feeling buried is **pacing and layering**:

### 1. Pick Your Reading Track (You Can Switch Anytime!)

| Track | Best For | How to Read Each Chapter |
| :--- | :--- | :--- |
| **Intuition Track** | First read-through, curiosity, building rock-solid mental models | Read the opening story, plain-English explanations, diagrams, worked numerical examples, and **Pause & Predict** checks. **Skip the `Level-Up Math` callout boxes** on your first pass! You can even flip the **"Intuition Mode"** switch inside the Interactive Web Companion to hide formal equations automatically. |
| **Full Math Track** | Going deep, competition prep, university-level rigor | Read everything above **plus** open every `Level-Up Math (Optional Deep Dive)` box, trace every equation line by line, and tackle all `[Thinker]` and `[Boss Level]` problems in the Mastery Workbook. |

### 2. Follow the 15-Minute Rule

- Each chapter takes about **12 to 15 minutes** to read calmly. Never force yourself to binge three chapters in one sitting.
- When you hit a **Pause & Predict** expandable box, actually pause for 20 seconds and make a prediction in your head *before* clicking to reveal the answer. Even a wrong guess rewires your brain faster than passive reading!
- Every chapter includes a **"Watch Out!"** section highlighting the exact mental traps that trip up adults and experts. Those are often the most valuable two minutes of the chapter.
- If a term feels fuzzy two chapters later, jump straight to the [A–Z Glossary & Cheat Sheets](part4-synthesis/glossary-and-cheat-sheet.md) instead of getting stuck.

### 3. Pair Chapters with the Interactive Visual Labs

Reading a formula is good; *sliding a parameter and watching the universe react* is unforgettable.

Open **[interactive/index.html](interactive/index.html)** directly in any web browser (Chrome, Edge, Safari, or Firefox). It requires **no internet connection, no login, and no installation**. Inside, you get:

- **All 15 Chapters + Glossary + Workbook** in a calm distraction-free reader with a live **"Intuition Mode / Show Level-Up Math"** toggle and progress checkboxes.
- **8 Interactive Visual Labs** designed to match specific chapters:

| Interactive Lab | Best Paired With | What You Can Experiment With |
| :--- | :--- | :--- |
| **Lab 1: LLN & CLT Simulator** | [Ch 5](part1-probability/ch05-limit-laws-markov-and-information.md) | Roll 1 to 10 dice up to 5,000 times; watch averages stabilize and histograms morph into a bell curve. |
| **Lab 2: Bayes 1,000-Person Grid** | [Ch 2](part1-probability/ch02-conditional-and-bayes.md), [Ch 15](part4-synthesis/ch15-the-unified-thinking-engine.md) | Drag Base Rate, Sensitivity, and False Positive sliders on a 1,000-dot population grid to see why rare-event positives fool people. |
| **Lab 3: Distribution Playground** | [Ch 4](part1-probability/ch04-essential-distributions.md) | Explore Binomial, Poisson, Normal, and Beta curves live as you drag their parameters. |
| **Lab 4: Causal DAG & `do(X)` Surgery** | [Ch 7](part2-causal-inference/ch07-causal-graphs-and-d-separation.md), [Ch 9](part2-causal-inference/ch09-observational-identification.md) | Click nodes to condition on Chains, Forks, and Colliders, and click `do(X)` to snip incoming arrows visually. |
| **Lab 5: Simpson's Paradox Sandbox** | [Ch 6](part2-causal-inference/ch06-correlation-causation-and-ladder.md), [Ch 15](part4-synthesis/ch15-the-unified-thinking-engine.md) | Skew a confounder and watch a winning treatment magically look like a loser in the combined totals. |
| **Lab 6: Utility Curve & EVPI / EVSI** | [Ch 11](part3-decision-theory/ch11-utility-and-expected-utility.md), [Ch 12](part3-decision-theory/ch12-value-of-information-and-sequential.md) | Bend your risk-aversion curve to compare Expected Value vs. Certainty Equivalent, and compute what a test is worth before buying it. |
| **Lab 7: Multi-Armed Bandits & Kelly** | [Ch 12](part3-decision-theory/ch12-value-of-information-and-sequential.md), [Ch 14](part3-decision-theory/ch14-real-world-decisions-and-calibration.md) | Play a 3-arm bandit against Epsilon-Greedy and Thompson Sampling, and race Half-Kelly vs. Full-Kelly vs. Overbetting. |
| **Lab 8: Newcomb (EDT vs. CDT) & 2×2 Games** | [Ch 13](part3-decision-theory/ch13-causal-vs-evidential-and-games.md) | Pit Evidential vs. Causal Decision Theory on Newcomb's Problem, and solve Prisoner's Dilemma, Stag Hunt, Chicken, and Mixed Nash Equilibria live. |

- **Interactive 24-Question Mastery Quiz** (8 questions per pillar) with instant step-by-step explanations.

---

## Complete Table of Contents

### Part I: Probability Theory — *"What Should I Believe?"*

| Ch | Title | Core Ideas Covered |
| :---: | :--- | :--- |
| **1** | [Uncertainty, Sets, and the Art of Counting](part1-probability/ch01-uncertainty-and-counting.md) | Sample spaces, events, union/intersection/complement, Kolmogorov's 3 axioms, inclusion-exclusion, permutations, combinations, Pascal's triangle, Birthday Paradox |
| **2** | [Conditional Probability and Updating Your Beliefs (Bayes' Theorem)](part1-probability/ch02-conditional-and-bayes.md) | Conditional probability, multiplication rule, Law of Total Probability, independence vs. mutually exclusive, Bayes' Theorem (natural frequencies & odds/Bayes factor), base-rate fallacy, Monty Hall, Prosecutor's Fallacy |
| **3** | [Random Variables, Averages, and Spread](part1-probability/ch03-random-variables-and-expectation.md) | Discrete & continuous random variables, PMF, PDF, CDF, Expected Value, Linearity of Expectation, LOTUS intuition, Variance & Standard Deviation, Covariance & Correlation, Laws of Total Expectation & Total Variance |
| **4** | [The Field Guide to Probability Distributions](part1-probability/ch04-essential-distributions.md) | Bernoulli, Binomial, Geometric, Negative Binomial, Hypergeometric, Poisson, Uniform, Normal/Gaussian (68-95-99.7 & z-scores), Exponential (memorylessness), Beta, Gamma/Chi-square intuition, joint/marginal/conditional distributions |
| **5** | [Big Numbers, Random Walks, Information, and Learning from Data](part1-probability/ch05-limit-laws-markov-and-information.md) | Markov & Chebyshev inequalities, Law of Large Numbers, Gambler's Fallacy vs. Regression to the Mean, Central Limit Theorem, Monte Carlo simulation, Markov Chains, Shannon Entropy & KL divergence, Frequentist vs. Bayesian inference (MLE, MAP, Beta-Binomial, p-values, confidence vs. credible intervals) |

### Part II: Causal Inference — *"What Happens If I Intervene?"*

| Ch | Title | Core Ideas Covered |
| :---: | :--- | :--- |
| **6** | [Correlation, Causation, and the Ladder of Causation](part2-causal-inference/ch06-correlation-causation-and-ladder.md) | Spurious correlation, reverse causality, confounding, selection bias, Berkson's paradox, survivorship bias, Simpson's Paradox, Judea Pearl's 3-Rung Ladder (Seeing, Doing, Imagining) |
| **7** | [Causal Graphs and the Art of d-Separation](part2-causal-inference/ch07-causal-graphs-and-d-separation.md) | Directed Acyclic Graphs, Chains ($A \to B \to C$), Forks ($A \leftarrow B \to C$), Colliders ($A \to B \leftarrow C$), conditioning as opening/closing valves, visual d-separation algorithm, Good vs. Bad Controls (overcontrol, collider bias, M-bias) |
| **8** | [Potential Outcomes and the Power of Experiments](part2-causal-inference/ch08-potential-outcomes-and-experiments.md) | Neyman-Rubin potential outcomes $Y_i(1)$ and $Y_i(0)$, Fundamental Problem of Causal Inference, ITE/ATE/ATT/CATE, Consistency/Positivity/Exchangeability/SUTVA, RCTs & A/B testing, blinding, non-compliance & Intention-to-Treat (ITT), multiple-testing pitfalls |
| **9** | [Finding Causes Without Experiments (Observational Identification)](part2-causal-inference/ch09-observational-identification.md) | Pearl's `do`-operator $P(Y \mid \operatorname{do}(X=x))$ & graph surgery, Backdoor Criterion & Adjustment, Stratification, Propensity Scores, Matching & IPW, Front-Door Criterion, Instrumental Variables (Wald estimator & LATE), Difference-in-Differences, Regression Discontinuity, Natural Experiments, Pearl's 3 `do`-calculus rules |
| **10** | [Counterfactuals, Structural Models, and Causal Discovery](part2-causal-inference/ch10-counterfactuals-scms-and-discovery.md) | Structural Causal Models (SCMs), Pearl's 3-Step Counterfactual Recipe (Abduction $\to$ Action $\to$ Prediction), Probabilities of Necessity & Sufficiency (PN, PS, PNS), Direct vs. Indirect Mediation Effects, Counterfactual Fairness, Sensitivity Analysis (E-value intuition), Causal Discovery basics & Markov Equivalence Classes |

### Part III: Decision Theory — *"What Should I Do?"*

| Ch | Title | Core Ideas Covered |
| :---: | :--- | :--- |
| **11** | [Utility and Expected Utility — How to Choose When the Future Is Uncertain](part3-decision-theory/ch11-utility-and-expected-utility.md) | Actions, states, outcomes, payoffs; decisions under ignorance (Maximax, Maximin, Minimax Regret, Laplace); St. Petersburg Paradox; diminishing marginal utility; risk aversion, Certainty Equivalent & Risk Premium; VNM axioms & representation theorem; Savage's subjective EU; Decision Trees & backward induction |
| **12** | [The Value of Information and Sequential Decisions — When to Look, When to Explore, and When to Stop](part3-decision-theory/ch12-value-of-information-and-sequential.md) | Expected Value of Perfect Information (EVPI) & Sample Information (EVSI) with Bayes' theorem, Multi-Armed Bandits ($\epsilon$-greedy, UCB, Thompson Sampling), Optimal Stopping & the Secretary Problem ($1/e \approx 37\%$ rule), Markov Decision Processes (MDPs), discount factor $\gamma$, Bellman's Principle & Dynamic Programming |
| **13** | [Causal vs. Evidential Decisions and Game Theory — When Actions Signal Secrets or Face Other Minds](part3-decision-theory/ch13-causal-vs-evidential-and-games.md) | Evidential Decision Theory ($P(s \mid a)$) vs. Causal Decision Theory ($P(s \mid \operatorname{do}(a))$), Smoking Lesion, Newcomb's Problem (plus Functional/Updateless glimpse), Game Theory: payoff matrices, strict/weak dominance, Prisoner's Dilemma, Stag Hunt, Chicken, Pure & Mixed Nash Equilibria, Subgame Perfect Equilibrium, Vickrey auctions, Tragedy of the Commons, Schelling focal points |
| **14** | [Real-World Decisions and Calibration — Psychology, Growth, and Honesty with Yourself](part3-decision-theory/ch14-real-world-decisions-and-calibration.md) | Allais & Ellsberg Paradoxes, Prospect Theory (reference points, loss aversion, probability weighting), cognitive biases (anchoring, framing, sunk cost, availability, planning fallacy), Kelly Criterion (geometric vs. arithmetic growth), Calibration & Proper Scoring Rules (Brier & Log scores), Fermi estimation, pre-mortems, Pareto Frontiers |

### Part IV: Synthesis, Reference, and Mastery

| Resource | What Is Inside |
| :--- | :--- |
| **[Chapter 15: The Unified Thinking Engine](part4-synthesis/ch15-the-unified-thinking-engine.md)** | How Probability, Causality, and Decision Theory lock into one loop — demonstrated end-to-end with 3 fully worked Capstone Case Studies (Medical Diagnosis, Science-Fair App Experiment, and Makers' Market Strategy) plus a joyful "Where to Go Next" roadmap. |
| **[Glossary & One-Page Visual Cheat Sheets](part4-synthesis/glossary-and-cheat-sheet.md)** | Complete A–Z plain-English glossary with chapter references, three crisp one-page formula & visual cheat sheets (one per pillar), and a "Which Tool Do I Reach For?" decision flowchart. |
| **[Mastery Workbook & Worked Solutions](part4-synthesis/mastery-workbook-and-solutions.md)** | 33 original practice problems (10 Probability, 10 Causal Inference, 10 Decision Theory, 3 Grand Synthesis Capstones) tagged `[Warm-Up]`, `[Thinker]`, or `[Boss Level]`, each with a complete hidden step-by-step worked solution. |
| **[Interactive Visual Web Companion](interactive/index.html)** | Offline browser app bundling all 15 chapters, 8 interactive labs, Intuition/Math toggle, and a 24-question Mastery Quiz. |

---

## Quick Legend for Symbols and Boxes

So every chapter feels familiar the moment you open it:

- **Consistent Notation:**
  - Probability: $P(A)$ is the probability of event $A$; $P(A \mid B)$ is the probability of $A$ given $B$; $A^c$ is "not $A$"; $\cap$ means "and"; $\cup$ means "or"; $\mathbb{E}[X]$ is expected value; $\operatorname{Var}(X)$ is variance; $\sigma_X$ is standard deviation.
  - Causality: $X \to Y$ means $X$ directly causes $Y$; $P(Y \mid \operatorname{do}(X = x))$ is the distribution of $Y$ when we *intervene* to set $X = x$; $Y_i(1)$ and $Y_i(0)$ are individual potential outcomes; $\text{ATE} = \mathbb{E}[Y(1) - Y(0)]$.
  - Decisions: $a \in \mathcal{A}$ is an action; $s \in \mathcal{S}$ is a world state; $U(o)$ is the utility of outcome $o$; $\text{EU}(a)$ is the expected utility of action $a$.
- **`> Level-Up Math (Optional Deep Dive):`** Formal equations and deeper mathematical structure—100% optional on your first read.
- **`Watch Out!`:** Classic illusions and subtle traps to spot before they fool you.
- **`Pause & Predict`:** Quick hidden self-checks so you actively test your intuition as you read.

Ready to start? Open **[Chapter 1: Uncertainty, Sets, and the Art of Counting](part1-probability/ch01-uncertainty-and-counting.md)**—or launch **[interactive/index.html](interactive/index.html)** and explore!
