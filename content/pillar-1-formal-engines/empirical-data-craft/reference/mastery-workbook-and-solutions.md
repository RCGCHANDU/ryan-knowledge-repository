# 🏋️ Ryan's Mastery Workbook & Solutions

> **Practice is where understanding becomes skill.** This workbook climbs in four gentle tiers, from quick "do I get the idea?" checks up to designing your own complete experiment. Try each problem **before** peeking. Getting something wrong and then seeing why is the fastest way to learn.

**Quick links:** [🏠 Start Here](../00-START-HERE.md) · [📖 Glossary & Cheat Sheets](glossary-and-cheat-sheet.md) · [🧪 Hands-On Lab Kit](hands-on-experiments.md) · [💻 Interactive Web Lab](../interactive/index.html)

| Tier | What it trains | Count | Suggested time |
|---|---|---|---|
| [🟢 Tier 1: Quick Concept Checks](#-tier-1-quick-concept-checks) | Core distinctions, 2 per unit | 16 questions | 15–20 min |
| [🔵 Tier 2: Worked Numbers & Craft Drills](#-tier-2-worked-numbers--craft-drills) | Calculations and data tables | 8 problems | 45–60 min (split it up!) |
| [🟠 Tier 3: "Empirical Detective" Flaw-Hunting Cases](#-tier-3-empirical-detective-flaw-hunting-cases) | Spotting hidden flaws in real-world claims | 8 cases | 30–40 min |
| [🔴 Tier 4: Mini-Design Challenges](#-tier-4-mini-design-challenges) | Designing a complete study from scratch | 2 challenges | 30 min each |
| [✅ Complete Worked Solutions](#-complete-worked-solutions) | Every answer, every step | — | — |

> [!TIP]
> **Anti-overwhelm rule:** do **one tier per sitting** (or even half a tier). Have a calculator, a pencil, and the [Glossary & Cheat Sheets](glossary-and-cheat-sheet.md) nearby. Looking things up is not cheating. It's how real scientists work!

---

## 🟢 Tier 1: Quick Concept Checks

*Answer in a sentence or pick the letter. Each pair matches one unit.*

**Unit 1: Asking Sharp Empirical Questions & Operationalization** ([review Unit 1](../units/unit-01-questions-and-operationalization.md))

**Q1.** Which question is **empirical and testable** as written?
- (a) Is pizza better than tacos?
- (b) Do students who slept 8+ hours the night before score higher on Friday's math quiz than students who slept under 6 hours?
- (c) Is it wrong to skip breakfast?

**Q2.** A teacher measures "creativity" by counting the number of words in each student's story. Two teachers counting the same story always get the same number. Is this measure **reliable**? Is it **valid**? Explain in one sentence each.

**Unit 2: Measurement Craft, Error, Calibration & Uncertainty** ([review Unit 2](../units/unit-02-measurement-error-and-uncertainty.md))

**Q3.** Your darts land in a tight cluster, but the whole cluster is 5 cm to the left of the bullseye. Are you **accurate**, **precise**, both, or neither? Will throwing 100 more darts fix the problem?

**Q4.** You collect **4 times** as many measurements. What happens (roughly) to the **SD** and to the **SE**?

**Unit 3: Designing Clean Experiments — Controls, Randomization & Blinding** ([review Unit 3](../units/unit-03-experimental-design-core.md))

**Q5.** A school tests a new study app by letting students **choose** whether to use it. App users score higher. Why is this weaker evidence than **randomly assigning** students to use the app?

**Q6.** On a 2×2 interaction plot, the two lines are **clearly not parallel** (one is steep, one is nearly flat). What does that tell you?

**Unit 4: Sampling, Field Reality, Quasi-Experiments & Ethics** ([review Unit 4](../units/unit-04-sampling-field-and-ethics.md))

**Q7.** In World War II, analysts studied bullet holes on bombers that **returned** from missions. Most holes were on the wings and tail, few on the engines. Where should extra armor go, and what bias is at play?

**Q8.** A tiny study (8 people per group, low power) finds a "significant" and **huge** effect. Compared to the true effect, is this estimate most likely too big, too small, or about right? What's the name for this?

**Unit 5: Data Architecture, Provenance, Tidy Data & Hygiene** ([review Unit 5](../units/unit-05-data-hygiene-and-tidy-craft.md))

**Q9.** Which layout is **tidy** for analyzing quiz scores over time?

Layout X:

| student | week1 | week2 |
|---|---|---|
| Ana | 7 | 8 |

Layout Y:

| student | week | score |
|---|---|---|
| Ana | 1 | 7 |
| Ana | 2 | 8 |

**Q10.** On a survey, students with the **lowest** grades are the most likely to skip the question "What is your grade average?" Is this missing data **MCAR**, **MAR**, or **MNAR**?

**Unit 6: Exploratory Data Analysis (EDA) & Honest Visualization** ([review Unit 6](../units/unit-06-eda-and-honest-visualization.md))

**Q11.** In a town, the **mean** household income is \$95,000 and the **median** is \$40,000. Which number better describes a "typical" household, and what does the gap tell you about the data's shape?

**Q12.** In one sentence: what causes **Simpson's Paradox**?

**Unit 7: Statistical Inference in Practice, Pitfalls & Stress-Testing** ([review Unit 7](../units/unit-07-inference-pitfalls-and-stress-testing.md))

**Q13.** True or false: "$p = 0.04$ means there's a 4% chance the null hypothesis (no effect) is true." Explain.

**Q14.** A study tests **20 different snacks** for effects on memory and reports only the one snack with $p = 0.03$. Name the problem, and estimate how many "significant" snacks you'd expect by pure luck if **none** of them really work.

**Unit 8: Reproducibility, Lab Notebooks, Replication & Scientific Craft** ([review Unit 8](../units/unit-08-reproducibility-and-scientific-craft.md))

**Q15.** Using the Turing Way 2×2: (a) your friend reruns **your** spreadsheet on **your** data and gets your exact numbers; (b) your friend collects **new** data, follows **your** method, and finds the same effect. Which word describes each?

**Q16.** Give **two** specific ways that **pre-registration** protects a study from fooling its own researcher.

---

## 🔵 Tier 2: Worked Numbers & Craft Drills

*Show your work! Calculators welcome. Round to 2 decimal places unless told otherwise.*

### Problem 1: NOIR Scale Sorting ([Unit 1](../units/unit-01-questions-and-operationalization.md))

Classify each variable as **Nominal**, **Ordinal**, **Interval**, or **Ratio**:

| | Variable |
|---|---|
| (a) | Favorite shirt color |
| (b) | T-shirt size (S, M, L, XL) |
| (c) | Temperature in °F |
| (d) | Number of push-ups in one minute |
| (e) | Soccer jersey number |
| (f) | Movie rating (1–5 stars) |
| (g) | Year of birth |
| (h) | Reaction time in milliseconds |

Then answer:
- (i) Is "Ryan did **twice as many** push-ups as Sam (30 vs. 15)" a meaningful statement? What about "Today (60 °F) is **twice as hot** as yesterday (30 °F)"?
- (ii) The starting lineup's jersey numbers are 3, 7, 10, 11, 23. Their "average" is 10.8. Why is this number meaningless?

### Problem 2: SD, SE, CI & the 1/√n Law ([Unit 2](../units/unit-02-measurement-error-and-uncertainty.md))

Ryan throws the same paper airplane 5 times. The distances (m) are: **12, 15, 11, 14, 13**.

- (a) Compute the **mean**.
- (b) Compute the **sample SD** (divide by $n - 1$).
- (c) Compute the **SE**.
- (d) Compute the **approximate 95% CI** (mean ± 2 SE).
- (e) If the SD stays about the same, how many throws would Ryan need to **halve** the SE?
- (f) Ryan discovers that the first 50 cm of the tape measure had been torn off, so its "0" end actually started at the 50 cm mark. That means **every** reading was **0.5 m too long**. What happens to the mean, the SD, and the SE? Would more throws fix this?

### Problem 3: 2×2 Factorial Interaction Math ([Unit 3](../units/unit-03-experimental-design-core.md))

Ryan grows bean plants under two factors, **Light** (low/high) and **Fertilizer** (no/yes). Here is the average height after 3 weeks (cm):

| | **No fertilizer** | **Fertilizer** |
|---|---|---|
| **Low light** | 10 | 12 |
| **High light** | 14 | 22 |

- (a) What is the effect of fertilizer in low light? In high light?
- (b) What is the **main effect of fertilizer**?
- (c) What is the **main effect of light**?
- (d) What is the **interaction** (difference of differences)? Check it both ways.
- (e) Describe the interaction in plain English.

### Problem 4: Difference-in-Differences ([Unit 4](../units/unit-04-sampling-field-and-ethics.md))

School A moved its start time from 7:30 to 8:30. School B (similar town, similar students) kept 7:30. Here are average tardies per week:

| | Before change | After change |
|---|---|---|
| **School A** (later start) | 40 | 25 |
| **School B** (no change) | 38 | 33 |

- (a) What is the naive "before vs. after" change at School A?
- (b) What is the change at School B, and what might explain it?
- (c) Compute the **DiD estimate** of the later start time's effect.
- (d) What key assumption does DiD rely on? Describe one real-world event that would break it.

### Problem 5: Tidy-Data Reshape & the Sentinel Trap ([Unit 5](../units/unit-05-data-hygiene-and-tidy-craft.md))

Here is a "wide" table of quiz scores (Ben was absent for week 2):

| student | quiz_wk1 | quiz_wk2 | quiz_wk3 |
|---|---|---|---|
| Ana | 7 | 8 | 9 |
| Ben | 6 | NA | 8 |
| Cy | 9 | 9 | 10 |

- (a) Reshape it into a **tidy (long)** table with columns `student`, `week`, `score`. How many rows will it have?
- (b) Compute the average score for each week, correctly **ignoring** the missing value. Note the $n$ for each week.
- (c) What would week 2's average be if someone had (wrongly) typed Ben's missing score as **0**? As **−999**?

### Problem 6: Simpson's Paradox Check ([Unit 6](../units/unit-06-eda-and-honest-visualization.md))

Two tutoring apps were used by students in **easy** and **hard** courses. Here are the pass counts:

| | Easy courses | Hard courses | All courses |
|---|---|---|---|
| **BrainBoost** | 81 / 87 passed | 192 / 263 passed | ? |
| **QuizWhiz** | 234 / 270 passed | 55 / 80 passed | ? |

- (a) Compute each app's pass rate (%) in easy courses, in hard courses, and overall.
- (b) Which app wins in **each subgroup**? Which wins **overall**?
- (c) Explain **why** the overall result flips.
- (d) If your friend is about to take a course, which app would you recommend, and what assumption are you making?

### Problem 7: Relative vs. Absolute Risk & Bonferroni ([Unit 7](../units/unit-07-inference-pitfalls-and-stress-testing.md))

Headline: **"Gamer Gummies DOUBLE your risk of headaches!"** The study found headaches in **3 of every 10,000** non-users and **6 of every 10,000** users.

- (a) Compute the **relative risk**.
- (b) Compute the **absolute risk difference**, as a proportion and in percentage points.
- (c) Compute the **number needed to harm** (NNH).
- (d) The fine print says the researchers tested **20 different side effects**. Assuming no gummy side effects are real, what's the chance that **at least one** shows $p < 0.05$ by luck? How many would you **expect**?
- (e) The four smallest p-values were 0.003, 0.012 (headaches), 0.030, and 0.041. The other 16 were all above 0.10. Using a **Bonferroni** cutoff, which results survive?

### Problem 8: Permutation Intuition ([Unit 7](../units/unit-07-inference-pitfalls-and-stress-testing.md))

A mini-experiment: 6 seeds were randomly split into two groups of 3. Here is their growth (mm):

- **Group A (fertilizer):** 7, 8, 9
- **Group B (water):** 4, 5, 6

- (a) What is the observed difference in means (A − B)?
- (b) How many different ways can the 6 values be split into two groups of 3?
- (c) If fertilizer did nothing (so the labels are meaningless), how many of those splits give a difference **at least as large** as the observed one? What's the one-sided permutation p-value? The two-sided one?
- (d) Now suppose instead Group A = 6, 8, 9 and Group B = 4, 5, 7. Recompute the observed difference and the one-sided and two-sided p-values.
- (e) What's the **smallest** one-sided p-value this design (3 vs. 3) could **ever** produce? What does that teach you about tiny experiments?
- (f) **Bonus:** compute Cohen's d for the original data (each group's SD is 1).

---

## 🟠 Tier 3: "Empirical Detective" Flaw-Hunting Cases

*Each case hides **2–3 empirical flaws** (some hide more!). Name each flaw using course vocabulary and say how you'd fix it. Use the [10-Point Study Audit Card](glossary-and-cheat-sheet.md#b5-pre-experiment-launch-checklist--10-point-study-audit-card) as your magnifying glass. 🔍*

### Case 1: 🌱 The Science-Fair Plant Concert

> Maya's project: **"Music Makes Plants Grow Faster!"** She put 3 bean plants next to the speaker in her sunny bedroom and 3 "control" plants in the cool basement. She measured all the heights herself each day, knowing which plants were which. She planned 2 weeks, but on day 9 the music plants were ahead, so she stopped and declared victory.

### Case 2: 📱 The Viral Celery-Juice TikTok

> A creator with 2 million likes: *"My skin was the WORST it's ever been, so I started drinking celery juice every morning. After 7 days, it cleared up! 🥬✨"* Thousands of comments say "Worked for me too!!"

### Case 3: 🏫 The Student-Council Lunch Survey

> The student council left paper surveys on a table at the end of the lunch line: *"Wouldn't you agree that our far-too-short lunch period should be longer? YES / NO."* Of the school's 800 students, 50 filled it out, and **94% said YES**. The council announced: "The student body overwhelmingly demands longer lunch!"

### Case 4: 🎮 The Gaming Site's A/B Test

> A gaming store tested a new red "BUY NOW" button against the old blue one. The team checked results **every hour** and stopped the test at hour 6 (on a Saturday) once the red button hit $p < 0.05$. They had tracked 12 different metrics (clicks, time on page, purchases, cart size…). The press release: **"Red button boosts purchases by 40%!"**

### Case 5: 🍫 The Chocolate Heart Headline

> **"Chocolate lovers are 50% LESS likely to have heart attacks!"** The study surveyed 2,000 adults about how much chocolate they **remember** eating per week, then tracked heart attacks for 5 years: 2% of non-chocolate eaters and 1% of chocolate eaters had one. The study was funded by a candy company.

### Case 6: 🏀 The Hot-Hand Playoff Streak

> A middle-school basketball player hits **9 of 10** three-pointers in one game. The coach decides to run every play through her next game, where she hits **4 of 10**. The announcer says: *"She clearly choked under the pressure of all that attention."*

### Case 7: 🤖 The 99%-Accurate Pass Predictor

> A classmate builds a machine-learning model to predict which students will pass the final exam, and reports **99% accuracy**. Looking closer: (1) one of the input columns is `final_letter_grade`, (2) some students appear twice in the dataset (duplicate rows from a bad join), and the random train/test split put copies of the same student in both, and (3) he tried 50 model settings and picked the one that scored best **on the test set**.

### Case 8: 🧠 The Brain-Training Press Release

> **"BrainBlast app boosts IQ by 15 points: clinically proven!"** Fine print: the company ran 10 small studies and published the one that worked (24 participants). "IQ" was measured with the app's own puzzle test, the same type of puzzles the app trains you on. No independent team has repeated the study.

---

## 🔴 Tier 4: Mini-Design Challenges

*Design a complete, end-to-end study. There's no single "right" answer. Compare your design with the model solution and the rubric.*

**Your design must include all 8 parts:**

1. **Sharp question & prediction** (including what would **refute** it)
2. **Operational definitions** (outcome, treatment, units, instrument)
3. **Design choice** (between, within/crossover, blocked, or factorial) with a reason
4. **Controls & randomization** (comparison group, random assignment **and** order)
5. **Blinding** (who doesn't know what?)
6. **Sample size & power awareness** (how many, and what size effect could you realistically detect?)
7. **Tidy data schema** (column names, units, missing-data code)
8. **Pre-registration summary** (stopping rule, exclusion rules, analysis plan) **+ ethics**

### Challenge A: 🍬 "Does Chewing Gum Help You Remember?"

Ryan wants to know whether chewing (sugar-free) gum while studying a word list helps people recall more words 5 minutes later. He can recruit about **20 friends and classmates**. Design the study.

### Challenge B: 🌱 "Does Plant Food Make Bean Plants Grow Taller?"

Ryan has **20 identical bean seeds and pots**, a bottle of liquid plant food, and two spots in the house: a **sunny windowsill** (room for 10 pots) and a **shadier shelf** (room for 10 pots). He has **4 weeks**. Design the study.

---

## 🛑 SPOILER WALL 🛑

> [!WARNING]
> **Everything below is answers.** Make an honest attempt first. Even a wrong guess makes the right answer stick much better. Each solution is folded inside a clickable section, so you can reveal one at a time.

---

## ✅ Complete Worked Solutions

### 🟢 Tier 1 Solutions

<details>
<summary>Q1–Q4 (Units 1–2)</summary>

**Q1. (b).** It names a specific group, a measurable outcome (quiz score), and a comparison, and data could prove it wrong. (a) is a matter of taste unless you operationalize "better" (for example, a blind taste-rating survey). (c) is a values question, not an empirical one.

**Q2.** **Reliable: yes.** Word counts are consistent, and two people get the same number. **Valid: poorly.** Story length isn't creativity. A long, boring story would score "more creative" than a short, brilliant one. *Reliable ≠ valid!*

**Q3.** **Precise but not accurate.** The tight cluster means low noise, and the offset means bias. **More throws won't fix it**: averaging 100 throws gives a very precise estimate of the **wrong** spot. You need **calibration** (adjust your aim or technique).

**Q4.** **SD stays about the same** (it describes how spread out individual measurements are, which doesn't change with more data). **SE halves**, because $\text{SE} = s/\sqrt{n}$ and $\sqrt{4} = 2$.

</details>

<details>
<summary>Q5–Q8 (Units 3–4)</summary>

**Q5.** Students who **choose** the app may already be more motivated, have more free time, or have better devices. Those are **confounders** that boost scores on their own. **Random assignment** balances motivation (and every other hidden factor) between groups on average, so a difference can be credited to the app.

**Q6.** There's an **interaction**: the effect of one factor **depends on** the level of the other. (Parallel lines would mean no interaction.)

**Q7.** Put armor on the **engines** (and wherever the returning planes **lacked** holes). Planes hit in the engines **didn't come back**, so they weren't in the data. That's **survivorship bias** (statistician Abraham Wald's famous insight).

**Q8.** **Too big.** In a low-power study, only the luckiest, most exaggerated estimates clear the significance bar, so the "significant" ones overestimate the truth. This is the **winner's curse** (also called effect-size inflation).

</details>

<details>
<summary>Q9–Q12 (Units 5–6)</summary>

**Q9. Layout Y is tidy.** "Week" is a variable, so it gets its own column. In Layout X, the week values are hidden inside column **names** (`week1`, `week2`). Each row in Y is one observation (one student in one week).

**Q10. MNAR (missing not at random).** Whether the value is missing depends on the **missing value itself** (low grades → skipped). Simply averaging the answers you have will make grades look **higher** than they really are.

**Q11. The median (\$40,000).** A mean far above the median means the data are **right-skewed**: a few very high incomes drag the mean up, while the median stays with the typical household.

**Q12.** A **lurking (confounding) variable** is unevenly spread across the groups being compared, so the combined totals mix "apples and oranges" and can reverse the trend that holds inside every subgroup.

</details>

<details>
<summary>Q13–Q16 (Units 7–8)</summary>

**Q13. False.** A p-value assumes the null hypothesis is **true** and asks how surprising the data are. $p = 0.04$ means: *if there were no effect, data at least this extreme would show up about 4% of the time.* It is **not** the probability that the null (or your hypothesis) is true.

**Q14. Multiple comparisons** (and selective reporting / p-hacking). With 20 useless snacks tested at $\alpha = 0.05$, you'd **expect** $20 \times 0.05 = 1$ false "significant" result, and the chance of at least one is $1 - 0.95^{20} \approx 64\%$. The $p = 0.03$ snack is quite likely that fluke.

**Q15.** (a) **Reproducible** (same data, same analysis, same result). (b) **Replicable** (new data, same analysis, same result).

**Q16.** Any two of these:
- It prevents **HARKing** (you can't pretend you predicted something after seeing it).
- It prevents **p-hacking** and **outcome switching** (the main outcome and analysis are locked in).
- It prevents **optional stopping** (the sample size and stopping rule are fixed in advance).
- It separates **confirmatory** from **exploratory** findings clearly.
- Public registries make "failed" studies visible, which fights the **file-drawer effect**.

</details>

---

### 🔵 Tier 2 Solutions

<details>
<summary>Problem 1: NOIR Scale Sorting</summary>

| | Variable | Scale | Why |
|---|---|---|---|
| (a) | Shirt color | **Nominal** | Labels with no order |
| (b) | T-shirt size | **Ordinal** | Ordered, but the gaps between S→M and L→XL aren't guaranteed equal |
| (c) | °F | **Interval** | Equal steps, but 0 °F isn't "no heat" |
| (d) | Push-ups | **Ratio** | Equal steps **and** a true zero (0 push-ups = none) |
| (e) | Jersey number | **Nominal** | Just a name tag that happens to be a number |
| (f) | Star rating | **Ordinal** | Ordered categories, unequal or unknown gaps |
| (g) | Year of birth | **Interval** | Equal steps, but "year 0" is an arbitrary calendar choice |
| (h) | Reaction time (ms) | **Ratio** | True zero exists (0 ms) |

**(i)** "Twice as many push-ups" ✅ **is meaningful**, because ratios work on ratio scales: $30/15 = 2$. "Twice as hot" ❌ **is not**, because °F has no true zero. In kelvin (which does have a true zero), 30 °F ≈ 272 K and 60 °F ≈ 289 K, a ratio of only about 1.06!

*(Check: K = (°F − 32) × 5/9 + 273.15. So 30 °F → (−2)(5/9) + 273.15 ≈ 272.0 K, and 60 °F → (28)(5/9) + 273.15 ≈ 288.7 K. Then 288.7/272.0 ≈ 1.06.)*

**(ii)** The "average" is arithmetically right: $(3 + 7 + 10 + 11 + 23)/5 = 54/5 = 10.8$. But jersey numbers are **nominal** labels. Averaging them is like averaging names. "10.8" describes nothing real about the players.

</details>

<details>
<summary>Problem 2: SD, SE, CI & the 1/√n Law</summary>

**(a) Mean:** $(12 + 15 + 11 + 14 + 13)/5 = 65/5 = \mathbf{13}$ m.

**(b) SD:**

| Value | Deviation ($x - 13$) | Squared |
|---|---|---|
| 12 | −1 | 1 |
| 15 | +2 | 4 |
| 11 | −2 | 4 |
| 14 | +1 | 1 |
| 13 | 0 | 0 |
| **Sum** | **0** ✅ | **10** |

$$
s = \sqrt{\frac{10}{5 - 1}} = \sqrt{2.5} \approx \mathbf{1.58}\ \text{m}
$$

**(c) SE:** $1.58/\sqrt{5} = 1.58/2.236 \approx \mathbf{0.71}$ m.

**(d) 95% CI:** $13 \pm 2 \times 0.71 = 13 \pm 1.41$ → **about 11.59 m to 14.41 m**.

**(e)** To halve the SE you need **4×** the throws: $4 \times 5 = \mathbf{20}$ throws. (Check: $1.58/\sqrt{20} = 1.58/4.472 \approx 0.35$, which is half of 0.71 ✅.)

**(f)** The **mean drops by 0.5** to **12.5 m** once corrected. The **SD and SE don't change at all**, because every value shifted by the same amount, so the spread is identical. **More throws would NOT fix it.** This is **systematic bias**, and only **calibration** (correcting the 0.5 m offset) removes it.

</details>

<details>
<summary>Problem 3: 2×2 Factorial Interaction Math</summary>

**(a)** Fertilizer effect in **low light** $= 12 - 10 = \mathbf{2}$ cm. In **high light** $= 22 - 14 = \mathbf{8}$ cm.

**(b) Main effect of fertilizer** $= (2 + 8)/2 = \mathbf{5}$ cm.

**(c)** Light effect **without** fertilizer $= 14 - 10 = 4$ cm. **With** fertilizer $= 22 - 12 = 10$ cm. **Main effect of light** $= (4 + 10)/2 = \mathbf{7}$ cm.

**(d) Interaction** (difference of differences):
- Way 1: fertilizer effect in high light − in low light $= 8 - 2 = \mathbf{6}$ cm.
- Way 2: light effect with fertilizer − without $= 10 - 4 = \mathbf{6}$ cm ✅ (matches!).

**(e)** **Fertilizer helps much more when there's plenty of light** (8 cm vs. 2 cm). Plants can only use the extra nutrients if they have enough light energy. On an interaction plot, the "high light" line is much steeper than the "low light" line. Saying "fertilizer adds 5 cm" alone would be misleading, because **it depends on light**.

</details>

<details>
<summary>Problem 4: Difference-in-Differences</summary>

**(a)** Naive change at School A $= 25 - 40 = \mathbf{-15}$ tardies/week.

**(b)** Change at School B $= 33 - 38 = \mathbf{-5}$ tardies/week. Something improved tardies **everywhere**, with no start-time change. Maybe the weather got better (spring vs. winter), or students settled into routines as the year went on.

**(c)**

$$
\text{DiD} = (25 - 40) - (33 - 38) = (-15) - (-5) = \mathbf{-10}\ \text{tardies/week}
$$

The later start time is estimated to cut tardies by **10 per week**, not 15. The naive estimate wrongly credited the general improvement (−5) to the policy.

**(d)** **Parallel trends:** without the policy, School A's tardies would have fallen by the same amount as School B's. It breaks if something **else** changed **only at School A** at the same time. For example, School A got a strict new principal who started giving detentions for lateness, or a new bus route opened only in School A's town.

</details>

<details>
<summary>Problem 5: Tidy-Data Reshape & the Sentinel Trap</summary>

**(a)** 3 students × 3 weeks = **9 rows**:

| student | week | score |
|---|---|---|
| Ana | 1 | 7 |
| Ana | 2 | 8 |
| Ana | 3 | 9 |
| Ben | 1 | 6 |
| Ben | 2 | NA |
| Ben | 3 | 8 |
| Cy | 1 | 9 |
| Cy | 2 | 9 |
| Cy | 3 | 10 |

**(b)**
- Week 1: $(7 + 6 + 9)/3 = 22/3 \approx \mathbf{7.33}$ ($n = 3$)
- Week 2: $(8 + 9)/2 = 17/2 = \mathbf{8.50}$ ($n = 2$, so report this!)
- Week 3: $(9 + 8 + 10)/3 = 27/3 = \mathbf{9.00}$ ($n = 3$)

> [!NOTE]
> Week 2's average is based on only 2 students, and it's missing Ben, who scored lowest in weeks 1 and 3. So week 2's 8.50 is probably a bit flattering. Always report $n$ next to an average!

**(c)**
- Missing coded as **0**: $(8 + 0 + 9)/3 = 17/3 \approx \mathbf{5.67}$. It looks like everyone bombed week 2!
- Missing coded as **−999**: $(8 - 999 + 9)/3 = -982/3 \approx \mathbf{-327.33}$. That's an impossible "average quiz score".

Both are silent disasters. Always use a true missing code like `NA` and document it in the data dictionary.

</details>

<details>
<summary>Problem 6: Simpson's Paradox Check</summary>

**(a)**

| | Easy | Hard | Overall |
|---|---|---|---|
| **BrainBoost** | $81/87 \approx 93.1\%$ | $192/263 \approx 73.0\%$ | $(81 + 192)/(87 + 263) = 273/350 = 78.0\%$ |
| **QuizWhiz** | $234/270 \approx 86.7\%$ | $55/80 \approx 68.8\%$ | $(234 + 55)/(270 + 80) = 289/350 \approx 82.6\%$ |

**(b)** **BrainBoost wins in BOTH subgroups** (93.1% > 86.7% in easy courses; 73.0% > 68.8% in hard courses). Yet **QuizWhiz wins overall** (82.6% > 78.0%). 🤯

**(c)** **Course difficulty is a lurking variable that's unevenly split.** BrainBoost was mostly used in **hard** courses ($263/350 \approx 75\%$ of its students), while QuizWhiz was mostly used in **easy** courses (only $80/350 \approx 23\%$ of its students were in hard courses). Hard courses have lower pass rates no matter which app is used, so BrainBoost's overall number gets dragged down by its tougher mix of students, not by being a worse app.

**(d)** Recommend **BrainBoost**, because it does better when you compare **like with like** (easy vs. easy, hard vs. hard). **Assumption:** course difficulty is a real confounder (it affects both which app is used and passing), **not** something the app itself causes. Simpson's Paradox can't be solved by math alone. You need to understand **how the data were produced**.

*(These numbers come from a famous real medical study comparing two kidney-stone treatments, relabeled here as tutoring apps.)*

</details>

<details>
<summary>Problem 7: Relative vs. Absolute Risk & Bonferroni</summary>

**(a) Relative risk:**

$$
\text{RR} = \frac{6/10{,}000}{3/10{,}000} = \frac{6}{3} = \mathbf{2}
$$

So the risk "doubles". Technically true!

**(b) Absolute risk difference:** $6/10{,}000 - 3/10{,}000 = 3/10{,}000 = \mathbf{0.0003}$, which is **0.03 percentage points** (from 0.03% to 0.06%).

**(c) NNH:** $1/0.0003 = 10{,}000/3 \approx \mathbf{3{,}333}$. About **3,333 people** would have to eat Gamer Gummies for **one** extra person to get a headache. That sounds a lot less scary than "DOUBLES!"

**(d)** Chance of at least one false positive: $1 - 0.95^{20} \approx 1 - 0.358 = \mathbf{0.642}$, or **about 64%**. Expected number of false positives $= 20 \times 0.05 = \mathbf{1}$.

**(e)** Bonferroni cutoff $= 0.05/20 = \mathbf{0.0025}$. Check each:
- 0.003 > 0.0025 ❌
- 0.012 (headaches) > 0.0025 ❌
- 0.030 ❌
- 0.041 ❌

**None survive.** Four results under 0.05 is a bit more than the 1 you'd expect from luck alone, so it might be worth re-testing in a new, pre-registered study. But none of them clear the corrected bar, so this study gives **no solid evidence** that the gummies cause headaches. The headline is built on uncorrected multiple comparisons **and** a scary-sounding relative risk.

</details>

<details>
<summary>Problem 8: Permutation Intuition</summary>

**(a)** Mean A $= (7 + 8 + 9)/3 = 24/3 = 8$. Mean B $= (4 + 5 + 6)/3 = 15/3 = 5$. Observed difference $= 8 - 5 = \mathbf{3}$ mm.

**(b)** The number of ways to choose 3 of 6 for Group A is

$$
\binom{6}{3} = \frac{6 \times 5 \times 4}{3 \times 2 \times 1} = \frac{120}{6} = \mathbf{20}
$$

**(c)** 🚀 **Shortcut:** all 6 values sum to $4 + 5 + 6 + 7 + 8 + 9 = 39$. If Group A sums to $S$, then the difference $= S/3 - (39 - S)/3 = (2S - 39)/3$. A difference of 3 or more needs $2S - 39 \ge 9$, so $S \ge 24$. The **only** 3-number group summing to 24 or more is $\{7, 8, 9\}$ (the maximum). So exactly **1 of 20** splits.
- One-sided p-value $= 1/20 = \mathbf{0.05}$
- Two-sided p-value (differences of +3 **or** −3): $\{4, 5, 6\}$ in Group A gives −3, so $2/20 = \mathbf{0.10}$

**(d)** New data: A = 6, 8, 9 (sum 23, mean $23/3 \approx 7.67$) and B = 4, 5, 7 (sum 16, mean $16/3 \approx 5.33$). Observed difference $= 7/3 \approx \mathbf{2.33}$ mm.
- Splits with $S \ge 23$: $\{7, 8, 9\}$ (sum 24) and $\{6, 8, 9\}$ (sum 23) give **2 of 20**, so the one-sided $p = 2/20 = \mathbf{0.10}$.
- Splits at least this extreme in the other direction ($S \le 16$): $\{4, 5, 6\}$ (15) and $\{4, 5, 7\}$ (16) give 2 more, so the two-sided $p = 4/20 = \mathbf{0.20}$.

**(e)** The smallest possible one-sided p-value is $1/20 = 0.05$ (the most extreme split possible). **Lesson:** with only 3 vs. 3, even a "perfect" result barely reaches $p = 0.05$, and a two-sided test can **never** get below 0.10. Tiny experiments simply can't provide strong evidence, no matter how dramatic the data look. You need **more units** (power!).

**(f) Bonus:** both groups have SD $= 1$ (deviations −1, 0, +1 → squares sum to 2 → $\sqrt{2/2} = 1$). So the pooled SD $= 1$ and $d = (8 - 5)/1 = \mathbf{3}$. That's an enormous effect size, yet the p-value is still only 0.05, because $n$ is so small. **Effect size and p-value answer different questions!**

</details>

---

### 🟠 Tier 3 Solutions

<details>
<summary>Case 1: 🌱 The Science-Fair Plant Concert</summary>

1. **Confounding by location:** the "music" plants got a **sunny, warm bedroom**, while the controls got a **cool, dim basement**. Light and temperature (not music) could explain everything. *Fix:* keep all plants in the same room and randomly assign which ones get music (use headphones or a sound barrier, or alternate rooms with randomized assignment).
2. **No blinding (observer/expectancy bias):** Maya measured heights **knowing** which plants were "supposed" to win. *Fix:* have someone else measure, using coded pot labels.
3. **Optional stopping:** she ended the study early because the result looked good. *Fix:* pre-register "measure on day 14, period."
4. **Bonus flaw: tiny sample (3 vs. 3)** with no randomization means low power and easy flukes (see Tier 2 Problem 8!).

</details>

<details>
<summary>Case 2: 📱 The Viral Celery-Juice TikTok</summary>

1. **Regression to the mean:** she started the juice when her skin was "the WORST it's ever been". Extreme bad stretches usually improve on their own. *Fix:* a control group that also starts at a bad time.
2. **No control group / n = 1:** we have no idea what would have happened **without** celery juice. *Fix:* a randomized comparison (juice vs. no juice, or vs. a placebo drink).
3. **Selection / survivorship bias in comments:** people it worked for comment "worked for me!", while people it didn't help stay silent. The comment section is a biased sample.
4. **Bonus: placebo / expectancy effects,** plus a vague, self-judged outcome ("cleared up") with no operational definition. *Fix:* standardized photos rated by blinded judges.

</details>

<details>
<summary>Case 3: 🏫 The Student-Council Lunch Survey</summary>

1. **Leading question (biased wording):** "Wouldn't you agree that our **far-too-short** lunch…" pushes people toward YES. *Fix:* neutral wording, like "Should the lunch period be shorter, stay the same, or be longer?"
2. **Self-selection / convenience sample:** only students who walked by that table **and** cared enough answered. People who feel strongly (the ones who want longer lunch!) are the most likely to respond. *Fix:* a random sample of students from the full roster.
3. **Low response rate / nonresponse bias:** $50/800 = 6.25\%$ responded. "Student body overwhelmingly demands" is a huge over-claim from 6% of students.
4. **Bonus: sampling-frame problem:** students who skip the cafeteria line (they bring lunch, eat elsewhere, or are in clubs) were never even offered the survey.

</details>

<details>
<summary>Case 4: 🎮 The Gaming Site's A/B Test</summary>

1. **Optional stopping (peeking):** checking every hour and stopping at the first $p < 0.05$ hugely inflates false positives (remember Peeking Pete from [Lab 7](hands-on-experiments.md#lab-7-the-coin-flip-optional-stopping-trap--permutation-shuffle)). *Fix:* fix the sample size or duration in advance.
2. **Multiple comparisons:** 12 metrics tracked, and the "win" was reported on whichever one looked best. *Fix:* pre-specify **one** primary metric, and correct for the others (for example, Bonferroni).
3. **Unrepresentative time window / novelty effect:** 6 hours on a Saturday isn't a normal week, and a brand-new button gets extra clicks just for being new. *Fix:* run for full weeks.
4. **Bonus: winner's curse:** a result caught at its lucky peak overstates the effect. The "40%" will likely shrink a lot on re-testing.

</details>

<details>
<summary>Case 5: 🍫 The Chocolate Heart Headline</summary>

1. **Observational study, so confounding:** people who eat chocolate may differ in wealth, stress, exercise, or overall diet. Correlation ≠ causation. *Fix:* a randomized trial, or at least careful adjustment for confounders, with cautious language.
2. **Relative risk only:** "50% less likely" is really $2\% \to 1\%$, an **absolute** difference of **1 percentage point** (NNT $= 1/0.01 = 100$). *Fix:* report both.
3. **Measurement problem:** chocolate intake was **self-reported from memory**, which is noisy and possibly biased (people who've had heart scares may under-report treats). *Fix:* better operationalization (food diaries, receipts).
4. **Bonus: conflict of interest:** candy-company funding doesn't make the result automatically wrong, but it raises the bar. Look for pre-registration, shared data, and independent replication.

</details>

<details>
<summary>Case 6: 🏀 The Hot-Hand Playoff Streak</summary>

1. **Regression to the mean:** 9/10 was an extreme game, picked out **because** it was extreme. Her next game was always likely to be closer to her normal shooting percentage (suppose she's a 40–50% shooter: 4/10 is completely normal!). No "choking" is needed to explain it.
2. **Tiny sample:** 10 shots is very noisy. Even a 45% shooter will sometimes hit 9/10 or 2/10 by luck. *Fix:* judge her ability from hundreds of shots.
3. **Confounding / changed conditions:** with every play running through her, defenders **guard her more closely**, and she takes harder shots. The situation changed, not just the "pressure."
4. **Bonus: story-telling after the fact (like HARKing):** the announcer invents a psychological cause after seeing the result, with no way to test it.

</details>

<details>
<summary>Case 7: 🤖 The 99%-Accurate Pass Predictor</summary>

1. **Data leakage (target leakage):** `final_letter_grade` basically **is** the answer. The model can "predict" passing by reading the grade, but that information doesn't exist before the exam. *Fix:* only use inputs that are available **at prediction time**.
2. **Duplicate rows leaking across the split:** copies of the same student in both train and test let the model "remember" answers instead of generalizing. *Fix:* remove duplicates **before** splitting, and split by student ID.
3. **Tuning on the test set (overfitting to the benchmark):** trying 50 settings and keeping the best **test** score is a form of multiple comparisons. The test set is no longer an honest final exam. *Fix:* use a separate validation set for tuning, and touch the test set **once** at the very end.

</details>

<details>
<summary>Case 8: 🧠 The Brain-Training Press Release</summary>

1. **File-drawer effect / selective publication:** 10 studies run, 1 published. If the app did nothing, about 1 in 20 studies would "work" by luck, and with 10 tries a fluke is quite likely ($1 - 0.95^{10} \approx 40\%$). *Fix:* pre-register **all** studies and publish all results.
2. **Invalid outcome measure (Goodhart's Law / teaching to the test):** measuring "IQ" with the **same kind of puzzles** the app trains you on only shows you got better at those puzzles, not that general intelligence rose. *Fix:* use independent, validated tests of broader abilities.
3. **Small sample + winner's curse:** 24 participants, plus a dramatic 15-point jump, means the estimate is very likely inflated. *Fix:* large, independent replication.
4. **Bonus:** "clinically proven" with **no independent replication** and a **company-run** study. That's a conflict of interest plus a single-study claim.

*(Check: $0.95^{10} \approx 0.599$, so $1 - 0.599 \approx 0.401$, about 40%.)*

</details>

---

### 🔴 Tier 4 Model Solutions

<details>
<summary>Challenge A: 🍬 Chewing Gum & Memory (model design)</summary>

**1. Question & prediction:** "Do people recall more words, 5 minutes after studying a 20-word list, when chewing sugar-free gum during study than when not chewing?" **Supports:** gum condition recalls more words on average, with a CI for the difference that excludes 0. **Refutes:** difference near 0 (CI includes 0 and is narrow) or favoring no-gum.

**2. Operational definitions:**
- **Treatment:** chewing one piece of the same brand of sugar-free gum from 1 minute before studying until the end of the 2-minute study period, vs. no gum.
- **Outcome:** number of words correctly written down in 2 minutes, after a 5-minute delay filled with a simple distractor task (counting backward by 3s). Score 0–20. Spelling mistakes count as correct if the word is recognizable (decided in advance!).

**3. Design: within-subjects crossover.** Each person does **both** conditions on two different days. People differ hugely in memory, so using each person as their own control boosts power a lot.

**4. Controls & randomization:**
- Two **different but equally hard** word lists (List 1 and List 2) are needed, because you can't reuse a list.
- **Counterbalance:** randomly assign each participant (shuffled cards) to one of 4 orders: Gum-List1 → NoGum-List2, Gum-List2 → NoGum-List1, NoGum-List1 → Gum-List2, NoGum-List2 → Gum-List1. This balances learning effects and list difficulty.
- Same room, same time of day, same instructions (written SOP).

**5. Blinding:** participants **can't** be blind to chewing gum. But the **scorer** can be: answer sheets are coded, and a friend who doesn't know the condition counts the words.

**6. Sample size & power awareness:** about **20 people** (that's who Ryan can recruit). A between-groups version would need about $16/d^2$ per group, which is 64 per group to detect $d = 0.5$, far too many! The crossover needs far fewer: as a rough guide, a paired design with 20 people can reliably detect only fairly noticeable effects (around $d \approx 0.6$ or larger). **Honest statement:** "If gum has a small effect, this study will probably miss it. A null result here means 'no large effect', not 'no effect'."

**7. Tidy schema:**

| participant_id | session | order_group | condition | word_list | words_recalled | scorer_initials | notes |
|---|---|---|---|---|---|---|---|
| P01 | 1 | 3 | no_gum | L1 | 9 | KT | |
| P01 | 2 | 3 | gum | L2 | 11 | KT | |

Data dictionary notes: `words_recalled` is an integer 0–20, and `NA` = session not completed.

**8. Pre-registration & ethics:**
- **Stopping rule:** stop after exactly 20 participants complete both sessions, or by a fixed date.
- **Exclusions (decided now):** a participant is excluded only if they miss a session or have a gum allergy. No excluding "weird" scores after seeing them.
- **Analysis:** for each person, compute the difference (gum − no gum). Report the mean difference, SD, SE, ~95% CI, and Cohen's d. Optional: a sign count or a permutation (sign-flip) test.
- **Ethics:** parental OK for minors, informed consent, sugar-free gum only after an allergy check, the right to quit any time, and scores kept private (IDs, not names).

</details>

<details>
<summary>Challenge B: 🌱 Plant Food & Bean Height (model design)</summary>

**1. Question & prediction:** "Do bean plants given liquid plant food (at the label dose, once per week) grow taller over 4 weeks than plants given plain water?" **Supports:** the fed group is taller on average, with a CI for the difference above 0. **Refutes:** a difference near 0 or negative.

**2. Operational definitions:**
- **Treatment:** label dose of plant food mixed in 100 mL of water, given every Saturday, vs. 100 mL of plain water (identical schedule and volume).
- **Outcome:** height in **mm** from the soil surface to the highest growing tip, measured with the same ruler on day 28. (Also record weekly heights, and whether each seed sprouted.)

**3. Design: randomized block design.** Sunlight is a known, strong nuisance factor, so treat **windowsill** and **shelf** as two **blocks** of 10 pots each.

**4. Controls & randomization:** in **each** block, randomly assign 5 pots to plant food and 5 to plain water (shuffle 10 cards: 5 "F", 5 "W"). Randomize pot positions within each spot too (the end of a windowsill may get more light). Same soil, same pot size, same planting depth, same watering volume.

**5. Blinding:** a family member mixes the two watering bottles and labels them only "Bottle 1" and "Bottle 2", keeping the key in a sealed envelope. Ryan waters and measures **without knowing** which bottle is plant food. (Coded pot labels too.)

**6. Sample size & power awareness:** 10 plants per treatment (5 per block × 2 blocks). Using Lehr's rule, $n \approx 16/d^2$ gives $d \approx \sqrt{16/10} = \sqrt{1.6} \approx 1.26$. So this study can only reliably detect a **very large** effect (over 1 SD). Blocking helps by removing sunlight noise, but it's still a small study. **Honest statement:** "A null result means 'no huge effect detected'. A smaller real effect could easily be missed."

**7. Tidy schema:**

| pot_id | block | position | treatment_code | treatment (unblinded later) | day | height_mm | sprouted | notes |
|---|---|---|---|---|---|---|---|---|
| W03 | windowsill | 3 | bottle_2 | food | 28 | 154 | yes | |
| S07 | shelf | 7 | bottle_1 | water | 28 | NA | no | seed never sprouted |

Missing code: `NA`, with the reason in `notes`.

**8. Pre-registration & ethics/data plan:**
- **Primary outcome:** day-28 height. **Stopping rule:** measure on day 28, no early stopping.
- **Missing plants:** non-sprouting seeds are **reported** (count per group) and **not silently dropped**. If plant food affects sprouting, then missingness is related to treatment (possibly MNAR/MAR). That's why sprouting gets analyzed as its own outcome too.
- **Analysis:** within each block, compute the difference in mean heights (food − water), then average the two block differences. Report the CI and effect size. Sensitivity analysis: repeat with medians.
- **Exploratory:** a growth-curve plot of weekly heights, clearly labeled "exploratory".
- **Ethics/safety:** read the plant-food label, have an adult handle the concentrate, and wash hands. Keep raw data read-only, and log cleaning rules.

</details>

<details>
<summary>📏 Tier 4 Self-Scoring Rubric (16 points per design)</summary>

| Part | 0 points | 1 point | 2 points |
|---|---|---|---|
| 1. Question & prediction | Vague | Testable but no refutation criterion | Testable + supports/refutes stated |
| 2. Operational definitions | Missing | Outcome **or** treatment defined | Both defined with units & instrument |
| 3. Design choice | None | Named | Named + justified (e.g., why blocked or crossover) |
| 4. Controls & randomization | None | Control **or** randomization | Both, incl. randomized order/positions |
| 5. Blinding | None | Mentioned | Specific: who is blind and how |
| 6. Sample size & power | None | A number given | Number + honest MDE/power statement |
| 7. Tidy schema | None | Columns listed | Columns + units + missing code |
| 8. Pre-reg & ethics | None | Some of: stopping rule, exclusions, analysis | All three + ethics |

**14–16:** you think like a professional experimentalist. 🏆 **10–13:** strong; patch the gaps. **Under 10:** revisit the [Pre-Experiment Launch Checklist](glossary-and-cheat-sheet.md#b5-pre-experiment-launch-checklist--10-point-study-audit-card) and try again.

</details>

---

> [!IMPORTANT]
> **You made it through the whole workbook!** If you can explain *why* each answer is right (not just *what* it is), you've mastered empirical data craft at a level many adults never reach. Next step: run your own pre-registered study with [Lab 8](hands-on-experiments.md#lab-8-your-first-pre-registered-reproducible-mini-study), and invite a friend to replicate it. 🎉

**Where next?** [🏠 Start Here](../00-START-HERE.md) · [📖 Glossary & Cheat Sheets](glossary-and-cheat-sheet.md) · [🧪 Hands-On Lab Kit](hands-on-experiments.md) · [💻 Interactive Web Lab](../interactive/index.html)
