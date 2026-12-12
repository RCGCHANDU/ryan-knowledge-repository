# Chapter 6: Correlation, Causation, and the Ladder of Causation

> **The Big Question:** If two things move together in data—like ice cream sales and swimming accidents, or taking a medicine and feeling sicker—how can you tell whether one actually *causes* the other, or whether the data is playing a trick on you?

**Estimated reading time:** ~14 minutes

**What You Need First:** Conditional probability $P(A \mid B)$ and independence from [Chapter 2](../part1-probability/ch02-conditional-and-bayes.md), plus correlation from [Chapter 3](../part1-probability/ch03-random-variables-and-expectation.md).

---

## 1. The Great Ice Cream Mystery

Every June, something strange happens across beach towns everywhere. Ice cream sales shoot up. In the exact same weeks, swimming-pool drownings shoot up too. Come October, ice cream sales plummet—and drownings plummet right alongside them.

If you plot monthly ice cream sales against monthly drownings on a scatter plot, the dots line up like a rocket launching into the sky. The statistical correlation is huge and positive.

So should the mayor ban waffle cones to save lives?

Of course not. You already spot the real culprit in one second: **summer heat**. Hot weather makes people buy ice cream, *and* hot weather makes people jump into pools and lakes. Ice cream and drownings do not cause each other; they are both puppets dangling from the same invisible strings held by the weather.

In Part I, you built a powerful toolkit for **probability**—measuring how likely events are and updating beliefs when you observe new clues. That toolkit answers questions like *"If I see high ice cream sales today, is drowning risk probably high too?"* (Yes!)

Part II upgrades your thinking to **causal inference**—the science of figuring out what actually *makes* things happen, and what will change if you step in and *do* something. Because as you are about to see, probability alone can easily fool even seasoned scientists if you confuse *seeing* with *doing*.

---

## 2. Five Ways Data Tricks You ("Correlation $\neq$ Causation")

When two variables $X$ and $Y$ are statistically associated—meaning knowing $X$ helps you predict $Y$—our brains instinctively jump to "$X$ causes $Y$." In reality, there are at least **five other ways** $X$ and $Y$ can move together without $X$ causing $Y$.

### Trick 1: Hidden Puppet Masters (Confounding)

A **confounder** (or *common cause*) is a third variable $Z$ that causes both $X$ and $Y$.

```mermaid
flowchart TD
    Z["Summer Heat (Z)"] --> X["Ice Cream Sales (X)"]
    Z --> Y["Swimming Drownings (Y)"]
```

Another classic example: among kids aged 6 to 14, **shoe size** is strongly correlated with **reading speed**. Kids with bigger feet read much faster! Does buying size-11 sneakers make you a better reader? No—**age** is the confounder causing both bigger feet and stronger reading skills.

### Trick 2: Flipping the Arrow (Reverse Causality)

Sometimes $X$ and $Y$ really are causally connected—just in the **opposite direction** from what you guessed!

- Data shows that students who go to after-school math tutoring have *lower* grades than students who do not. Does tutoring harm math grades? No—struggling with math *causes* students to sign up for tutoring ($\text{Low Grades} \to \text{Tutoring}$), not the other way around.
- Cities with more firefighters on scene have far more fire damage. Firefighters do not cause fire damage; bigger fires cause more firefighters to be called in.

### Trick 3: Pure Coincidence (Spurious Correlations)

If you track thousands of variables over time, some of them will wiggle up and down together purely by dumb luck—or simply because both happen to rise over the same decade. For example, global smartphone sales and average heights of trees planted in 2010 both rose every year for a decade, giving a near-perfect correlation with zero causal link.

Any time you compare two things that both trend upward over time (population, prices, internet usage), you can manufacture a **spurious correlation** out of thin air.

### Trick 4: Looking Only at Survivors (Survivorship Bias)

During World War II, engineers examined bomber planes that returned from combat missions and plotted every bullet hole on a diagram. Most of the bullet holes were clustered on the wings and tail; almost *none* were on the engines or cockpit.

At first, military leaders wanted to bolt heavy armor onto the wings and tail where the bullet holes were. Then mathematician **Abraham Wald** pointed out a life-saving catch: they were only looking at planes that *made it back*.

Planes hit in the wings could still limp home, so they showed up in the dataset. Planes hit in the engines crashed in the ocean and never returned to be counted! The missing holes showed *exactly* where the armor actually needed to go: the engines and cockpit.

**Survivorship bias** happens whenever your dataset silently filters out the failures and only shows you the "survivors." You see the same trap today when people say, *"Look at these three famous tech billionaires who dropped out of college—dropping out must cause success!"* You never hear about the thousands of dropouts who did not build billion-dollar companies because they are invisible in the highlight reel.

