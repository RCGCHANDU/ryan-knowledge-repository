# Unit 5: Data Architecture, Provenance, Tidy Data & Hygiene

**Part III: Data Craft — Wrangling & Exploring Honestly** | **Estimated Reading Time:** ~25–30 minutes (7 bite-sized sections)

> **Where We Are:** [Course Home](../00-START-HERE.md) · Previous: [Unit 4: Sampling, Field Reality, Quasi-Experiments & Ethics](unit-04-sampling-field-and-ethics.md) · Next: [Unit 6: Exploratory Data Analysis & Honest Visualization](unit-06-eda-and-honest-visualization.md)

---

In Part I and Part II, you learned how to ask sharp empirical questions, calibrate your instruments, design fair randomized experiments, and sample the real world ethically. Now imagine you have spent three weeks carefully collecting measurements. Your notebook is full. Your sensors worked. Your control group was spotless.

Here is a secret that working scientists learn the hard way: **more experiments are ruined *after* data collection than during it.** A single accidental spreadsheet sort, a mixed-up unit, a `-999` error code averaged into rainfall, or a sneaky data leak can quietly destroy weeks of honest work—without raising a single warning pop-up!

This unit teaches you **data craft**: the habits that keep your numbers clean, traceable, and bulletproof from the moment they leave your notebook to the moment you plot them.

---

## 5.1 The First Sacred Rule of Data Craft: Raw Data Is Read-Only!

*(~3 min read)*

Imagine you spend three weeks measuring how tall 24 bean sprouts grow under different fertilizers. You type all 24 plants' measurements into a spreadsheet called `beans.xlsx`. One afternoon, you open it in Excel to "clean it up":

- You spot a typo (`142` cm instead of `14.2` cm) and type over it directly.
- You delete a row from a pot that fell off the windowsill.
- You sort the `Height` column from tallest to shortest—except you accidentally forgot to select the `Plant_ID` column!
- You press **Ctrl+S** (Save) and close the window.

When you reopen the file tomorrow, every height is glued to the wrong plant, your deleted row is gone, and you have no proof of what the original measurements actually were. Three weeks of work—vanished in one mouse click.

This is why empirical scientists live by **The First Sacred Rule of Data Craft**:

> [!IMPORTANT]
> **RAW DATA IS READ-ONLY.** Never edit, overwrite, sort, or delete numbers inside your original raw data file. Treat your raw file like evidence sealed inside a glass display case in a museum.

Instead of editing raw data by hand, you separate your work into three distinct stages called **Data Provenance** (or **Data Lineage**)—the exact, step-by-step recipe showing how your final clean numbers were born from the original measurements:

```mermaid
flowchart LR
    A["1. Raw Data (Read-Only / Untouched)"] --> B["2. Cleaning Script or Step-by-Step Log"]
    B --> C["3. Processed Tidy Data (Analysis-Ready)"]
    C --> D["4. Charts, Summaries & Conclusions"]
    E["Spot a Cleaning Mistake?"] -->|"Fix rule in Step 2 & re-run"| B
```

Why is this architecture magical?

1. **Undo is permanent:** If you realize two weeks later that deleting the fallen pot was a mistake—or that you converted centimeters wrong—you just tweak one line in your cleaning script (or cleaning log) and regenerate `processed_data.csv` from the untouched raw file in seconds.
2. **Total transparency:** Any teammate, teacher, or reviewer (and *future you* six months from now!) can trace every single final number straight back to the original measurement.
3. **Zero mystery edits:** If you keep raw files inside a `data/raw/` folder and clean outputs inside `data/processed/` (a habit we will turn into a full reproducible folder blueprint in [Unit 8](unit-08-reproducibility-and-scientific-craft.md)), you can literally mark files in `data/raw/` as Read-Only in your operating system so an accidental **Ctrl+S** is impossible!

> [!TIP]
> Don't know Python or R yet? No problem! Even if you work in a spreadsheet program, you can obey the Sacred Rule: keep `2026-12-12_beans_RAW.csv` completely untouched, make a working copy called `beans_CLEAN.csv`, and keep a plain text file `cleaning_log.txt` listing every single change you made, why you made it, and on what date.

