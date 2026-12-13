# Unit 6: Exploratory Data Analysis (EDA) & Honest Visualization

**Part III: Data Craft — Wrangling & Exploring Honestly** | **Estimated Reading Time:** ~25–30 minutes (5 rich sections)

> **Where We Are:** [Course Home](../00-START-HERE.md) · Previous: [Unit 5: Data Architecture, Provenance, Tidy Data & Hygiene](unit-05-data-hygiene-and-tidy-craft.md) · Next: [Unit 7: Statistical Inference in Practice, Pitfalls & Stress-Testing](unit-07-inference-pitfalls-and-stress-testing.md)

---

Your data is now tidy, verified, and cleanly archived. Temptation strikes immediately: *"Let's calculate the average, grab a correlation number, and declare victory!"*

Hold everything! Summary numbers are like a blurry silhouette seen through a foggy window—sometimes helpful, often dangerously deceptive. A single chart can reveal in two seconds a secret curve, a split group, a wild outlier, or a sneaky paradox that twenty summary statistics completely hide.

In this unit, you will learn how to explore data like a detective, choose the right chart for every question, pick summaries that don't panic around outliers, spot visual lies in two seconds flat, and outsmart three of the most famous paradoxes in all of empirical science.

---

## 6.1 John Tukey's EDA Philosophy & Why Summary Numbers Alone Lie

*(~5 min read)*

In 1977, legendary statistician **John Tukey**—the same creative genius who invented the **box plot** and coined the words *bit* and *software*—launched a revolution called **Exploratory Data Analysis (EDA)**. His core philosophy was refreshingly direct:

> **Look at your data with your own eyes FIRST—before running any fancy formula or trusting any summary statistic.**

Tukey compared EDA to **detective work**: gathering clues, sketching patterns, hunting for surprises, and asking *"What is actually going on here?"* Only *after* the detective work do you step into the courtroom to run formal confirmatory tests (which you will master in [Unit 7](unit-07-inference-pitfalls-and-stress-testing.md)).

### Proof That Summary Numbers Can Lie: Anscombe's Quartet (1973)

To prove Tukey's point forever, statistician **Francis Anscombe** crafted four famous mini-datasets (each with $n = 11$ pairs of $(x, y)$ numbers):

| Pair # | Set I ($x, y$) | Set II ($x, y$) | Set III ($x, y$) | Set IV ($x, y$) |
| :---: | :---: | :---: | :---: | :---: |
| 1 | (10, 8.04) | (10, 9.14) | (10, 7.46) | (8, 6.58) |
| 2 | (8, 6.95) | (8, 8.14) | (8, 6.77) | (8, 5.76) |
| 3 | (13, 7.58) | (13, 8.74) | (13, 12.74) | (8, 7.71) |
| 4 | (9, 8.81) | (9, 8.77) | (9, 7.11) | (8, 8.84) |
| 5 | (11, 8.33) | (11, 9.26) | (11, 7.81) | (8, 8.47) |
| 6 | (14, 9.96) | (14, 8.10) | (14, 8.84) | (8, 7.04) |
| 7 | (6, 7.24) | (6, 6.13) | (6, 6.08) | (8, 5.25) |
| 8 | (4, 4.26) | (4, 3.10) | (4, 5.39) | (19, 12.50) |
| 9 | (12, 10.84) | (12, 9.13) | (12, 8.15) | (8, 5.56) |
| 10 | (7, 4.82) | (7, 7.26) | (7, 6.42) | (8, 7.91) |
| 11 | (5, 5.68) | (5, 4.74) | (5, 5.73) | (8, 6.89) |

If you hand all four datasets to a calculator and ask for standard summary statistics, **all four come back nearly identical!**
- Mean of $x$: $\bar{x} = 9.00$ (all four!)
- Sample variance of $x$: $s_x^2 = 11.00$ (all four!)
- Mean of $y$: $\bar{y} = 7.50$ (all four, to 2 decimal places!)
- Sample variance of $y$: $s_y^2 \approx 4.125$ (`4.127`, `4.128`, `4.123`, `4.123`)
- Correlation: $r \approx 0.816$ (`0.816`, `0.816`, `0.816`, `0.817`)
- Best-fit straight line: $\hat{y} = 3.00 + 0.50x$ (all four!)