### Trick 5: Gatekeeper Traps (Selection Bias and Berkson's Paradox)

Survivorship bias is a special case of a broader trap called **selection bias**: when the way people or items enter your sample depends on the very traits you are comparing.

The wildest version of selection bias is **Berkson's Paradox**, where filtering on a combined outcome creates a *fake negative correlation* between two completely independent traits.

#### Worked Example: The Esports Tryout Puzzle (Berkson's Paradox)

Suppose 100 middle-schoolers try out for an elite esports squad. Two skills matter: **Great Aim** ($A$) and **Great Strategy** ($S$). Across all 100 applicants, suppose these two skills are completely **independent**:
- Half the applicants (50 out of 100) have Great Aim.
- Half the applicants (50 out of 100) have Great Strategy.
- Because the two traits are independent, the 100 applicants split evenly into four groups of 25:

| | Great Strategy ($S=1$) | Average Strategy ($S=0$) | Row Total |
| :--- | :---: | :---: | :---: |
| **Great Aim ($A=1$)** | 25 *(Admitted)* | 25 *(Admitted)* | **50** |
| **Average Aim ($A=0$)** | 25 *(Admitted)* | 25 *(Cut)* | **50** |
| **Column Total** | **50** | **50** | **100** |

Check independence across all 100 applicants first:
- Among players with Great Aim: $P(S=1 \mid A=1) = \frac{25}{50} = 50\%$.
- Among players with Average Aim: $P(S=1 \mid A=0) = \frac{25}{50} = 50\%$.

Knowing someone's aim tells you *nothing* about their strategy. Zero correlation!

Now the coach announces the tryout rule: **you make the team if you have Great Aim OR Great Strategy (or both).** Only the bottom-right box (Average Aim AND Average Strategy: 25 players) gets cut. The other $25 + 25 + 25 = 75$ players make the roster.

Now imagine you are a sports reporter who *only* interviews the 75 players on the team:
- Among teammates with Great Aim ($25 + 25 = 50$ players):
  $$P(S=1 \mid A=1, \text{Admitted}) = \frac{25}{50} = 50\%$$
- Among teammates with Average Aim (only $25$ players made the team!):
  $$P(S=1 \mid A=0, \text{Admitted}) = \frac{25}{25} = 100\%$$

Wait a second! On the team, players with *worse* aim have *double* the chance of having Great Strategy ($100\%$ vs. $50\%$). The reporter writes a headline: *"Practicing aim destroys your strategic brain!"*

Did practicing aim hurt strategy? Not at all! Think about why: if a player with weak aim made it onto an elite roster, they *had* to have awesome strategy to get past the gatekeeper. Filtering on admission created an illusion of a trade-off where none existed.

> **Pause & Predict #1:** Every week, Mia notices that whenever the cafeteria serves pizza, more students visit the school nurse with stomachaches that afternoon. Before blaming the cafeteria pizza, list **two different causal explanations** (using the tricks above) that could produce this exact correlation—one where pizza *is* the cause, and one where it is *not*.
>
> <details>
> <summary>Check your thinking</summary>
>
> 1. **Direct causation ($\text{Pizza} \to \text{Stomachaches}$):** Perhaps the pizza is genuinely undercooked, overly greasy, or triggering dairy sensitivities, directly causing stomachaches.
> 2. **Confounding ($\text{Pizza} \leftarrow \text{Day of Week / Schedule} \to \text{Stomachaches}$):** Suppose Pizza Day is always Friday, which is *also* the day teachers schedule big weekly math tests (causing stress stomachaches) or intense PE mile runs right after lunch! Friday's schedule causes both pizza being served and more nurse visits.
> 3. *(Bonus—Selection / Measurement Bias):* Perhaps students love pizza so much they eat twice as fast so they can get extra recess time, and eating too fast causes the stomachaches (here pizza causes fast eating, which is an indirect causal chain—we will map those cleanly in Chapter 7!).
>
> </details>

---

## 3. Simpson's Paradox: When the Whole Disagrees with Every Part

Now for the most famous brain-bender in statistics and causal inference. Is it mathematically possible for **Treatment A** to beat **Treatment B** for *mild* patients, AND beat **Treatment B** for *severe* patients, yet **lose** to Treatment B when you combine everyone together?

It sounds impossible—like saying Team A beat Team B in the first half *and* beat Team B in the second half, yet lost the game! Yet with **percentages**, this reversal really happens. It is called **Simpson's Paradox**.

