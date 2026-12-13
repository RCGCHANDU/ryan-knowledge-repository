# 📖 Ryan's Glossary & Cheat Sheets

> **What this is:** Your pocket reference for the whole course. Use it when a word slips your mind, when you need to pick a design or a chart fast, or when you want to check a formula.
>
> **How to use it:** Don't read it start to finish like a chapter. Look things up when you need them. Every term tells you which unit explains it properly, so you can jump back there for the full story.

**Quick links:** [🏠 Start Here](../00-START-HERE.md) · [🧪 Hands-On Lab Kit](hands-on-experiments.md) · [🏋️ Mastery Workbook](mastery-workbook-and-solutions.md) · [💻 Interactive Web Lab](../interactive/index.html)

**Unit key** (click a unit tag in the tables to jump there):

| Tag | Unit |
|---|---|
| U1 | [Unit 1: Asking Sharp Empirical Questions & Operationalization](../units/unit-01-questions-and-operationalization.md) |
| U2 | [Unit 2: Measurement Craft, Error, Calibration & Uncertainty](../units/unit-02-measurement-error-and-uncertainty.md) |
| U3 | [Unit 3: Designing Clean Experiments — Controls, Randomization & Blinding](../units/unit-03-experimental-design-core.md) |
| U4 | [Unit 4: Sampling, Field Reality, Quasi-Experiments & Ethics](../units/unit-04-sampling-field-and-ethics.md) |
| U5 | [Unit 5: Data Architecture, Provenance, Tidy Data & Hygiene](../units/unit-05-data-hygiene-and-tidy-craft.md) |
| U6 | [Unit 6: Exploratory Data Analysis (EDA) & Honest Visualization](../units/unit-06-eda-and-honest-visualization.md) |
| U7 | [Unit 7: Statistical Inference in Practice, Pitfalls & Stress-Testing](../units/unit-07-inference-pitfalls-and-stress-testing.md) |
| U8 | [Unit 8: Reproducibility, Lab Notebooks, Replication & Scientific Craft](../units/unit-08-reproducibility-and-scientific-craft.md) |

---

## Contents