If you only read the summary table, you would swear all four datasets tell the exact same linear story. Now **plot them**:

```text
  Set I: Clean Linear + Noise       Set II: Smooth Curve (Parabola!)
  y |            *   *              y |         * * *
    |        * *   *                  |       *       *
    |      *   *                      |     *           *
    |    * *                          |    *
    +------------------- x            +------------------- x

  Set III: Tight Line + 1 Outlier   Set IV: Vertical Stack + 1 Extreme Point
  y |           *  <-- outlier!     y |                 *  <-- single leverage point!
    |             *                   |      *
    |         * *                     |      *
    |     * *                         |      *  (10 points all at x = 8!)
    +------------------- x            +------------------- x
```

Four completely different realities hiding behind the **exact same summary numbers**!

- **Set I:** A normal straight-line relationship with gentle scatter—the *only* one where the straight-line formula makes sense!
- **Set II:** A smooth curved parabola—fitting a straight line completely misses the bend!
- **Set III:** A laser-tight straight line, except ONE high outlier at `(13, 12.74)` tilts the whole line upward!
- **Set IV:** Ten points stacked vertically at $x = 8$ (zero trend at all!), plus ONE extreme point at `(19, 12.50)` single-handedly inventing a fake $r = 0.817$ correlation!

### Meet the Modern Sequel: The Datasaurus Dozen (2017)