### Worked Example: Cold-Laser vs. Rest & Ice for Knee Sprains

A sports clinic tracks 500 young athletes with knee sprains who received either **Treatment A** (a new Cold-Laser Therapy) or **Treatment B** (standard Rest & Ice). A patient counts as "recovered" if they are back on the field within 2 weeks.

Here are the clinic's complete numbers, broken down by whether the sprain was **Mild** or **Severe**:

| Sprain Severity | Treatment A (Cold-Laser) | Treatment B (Rest & Ice) | Who Wins? |
| :--- | :---: | :---: | :---: |
| **Mild Sprains** | $45 / 50 = \mathbf{90\%}$ | $170 / 200 = \mathbf{85\%}$ | **Treatment A** ($+5\%$) |
| **Severe Sprains** | $120 / 200 = \mathbf{60\%}$ | $25 / 50 = \mathbf{50\%}$ | **Treatment A** ($+10\%$) |
| **Combined (All 500)** | $165 / 250 = \mathbf{66\%}$ | $195 / 250 = \mathbf{78\%}$ | **Treatment B** ($+12\%$) |

Hold everything and check every single piece of arithmetic yourself!
- **Treatment A combined:**
  - Recovered: $45 + 120 = 165$
  - Total patients: $50 + 200 = 250$
  - Overall recovery rate: $\frac{165}{250} = 0.66 = \mathbf{66\%}$
- **Treatment B combined:**
  - Recovered: $170 + 25 = 195$
  - Total patients: $200 + 50 = 250$
  - Overall recovery rate: $\frac{195}{250} = 0.78 = \mathbf{78\%}$

Every single row checks out!
- If your sprain is **Mild**, Treatment A beats B ($90\%$ vs. $85\%$).
- If your sprain is **Severe**, Treatment A beats B ($60\%$ vs. $50\%$).
- Yet when you lump all 500 athletes together, Treatment B appears to crush Treatment A ($78\%$ vs. $66\%$).

### How on Earth Did That Happen?

Look at the **denominators** (the group sizes), not just the percentages!
- Treatment A was given to **200 Severe** sprains and only **50 Mild** sprains ($80\%$ of its patients were tough cases!).
- Treatment B was given to **200 Mild** sprains and only **50 Severe** sprains ($80\%$ of its patients were easy cases!).

Think of it like a weighted average from Chapter 3:
- Treatment A's overall $66\%$ is pulled heavily toward its Severe rate ($60\%$):
  $$\frac{50}{250}(90\%) + \frac{200}{250}(60\%) = 0.20(90\%) + 0.80(60\%) = 18\% + 48\% = 66\%$$
- Treatment B's overall $78\%$ is pulled heavily toward its Mild rate ($85\%$):
  $$\frac{200}{250}(85\%) + \frac{50}{250}(50\%) = 0.80(85\%) + 0.20(50\%) = 68\% + 10\% = 78\%$$

Doctors naturally reserved the shiny new Cold-Laser machine for the nastiest injuries, while handing ice packs to mild twists. **Sprain Severity** acted as a massive confounder: it influenced *both* which treatment doctors chose and how likely the athlete was to heal in 2 weeks!

```mermaid
flowchart TD
    S["Sprain Severity (Confounder)"] --> T["Treatment Chosen (A vs. B)"]
    S --> R["Recovery in 2 Weeks"]
    T --> R
```

So if you sprain your knee tomorrow, which treatment should you ask for? **Treatment A!** Whether your sprain turns out to be mild or severe, Treatment A gives you the higher recovery chance.

> **Level-Up Math (Optional Deep Dive):** Formally, Simpson's Paradox occurs when a binary outcome $Y$, binary treatment $X$, and third variable $Z$ satisfy:
> $$P(Y=1 \mid X=1, Z=z) > P(Y=1 \mid X=0, Z=z) \quad \text{for every value } z,$$
> yet simultaneously in the marginal (combined) distribution:
> $$P(Y=1 \mid X=1) < P(Y=1 \mid X=0).$$
> By the Law of Total Probability (Chapter 2), $P(Y=1 \mid X=x) = \sum_z P(Y=1 \mid X=x, Z=z)\,P(Z=z \mid X=x)$. The reversal happens whenever the conditional weights $P(Z=z \mid X=1)$ and $P(Z=z \mid X=0)$ differ sharply enough to outweigh the within-group advantage of $X=1$. Crucially, **statistics alone cannot tell you whether to trust the combined table or the split table**—only the *causal direction* between $Z$, $X$, and $Y$ decides that!