---

## 5.2 Tidy Data: Hadley Wickham's Three Rules

*(~4 min read)*

Most spreadsheets humans build for their own eyes look neat at a glance—with bold title banners, merged cells, side-by-side week columns, footnotes like `14.2*`, and yellow highlighter to mean "wilted."

To a human eye, that looks organized. To a data analysis tool, it is a tangled plate of spaghetti.

In 2014, statistician **Hadley Wickham** popularized a brilliantly simple structure called **Tidy Data** that makes every chart, summary, and statistical check effortless. Tidy Data has just **three rules**:

1. **Each variable forms a column.** (One kind of attribute—like `plant_id`, `day`, or `height_cm`—gets its own dedicated column.)
2. **Each observation forms a row.** (One measurement event gets its own single row.)
3. **Each type of observational unit forms a table.** (Don't glue repeating plant background facts—like `treatment` or `window_side`—onto every single daily measurement if they belong in their own table linked by an ID!)

Let's see the transformation side-by-side on a real bean-sprout experiment.

### The Messy Table ("Human-Friendly, Computer-Hostile")

| Plant / Group | Day 1 (cm) | Day 7 (cm) | Day 14 (cm) |
| :--- | :---: | :---: | :---: |
| P1 (Compost - South) | 2.1 | 8.4 | 14.2* |
| P2 (Control - South) | 2.0 | — | 10.5 |
| P3 (Compost - North) | 1.9 | 7.6 | 13.1 |

*\*Note: P1 was slightly wilted on Day 14; ruler was missing for P2 on Day 7.*

Look at **five hidden traps** crammed into this tiny table:
- `Plant / Group` jams **three separate variables** (`plant_id`, `treatment`, `window_side`) into one text string!
- `Day 1 (cm)`, `Day 7 (cm)`, and `Day 14 (cm)` are actually **values of a variable** (`day`), not separate variables! (This is called **wide format**—great for displaying a finished table, terrible for plotting height over time.)
- `14.2*` puts an asterisk inside a number cell, forcing computers to treat the entire column as **text** instead of numbers!
- `—` (an em-dash) is used instead of a standard missing marker (`NA`).
- Important observations (`slightly wilted`, `ruler lost`) are buried in a floating footnote outside the data.

### The Tidy Transformation (Two Clean Tables Linked by `plant_id`)

**Table 1 — `plants.csv` (Observational unit: 1 row = 1 plant)**

| plant_id | treatment | window_side |
| :--- | :--- | :--- |
| P1 | compost | south |
| P2 | control | south |
| P3 | compost | north |

**Table 2 — `measurements.csv` (Observational unit: 1 row = 1 daily height check)**

| plant_id | day | height_cm | note |
| :--- | :---: | :---: | :--- |
| P1 | 1 | 2.1 | |
| P1 | 7 | 8.4 | |
| P1 | 14 | 14.2 | slightly wilted |
| P2 | 1 | 2.0 | |
| P2 | 7 | NA | ruler lost |
| P2 | 14 | 10.5 | |
| P3 | 1 | 1.9 | |
| P3 | 7 | 7.6 | |
| P3 | 14 | 13.1 | |

Notice how clean that is! Every column holds **one** kind of information, every number column holds **pure numbers** (or `NA`), and you can immediately group by `treatment`, filter by `day == 14`, or plot `height_cm` versus `day` in one line!

#### Pause & Check Your Intuition #1

Your school counselor hands you this table of student test scores:

| Student | Math_Fall | Math_Spring | Science_Fall | Science_Spring |
| :--- | :---: | :---: | :---: | :---: |
| Maya | 84 | 90 | 88 | 91 |
| Leo | 76 | 82 | 80 | 85 |

Which Tidy Data rule is broken here, and what columns should the tidy version of this table have? How many rows will the tidy table have for these 2 students?

<details>
<summary>Check your thinking</summary>

**Rule broken:** Rule 1 (*Each variable forms a column*). The column headers `Math_Fall`, `Math_Spring`, `Science_Fall`, and `Science_Spring` actually hide **two variables**—`subject` (`math` / `science`) and `term` (`fall` / `spring`)—inside the column names!

**Tidy columns:** `student_id`, `subject`, `term`, `score`

**Row count:** $2\text{ students} \times 2\text{ subjects} \times 2\text{ terms} = 8\text{ rows}$ (1 row per student-subject-term score).

</details>

---

## 5.3 Data Dictionaries, Metadata & Naming Craft (Plus Famous Spreadsheet Disasters!)

*(~4 min read)*

Bad naming and undocumented units don't just annoy your teacher—they have literally crashed spacecraft and forced biologists to rename human genes.

### Disaster Story 1: The \$125 Million Unit Mix-Up (NASA, 1999)

In September 1999, NASA's **Mars Climate Orbiter**—a \$125 million spacecraft (part of a \$327.6 million mission)—approached Mars after a nine-month journey and burned up in the Martian atmosphere. What went wrong?

One engineering team's software exported thruster impulse values in **imperial units** (pound-force seconds, $\text{lbf}\cdot\text{s}$). NASA's navigation team expected **metric units** (newton-seconds, $\text{N}\cdot\text{s}$). Because $1\text{ lbf}\cdot\text{s} \approx 4.448\text{ N}\cdot\text{s}$, the thruster adjustments were off by more than a factor of 4! Nobody had baked the unit directly into the variable name or checked unit metadata at the boundary.

### Disaster Story 2: Excel Ate Our Human Genes!

For years, biologists opened gene tables in Microsoft Excel, saved them, and quietly corrupted their own discoveries. Why? Excel tries to be "helpful" by guessing whether text looks like a date. Human gene symbols like **`MARCH1`** (Membrane-Associated Ring-CH-Type Finger 1) and **`SEPT2`** (Septin 2) were silently auto-converted into calendar dates (`1-Mar` and `2-Sep`)!

A 2016 audit of published genetics papers found that **roughly 1 in 5** papers with Excel supplementary gene lists contained date-corrupted gene names. The problem was so stubborn that in 2020 the official Human Gene Nomenclature Committee actually **renamed** the genes (`MARCH1` $\rightarrow$ `MARCHF1`, `SEPT2` $\rightarrow$ `SEPTIN2`) just to survive Excel!

### Four Habits That Prevent Data Disasters

1. **Bake units straight into column names:** Write `height_cm`, `reaction_time_ms`, `mass_g`, or `temp_c`—NEVER ambiguous names like `height`, `time`, or `temp`. Use lowercase `snake_case` with no spaces or weird symbols (`plant_id`, not `Plant # / ID!`).
2. **Use ISO-8601 dates (`YYYY-MM-DD`):** What date is `04/05/2026`? In the United States, April 5. In the UK and much of the world, May 4! Writing **`2026-04-05`** is internationally unambiguous **and** sorts alphabetically in exact chronological order!
3. **Store data in plain UTF-8 CSV or TSV—not fragile formatted spreadsheets:** Plain comma-separated (`.csv`) or tab-separated (`.tsv`) text files in UTF-8 encoding can be read by any computer today or 50 years from now. Never rely on merged cells, hidden Excel formulas, or **cell background color** to encode meaning ("yellow cell = outlier" vanishes the second you export to CSV!). Add an explicit column like `quality_flag` (`ok`, `suspect`, `wilted`) instead.
4. **Always write a Data Dictionary (Codebook):** A small companion file (`data_dictionary.md` or `.csv`) that explains every column so no one ever has to guess what `trt = 2` means.

| column_name | data_type | units | allowed_values / range | missing_code | description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `plant_id` | string | none | `P1`–`P24` (unique) | none allowed | Unique identifier for each potted sprout |
| `measure_date` | date | ISO-8601 | `2026-04-01` to `2026-04-21` | none allowed | Calendar date measurement was recorded |
| `treatment` | category | none | `control`, `compost` | none allowed | Randomly assigned soil treatment |
| `height_cm` | float | cm | `0.0` to `40.0` | `NA` | Stem height from soil surface to highest tip |
| `quality_flag` | category | none | `ok`, `wilted`, `damaged` | none allowed | Visual condition noted before measuring |

> [!TIP]
> **The Six-Month Test:** Imagine opening your data folder six months from now after summer vacation. Without a Data Dictionary, will you remember whether `score_v2` was out of 20 or out of 100, or whether `group = 0` was control or treatment? Your closest collaborator is always *future you*—and future you doesn't answer emails!

---

## 5.4 Defensive Data Validation, Sanity Checks & Join Traps

*(~4 min read)*

Before an airplane takes off, pilots run a pre-flight checklist—even if they have flown that exact plane a thousand times. Before analyzing a dataset, empirical craftspeople run **defensive validation checks** to catch silent corruption early.

### The Four Core Sanity Checks

| Check Type | What You Test | Real Example Caught Immediately |
| :--- | :--- | :--- |
| **Range & Plausibility** | Do all numbers sit inside physically possible bounds? | A student's age typed as `-13` or `135`; a test percentage of `118%`; a plant shrinking from `14 cm` to `-2 cm`. |
| **Data-Type Check** | Is every numeric column actually numeric? | One cell typed as `"12.5 cm"` or `"approx 12"` turns an entire height column into text! |
| **Uniqueness & Primary Keys** | Does each entity ID appear **exactly once** in its master table? | `P7` entered twice in `plants.csv` will cause double-counting later! |
| **Timezones & DST Safety** | Are timestamps immune to clock jumps? | On Daylight Saving Time "fall-back" night, **1:30 AM happens twice**; on "spring-forward" night, **2:30 AM doesn't exist!** Fix: record **UTC** timestamps (`2026-11-01T06:30:00Z`) or simple `elapsed_min` since the experiment started. |

### Join Traps: Where Combining Tables Silently Wrecks Averages

Remember our tidy setup from Section 5.2 (`plants.csv` + `measurements.csv`)? Eventually you will **join** (merge) two tables on a shared key like `plant_id` or `student_id`. Joins are one of the sneakiest sources of invisible bugs in all of data science! Watch out for three classic traps:

1. **Whitespace & Capitalization Mismatches:**
   Suppose `fruits_prices.csv` lists `"Apple"` and `fruits_sales.csv` lists `"Apple "` (with an invisible trailing space!) or `"apple"`. To a human, they look identical. To a computer, `"Apple" != "Apple "`—so the match silently fails! **Fix:** Always trim whitespace and standardize letter case (e.g., all lowercase) on key columns before joining.

2. **Silently Dropped Unmatched Rows (Inner Join vs. Left Join):**
   Suppose `roster.csv` has **30 students**, and `quiz_scores.csv` has **27 students** (3 students were absent).
   - An **inner join** keeps *only* IDs present in both tables $\rightarrow$ your output shrinks to **27 rows**, silently erasing the 3 absent students!
   - A **left join** starting from `roster.csv` keeps all **30 students** and puts `NA` for the 3 missing scores—so you *see* who was absent!

3. **Many-to-Many Row Explosion (The Silent Double-Count!):**
   Let's trace a tiny worked example! Suppose you want to join `students.csv` with `quiz_scores.csv` on `student_id`.
   - Accidentally, `student_id = 104` (Sam) appears **2 times** in `students.csv` (say, once with homeroom `"7A"` and an old unremoved row with `"7B"`).
   - In `quiz_scores.csv`, Sam has **3 quiz rows** (`80, 90, 100`).
   - When you join on `student_id = 104`, the computer pairs **every** left row with **every** right row:
     $$2\text{ rows in students} \times 3\text{ rows in quizzes} = 6\text{ rows in the joined table!}$$
   - Sam's three scores (`80, 90, 100`) now appear **twice** (`80, 90, 100, 80, 90, 100`), secretly giving Sam **double weight** in the class average!

> [!WARNING]
> **The Golden Rule of Joins:** ALWAYS assert and check your **row count before and after every single join!** If joining a 30-row table with a lookup table suddenly produces 28 rows (silent drop) or 34 rows (row explosion), STOP immediately and hunt down the mismatched or duplicated key.

#### Pause & Check Your Intuition #2

You have `participants.csv` with **20 unique participant IDs** and `survey.csv` with **20 survey responses** (one per participant, or so you think!). You run an inner join on `participant_id`:
- **Scenario A:** The joined table comes back with **18 rows**.
- **Scenario B:** The joined table comes back with **24 rows**.

What most likely went wrong in Scenario A, and what most likely went wrong in Scenario B?

<details>
<summary>Check your thinking</summary>

- **Scenario A (18 rows — shrunk!):** Two participant IDs failed to match between the two tables! Common culprits: typos (`P04` vs. `P4`), trailing spaces (`"P12 "` vs. `"P12"`), uppercase/lowercase differences (`"p08"` vs. `"P08"`), or two participants never submitted a survey while two extra non-roster IDs did.
- **Scenario B (24 rows — exploded!):** Duplicate keys! At least one `participant_id` appears multiple times in `survey.csv` (for example, someone clicked "Submit" twice—or even worse, duplicates exist in *both* tables causing a many-to-many multiplication!). Always check key uniqueness before joining!

</details>

---

## 5.5 Missing Data Craft: Why Blank Is Never Zero & The 3 Missingness Mechanisms

*(~5 min read)*

In real-world experiments, values go missing all the time: a student is out sick, a rain gauge clogs, a survey respondent skips question 9, or a battery dies. How you represent and handle missing values can flip your entire conclusion upside down.

### Mistake 1: Typing `0` When Data Is Missing

**`0` is a real measurement.** Zero millimeters of rain means the sky was bone-dry. **`NA` (or `null`) means "we do not know."** Mixing them up wrecks your numbers!

Let's check the arithmetic on a 5-student math quiz:
- Four students took the test and scored: `80, 90, 85, 85`.
- The 5th student was home with the flu (`NA`).
- **Honest average of the 4 test-takers:**
  $$\bar{x}_{\text{honest}} = \frac{80 + 90 + 85 + 85}{4} = \frac{340}{4} = 85.0$$
- **What happens if someone fills the blank cell with `0`:**
  $$\bar{x}_{\text{broken}} = \frac{80 + 90 + 85 + 85 + 0}{5} = \frac{340}{5} = 68.0$$

One fake zero dragged the class average down by **17 full points**—making an `85` (solid B) look like a `68` (D+)!

### Mistake 2: Forgetting Sentinel Values (`-999`, `9999`)

Older weather stations and survey software couldn't leave numeric cells blank, so they stuffed in an "obviously impossible" code like **`-999`** or **`9999`** (called a **sentinel value**) to mean "sensor broken."

Now watch what happens if an analyst forgets to replace `-999` with `NA` before averaging 5 days of rainfall (`10, 12, 8, 10, -999` mm):
- **True average of the 4 working days:**
  $$\frac{10 + 12 + 8 + 10}{4} = \frac{40}{4} = 10.0\text{ mm}$$
- **Accidental average including `-999`:**
  $$\frac{10 + 12 + 8 + 10 + (-999)}{5} = \frac{-959}{5} = -191.8\text{ mm}$$

Congratulations—your spreadsheet just announced **negative 191.8 millimeters of rain**! Always convert sentinel values to explicit `NA` during your cleaning script!

### Why Is Data Missing? The 3 Missingness Mechanisms

Not all missing data is equally dangerous. Statistician **Donald Rubin** classified missing data into three mechanisms depending on *why* a value disappeared:

```mermaid
flowchart TD
    Q1["Why is the value missing?"] --> A["Pure random accident unrelated to anything"]
    Q1 --> B["Depends on OTHER variables we DID record"]
    Q1 --> C["Depends on the MISSING VALUE ITSELF"]
    A --> M1["MCAR (Missing Completely At Random) — Lower n, NO bias"]
    B --> M2["MAR (Missing At Random) — Fixable by adjusting for recorded variables"]
    C --> M3["MNAR (Missing Not At Random) — High danger of severe bias!"]
```

| Mechanism | Plain-English Meaning | Everyday Example | What Happens If You Just Drop Missing Rows? |
| :--- | :--- | :--- | :--- |
| **MCAR** *(Missing Completely At Random)* | Missingness is pure bad luck—completely unrelated to any variable, observed or unobserved. | Someone accidentally spills coffee on 3 randomly shuffled survey sheets out of 50. | **Unbiased**, just slightly noisier (smaller sample size $n$). |
| **MAR** *(Missing At Random)* | *(Tricky name!)* Missingness *is* systematic, **but fully explained by other variables you DID record.** | In a school sleep survey, 8th graders skip the "bedtime" question 40% of the time while 6th graders skip it only 5% of the time—and you recorded everyone's grade. | Overall naive average is skewed toward 6th graders, **but** you can rescue the truth by analyzing grades separately or weighting by grade! |
| **MNAR** *(Missing Not At Random)* | Missingness depends directly on the **hidden missing value itself**! | Students who scored below 50% feel embarrassed and leave the score blank; OR patients with the worst side effects drop out of a drug trial early. | **Severe bias!** Dropping missing rows hides the exact lowest scores or sickest patients—making the class or medicine look artificially amazing! (Notice how this mirrors **Survivorship** and **Non-Response Bias** from [Unit 4](unit-04-sampling-field-and-ethics.md)!) |

> [!WARNING]
> **Watch out for "mean imputation"!** Simply plugging the overall average into every missing cell feels tidy, but it creates fake "perfectly average" people, artificially shrinks your spread (Standard Deviation), and hides your true uncertainty. Even better habits: (1) prevent missingness during collection, (2) always report *how many* values were missing in *each group*, and (3) ask whether dropout could be **MNAR**!

#### Pause & Check Your Intuition #3

Classify each scenario as **MCAR**, **MAR**, or **MNAR**:
1. A digital luggage scale's battery randomly dies halfway through weighing a thoroughly shuffled stack of 40 backpacks.
2. A step-counter app's users frequently turn off tracking on days when they sit on the couch and barely walk.
3. At a library exit survey, morning visitors rushing to class skip the last two questions far more often than relaxed afternoon visitors, and the survey automatically timestamps every visitor's arrival hour.

<details>
<summary>Check your thinking</summary>

1. **MCAR:** Because the backpacks were randomly shuffled, which backpacks missed getting weighed has zero relationship to their weight or anything else.
2. **MNAR:** Whether a day's step count is missing depends directly on the unobserved step count itself (low-step days vanish!). Averaging only tracked days will heavily overestimate how active users really are.
3. **MAR:** Missingness isn't purely random—it depends on time of day—**but** time of day was recorded for every visitor! By checking morning and afternoon visitors separately (or adjusting for arrival hour), we can account for the missingness.

</details>

---

## 5.6 Outlier & Anomaly Craft: Garbage Typo or Nobel-Worthy Discovery?

*(~4 min read)*

Imagine you are scanning a column of 30 numbers and one value sticks out like a neon giraffe in a flock of sheep. What should you do? Hit Delete?

**WAIT!** Before you ever touch that Delete key, hear one of the most famous detective stories in modern science: **The 1985 Discovery of the Antarctic Ozone Hole.**

In the late 1970s and early 1980s, NASA's Nimbus-7 satellite carried an instrument called TOMS that measured Earth's protective ozone layer from space. Its automated data-processing software had a seemingly sensible rule: *"Any ozone reading below 180 Dobson Units is physically impossible—flag it as a sensor glitch and exclude it from automated maps."*

For years, every Antarctic spring, ozone levels really *were* plunging below 180 Dobson Units—and the automated outlier filter quietly swept those shocking readings aside! Meanwhile, three British Antarctic Survey scientists—Joe Farman, Brian Gardiner, and Jonathan Shanklin—using ground-based instruments at Halley Bay checked their raw measurements carefully, triple-checked that their instruments weren't broken, and published the bombshell discovery of the **Antarctic Ozone Hole** in *Nature* in 1985.

Here is the coolest twist—connecting straight back to **Section 5.1**: NASA had obeyed the Sacred Rule and kept the **untouched raw satellite archive**! As soon as the British team published, NASA scientists re-ran their code on the raw archive without the aggressive filter—and immediately saw the massive continent-sized ozone hole stretching back years! That verified discovery led directly to the 1987 **Montreal Protocol**, one of the greatest environmental success stories in human history.

### Every Outlier Has Exactly One of Three Causes

When you spot an unusual point, be a detective—never a censor. Ask which of these three buckets it belongs in:

| Cause | Example | Honest Empirical Action |
| :--- | :--- | :--- |
| **1. Data-Entry / Recording Typo** | Typing `1650` cm instead of `165.0` cm for a 7th grader's height (decimal slip). | Verify against the original paper notebook or timestamped log. Fix it **inside your cleaning script** with a written note explaining the evidence. |
| **2. Instrument / Sensor Glitch** | A digital thermometer falls onto a hot desk lamp during Trial 9 and logs `68°C` for room air, noted in the lab notebook. | Exclude **only** using an objective, documented rule (ideally decided *before* looking at the final comparison!). |
| **3. Genuine Extraordinary Phenomenon** | A real genetic variant, a record heatwave, a super-gliding paper airplane, or the Antarctic Ozone Hole! | **KEEP IT!** Do NOT erase reality just because it looks messy or ruins your straight line! |

### The 4-Step Outlier Craft Protocol

1. **Investigate first:** Inspect the raw log, equipment notes, and physical plausibility.
2. **Never delete "because it hurts my hypothesis":** Cherry-picking out inconvenient points is a form of scientific fraud (we'll see more on this in [Unit 7](unit-07-inference-pitfalls-and-stress-testing.md)).
3. **Log every exclusion rule objectively:** Write the exact rule in your cleaning script (`exclude if lab_flag == "equipment_dropped"`).
4. **Always run a Sensitivity Analysis:** Compute and report your result **WITH** the questionable outlier AND **WITHOUT** it!
   - If both give the same conclusion $\rightarrow$ your finding is rock-solid!
   - If removing a single point completely flips your answer $\rightarrow$ be honest and tell your readers that everything hinges on that one unusual observation!

> [!TIP]
> You will also meet **robust statistics** (like the **median** and **IQR**) in [Unit 6](unit-06-eda-and-honest-visualization.md)—smart mathematical summaries that naturally stay calm around outliers without deleting a single row of data!

---

## 5.7 Data Leakage & Split Hygiene: Never Peek at the Answer Key!

*(~4 min read)*

Suppose you want to know how well you actually understand algebra before Friday's big test. The night before, you accidentally find a copy of the exact test with every answer circled, memorize all 20 answers, and score **100%** on Friday. Did you master algebra? Of course not! The moment you face a fresh quiz next week, your score crashes to 55%.

In data science, machine learning, and predictive experiments, secretly peeking at your evaluation data is called **Data Leakage**—and it is the #1 reason models look "99% accurate" in a notebook and fail miserably in the real world.

To test a predictive model honestly, scientists split their dataset into a **Training Set** (the "practice workbook" used to build the model—say 80% of rows) and a **Test / Holdout Set** (the "locked final exam" untouched until the very end—say 20% of rows).

Watch out for **three sneaky forms of Data Leakage**:

### 1. Preprocessing Leakage (Scaling or Imputing *Before* Splitting)

Imagine you fill missing heights using the average height, or rescale scores using the mean and standard deviation. If you compute that mean and SD across **100% of the data first**, and *then* split into Train (80%) and Test (20%), information from the Test set has already leaked into your Training set!

```mermaid
flowchart TD
    subgraph Wrong["WRONG: Leaky Pipeline (Peeking at the Exam)"]
        W1["Full Dataset (100%)"] --> W2["Compute Mean/SD & Impute NAs on ALL 100%"]
        W2 --> W3["Split into Train (80%) & Test (20%)"]
        W3 --> W4["Inflated, Fake Test Score!"]
    end
    subgraph Right["RIGHT: Clean Split-First Pipeline"]
        R1["Full Dataset (100%)"] --> R2["Split FIRST: Train (80%) vs. Locked Test (20%)"]
        R2 --> R3["Learn Mean/SD & Imputation Rules on Train ONLY"]
        R3 --> R4["Apply Train Rules to Test Set"]
        R4 --> R5["Honest Real-World Test Score!"]
    end
```

### 2. Target Leakage (Including a Clue From the Future!)

Suppose a hospital builds a model to predict which incoming patients will develop pneumonia, and accidentally leaves a column called `prescribed_pneumonia_antibiotic` in the input features. The model hits 98% accuracy! Why? Because doctors only prescribe that antibiotic *after* diagnosing pneumonia! At admission time (when you actually need the prediction), that column doesn't exist yet.

### 3. Temporal (Time-Travel) Leakage

Suppose you want to predict tomorrow's cafeteria pizza demand using 60 days of daily sales. If you randomly shuffle all 60 days into an 80/20 split, your model gets to train on **Thursday's** sales to "predict" **Wednesday's** sales—literally peeking into the future! Whenever data unfolds over time, **split chronologically**: train on the past (Days 1–48), test on the future (Days 49–60).

> [!IMPORTANT]
> **The Holdout Lockbox Rule:** Decide your Train/Test split **first**, lock the Test set away immediately, and never compute a single average, fill a single missing value, or pick a single feature using information from inside the Test box!

#### Pause & Check Your Intuition #4

A student builds a model to predict on **Thursday evening** which of 120 middle-schoolers will pass Friday morning's science exam. The student's workflow uses these columns: `attendance_rate`, `homework_avg`, `signed_retest_slip_Monday`, and `quiz_zscore` (computed by subtracting the 120-student mean and dividing by the 120-student SD *before* doing an 80/20 Train/Test split).

Spot **two** separate Data Leakage bugs in this workflow!

<details>
<summary>Check your thinking</summary>

1. **Target Leakage:** `signed_retest_slip_Monday` only exists *after* Friday's exam is already graded (only students who failed receive a retest slip on Monday!). It cannot be known on Thursday evening when making a real prediction.
2. **Preprocessing Leakage:** Computing `quiz_zscore` using the mean and SD of all 120 students *before* splitting lets information from the 24 held-out Test students leak into the Training scaling! The student must split into 96 Train / 24 Test **first**, compute the mean and SD using only the 96 Train students, and apply those exact numbers to scale the 24 Test students.

</details>

---

## 5-Line Unit Recap

1. **Raw data is sacred and read-only:** never overwrite original files—build a traceable **provenance** pipeline from raw data $\rightarrow$ cleaning script/log $\rightarrow$ processed data.
2. **Make every dataset Tidy:** 1 variable per column, 1 observation per row, 1 observational unit per table—saved in plain UTF-8 CSV/TSV with units in column names (`height_cm`), ISO-8601 dates (`YYYY-MM-DD`), and a **Data Dictionary**.
3. **Validate defensively:** check ranges, data types, key uniqueness, timezones, and **always check row counts before and after every join** to catch silent drops and many-to-many row explosions.
4. **Respect missing data and outliers:** `NA` is never `0` (and scrub `-999` sentinels!); distinguish **MCAR, MAR, and MNAR**; and always investigate outliers before excluding—reporting sensitivity analyses **with and without** them.
5. **Prevent Data Leakage:** split Train vs. Test **before** scaling or imputing, remove post-outcome clues (target leakage), and split time-series data chronologically!

---

## Put It Into Practice

- **Hands-On Experiment:** Complete **Lab 5: Messy-to-Tidy Data Rescue** in [Ryan's Home & School Empirical Lab Kit](../reference/hands-on-experiments.md) — clean a real messy log with typos, `-999` sentinels, mixed units, and a suspect outlier without touching raw data!
- **Interactive Web Lab:** Open [the Interactive Lab](../interactive/index.html) and try **Lab 4: Chart Lie Detector & Simpson's Paradox Explorer** — toggle the **Outlier Drop** switch to see how removing a single observation can shift a story!
- **Mastery Workbook:** Test your skills on Unit 5 Concept Checks, the Tidy-Data Reshape drill, and the Tier 3 ML Benchmark Leak detective case in [the Mastery Workbook & Solutions](../reference/mastery-workbook-and-solutions.md).
- **Quick Reference:** Look up any term (provenance, tidy data, sentinel value, MCAR/MAR/MNAR, leakage) in [the Glossary & Cheat Sheet](../reference/glossary-and-cheat-sheet.md).

---

**Up Next $\rightarrow$** [Unit 6: Exploratory Data Analysis (EDA) & Honest Visualization](unit-06-eda-and-honest-visualization.md) — Now that your data is clean, tidy, and traceable, it's time to actually *see* it with your own eyes—before trusting a single summary statistic!