In 2017, researchers Justin Matejka and George Fitzmaurice (building on Alberto Cairo's famous "Datasaurus") pushed Anscombe's point to hilarious extremes: they created **13 totally different datasets**—including a literal **T-Rex dinosaur**, a star, an X, concentric circles, and vertical stripes—that **ALL** share the exact same mean $x$, mean $y$, SD of $x$, SD of $y$, and correlation $r$ to two decimal places!

> [!IMPORTANT]
> **The First Law of EDA:** Never trust a mean, standard deviation, or correlation until you have **plotted the raw data**!

---

## 6.2 Choosing the Right Visual Lens (Your Chart Decision Toolkit)

*(~5 min read)*

Just as you wouldn't use a telescope to inspect a snowflake or a microscope to spot Jupiter, different data questions demand different visual lenses.

| What You Want to See | Best Visual Lens | What It Reveals Instantly | Watch Out For! |
| :--- | :--- | :--- | :--- |
| **Shape of 1 numeric variable** *(e.g., 100 reaction times)* | **Histogram** | Peaks (unimodal vs. bimodal), skew, gaps, and range. | **Bin width changes the story!** Too wide hides double peaks; too narrow turns shape into jagged static. Always test 2–3 bin widths! |
| **Comparing groups on 1 numeric variable** *(e.g., 3 fertilizer groups)* | **Box Plot + Strip / Beeswarm Overlay** | Median, middle 50% (IQR box), spread, clusters, and every individual observation! | **NEVER hide small samples behind plain bar charts!** ("Bar charts hide distributions!") |
| **Relationship between 2 numeric variables** *(e.g., study time vs. quiz score)* | **Scatter Plot** | Linear vs. curved trends, clusters, gaps, and leverage outliers. | Overplotting when $n$ is huge (fix by using semi-transparent dots!). |
| **Checking if a line really fits** | **Residual Plot** *(actual $y - \hat{y}$ vs. $x$)* | Hidden curves or widening scatter! Good fit = boring random cloud around $0$. | A U-shape or arch in residuals proves your data is curved, not straight! |
| **Comparing many subgroups or series** | **Small Multiples (Faceting)** | Side-by-side mini-charts sharing the **exact same axes**, preventing messy "spaghetti charts." | Accidentally giving each panel a different y-axis scale makes visual comparison dishonest! |
| **Change over ordered time** *(e.g., daily temperature)* | **Line Chart** | **Trend** (long-term rise/fall), **Seasonality** (repeating cycles), and **Autocorrelation** (today resembles yesterday). | Connecting unordered categories (like "Apples, Bananas, Cherries") with a line makes no sense! |

### Golden Rule of Group Comparisons: "Bar Charts Hide Distributions!"

In many science textbooks and news articles, people compare two groups using a **"dynamite plot"**: a solid bar up to the mean with a little error-bar whisker poking out the top. Why do experienced data scientists strongly dislike them for continuous measurements?

Because **four totally different datasets**—a neat bell curve, two separate clusters (half the class scoring 50 and half scoring 100), a skewed set with one giant outlier, or a tiny sample of $n = 3$—can produce the **exact same bar height**!

Whenever your group size is small or moderate (say $n \le 50$), follow the **Show-the-Dots Rule**: draw a **Box Plot** (showing the 25th percentile $Q_1$, the Median, and the 75th percentile $Q_3$) and overlay **every individual data point** as jittered dots (**strip plot**) or non-overlapping dots (**beeswarm plot**). Zero secrets!

### Spotting Three Ingredients in Time-Series Line Charts

When your x-axis is time (minutes, days, years), train your eyes to separate three distinct patterns:
1. **Trend:** The slow, overall direction (e.g., global temperatures rising over decades).
2. **Seasonality:** Predictable repeating waves (e.g., ice cream sales peaking every July and dipping every January).
3. **Autocorrelation:** Adjacent time points are "sticky"—if today is 34°C, tomorrow is probably hot too, not a brand-new random draw! (That matters hugely when estimating uncertainty, because 30 consecutive hourly readings are *not* 30 independent trials.)

#### Pause & Check Your Intuition #1

Two 15-student study groups take a 100-point biology exam. A school newsletter prints a simple bar chart showing **Group A Mean = 75** and **Group B Mean = 75**, with the caption: *"Both study methods produced identical learning!"*

Why could that conclusion be completely wrong, and what single chart would instantly tell the honest story?

<details>
<summary>Check your thinking</summary>

Two groups can share an identical mean of `75` while behaving completely differently! For example, every student in Group A might have scored tightly between `71` and `79` (consistent mastery), while Group B could be **bimodal**—half the students acing it at `95–100` and half struggling at `50–55`!

**Honest chart:** A **Box Plot with a Strip/Beeswarm overlay** showing all 15 individual student scores for each group side-by-side. With $n = 15$ per group, showing every single dot exposes clusters, spread, and outliers immediately!

</details>

---

## 6.3 Robust vs. Sensitive Summaries & When Log Scales Rescue Skewed Data

*(~5 min read)*

Some summary statistics panic the second one extreme number enters the room. Others stay calm and steady. Knowing which tool to reach for is pure data craft.

### Worked Story: "A Billionaire Walks Into a Coffee Shop"

Suppose **9 everyday people** are sipping lattes in a cozy neighborhood coffee shop. Their annual incomes (in thousands of dollars) are perfectly balanced around \$50,000:

$$36,\; 40,\; 44,\; 48,\; \mathbf{50},\; 52,\; 56,\; 60,\; 64 \quad (\text{in thousands of dollars})$$

Let's compute **five summaries** for these 9 people *(using the standard school/Tukey quartile rule: $Q_1$ is the median of the lower half below the median, and $Q_3$ is the median of the upper half above the median)*:
- **Mean:** $(36+40+44+48+50+52+56+60+64) / 9 = 450 / 9 = 50$ thousand = **\$50,000**
- **Median** *(middle 5th value)*: **\$50,000**
- **Sample Standard Deviation ($s$):** **\$9,165** *(typical distance from the mean, in dollars—the same units as the data)*
- **IQR ($Q_3 - Q_1$):** Lower half `{36, 40, 44, 48}` $\rightarrow Q_1 = 42$; Upper half `{52, 56, 60, 64}` $\rightarrow Q_3 = 58$; so $\text{IQR} = 58 - 42 = 16$ thousand = **\$16,000** *(width of the middle 50% of people!)*
- **MAD (Median Absolute Deviation):** Find how far each person sits from the median (`50`): `14, 10, 6, 2, 0, 2, 6, 10, 14`. Sort them: `0, 2, 2, 6, 6, 10, 10, 14, 14`. The middle deviation is **\$6,000**!

Now the door chimes—and a famous tech billionaire earning **\$100,000,000 a year** (`100,000` thousand) walks in to order an espresso! Watch what happens to our 5 summaries for all **10 people**:

| Statistic | Type | Before (9 People) | After Billionaire Walks In (10 People) | Did One Outlier Hijack It? |
| :--- | :--- | :---: | :---: | :---: |
| **Mean** | Sensitive center | \$50,000 | **\$10,045,000** | **YES!** Jumped more than **200×**! |
| **Median** | **Robust** center | \$50,000 | **\$51,000** *(avg of 50 & 52)* | **NO!** Barely budged! |
| **Sample SD ($s$)** | Sensitive spread | \$9,165 | **\$31,606,966** | **YES!** Exploded **3,400×**! |
| **IQR ($Q_3 - Q_1$)** | **Robust** spread | \$16,000 | **\$16,000** *($60 - 44$)* | **NO!** Didn't change by a penny! |
| **MAD** | **Robust** spread | \$6,000 | **\$8,000** *(avg of 7 & 9)* | **NO!** Calm and steady! |

Let's verify that arithmetic!
- New total income = \$450,000 + \$100,000,000 = \$100,450,000. Divided by 10 people = **\$10,045,000**! Suddenly the "average" customer in this humble coffee shop is a decamillionaire—even though 9 out of 10 people earn between \$36,000 and \$64,000!
- Meanwhile, the **Median** is the average of the 5th and 6th values (`50` and `52` thousand) = **\$51,000**. The lower half `{36, 40, 44, 48, 50}` has median $Q_1 = 44$ and the upper half `{52, 56, 60, 64, 100000}` has median $Q_3 = 60$, so **IQR** $= 60 - 44 = 16$ thousand = **\$16,000**. And the 10 sorted absolute deviations from `51` are `{1, 1, 3, 5, 7, 9, 11, 13, 15, 99949}`, giving **MAD** $= (7 + 9)/2 = 8$ thousand = **\$8,000**—calm and steady!

### Pearson $r$ vs. Spearman $\rho$: Straight Lines vs. Steady Climbs

The exact same "sensitive vs. robust" idea applies to measuring correlation between two variables:
- **Pearson correlation ($r$)** measures how tightly points hug a **straight line**. Like the mean, $r$ gets fooled by curves and easily hijacked by one outlier (remember Anscombe Set IV!).
- **Spearman rank correlation ($\rho$)** first replaces every $x$ and $y$ with its **rank** (`1st, 2nd, 3rd, ...`) and *then* computes correlation. It measures any **monotonic** relationship ("as $x$ goes up, does $y$ consistently go up—even along a curve?").

Check this 5-point curved example where $y = x^3$:
- $x = \{1, 2, 3, 4, 5\}$ and $y = \{1, 8, 27, 64, 125\}$.
- Because $y = x^3$ bends sharply upward instead of forming a straight line, **Pearson $r = 0.943$** (imperfect!).
- Because the ranks of $x$ (`1, 2, 3, 4, 5`) match the ranks of $y$ (`1, 2, 3, 4, 5`) in exact order, **Spearman $\rho = 1.000$** (perfect monotonic climb!).

### When Log Scales Rescue Skewed & Multiplicative Data

Imagine plotting the populations of 5 places on a normal linear axis: a small village (`1,000`), a town (`10,000`), a medium city (`100,000`), a large metro (`1,000,000`), and Tokyo (`37,000,000`). On a normal linear ruler from `0` to `37,000,000`, the first three places get squashed into a microscopic 1-millimeter smear at the bottom!

A **Logarithmic ($\log_{10}$) Scale** solves this brilliantly: every equal visual step on the axis means **multiplying by 10**:
$$10^3\;(1{,}000) \;\longrightarrow\; 10^4\;(10{,}000) \;\longrightarrow\; 10^5\;(100{,}000) \;\longrightarrow\; 10^6\;(1{,}000{,}000) \;\longrightarrow\; 10^7\;(10{,}000{,}000)$$

Log scales are superpowers for **earthquakes** (each step on the magnitude scale releases ~31.6× more energy!), **city sizes**, **bacterial doubling**, **viral views**, and **compound growth**:
- Equal visual jumps mean **equal percentage / multiplicative changes** (doubling from `10` to `20` looks the exact same height as doubling from `1,000` to `2,000`!).
- Exponential growth ($y = 2^t$) turns into a crisp, easy-to-read **straight line**!

> [!WARNING]
> **Two Rules for Honest Log Scales:** (1) Log scales only work for **strictly positive numbers** ($x > 0$—you can never take $\log(0)$ or $\log(-5)$!), and (2) **ALWAYS label the axis loudly as "Log Scale"** so readers don't misread equal visual jumps as equal additions!

#### Pause & Check Your Intuition #2

A tiny game startup has **19 programmers** each earning **\$60,000/year** and **1 CEO** earning **\$2,060,000/year**.
1. Calculate the **Mean** salary and the **Median** salary of all 20 employees.
2. If the company advertises *"Join us! Our average employee makes \$160,000!"*, is that mathematically true—and is it honest?

<details>
<summary>Check your thinking</summary>

1. **Mean:** Total payroll = 19 × \$60,000 + \$2,060,000 = \$1,140,000 + \$2,060,000 = \$3,200,000. Dividing by 20 employees gives **Mean = \$160,000**.
   **Median:** Sorting all 20 salaries puts \$60,000 in both the 10th and 11th spots, so **Median = \$60,000**!
2. **Mathematically true, practically misleading!** Not a single non-CEO employee earns anywhere near \$160,000. On heavily skewed data like salaries, housing prices, or viral view counts, **always ask for the Median and IQR** alongside (or instead of) the Mean!

</details>

---

## 6.4 Visual Lie Detection & Edward Tufte's Graphical Integrity

*(~5 min read)*

Bad charts don't always break math rules—they hijack human eyesight! Information-design pioneer **Edward Tufte** gave us a crisp mathematical weapon to catch visual exaggerations: the **Lie Factor**.

$$\text{Lie Factor} = \frac{\text{Size of effect shown in graphic}}{\text{Size of effect in the actual data}}$$

An honest chart has a **Lie Factor right around $1.0$** (between $0.95$ and $1.05$). Let's see how sneaky charts break it—and how you can spot **all six visual lies** in two seconds!

### Lie #1: The Truncated Y-Axis (The Fake Cliff)

Suppose school attendance inches up from **94%** last year to **96%** this year—a nice, modest relative gain of:
$$\frac{96 - 94}{94} = \frac{2}{94} \approx +2.13\%$$

Now suppose someone draws a **bar chart** whose y-axis starts at **93%** instead of **0%**:
- The `94%` bar is $94 - 93 = \mathbf{1\text{ unit}}$ tall.
- The `96%` bar is $96 - 93 = \mathbf{3\text{ units}}$ tall—**3× taller**, a visual jump of $\frac{3 - 1}{1} = +200\%$!
- **Lie Factor:** $\frac{200\%}{2.1277\%} = \mathbf{94.0}$!! The chart exaggerates a tiny 2% nudge by **94 times**!

> [!IMPORTANT]
> **Crucial Nuance — When Non-Zero Baselines ARE Completely Honest!**
> - **Bar charts** represent quantity by **bar length from zero** $\rightarrow$ **ALWAYS start bar charts at 0!**
> - **Line charts and dot plots** represent quantity by **position along a scale**. If you are tracking human body temperature (`36.5°C` to `39.5°C`—nobody lives at `0°C`!) or global average temperature anomalies, forcing the y-axis down to `0°C` would flatten a life-threatening fever into an invisible horizontal line! Zooming a **line chart** is honest **as long as you don't use solid bars and you clearly label the zoomed y-axis!**

### Lies #2–#6 at a Glance

| Visual Trick | How It Fools Your Eyes | Honest Craft Fix |
| :--- | :--- | :--- |
| **2. Dual Y-Axes** | Putting two separate y-axes (left & right) on one chart lets a designer slide and stretch either scale until two totally unrelated curves look like identical twins! | Use **two stacked small-multiple panels** (one above the other) or a **scatter plot** of $x$ vs. $y$. |
| **3. 3D Pie & Area-vs.-Radius Squaring** | Tilting a 3D pie chart makes front slices look gigantic and back slices shrink. Worse: doubling a circle's **radius** (or doubling both width and height of an icon) multiplies its **area** by $2^2 = \mathbf{4\times}$ (`+300%` visual jump for a `+100%` data jump $\rightarrow$ **Lie Factor = 3.0**!). | Ditch 3D pies for clean **sorted horizontal bar charts**. For bubble charts, always scale **area** proportional to value (multiply radius by $\sqrt{2} \approx 1.414$ to double area!). |
| **4. Cherry-Picked Time Windows** | Zooming in on just Tuesday-to-Thursday where a noisy score happened to bounce up, while hiding the 6-month downward slide before it. | Show the **full relevant time history** (or clearly mark the zoom window alongside the full timeline). |
| **5. Misleading Cumulative Charts** | Plotting *total all-time users* can **only go up or stay flat**—even if monthly new signups collapsed to zero! | Always check whether a chart is **per-period** (new each month) or **cumulative**—show per-period rates to reveal true momentum! |
| **6. Rainbow Colormaps & Colorblind Traps** | Classic "rainbow/jet" colorbars create fake sharp neon bands where data changes smoothly, and confuse ~8% of boys/men who have red-green color vision deficiency! | Use perceptually uniform, colorblind-safe palettes (**Viridis**, **Cividis**, **Okabe-Ito**) and pair colors with **distinct shapes or line styles**! |

#### Pause & Check Your Intuition #3

A phone company advertises its new battery with a **bar chart**: Old Model = `9.5 hours`, New Model = `10.0 hours`. Looking closely, you notice the y-axis starts at **`9.4 hours`**!
1. What is the real percentage increase in battery life?
2. How many times taller is the New Model's bar than the Old Model's bar, and what is Tufte's **Lie Factor**?

<details>
<summary>Check your thinking</summary>

1. **Real data increase:**
   $$\frac{10.0 - 9.5}{9.5} = \frac{0.5}{9.5} \approx 5.26\%$$
2. **Visual bar heights:**
   - Old Model bar height: $9.5 - 9.4 = 0.1$ units
   - New Model bar height: $10.0 - 9.4 = 0.6$ units (**6× taller!**)
   - Visual percentage increase: $\frac{0.6 - 0.1}{0.1} = +500\%$
3. **Lie Factor:**
   $$\text{Lie Factor} = \frac{500\%}{5.263\%} = \mathbf{95.0}$$
   The bar chart exaggerates a modest 5.3% battery improvement by **95 times**!

</details>

---

## 6.5 Famous Data Paradoxes & Optical Illusions

*(~6 min read)*

Even when your data is 100% clean and your charts have a Lie Factor of `1.0`, statistics still has three mind-bending optical illusions waiting to ambush careless thinkers. Learn them once, and you will never fall for them again!

### Paradox 1: Simpson's Paradox — Winning Every Subgroup, Losing Overall!

In 1973, UC Berkeley looked at its graduate school admissions numbers and panicked: overall, men were admitted at a noticeably higher rate (`44%`) than women (`35%`). Was the university discriminating against women?

When statisticians split the exact same data by **academic department**, they got the shock of their lives: inside almost every individual department, women were admitted at **equal or slightly *higher* rates** than men! How is that even mathematically possible?!

Let's prove it with a crystal-clear **worked 2×2 table** you can verify in your head! Suppose two coding study apps—**Method A** and **Method B**—are tested on **Easy** and **Hard** programming challenges:

| Challenge Difficulty | Method A (Solved / Attempts) | Method B (Solved / Attempts) | Winner Inside Subgroup |
| :--- | :---: | :---: | :---: |
| **Easy Challenges** | $90 / 100 = \mathbf{90\%}$ | $340 / 400 = \mathbf{85\%}$ | **Method A** (+5 pts) |
| **Hard Challenges** | $120 / 400 = \mathbf{30\%}$ | $20 / 100 = \mathbf{20\%}$ | **Method A** (+10 pts) |
| **Combined Overall** | $(90+120)/(100+400) = 210/500 = \mathbf{42\%}$ | $(340+20)/(400+100) = 360/500 = \mathbf{72\%}$ | **Method B?!** (+30 pts!) |

Read that table twice—there is ZERO arithmetic trick!
- On **Easy** challenges, **Method A wins** ($90\% > 85\%$).
- On **Hard** challenges, **Method A wins** ($30\% > 20\%$).
- Combine both rows together, and suddenly **Method B crushes Method A overall** ($72\% > 42\%$)!

**How did the reversal happen?** Look at the group sizes! **Challenge Difficulty** acted as a lurking **confounder** (remember [Unit 3](unit-03-experimental-design-core.md)!):
- Method A received **400 Hard** problems and only **100 Easy** problems (80% hard!).
- Method B received **400 Easy** problems and only **100 Hard** problems (80% easy!).

```mermaid
flowchart TD
    D["Lurking Confounder: Problem Difficulty (Easy vs. Hard)"] -->|"Steered Method A mostly to Hard!"| M["Method Used (A vs. B)"]
    D -->|"Hard problems have much lower solve rates!"| S["Success Rate (%)"]
    M -->|"True Effect: Method A is actually better!"| S
```

At UC Berkeley in 1973, the exact same thing happened: women disproportionately applied to fiercely competitive departments (like English and History, which had low acceptance rates for *everyone*), while men disproportionately applied to less-crowded engineering departments with high acceptance rates.

> [!TIP]
> **How to Defeat Simpson's Paradox:** Never blindly trust an aggregated overall percentage when groups weren't randomized! Always ask: *"Could a lurking subgroup (difficulty, age, department, severity) have lopsided group sizes?"*—and play with the live sliders in **Lab 4 (Panel B)** inside [the Interactive Lab](../interactive/index.html) to watch Simpson's Paradox flip before your eyes!

### Paradox 2: The Ecological Fallacy — Groups Are Not Individuals

Suppose you plot 25 countries and discover a strong positive correlation between **average chocolate eaten per person** and **Nobel Prizes won per million residents**. Does eating a chocolate bar tonight raise *your* personal odds of winning a Nobel Prize?

Of course not! That mistake—**assuming a pattern observed across group averages automatically applies to individuals inside those groups**—is called the **Ecological Fallacy**.

Why? Wealthier countries happen to have both higher spending on luxury treats (like Swiss chocolate) *and* massive university research budgets. Even more subtly: imagine School District X has higher average household income *and* higher average math scores than School District Y. That still does **not** tell you whether a particular wealthy student scored high or a particular lower-income student scored low—inside a district, the individual pattern can be flat or even reversed!

**Rule of thumb:** Always match the level of your claim (country, school, individual) to the level of your data!

### Paradox 3: Regression to the Mean — Why Yelling Looks Like It Works!

Psychologist **Daniel Kahneman** once taught Israeli Air Force flight instructors a famous principle of human psychology—and one senior instructor interrupted him angrily:

*"Wait a second! Every time I praise a student pilot for an amazingly smooth landing, their next landing is worse! Every time I scream at a student after a terrible landing, their next landing improves! So yelling works and praise backfires!"*

Kahneman smiled—the instructor had just discovered **Regression to the Mean** without realizing it!

Remember [Unit 2](unit-02-measurement-error-and-uncertainty.md)'s measurement equation? Every real-world performance is a mix of **True Skill + Random Luck**:
- When a pilot pulls off a **once-in-a-month masterpiece landing**, they probably got a bit of **good luck** (calm air, ideal timing). On the very next landing, luck naturally drifts back toward normal—so the landing looks slightly worse *whether the instructor praises them or stays completely silent!*
- When a pilot suffers a **terrible, bumpy landing**, they probably caught a burst of **bad luck** (a sudden wind gust). On the very next landing, luck drifts back toward normal—so the landing improves *even if nobody yells a single word!*

You can feel this instantly with **three normal dice** (whose average sum is $3 \times 3.5 = \mathbf{10.5}$):
- Suppose on Roll #4 you roll an extreme, lucky **`17`**. Did the dice "get overconfident"? No—on Roll #5, your expected sum is still `10.5`, so there is an overwhelming chance your next roll drops back down toward the middle!
- Suppose on Roll #9 you roll an unlucky **`4`**. On Roll #10, even if you yell at the dice or spray them with "lucky water," the next roll will almost certainly bounce right back up toward `10.5`!

> [!WARNING]
> **The Huge Experimental Trap:** If you select *only* the 5 students with the lowest score on Monday's quiz (or the 10 patients with the highest fever today), give them a useless "miracle bracelet," and measure them again on Friday **with no randomized control group**, their numbers will automatically bounce closer to average purely from **Regression to the Mean**—tricking you into thinking the fake bracelet worked! That is yet another reason why [Unit 3](unit-03-experimental-design-core.md)'s randomized control group is non-negotiable.

#### Pause & Check Your Intuition #4

A junior-high basketball coach notices that whenever a player shoots a red-hot **8-for-10** game (well above their usual 50% average), they cool down to around **5-for-10** in the very next game. The coach tells the team: *"Getting praised in the locker room after a hot game makes players relax and lose their edge!"*

What non-psychological explanation must the coach check first, and how could the coach test whether praise *actually* hurts?

<details>
<summary>Check your thinking</summary>

**Explanation:** **Regression to the Mean!** An 8-for-10 game combines a player's 50% skill with a streak of good shooting luck. On the very next game, shooting luck naturally drifts back toward average (~5-for-10) *even if the coach says nothing at all*!

**How to test honestly:** Next time players have an unusually hot game, flip a coin to randomly assign half of them to receive praise and the other half to receive neutral feedback (a randomized control group!). Only if the *praised* group drops **significantly more** than the *unpraised* hot-streak group could you blame praise!

</details>

---

## 5-Line Unit Recap

1. **Plot before you summarize:** John Tukey's EDA rule—Anscombe's Quartet and the Datasaurus Dozen prove wildly different datasets can share identical means, variances, and correlations.
2. **Pick the right visual lens and show the dots:** use histograms (checking multiple bin widths), scatter/residual plots, small multiples, and **box + strip/beeswarm overlays**—because plain bar charts hide distributions!
3. **Choose robust summaries for skewed data:** pair **Median + IQR / MAD** (and **Spearman $\rho$**) when outliers or curves appear, and use clearly labeled **Log Scales** when positive data spans orders of magnitude.
4. **Stay alert for visual lies:** check Tufte's **Lie Factor**—never truncate bar-chart baselines, beware dual y-axes, 3D pies, area-vs.-radius squaring, cherry-picked windows, cumulative curves, and rainbow colormaps.
5. **Respect the three grand data paradoxes:** stratify to catch **Simpson's Paradox**, never apply group averages to individuals (**Ecological Fallacy**), and use randomized control groups so **Regression to the Mean** never fools you!

---

## Put It Into Practice

- **Interactive Web Lab:** Open [the Interactive Lab](../interactive/index.html) and explore **Lab 4: Chart Lie Detector & Simpson's Paradox Explorer** — toggle Truncated Y-Axis, Cherry-Picked Window, Outlier Drop, and Histogram Bin Width in Panel A, then flip a real Simpson's Paradox live in Panel B!
- **Hands-On Experiment:** Run **Lab 6: Chart Lie Detector & Regression-to-the-Mean Dice Lab** in [Ryan's Home & School Empirical Lab Kit](../reference/hands-on-experiments.md) — prove Regression to the Mean with 3 ordinary dice and draw honest vs. misleading versions of your own data!
- **Mastery Workbook:** Tackle the Unit 6 Concept Checks, the Simpson's Paradox calculation drill, and the Tier 3 sports-streak detective case in [the Mastery Workbook & Solutions](../reference/mastery-workbook-and-solutions.md).
- **Quick Reference:** Keep the **"Which Chart Should I Pick?"** and **"Which Summary Statistic Should I Trust?"** tables handy in [the Glossary & Cheat Sheet](../reference/glossary-and-cheat-sheet.md).

---

**Up Next $\rightarrow$** [Unit 7: Statistical Inference in Practice, Pitfalls & Stress-Testing](unit-07-inference-pitfalls-and-stress-testing.md) — Now that you can wrangle data cleanly and explore it honestly with your eyes, let's step into the courtroom: what do effect sizes, confidence intervals, and $p$-values *really* mean, and how do scientists avoid fooling themselves with chance?