> **Pause & Predict #2:** Imagine a friend shows you the *exact same numbers* from the $500$-patient table above, except now the rows are NOT "Sprain Severity before treatment." Instead, Treatment A is a new blood-pressure pill, Treatment B is a placebo, and the two rows are **"Low Blood Pressure measured *after* taking the pill"** vs. **"High Blood Pressure measured *after* taking the pill."** Wait—if the pill works *by lowering blood pressure*, should you still ignore the combined numbers and trust the split table?
>
> <details>
> <summary>Check your thinking</summary>
>
> **NO!** This is the deepest lesson of Simpson's Paradox. When the third variable ($Z$) is a **confounder** that happens *before* treatment (like Sprain Severity), splitting by $Z$ removes the bias and reveals the truth (Treatment A wins).
>
> But when $Z$ happens *after* treatment and is the **mechanism** by which the pill works (Treatment $\to$ Lower Blood Pressure $\to$ Recovery), splitting by post-treatment blood pressure holds the pill's main benefit artificially constant! In that causal story, you would want the **combined** table (showing the total effect), NOT the split table. Same exact data table, opposite decision—because the *causal story* changed! You will master the exact graphical rule for this in Chapter 7.
>
> </details>

---

## 4. Judea Pearl's Ladder of Causation

So if raw data tables cannot even tell us which way Simpson's Paradox points, what kind of math *can*?

Computer scientist and Turing Award winner **Judea Pearl** organized all causal reasoning into a three-step climb called the **Ladder of Causation**. Each rung lets you answer questions that are *mathematically impossible* to answer using only the rungs below it!

```mermaid
flowchart LR
    R1["Rung 1: SEEING (Association) — What if I observe X? — P(Y | X)"] --> R2["Rung 2: DOING (Intervention) — What if I actively change X? — P(Y | do(X))"]
    R2 --> R3["Rung 3: IMAGINING (Counterfactuals) — What would have happened if I had acted differently?"]
```

Let's climb all three rungs using one crisp, everyday object: **a barometer** (a dial that measures air pressure, which drops right before a storm hits).

### Rung 1: Seeing (Association)

- **Core question:** *"What does observing $X$ tell me about $Y$?"*
- **Math notation:** $P(Y \mid X = x)$ — ordinary conditional probability from Part I.
- **Everyday example:** You glance at the wall barometer and see the needle has dropped low. What is the probability of rain today, $P(\text{Rain} \mid \text{Barometer Low})$? Very high!
- **Who lives here:** Pure pattern-finders, weather observers, most standard machine learning models that predict $Y$ from features $X$ without knowing *why* things happen.

### Rung 2: Doing (Intervention)

- **Core question:** *"What happens to $Y$ if I actively force $X$ to change?"*
- **Math notation:** $P(Y \mid \operatorname{do}(X = x))$ — notice the special word $\operatorname{do}(\cdot)$! It means we reach into the world and *set* $X$ to $x$, breaking whatever normally controls $X$.
- **Everyday example:** Suppose you take a screwdriver, open the barometer, and physically force the needle down to "Low." Does $P(\text{Rain} \mid \operatorname{do}(\text{Barometer Low}))$ go up? **Not by a single drop!** Why? Because air pressure causes *both* the barometer reading and the rain. Observing the needle gives you a clue about air pressure (Rung 1), whereas jamming the needle with a screwdriver does nothing to the sky (Rung 2).
- **The golden rule of Rung 2:** In general,
  $$P(Y \mid \operatorname{do}(X = x)) \neq P(Y \mid X = x).$$
  Seeing someone take headache medicine tells you they probably have a headache (Rung 1). *Giving* someone headache medicine makes their headache go away (Rung 2).

### Rung 3: Imagining (Counterfactuals)

- **Core question:** *"Looking back at what actually happened, what WOULD have happened if I had done something else?"*
- **Math notation:** $P(Y_{X=x} = y \mid X = x', Y = y')$ — read this as: *"Given that in reality $X$ was $x'$ and $Y$ turned out to be $y'$, what is the chance $Y$ would have been $y$ had we set $X$ to $x$ instead?"*
- **Everyday example:** You forgot your umbrella ($X = 0$), walked home in a downpour, and got soaked ($Y = 1$). Now you imagine an alternate universe identical to today's storm except for one twist: *what if you had grabbed your umbrella before leaving?* You would have stayed dry!
- **Why Rung 3 is even higher than Rung 2:** Rung 2 asks about average future effects of an action (*"If we give a new study app to 1,000 students, will average scores rise?"*). Rung 3 zooms in on a *specific past event* that already occurred, blending what we actually observed with a "what-if" rewind. It is the foundation of regret, learning from mistakes, legal blame (*"Would the crash have happened if the driver hadn't texted?"*), and algorithmic fairness.