- [Part A: A–Z Plain-English Glossary](#part-a-az-plain-english-glossary)
- [Part B: One-Page Decision Cheat Sheets](#part-b-one-page-decision-cheat-sheets)
  - [B1. Which Experimental / Study Design Should I Use?](#b1-which-experimental--study-design-should-i-use)
  - [B2. Which Chart Should I Pick?](#b2-which-chart-should-i-pick)
  - [B3. Which Summary Statistic Should I Trust?](#b3-which-summary-statistic-should-i-trust)
  - [B4. SD vs. SE vs. 95% CI vs. p-value](#b4-sd-vs-se-vs-95-ci-vs-p-value)
  - [B5. Pre-Experiment Launch Checklist & 10-Point Study Audit Card](#b5-pre-experiment-launch-checklist--10-point-study-audit-card)
- [Part C: Essential Mini-Formulas Reference](#part-c-essential-mini-formulas-reference)

---

## Part A: A–Z Plain-English Glossary

> [!TIP]
> If a definition still feels fuzzy, read the **example** column first. Examples usually click faster than definitions.

### A

| Term | Plain-English meaning | Tiny real-world example | Unit |
|---|---|---|---|
| **A/B test** | A randomized experiment that compares two versions (A and B) of something to see which works better. | A website randomly shows half its visitors a green button and half a blue one, then compares how many people click. | [U4](../units/unit-04-sampling-field-and-ethics.md) |
| **Ablation** | Removing one piece of a system or analysis at a time to see how much that piece really matters. | Your "Mega Study Routine" (flashcards + gum + standing desk) raised quiz scores. Drop one piece at a time: if the gain collapses only when the flashcards go, the flashcards were doing the work. | [U7](../units/unit-07-inference-pitfalls-and-stress-testing.md) |
| **Absolute risk** | The actual chance that something happens, written as a plain rate. | "2 out of every 1,000 people" is an absolute risk of 0.2%. | [U7](../units/unit-07-inference-pitfalls-and-stress-testing.md) |
| **Accuracy (trueness)** | How close your measurements are to the true value **on average**. Low bias means high accuracy. | A kitchen scale that reads 500 g for a 500 g weight (on average) is accurate. | [U2](../units/unit-02-measurement-error-and-uncertainty.md) |
| **Anscombe's Quartet** | Four small datasets with almost identical summary statistics that look completely different when you plot them. | Same mean, same SD, same correlation, but one dataset is a curve and another is a straight line with one outlier. **Always plot your data!** | [U6](../units/unit-06-eda-and-honest-visualization.md) |

### B

| Term | Plain-English meaning | Tiny real-world example | Unit |
|---|---|---|---|
| **Between-subjects design** | Each participant tries only **one** condition, and you compare different groups of people. | Class A studies with music and Class B studies in silence. | [U3](../units/unit-03-experimental-design-core.md) |
| **Bias (systematic error)** | An error that pushes **every** measurement in the same direction. | A bathroom scale that always reads 2 kg too heavy. | [U2](../units/unit-02-measurement-error-and-uncertainty.md) |
| **Blinding / double-blind** | Hiding who got which treatment. **Single-blind:** participants don't know. **Double-blind:** the people measuring don't know either. | In a taste test, neither the taster nor the person handing out cups knows which cup holds which brand. | [U3](../units/unit-03-experimental-design-core.md) |
| **Blocking** | Grouping similar units together first, then randomizing **inside** each group, so a known nuisance factor can't mess up the comparison. | You split plants into "sunny windowsill" and "shady shelf" blocks, then randomly assign fertilizer within each block. | [U3](../units/unit-03-experimental-design-core.md) |
| **Bonferroni correction** | When you run $m$ tests, you make each one stricter by dividing your significance cutoff by $m$. | 20 tests at $\alpha = 0.05$ means each test needs $p < 0.05/20 = 0.0025$. | [U7](../units/unit-07-inference-pitfalls-and-stress-testing.md) |
| **Bootstrap** | Estimating uncertainty by resampling your own data **with replacement** many times and watching how much the answer wobbles. | You redraw 10 reaction times from your 10 measurements (repeats allowed) 1,000 times to see how much the mean bounces around. | [U7](../units/unit-07-inference-pitfalls-and-stress-testing.md) |

### C

| Term | Plain-English meaning | Tiny real-world example | Unit |
|---|---|---|---|
| **Calibration** | Checking an instrument against a known reference and correcting it. | Putting a thermometer in ice water (0 °C). If it reads 1.5 °C, you subtract 1.5 from every reading. | [U2](../units/unit-02-measurement-error-and-uncertainty.md) |
| **Ceiling / floor effect** | When a measurement can't go higher (ceiling) or lower (floor), real differences get squashed. | A quiz so easy that everyone scores 100% can't show who learned more. | [U2](../units/unit-02-measurement-error-and-uncertainty.md) |
| **Cohen's d** | An effect size: the difference between two group means measured in "standard deviations". | If the music group scores 5 points higher and the SD is 10 points, $d = 0.5$ (a "medium" effect). | [U7](../units/unit-07-inference-pitfalls-and-stress-testing.md) |
| **Confidence interval (95% CI)** | A range of plausible values for the true quantity, built so that the method captures the truth about 95% of the time. | "Mean reaction time 200 ms, 95% CI 182 to 218 ms." | [U2](../units/unit-02-measurement-error-and-uncertainty.md), [U7](../units/unit-07-inference-pitfalls-and-stress-testing.md) |
| **Confounder** | A hidden third factor that affects both the "cause" and the "effect", which creates a fake or distorted link. | Ice-cream sales and sunburns rise together because **hot sunny weather** drives both. | [U3](../units/unit-03-experimental-design-core.md) |
| **Construct** | An invisible idea you want to study that can't be measured directly. | "Focus", "happiness", "plant vigor", "paper-towel quality". | [U1](../units/unit-01-questions-and-operationalization.md) |
| **Control group** | The comparison group that does **not** get the treatment, or gets the standard version. It shows what would have happened anyway. | Plants that get plain water while the test plants get fertilizer. | [U3](../units/unit-03-experimental-design-core.md) |
| **Convenience sample** | Studying whoever is easiest to reach, which often means a biased sample. | Surveying only your friends about whether school lunch is good. | [U4](../units/unit-04-sampling-field-and-ethics.md) |
| **Correlation (Pearson vs. Spearman)** | A number from −1 to +1 for how two variables move together. **Pearson** measures straight-line relationships and is sensitive to outliers. **Spearman** uses ranks, so it handles curved-but-steady patterns and outliers better. | Height and shoe size have a strong positive correlation. Correlation alone never proves causation! | [U6](../units/unit-06-eda-and-honest-visualization.md) |
| **Crossover design** | Every participant tries **all** conditions in a randomized order, often with a rest ("washout") between them. | Each friend does a memory test with music and without music, and a coin flip decides which comes first. | [U3](../units/unit-03-experimental-design-core.md) |

### D

| Term | Plain-English meaning | Tiny real-world example | Unit |
|---|---|---|---|
| **Data dictionary** | A document that explains every column in your dataset: its name, meaning, units, allowed values, and how missing values are coded. | `height_mm`: plant height in millimeters, measured from soil to tip, integer, `NA` = not measured. | [U5](../units/unit-05-data-hygiene-and-tidy-craft.md) |
| **Data leakage** | When information that wouldn't be available in real life sneaks into your analysis or model, so results look far better than they really are. | A "predict who passes" model that secretly uses the final exam score as an input. | [U5](../units/unit-05-data-hygiene-and-tidy-craft.md) |
| **Difference-in-differences (DiD)** | Compare how much a treated group changed with how much a similar untreated group changed over the same time. The **extra** change is the effect. | Treated school's tardies fall by 15 while the comparison school's fall by 5, so DiD $= -15 - (-5) = -10$. | [U4](../units/unit-04-sampling-field-and-ethics.md) |

### E

| Term | Plain-English meaning | Tiny real-world example | Unit |
|---|---|---|---|
| **Effect size** | **How big** a difference or relationship is, not just whether it exists. | "Tutoring raised scores by 8 points" is an effect size. "p = 0.03" is not. | [U7](../units/unit-07-inference-pitfalls-and-stress-testing.md) |
| **Expectancy (observer) bias** | When what you expect to see changes what you measure or report. | A researcher who believes fertilizer works "rounds up" fertilized plants' heights without meaning to. | [U2](../units/unit-02-measurement-error-and-uncertainty.md), [U3](../units/unit-03-experimental-design-core.md) |
| **Exploratory Data Analysis (EDA)** | Looking at your data with plots and simple summaries **before** formal testing, to find patterns, errors, and surprises. | Making a histogram of reaction times and noticing one 3-second value (someone sneezed!). | [U6](../units/unit-06-eda-and-honest-visualization.md) |

### F

| Term | Plain-English meaning | Tiny real-world example | Unit |
|---|---|---|---|
| **Factorial design (2×2)** | An experiment that tests two factors at once, using every combination of their levels. | Paper helicopters: {short, long rotor} × {0, 2 paperclips} = 4 versions. | [U3](../units/unit-03-experimental-design-core.md) |
| **Falsifiability** | A claim is falsifiable if some possible observation could prove it wrong. | "This ball bounces higher when warm" is falsifiable. "Invisible gremlins cause bounces" is not. | [U1](../units/unit-01-questions-and-operationalization.md) |
| **File-drawer effect** | Studies with boring or "failed" results stay hidden in the file drawer, so the published record looks more exciting than reality. | 20 labs test a supplement. The 1 lab that finds an effect publishes, and the 19 that found nothing don't. | [U8](../units/unit-08-reproducibility-and-scientific-craft.md) |

### G – H

| Term | Plain-English meaning | Tiny real-world example | Unit |
|---|---|---|---|
| **Goodhart's Law** | "When a measure becomes a target, it ceases to be a good measure." People game the number instead of improving the real thing. | Paying for dead cobras led people to **breed** cobras (the cobra effect). | [U1](../units/unit-01-questions-and-operationalization.md) |
| **HARKing** | **H**ypothesizing **A**fter the **R**esults are **K**nown: inventing your hypothesis after seeing the data, then pretending you predicted it. | Noticing that left-handers scored higher, then writing "We hypothesized left-handers would score higher." | [U7](../units/unit-07-inference-pitfalls-and-stress-testing.md) |

### I

| Term | Plain-English meaning | Tiny real-world example | Unit |
|---|---|---|---|
| **Informed consent** | People agree to join a study only after they understand what will happen, the risks, and that they can quit any time. | A permission form for your taste-test volunteers (and their parents). | [U4](../units/unit-04-sampling-field-and-ethics.md) |
| **Interaction effect** | When the effect of one factor **depends on** the level of another factor. | Fertilizer adds 2 cm in dim light but 8 cm in bright light. The fertilizer effect depends on light. | [U3](../units/unit-03-experimental-design-core.md) |
| **Inter-rater reliability** | How well two or more independent judges agree when they score the same things. | You and a friend each rate 10 drawings 1–5 for "creativity". Do your scores match? | [U1](../units/unit-01-questions-and-operationalization.md) |
| **Interrupted time series (ITS)** | Tracking a measurement over many time points and checking whether its level or trend jumps when a change happens. | Weekly cafeteria waste for 20 weeks, with a new "take only what you'll eat" sign added in week 10. | [U4](../units/unit-04-sampling-field-and-ethics.md) |
| **IQR (interquartile range)** | The spread of the middle 50% of your data: $Q_3 - Q_1$. Outliers barely affect it. | If $Q_1 = 12$ and $Q_3 = 20$, then IQR $= 8$. | [U6](../units/unit-06-eda-and-honest-visualization.md) |

### J – L

| Term | Plain-English meaning | Tiny real-world example | Unit |
|---|---|---|---|
| **Join** | Combining two tables by matching a shared key column. Always check row counts before and after! | Matching a `students` table and a `quiz_scores` table on `student_id`. | [U5](../units/unit-05-data-hygiene-and-tidy-craft.md) |
| **Lab notebook** | A dated, never-erased record of what you planned, did, saw, and changed, written **as it happens**. | "Mar 3, 4:10 pm: helicopter #3 rotor tore, rebuilt from same template." | [U8](../units/unit-08-reproducibility-and-scientific-craft.md) |
| **Levels of measurement (NOIR)** | Four kinds of scales: **N**ominal (labels), **O**rdinal (order), **I**nterval (equal steps, no true zero), **R**atio (equal steps and a true zero). The scale decides which math is allowed. | Jersey numbers (nominal), race finishing place (ordinal), °C (interval), height in cm (ratio). | [U1](../units/unit-01-questions-and-operationalization.md) |
| **Log scale** | An axis where each equal step means "×10" (or ×2) instead of "+10". It's great for data spanning huge ranges or growing by multiplying. | Plotting YouTube channel subscribers from 100 to 100,000,000 on one chart. | [U6](../units/unit-06-eda-and-honest-visualization.md) |

### M

| Term | Plain-English meaning | Tiny real-world example | Unit |
|---|---|---|---|
| **MAD (median absolute deviation)** | A sturdy measure of spread: the median of how far each value is from the median. | Data 1, 2, 3, 4, 100: median 3, distances 2, 1, 0, 1, 97, so MAD $= 1$. | [U6](../units/unit-06-eda-and-honest-visualization.md) |
| **Main effect** | The average effect of one factor, averaged across the levels of the other factor(s). | Averaged over both paperclip loads, long rotors fly 0.6 s longer. | [U3](../units/unit-03-experimental-design-core.md) |
| **Mean** | The arithmetic average: add everything up and divide by how many there are. One extreme value can drag it a lot. | (2 + 4 + 6) ÷ 3 = 4. | [U6](../units/unit-06-eda-and-honest-visualization.md) |
| **Median** | The middle value when the data are sorted. It's robust to outliers. | 1, 2, 3, 4, 100 has median 3 (but mean 22!). | [U6](../units/unit-06-eda-and-honest-visualization.md) |
| **Minimum detectable effect (MDE)** | The smallest true effect your study has a good chance (usually 80%) of detecting. | "With 20 plants per group, we can only reliably detect differences of 1 cm or more." | [U4](../units/unit-04-sampling-field-and-ethics.md) |
| **Missing data: MCAR / MAR / MNAR** | **MCAR:** missing completely at random (pure bad luck). **MAR:** missingness is explained by something else you **did** record. **MNAR:** missingness depends on the missing value itself. | MCAR: the cat knocked over a random sample. MAR: younger kids skipped a question more often, and you recorded age. MNAR: people with bad grades skip the "your grade" question. | [U5](../units/unit-05-data-hygiene-and-tidy-craft.md) |
| **Multiple comparisons** | The more tests you run, the more likely at least one "significant" result is pure luck. | 20 tests at 0.05 give a $1 - 0.95^{20} \approx 64\%$ chance of at least one false alarm. | [U7](../units/unit-07-inference-pitfalls-and-stress-testing.md) |

### N – O

| Term | Plain-English meaning | Tiny real-world example | Unit |
|---|---|---|---|
| **Natural experiment** | A situation where nature, rules, or luck assigned a "treatment" in an almost random way, so you can study causes without running the experiment yourself. | A birthday cutoff decides which kids start school a year earlier. | [U4](../units/unit-04-sampling-field-and-ethics.md) |
| **Noise (random error)** | Unpredictable scatter that pushes measurements up **or** down by chance. Averaging many measurements shrinks its effect on the mean. | Your stopwatch reaction varies by a few hundredths of a second every time. | [U2](../units/unit-02-measurement-error-and-uncertainty.md) |
| **Operational definition** | The exact, step-by-step recipe for turning a construct into a number anyone could repeat. | "Absorbency = mL of water a single 10 × 10 cm towel square holds after 10 s soaking and 10 s dripping." | [U1](../units/unit-01-questions-and-operationalization.md) |
| **Optional stopping** | Peeking at results as data come in and stopping the moment they look "significant". This greatly inflates false positives. | Flipping a fair coin and stopping as soon as heads "looks lopsided". | [U7](../units/unit-07-inference-pitfalls-and-stress-testing.md) |
| **Outlier** | A value far from the rest. It could be an error (fix it with a documented rule) or a real surprise (keep it and investigate). **Never** silently delete it. | One plant listed at 35 cm when all the others are 2–6 cm. | [U5](../units/unit-05-data-hygiene-and-tidy-craft.md) |

### P

| Term | Plain-English meaning | Tiny real-world example | Unit |
|---|---|---|---|
| **p-hacking** | Trying many analyses, subgroups, or data cuts until something hits $p < 0.05$, then reporting only that one. | Testing music vs. silence on boys, girls, mornings, afternoons, math, and spelling, then reporting only "music helps girls' spelling in the morning". | [U7](../units/unit-07-inference-pitfalls-and-stress-testing.md) |
| **p-value** | **If** there were truly no effect, the probability of seeing data at least this extreme. It is **not** the probability that the hypothesis is true. | $p = 0.03$: if the coin were fair, results this lopsided would show up only about 3% of the time. | [U7](../units/unit-07-inference-pitfalls-and-stress-testing.md) |
| **Permutation test** | Shuffle the group labels many times to see how big a difference you get by pure chance, then compare your real difference to that. | Shuffle 10 index cards into two piles of 5 over and over, and count how often the shuffled gap beats your real gap. | [U7](../units/unit-07-inference-pitfalls-and-stress-testing.md) |
| **Pilot study** | A tiny trial run before the real experiment, to catch problems with materials, timing, and procedure. **Not** to peek at results! | Dropping each helicopter once to find out your stopwatch technique is too sloppy. | [U3](../units/unit-03-experimental-design-core.md) |
| **Placebo** | A fake treatment that looks identical to the real one, so belief alone can't explain the results. | A sugar pill, or plain water dyed to look like the "energy drink". | [U3](../units/unit-03-experimental-design-core.md) |
| **Power (statistical power)** | The chance your study detects a real effect of a given size. Low power means you often miss real effects, and the "wins" you do get are exaggerated. | A study with 80% power finds a true effect 8 times out of 10. | [U4](../units/unit-04-sampling-field-and-ethics.md) |
| **Precision (repeatability)** | How tightly repeated measurements cluster together. Low noise means high precision, even if they're all off-target. | Five darts all landing in a tight bunch, even if the bunch is far from the bullseye. | [U2](../units/unit-02-measurement-error-and-uncertainty.md) |
| **Pre-registration** | Writing down your hypothesis, design, sample size, and analysis plan **before** collecting data, with a timestamp. | Emailing your plan to your teacher before running the helicopter study. | [U8](../units/unit-08-reproducibility-and-scientific-craft.md) |
| **Provenance** | The documented history of where data came from and every step that changed it. | "Raw file from Mar 1 notebook → typed by Ryan Mar 2 → cleaned with rules R1–R5 on Mar 3." | [U5](../units/unit-05-data-hygiene-and-tidy-craft.md) |
| **Proxy metric** | An easy-to-measure stand-in for the thing you really care about. | "Minutes on a homework app" as a proxy for "learning". | [U1](../units/unit-01-questions-and-operationalization.md) |

### R

| Term | Plain-English meaning | Tiny real-world example | Unit |
|---|---|---|---|
| **Randomization** | Letting chance (a coin, dice, random numbers) decide who gets which treatment, so hidden confounders balance out on average. | Rolling a die for each plant: even means fertilizer, odd means water. | [U3](../units/unit-03-experimental-design-core.md) |
| **Raw data (read-only)** | The original, untouched record of measurements. You never edit it. You clean a **copy** using written rules. | Keep `raw/plant_log_original.csv` locked, and do your fixes in `clean/` with a script or a rules log. | [U5](../units/unit-05-data-hygiene-and-tidy-craft.md) |
| **Regression discontinuity (RD)** | Comparing cases just above and just below a sharp cutoff rule, because they're nearly identical apart from the treatment. | Students scoring 79 vs. 80 on a test (80+ gets into honors). | [U4](../units/unit-04-sampling-field-and-ethics.md) |
| **Regression to the mean** | An extreme result is usually followed by a less extreme one, because part of "extreme" was luck. | The athlete on the magazine cover after a record season usually does worse next year (the "cover jinx"). | [U6](../units/unit-06-eda-and-honest-visualization.md) |
| **Relative risk** | How many **times** more (or less) likely something is in one group compared to another. | Risk goes from 1 in 1,000 to 2 in 1,000: relative risk $= 2$ ("doubles!"), but the absolute increase is only 0.1 percentage points. | [U7](../units/unit-07-inference-pitfalls-and-stress-testing.md) |
| **Reliability** | Consistency: do you get the same answer when you measure again, or when someone else measures? | A ruler is reliable. A "guess the length by eye" method is not. | [U1](../units/unit-01-questions-and-operationalization.md) |
| **Replication crisis** | The discovery (mostly in the 2010s) that many published findings don't hold up when other teams repeat the studies. | A large 2015 replication project in psychology got significant results again for only about 36% (roughly 1 in 3) of the 100 findings it retested. | [U8](../units/unit-08-reproducibility-and-scientific-craft.md) |
| **Reproducible / Replicable / Robust / Generalizable** | The Turing Way 2×2. **Reproducible:** same data + same analysis gives the same result. **Replicable:** new data + same analysis gives the same result. **Robust:** same data + different analysis gives the same result. **Generalizable:** new data + different analysis still gives the same result. | A friend reruns your spreadsheet and gets your exact numbers: reproducible. A friend collects new helicopter data and finds the same thing: replicable. | [U8](../units/unit-08-reproducibility-and-scientific-craft.md) |
| **Resolution** | The smallest change an instrument can display. | A ruler marked in millimeters has 1 mm resolution. A phone stopwatch shows 0.01 s. | [U2](../units/unit-02-measurement-error-and-uncertainty.md) |

### S

| Term | Plain-English meaning | Tiny real-world example | Unit |
|---|---|---|---|
| **Sampling frame** | The actual list or source you draw your sample from. If it leaves people out, so will your sample. | Using the school email list skips students who don't check email. | [U4](../units/unit-04-sampling-field-and-ethics.md) |
| **Selection bias** | Your sample differs systematically from the population you care about, because of **how** it was chosen. | An online poll about "do you like the internet?" | [U4](../units/unit-04-sampling-field-and-ethics.md) |
| **Sensitivity analysis** | Re-running your analysis under different reasonable choices to see whether the conclusion survives. | Analyze the plant data with **and** without the suspicious 35 cm value. Does the winner change? | [U7](../units/unit-07-inference-pitfalls-and-stress-testing.md) |
| **Sentinel value** | A fake placeholder number (like `-999` or `0`) used to mean "missing". It's dangerous if you accidentally do math with it. | Averaging heights that include `-999` drags the mean way down. | [U5](../units/unit-05-data-hygiene-and-tidy-craft.md) |
| **Significant figures** | The digits that carry real, trustworthy information. Don't report more precision than your instrument and method actually have. | A hand-timed stopwatch result should read "4.4 s", not "4.372819 s". | [U2](../units/unit-02-measurement-error-and-uncertainty.md) |
| **Simpson's Paradox** | A trend that shows up in every subgroup can reverse when the groups are combined, usually because of a lurking variable that's unevenly split. | Method A wins for easy cases **and** for hard cases, yet loses overall because it was given most of the hard cases. | [U6](../units/unit-06-eda-and-honest-visualization.md) |
| **SOP (standard operating procedure)** | A written step-by-step recipe so a measurement is done the exact same way every time, by anyone. | "Drop the ruler from the 0 mark, catcher's thumb top-edge at 0, no countdown, random 1–5 s delay." | [U2](../units/unit-02-measurement-error-and-uncertainty.md) |
| **Standard deviation (SD)** | The typical distance of individual values from the mean: how spread out the **individuals** are. | Reaction times with mean 200 ms and SD 18 ms: most people land roughly within 182–218 ms. | [U2](../units/unit-02-measurement-error-and-uncertainty.md) |
| **Standard error (SE)** | How uncertain your **mean** is. $\text{SE} = \text{SD}/\sqrt{n}$, so it shrinks as you collect more data. | SD = 18 ms with $n = 4$ gives SE = 9 ms. With $n = 16$, SE = 4.5 ms. | [U2](../units/unit-02-measurement-error-and-uncertainty.md) |
| **Stratified sampling** | Splitting a population into groups (strata) and randomly sampling from each one in proportion. | Randomly choosing 10 students from each grade instead of whoever is in the hallway. | [U4](../units/unit-04-sampling-field-and-ethics.md) |
| **Survivorship bias** | Looking only at the "survivors" that made it through some filter and ignoring the ones that didn't. | "Old buildings are so well-built!" Well, the badly built ones already fell down. | [U4](../units/unit-04-sampling-field-and-ethics.md) |

### T – Z

| Term | Plain-English meaning | Tiny real-world example | Unit |
|---|---|---|---|
| **Tidy data** | A layout where every **variable** is a column, every **observation** is a row, and every value has its own cell. | Columns `plant_id`, `day`, `height_mm`, with one row per plant per day. | [U5](../units/unit-05-data-hygiene-and-tidy-craft.md) |
| **Validity** | Whether you're measuring the thing you **think** you're measuring. Types: **face** (looks right), **content** (covers all parts), **construct** (matches the idea), **criterion** (agrees with a trusted benchmark). | Measuring "fitness" by shoe size is reliable (same every time) but not valid. | [U1](../units/unit-01-questions-and-operationalization.md) |
| **Winner's curse** | The first "significant" result from a small study usually overestimates the true effect, because only the lucky high estimates cleared the bar. | The first study says "+20 points!", and bigger follow-ups find "+5 points". | [U4](../units/unit-04-sampling-field-and-ethics.md) |
| **Within-subjects design** | Each participant experiences **every** condition, so each person acts as their own control. | Each friend is timed both with and without music. | [U3](../units/unit-03-experimental-design-core.md) |

> [!NOTE]
> That's **87 terms**. You don't need to memorize them. If you can explain each one to a friend with an example, you've mastered the vocabulary of empirical craft.

---

## Part B: One-Page Decision Cheat Sheets

### B1. Which Experimental / Study Design Should I Use?

Start with the most important question: **"Can I decide who gets the treatment?"** If yes, run a real experiment. If no, look for a clever natural experiment.

```mermaid
flowchart TD
    Q1{"Can YOU assign the treatment?"}
    Q1 -->|"Yes"| Q2{"Testing 2 factors at once?"}
    Q2 -->|"Yes"| F["2x2 Factorial"]
    Q2 -->|"No"| Q3{"Can each person try BOTH conditions?"}
    Q3 -->|"Yes, no lasting carryover"| C["Crossover (within-subjects)"]
    Q3 -->|"No"| Q4{"Big known nuisance factor?"}
    Q4 -->|"Yes"| B["Blocked randomized design"]
    Q4 -->|"No"| R["Simple RCT"]
    Q1 -->|"No"| Q5{"Is there a sharp cutoff rule?"}
    Q5 -->|"Yes"| RD["Regression Discontinuity"]
    Q5 -->|"No"| Q6{"Before AND after data for treated AND untreated groups?"}
    Q6 -->|"Yes"| DID["Difference-in-Differences"]
    Q6 -->|"No"| Q7{"Long time series with one change date?"}
    Q7 -->|"Yes"| ITS["Interrupted Time Series"]
    Q7 -->|"No"| OBS["Observational only: be very cautious about causes"]
```

| Design | Use it when… | How it works | Main superpower | Watch out for | Ryan-sized example |
|---|---|---|---|---|---|
| **Simple RCT** (randomized controlled trial) | You can assign treatments and units are fairly similar. | Randomly assign each unit to treatment or control, then compare. | Randomization balances **all** confounders on average, even ones you never thought of. | Needs enough units. With small $n$, groups can be unbalanced by luck. | 20 bean seeds: 10 randomly get fertilizer, 10 get water. |
| **Blocked randomized design** | One known nuisance factor (location, day, ability level) strongly affects the outcome. | Group similar units into blocks, then randomize **within** each block. | Removes the nuisance factor's noise, so you get sharper comparisons with the same $n$. | Blocks must be defined **before** you see the results. | Pots on the sunny sill vs. the shady shelf: randomize fertilizer within each spot. |
| **Crossover** (within-subjects) | Each participant can try every condition, and effects wear off. | Everyone gets both A and B. Randomize the order (AB or BA). | Each person is their own control, so you need far fewer people. | Carryover, learning, and fatigue effects. Fix: randomize order and add rest breaks. | Each friend takes a memory quiz with music and without, with coin-flip order. |
| **2×2 Factorial** | You want to test two factors **and** whether they interact. | Run all 4 combinations, randomize the run order, and repeat each one. | Gives two main effects **plus** the interaction, all from one experiment. | Needs replicates in every cell. Interactions need more data to pin down. | Helicopters: rotor {short, long} × paperclips {0, 2}. |
| **Natural experiment** | You can't assign treatment, but some rule or chance event did it for you. | Find a situation where "who got treated" was close to random. | Answers causal questions you could never ethically or practically test yourself. | Is it **really** as-good-as-random? Look for hidden differences. | A random lottery decides which students get a new tablet. |
| **Difference-in-Differences (DiD)** | One group got a change, a similar group didn't, and you have before **and** after data for both. | Effect = (treated change) − (control change). | Subtracts out trends that affect both groups, like seasons or a whole-school mood. | **Parallel trends assumption:** both groups must have been moving the same way before the change. | School A starts later and School B doesn't. Compare their change in tardies. |
| **Regression Discontinuity (RD)** | Treatment is given by a sharp cutoff on a score. | Compare units **just** above vs. **just** below the cutoff. | People at 79 and 80 are basically the same, so the cutoff acts like a coin flip. | People manipulating their score to cross the line, and only learning about cases near the cutoff. | Effect of the honors class: compare students who scored 78–79 vs. 80–81. |
| **Interrupted Time Series (ITS)** | Lots of measurements over time and one clear change date. | Check whether the level or slope jumps at the change. | Works with just one group if you have a long, steady "before" history. | Something else changing at the same moment, and seasonal patterns. | Daily cafeteria waste for 6 weeks before and after a new sign. |

> [!IMPORTANT]
> **Golden rule:** Randomize whenever you can. When you can't, borrow randomness from the world (cutoffs, lotteries, timing). Then state your assumptions out loud.

---

### B2. Which Chart Should I Pick?

| Your goal | Data type | Best chart(s) | Honest-chart rules | Traps to avoid 🚩 |
|---|---|---|---|---|
| Show the **distribution** of one numeric variable | One numeric column | **Histogram**, dot plot (small $n$), box plot | Try 2–3 bin widths. Show $n$. | Bins chosen to hide or invent bumps. Showing only a mean bar with no spread. |
| **Compare groups** on a numeric outcome | Category + number | **Dot/strip plot with means**, box plots, bar of means **with** error bars (say whether they're SD, SE, or CI!) | Show the individual points when $n$ is small. Label what the error bars are. | "Dynamite plots" (bars hiding the data). Unlabeled error bars. |
| Compare **counts or totals** across categories | Category + count | **Bar chart** (sorted) | Bar axes **must start at 0**. | Truncated bar axes that make a 2% gap look like 200%. 3-D bars. Pie charts with 9 slices. |
| Show **parts of a whole** | Proportions adding to 100% | Stacked bar, or a pie with ≤ 4 slices | Slices must add up to 100%. | Pies with tiny slivers. Comparing two pies side by side (use bars instead). |
| Show **change over time** | Time + number | **Line chart** | Mark when key changes happened. Keep the time spacing honest. | Cherry-picked start or end dates. Uneven time gaps drawn as equal. |
| Show a **relationship** between two numbers | Two numeric columns | **Scatter plot** (add a trend line if appropriate) | Plot before computing correlation (remember Anscombe!). | Implying causation. Hiding outliers. Over-fitting a curvy line to 6 points. |
| Data spanning a **huge range** or growing by multiplying | Positive numbers over 10×–1000× ranges | **Log-scale axis** | **Label clearly** that the axis is logarithmic. | Readers misreading a log axis as linear. Log of zero or negative values (impossible). |
| Compare **before vs. after** for the same people | Paired numbers | **Slope chart** (one line per person) or paired dot plot | Connect each person's own two points. | Plotting the two groups as if they were unrelated people. |

> [!WARNING]
> **The Big 5 chart lies:** (1) truncated bar axis, (2) cherry-picked time window, (3) dual y-axes stretched to fake a correlation, (4) area or 3-D icons that grow in two dimensions for a one-dimensional change, (5) missing $n$ or missing uncertainty.

---

### B3. Which Summary Statistic Should I Trust?

| Situation | ✅ Trust this | ❌ Be careful with | Why |
|---|---|---|---|
| Roughly symmetric data, no wild outliers | **Mean** + **SD** | (both are fine) | The mean uses every value. The SD pairs with it nicely. |
| Skewed data (incomes, YouTube views, reaction times with slow outliers) | **Median** + **IQR** | Mean + SD | One billionaire can drag the mean huge. The median and IQR barely notice. |
| Data with suspected outliers or errors | **Median** + **MAD** | Mean + SD | MAD is the most outlier-resistant spread measure you'll meet. |
| Ordinal data (ratings 1–5, finishing places) | **Median**, mode, counts per level | Mean of ratings (use with caution) | The steps between "3" and "4" may not equal the steps between "4" and "5". |
| Nominal data (colors, teams) | **Counts**, **percentages**, mode | Any mean or median | You can't average "red" and "blue", or jersey numbers! |
| Straight-line relationship, no outliers | **Pearson** correlation $r$ | — | It measures linear association. |
| Curved-but-steady relationship, ranks, or outliers present | **Spearman** rank correlation $\rho$ | Pearson $r$ | Spearman uses ranks, so one outlier can't hijack it. |
| Comparing groups and asking "how big?" | **Difference in means/medians** + **CI**, or **Cohen's d** | p-value alone | A p-value says nothing about size or importance. |
| Health-risk headlines | **Absolute risk** (and both raw rates) | Relative risk alone | "Doubles the risk!" might mean 1 → 2 in 10,000. |

> [!TIP]
> **Report both** when in doubt: "mean 22 (SD 43.6), median 3 (MAD 1)". A huge gap between mean and median is itself a clue that your data are skewed or contain outliers.

---

### B4. SD vs. SE vs. 95% CI vs. p-value

| | **Standard Deviation (SD)** | **Standard Error (SE)** | **95% Confidence Interval** | **p-value** |
|---|---|---|---|---|
| **Question it answers** | "How spread out are the **individual** values?" | "How uncertain is my **average**?" | "What range of true values is plausible?" | "If there were **no** effect, how surprising would data like mine be?" |
| **Describes** | The data (individuals) | The estimate (the mean) | The estimate (with a margin) | Compatibility of data with "no effect" |
| **Formula (simple version)** | $s = \sqrt{\dfrac{\sum (x_i - \bar{x})^2}{n-1}}$ | $\text{SE} = \dfrac{s}{\sqrt{n}}$ | $\bar{x} \pm 2 \times \text{SE}$ (rough) | Depends on the test (permutation, t-test, …) |
| **More data makes it…** | Stay about the same (it's a property of the population) | **Shrink** like $1/\sqrt{n}$ | **Narrower** | Smaller **if** a real effect exists. Bounces around if not. |
| **Units** | Same as the data (ms, cm) | Same as the data | Same as the data | None (a probability from 0 to 1) |
| **Worked example** | Reaction times 180, 210, 190, 220 ms → $s \approx 18.3$ ms | $18.3/\sqrt{4} \approx 9.1$ ms | $200 \pm 18.3$ → about 182 to 218 ms | Testing "mean = 250 ms?" → far outside the CI, so $p$ is small. |
| **Classic misread** 🚩 | Using SD error bars when you mean to show the uncertainty of the mean (or vice versa) without saying which. | "Small SE means individuals don't vary much." No! SE only describes the mean. | "There's a 95% chance the truth is in **this** interval." Strictly, 95% is the hit rate of the **method**. | "$p = 0.03$ means a 3% chance the result is a fluke" or "a 97% chance the hypothesis is true." Both wrong! |

> [!IMPORTANT]
> **One-sentence memory hook:** *SD describes the crowd. SE describes your estimate of the crowd's center. The CI is SE turned into a range. The p-value measures surprise under "nothing is going on".*

---

### B5. Pre-Experiment Launch Checklist & 10-Point Study Audit Card

#### 🚀 Pre-Experiment Launch Checklist (tick every box **before** collecting real data)

- [ ] **Sharp question:** written as one testable sentence with a clear outcome. ([U1](../units/unit-01-questions-and-operationalization.md))
- [ ] **Operational definitions:** exact measurement recipe for every variable, including units. ([U1](../units/unit-01-questions-and-operationalization.md))
- [ ] **Prediction stated in advance:** what result would support the idea, and what result would **refute** it? ([U1](../units/unit-01-questions-and-operationalization.md))
- [ ] **Instrument calibrated:** zeroed and tared, checked against a reference, resolution noted. ([U2](../units/unit-02-measurement-error-and-uncertainty.md))
- [ ] **SOP written:** someone else could follow it and measure the same way. ([U2](../units/unit-02-measurement-error-and-uncertainty.md))
- [ ] **Control group / comparison:** what would have happened without the treatment? ([U3](../units/unit-03-experimental-design-core.md))
- [ ] **Randomization plan:** coin, dice, or random-number list for assignment **and** run order. ([U3](../units/unit-03-experimental-design-core.md))
- [ ] **Blinding:** who could be influenced by knowing the condition, and how will you hide it? ([U3](../units/unit-03-experimental-design-core.md))
- [ ] **Sample size decided in advance**, with a rough power or MDE reason. ([U4](../units/unit-04-sampling-field-and-ethics.md))
- [ ] **Ethics:** safe, consent obtained, no one pressured, data kept private. ([U4](../units/unit-04-sampling-field-and-ethics.md))
- [ ] **Tidy data sheet + data dictionary** ready, with a missing-value code chosen (`NA`, not `-999`). ([U5](../units/unit-05-data-hygiene-and-tidy-craft.md))
- [ ] **Stopping rule:** "I will stop at exactly $n = \_\_$" (no peeking-and-stopping). ([U7](../units/unit-07-inference-pitfalls-and-stress-testing.md))
- [ ] **Pilot run** done to fix procedure problems, with pilot data kept separate. ([U3](../units/unit-03-experimental-design-core.md))
- [ ] **Pre-registration card** filled in and time-stamped (emailed or dated in your notebook). ([U8](../units/unit-08-reproducibility-and-scientific-craft.md))

#### 🕵️ 10-Point Study Audit Card (use this on any study, headline, or your own work)

| # | Audit question | 🚩 Red flag if… |
|---|---|---|
| 1 | **What exactly was measured, and is it a valid measure of the claim?** | The headline says "intelligence" but they measured "puzzle speed". |
| 2 | **Who was studied, and how were they chosen?** | Convenience sample, volunteers only, or survivors only. |
| 3 | **Was there a fair comparison group?** | No control, or a control that differs in obvious ways. |
| 4 | **Was assignment randomized (or as-good-as-random)?** | People chose their own treatment. |
| 5 | **Was anyone blind?** | The measurers knew who got what, on a subjective outcome. |
| 6 | **How big is the effect, in absolute terms, with uncertainty?** | Only relative risk, only "significant", no CI. |
| 7 | **How many tests or outcomes were checked?** | 20 outcomes, 1 reported "win", no correction. |
| 8 | **Was the plan pre-registered, and was the sample size fixed in advance?** | Hypothesis appears to fit the data suspiciously perfectly. Stopping rule unclear. |
| 9 | **Is the data and analysis shared and reproducible?** | "Data available on request" (and never sent). |
| 10 | **Has it been replicated by an independent team?** | Single small study, huge effect, lots of press. |

> [!TIP]
> Score it: **8–10 ✅** solid evidence. **5–7 ⚠️** interesting but unproven. **0–4 🚩** treat as entertainment, not knowledge. See Unit 8's **10-Point Bullshit Detector** for the full version: [U8](../units/unit-08-reproducibility-and-scientific-craft.md).

---

## Part C: Essential Mini-Formulas Reference

> [!NOTE]
> Every formula below comes with **every symbol defined** and a **1-line sanity check** you can redo on a calculator. If your check doesn't match, re-read the symbol list!

### C1. Mean (average)

$$
\bar{x} = \frac{\sum_{i=1}^{n} x_i}{n}
$$

- $\bar{x}$ = the sample mean ("x-bar")
- $x_i$ = the $i$-th measurement
- $\sum$ = "add them all up"
- $n$ = number of measurements

✅ **Sanity check:** data 2, 4, 6 → $\bar{x} = 12/3 = 4$.

### C2. Sample Standard Deviation (SD)

$$
s = \sqrt{\frac{\sum_{i=1}^{n} (x_i - \bar{x})^2}{n - 1}}
$$

- $s$ = sample standard deviation (typical spread of **individuals**)
- $x_i - \bar{x}$ = how far each value is from the mean (its "deviation")
- $n - 1$ = we divide by one less than $n$ because we used the data to estimate $\bar{x}$ (this is called Bessel's correction)

✅ **Sanity check:** data 2, 4, 6 → deviations −2, 0, 2 → squares 4, 0, 4 → sum 8 → $8/2 = 4$ → $s = \sqrt{4} = 2$.

### C3. Standard Error of the Mean (SE)

$$
\text{SE} = \frac{s}{\sqrt{n}}
$$

- $\text{SE}$ = uncertainty in the **mean**
- $s$ = sample SD
- $n$ = number of measurements

✅ **Sanity check:** $s = 2$, $n = 4$ → $\text{SE} = 2/\sqrt{4} = 2/2 = 1$.

### C4. Approximate 95% Confidence Interval

$$
\text{95\% CI} \approx \bar{x} \pm 2 \times \text{SE}
$$

- $\bar{x}$ = sample mean
- $2$ = rounded version of 1.96 (good enough for us; for very small $n$ the true multiplier is a bit bigger)
- $\pm$ = "plus or minus", which gives the lower and upper ends

✅ **Sanity check:** $\bar{x} = 20$, $\text{SE} = 1$ → $20 \pm 2$ → **18 to 22**.

### C5. The $1/\sqrt{n}$ Law (how SE shrinks)

$$
\frac{\text{SE}_{\text{new}}}{\text{SE}_{\text{old}}} = \sqrt{\frac{n_{\text{old}}}{n_{\text{new}}}}
$$

- $n_{\text{old}}, n_{\text{new}}$ = old and new sample sizes (assuming the SD stays about the same)

✅ **Sanity check:** going from $n = 4$ to $n = 16$ → $\sqrt{4/16} = \sqrt{0.25} = 0.5$ → SE is **halved**. (So 4× the data gives ½ the noise, and 100× the data gives $1/10$ the noise.) ⚠️ Systematic **bias does not shrink** at all!

### C6. Percent Error (accuracy check against a known true value)

$$
\text{percent error} = \frac{|\text{measured} - \text{true}|}{\text{true}} \times 100\%
$$

- $|\cdot|$ = absolute value (drop the minus sign)

✅ **Sanity check:** measured 9.5 cm, true 10 cm → $0.5/10 \times 100\% = 5\%$.

### C7. Median, IQR, and MAD (robust trio)

$$
\text{IQR} = Q_3 - Q_1 \qquad \text{MAD} = \text{median}\big(|x_i - \tilde{x}|\big)
$$

- $Q_1$ = 25th percentile (the median of the lower half); $Q_3$ = 75th percentile (the median of the upper half)
- $\tilde{x}$ = the median ("x-tilde")
- MAD = median absolute deviation

✅ **Sanity check:** data 1, 2, 3, 4, 100 → median $\tilde{x} = 3$; distances 2, 1, 0, 1, 97 → sorted 0, 1, 1, 2, 97 → **MAD = 1** (the 100 can't bully it, while the mean is 22!).

### C8. z-score (how unusual is one value?)

$$
z = \frac{x - \bar{x}}{s}
$$

- $z$ = number of SDs a value sits above (+) or below (−) the mean

✅ **Sanity check:** score 85, mean 70, SD 10 → $z = 15/10 = 1.5$.

### C9. Effect Size: Cohen's d

$$
d = \frac{\bar{x}_1 - \bar{x}_2}{s_{\text{pooled}}}
$$

- $\bar{x}_1, \bar{x}_2$ = the two group means
- $s_{\text{pooled}}$ = the combined ("pooled") SD of the two groups. If the groups are equal-sized, it's roughly the square root of the average of the two variances: $\sqrt{(s_1^2 + s_2^2)/2}$
- Rough guide: 0.2 small, 0.5 medium, 0.8 large

✅ **Sanity check:** means 75 vs. 70, pooled SD 10 → $d = 5/10 = 0.5$ (medium).

### C10. Relative Risk, Absolute Risk Difference, and Number Needed to Treat/Harm

$$
\text{RR} = \frac{p_T}{p_C} \qquad \text{ARD} = p_T - p_C \qquad \text{NNT (or NNH)} = \frac{1}{|\text{ARD}|}
$$

- $p_T$ = risk (proportion with the outcome) in the treated/exposed group
- $p_C$ = risk in the control/unexposed group
- RR = relative risk; ARD = absolute risk difference
- NNT/NNH = how many people must be treated/exposed for **one** extra person to benefit/be harmed

✅ **Sanity check:** $p_T = 2/1000 = 0.002$, $p_C = 1/1000 = 0.001$ → RR $= 2$ ("doubles!"), ARD $= 0.001$ (0.1 percentage points), NNH $= 1/0.001 = 1000$.

### C11. Family-Wise False-Alarm Chance & Bonferroni

$$
P(\text{at least one false positive}) = 1 - (1 - \alpha)^m \qquad \alpha_{\text{Bonferroni}} = \frac{\alpha}{m}
$$

- $\alpha$ = significance cutoff for one test (usually 0.05)
- $m$ = number of independent tests run when **no** real effects exist

✅ **Sanity check:** $m = 20$ → $1 - 0.95^{20} = 1 - 0.358 = 0.642$ (about **64%**!). Bonferroni cutoff: $0.05/20 = 0.0025$.

### C12. Difference-in-Differences (DiD)

$$
\text{DiD} = (\bar{Y}_{T,\text{after}} - \bar{Y}_{T,\text{before}}) - (\bar{Y}_{C,\text{after}} - \bar{Y}_{C,\text{before}})
$$

- $\bar{Y}_{T,\cdot}$ = average outcome for the **treated** group (before/after)
- $\bar{Y}_{C,\cdot}$ = average outcome for the **control** group (before/after)
- Key assumption: **parallel trends** (without treatment, both groups would have changed by the same amount)

✅ **Sanity check:** treated 70 → 80 (+10), control 72 → 75 (+3) → DiD $= 10 - 3 = 7$.

### C13. 2×2 Factorial: Main Effects and Interaction

For factors A (levels $A_1, A_2$) and B (levels $B_1, B_2$), with cell means $\bar{y}_{A_iB_j}$:

$$
\text{Main effect of A} = \frac{(\bar{y}_{A_2B_1} - \bar{y}_{A_1B_1}) + (\bar{y}_{A_2B_2} - \bar{y}_{A_1B_2})}{2}
$$

$$
\text{Interaction (difference of differences)} = (\bar{y}_{A_2B_2} - \bar{y}_{A_1B_2}) - (\bar{y}_{A_2B_1} - \bar{y}_{A_1B_1})
$$

- $\bar{y}_{A_iB_j}$ = average outcome in the cell with A at level $i$ and B at level $j$
- An interaction of **0** means the lines on an interaction plot are **parallel**

✅ **Sanity check:** helicopter flight times (s): short/0 clips 1.8, long/0 clips 2.6, short/2 clips 1.4, long/2 clips 1.8 → rotor effect at 0 clips $= 0.8$, at 2 clips $= 0.4$ → main effect $= (0.8 + 0.4)/2 = 0.6$ s; interaction $= 0.4 - 0.8 = -0.4$ s.

> [!NOTE]
> Some textbooks define the interaction as **half** the difference of differences. This course always uses the plain **difference of differences**. Just be consistent and say which one you use.

### C14. Rough Sample Size for 80% Power (Lehr's rule of thumb)

$$
n_{\text{per group}} \approx \frac{16}{d^2}
$$

- $n_{\text{per group}}$ = participants needed in **each** of two groups
- $d$ = the smallest effect size (Cohen's d) you care about detecting
- Assumes 80% power, two-sided $\alpha = 0.05$, two equal groups

✅ **Sanity check:** $d = 0.5$ → $16/0.25 = 64$ per group. ($d = 0.2$ → $16/0.04 = 400$ per group. Small effects are expensive!)

### C15. Regression to the Mean (expected next score)

$$
\hat{y}_{\text{next}} = \mu + r \, (x_{\text{now}} - \mu)
$$

- $\mu$ = the long-run average
- $r$ = correlation between one measurement and the next (0 = pure luck, 1 = pure skill)
- $x_{\text{now}}$ = the current (possibly extreme) score

✅ **Sanity check:** $\mu = 70$, $r = 0.5$, $x_{\text{now}} = 90$ → $70 + 0.5 \times 20 = 80$ (halfway back toward average).

### C16. Permutation-Test p-value (simple count version)

$$
p \approx \frac{\#\{\text{shuffles with a gap} \ge \text{observed gap}\}}{\#\{\text{total shuffles}\}}
$$

- "gap" = difference in group means (or any statistic you chose **in advance**)
- More shuffles give a more stable estimate

✅ **Sanity check:** 3 of 100 shuffles beat the real gap → $p \approx 3/100 = 0.03$.

### C17. Reaction Time from a Ruler Drop (physics bonus for Lab 2)

$$
t = \sqrt{\frac{2d}{g}}
$$

- $t$ = reaction time in seconds
- $d$ = distance the ruler fell before you caught it, **in meters** (cm ÷ 100)
- $g = 9.8\ \text{m/s}^2$ = acceleration due to gravity

✅ **Sanity check:** $d = 20$ cm $= 0.20$ m → $t = \sqrt{0.40/9.8} = \sqrt{0.0408} \approx 0.202$ s ≈ **202 ms**.

---

**Where next?** Put these tools to work in the [🧪 Hands-On Lab Kit](hands-on-experiments.md), test yourself in the [🏋️ Mastery Workbook](mastery-workbook-and-solutions.md), or head back to [🏠 Start Here](../00-START-HERE.md).