### Comparing the Three Rungs at a Glance

| Rung | Activity | Typical Question | Notation | School Example |
| :--- | :--- | :--- | :--- | :--- |
| **1. Seeing** | Association | *"If I see $X$, how likely is $Y$?"* | $P(Y \mid X=x)$ | *"Do students who own flashcards get higher Spanish grades?"* |
| **2. Doing** | Intervention | *"If I change $X$, what happens to $Y$?"* | $P(Y \mid \operatorname{do}(X=x))$ | *"If our teacher hands flashcards to everyone, will Spanish grades rise?"* |
| **3. Imagining** | Counterfactual | *"Given what happened, what if $X$ had been different?"* | $P(Y_{x} \mid X=x', Y=y')$ | *"Leo got a 72 without flashcards; would Leo have passed with an 80 if he had used them?"* |

Notice how the rest of Part II maps directly onto this ladder:
- **Chapter 7** builds **causal maps (DAGs)** so we can see how information and causation flow.
- **Chapters 8 and 9** teach you how to conquer **Rung 2 (Doing)**—first through experiments, then from observational data alone.
- **Chapter 10** takes you all the way to **Rung 3 (Imagining)**—computing exact counterfactuals!

> **Pause & Predict #3:** Classify each of the following three questions as **Rung 1 (Seeing)**, **Rung 2 (Doing)**, or **Rung 3 (Imagining)**:
> 1. *"If our school switches lunch to 30 minutes later next semester, will afternoon attention scores improve?"*
> 2. *"Are students who sit in the front row more likely to get A's?"*
> 3. *"Jordan missed the game-winning free throw after switching to new sneakers; would Jordan have made that shot wearing the old sneakers?"*
>
> <details>
> <summary>Check your thinking</summary>
>
> 1. **Rung 2 (Doing / Intervention):** You are asking about the effect of actively changing a school policy ($\operatorname{do}(\text{Later Lunch})$).
> 2. **Rung 1 (Seeing / Association):** You are simply observing a pattern in existing data ($P(\text{Grade A} \mid \text{Front Row})$), which could be confounded by student motivation.
> 3. **Rung 3 (Imagining / Counterfactual):** The shot already happened (and missed!), and you are rewinding that specific moment to ask what *would have happened* under a different past choice.
>
> </details>

---

## 5. Watch Out! Common Traps

1. **Trap: "Correlation NEVER implies causation, so observational data is useless."**
   *Correction:* Correlation does not *automatically* prove causation, because confounders, reverse causality, or selection bias might be hiding underneath. However, combining data with causal assumptions (Chapters 7–9) lets scientists uncover real causes even when experiments are impossible—which is how we know smoking causes lung cancer!
2. **Trap: "In Simpson's Paradox, ALWAYS trust the subgroup numbers and ignore the total."**
   *Correction:* Only split on a variable when it is a *confounder* (like Sprain Severity before treatment). Splitting on a *result* of treatment (like post-treatment blood pressure) or on a gatekeeper variable (like Berkson's Paradox) can create fake trends instead of fixing them. Always draw the causal story first!
3. **Trap: "Bigger data fixes confounding and selection bias."**
   *Correction:* Collecting 10 million observations of ice cream sales and drownings—or 10 million returning WWII planes—will not shrink confounding or survivorship bias by a single inch! More data reduces *random noise* (Chapter 5's Law of Large Numbers), NOT *systematic causal bias*.

---

## Chapter Takeaways

- **Association is not causation:** Two variables can move together because of confounding (hidden common causes), reverse causality, spurious coincidences, survivorship bias, or selection bias (like Berkson's Paradox).
- **Simpson's Paradox** shows that a trend appearing in *every* subgroup can flip completely when groups are combined if subgroup sizes are unbalanced across treatments.
- **Data alone cannot decide a causal question:** The exact same table can demand opposite conclusions depending on which arrows point which way.
- **Judea Pearl's Ladder of Causation** separates three distinct levels of reasoning: **Rung 1 (Seeing)** $P(Y \mid X)$, **Rung 2 (Doing)** $P(Y \mid \operatorname{do}(X))$, and **Rung 3 (Imagining)** counterfactuals.

**Next Up:** To keep confounders, mediators, and Berkson's gatekeepers straight without ever guessing, we need a clear visual language for cause and effect. In **Chapter 7 (Causal Graphs and d-Separation)**, you will learn how simple arrow diagrams work like water-pipe circuits that tell you—with 100% precision—which variables to control for and which ones will secretly wreck your analysis.
