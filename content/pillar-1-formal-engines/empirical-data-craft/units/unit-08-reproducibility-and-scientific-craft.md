# Unit 8: Reproducibility, Lab Notebooks, Replication & Scientific Craft

> **Part IV: From Data to Trustworthy Knowledge**
> **Where We Are:** [Course Roadmap](../00-START-HERE.md) · **Previous:** [Unit 7: Statistical Inference in Practice, Pitfalls & Stress-Testing](unit-07-inference-pitfalls-and-stress-testing.md) · **Reference:** [Glossary & Cheat Sheet](../reference/glossary-and-cheat-sheet.md) · **Hands-On:** [Interactive Web Lab](../interactive/index.html)
> **Estimated Reading Time:** ~25–30 minutes (7 bite-sized chunks — culminating in a full 8-unit Capstone Walkthrough!)

---

You now have almost the entire empiricist's toolkit. Yet there is one final superpower that separates a quick one-off classroom stunt from **real science**: *can another human — or Future-You six months from now — check your work, repeat your test, and trust what you found?*

In this final unit, you will learn the exact vocabulary of trustworthy evidence, uncover the detective story behind science's modern Replication Crisis, build a clean lab notebook and project folder like a real researcher, arm yourself with **Ryan's 10-Point Empirical Bullshit Detector**, and tie **all 8 units together** in a complete start-to-finish experiment!

---

## 8.1 The Turing Way $2 \times 2$ Matrix: Four Pillars of Trustworthy Results

People often toss around words like *"reproducible"* and *"replicable"* as if they meant the exact same thing — yet they test **completely different** aspects of truth!

Imagine baking your grandmother's famous chocolate-chip cookies:
1. If you use her **exact same bag of ingredients** and follow her **exact same recipe steps**, you should get the exact same cookies. That is **Reproducible**.
2. If your friend across town buys **brand-new ingredients** from their own grocery store and follows the **exact same recipe**, they should still get delicious, consistent cookies. That is **Replicable**.
3. If you use the **exact same ingredients** but bake them in a slightly different pan or convection oven (**a different reasonable method**), solid dough should still turn out great. That is **Robust**.
4. If a baker in high-altitude Colorado buys **local ingredients** AND **adapts the method** for thinner mountain air — and the cookies *still* come out awesome — the baking principle holds everywhere! That is **Generalizable**.

The open-science handbook **The Turing Way** organizes these four ideas into one crystal-clear $2 \times 2$ matrix:

| | **Same Data** | **Different (New) Data** |
| :--- | :--- | :--- |
| **Same Analysis / Method** | **Reproducible**<br>*(Same data + same code/steps $\rightarrow$ exact same numbers & charts)* | **Replicable**<br>*(New independent data + same protocol $\rightarrow$ consistent conclusion)* |
| **Different Reasonable Analysis / Method** | **Robust**<br>*(Same data + alternative cleaning/model $\rightarrow$ consistent conclusion)* | **Generalizable**<br>*(New data/population/context + new method $\rightarrow$ holds broadly!)* |

```mermaid
flowchart TD
    S["Original Scientific Finding"] --> D{"Using the SAME data?"}
    D -->|"Yes (Same Data)"| A1{"Using the SAME analysis?"}
    D -->|"No (New Data)"| A2{"Using the SAME protocol?"}
    A1 -->|"Yes"| R1["REPRODUCIBLE (Exact computational match)"]
    A1 -->|"No (Reasonable alternative)"| R2["ROBUST (Survives sensitivity checks)"]
    A2 -->|"Yes"| R3["REPLICABLE (Independent repeat agrees)"]
    A2 -->|"No (New context & method)"| R4["GENERALIZABLE (Broad scientific truth)"]
```

> [!IMPORTANT]
> **Reproducibility Is the Floor, Not the Ceiling!**
> If someone runs a buggy script on a biased spreadsheet and gets the exact same wrong answer twice, their mistake is 100% *reproducible* — yet still wrong! Reproducibility is the bare minimum so other people can **audit** your work; Robustness ([Unit 7](unit-07-inference-pitfalls-and-stress-testing.md)), Replicability, and Generalizability ([Unit 4](unit-04-sampling-field-and-ethics.md)) are what prove your discovery is actually true about the world.

#### Pause & Check Your Intuition #1
Match each scenario to **Reproducible**, **Replicable**, **Robust**, or **Generalizable**:
1. A scientist downloads Ryan's exact `scores.csv` and `analyze.py`, runs the script, and gets the identical $+3.50$ mean and exact same chart.
2. Ryan re-runs his own `scores.csv` using the **median** instead of the **mean** and dropping one outlier — the advantage still holds strong!
3. A seventh-grade class in Japan runs Ryan's exact flashcard protocol on 30 new students and finds a very similar memory boost.
4. College medical students in Canada test spaced repetition on anatomy diagrams instead of vocabulary words using a computer quiz instead of paper cards — and spacing *still* wins!

<details>
<summary>Check your thinking</summary>

1. **Reproducible** — same data + same analysis $\rightarrow$ exact same output.
2. **Robust** — same data + different reasonable analysis $\rightarrow$ consistent conclusion.
3. **Replicable** — brand-new data + same protocol $\rightarrow$ consistent conclusion.
4. **Generalizable** — new population, new subject matter, AND new method $\rightarrow$ the underlying principle holds broadly!

</details>

---

## 8.2 The Replication Crisis: A Modern Scientific Detective Story

Between 2011 and 2015, science ran a giant checkup on *itself* — and got a shocking diagnosis.

In a landmark project led by the **Open Science Collaboration (2015)**, hundreds of researchers teamed up to carefully repeat **100 famous psychology studies** originally published in top journals, using fresh participants and larger samples. Look at what happened:
- **97%** of the original studies had reported a "statistically significant" result ($p < 0.05$).
- Yet only **36%** of the replications reached $p < 0.05$, and on average the measured **effect size shrank to roughly half** of the original claim!

And psychology wasn't alone! Pharmaceutical labs trying to repeat landmark preclinical cancer-biology papers ran into similar trouble, and machine-learning researchers discovered that many hyped AI benchmarks vanished when data leakage ([Unit 5](unit-05-data-hygiene-and-tidy-craft.md)) or cherry-picked random seeds were fixed.

**Wait — did scientists suddenly turn evil?**
No! Almost nobody was faking data in a dark basement. Instead, the **Replication Crisis** was caused by **five interacting system bugs** — and because you finished Units 4–7, you already understand *every single one*:

1. **Publication Bias & the File-Drawer Effect** (named by psychologist Robert Rosenthal in 1979): Scientific journals loved exciting *"We found a breakthrough! ($p < 0.05$)"* stories and routinely rejected boring *"We tested it carefully and found nothing"* papers. Those null studies got stuffed into a forgotten desk drawer — the **File Drawer**!
   - **Worked Numbers:** Suppose **20 independent labs** test a completely useless "brain-boost" headband (true effect $= 0$). At $\alpha = 0.05$, on average $20 \times 0.05 = 1$ lab gets lucky purely by random chance ($p < 0.05$) and publishes a splashy paper (**"HEADBAND BOOSTS FOCUS!"**). The other **$19$ labs** get $p \ge 0.05$ and bury their results in the file drawer. Anyone reading the published journal sees **1 out of 1 papers ($100\%$!)** claiming the headband works — while **$95\%$ of the actual evidence** is invisible!
2. **Low Statistical Power & Winner's Curse ([Unit 4](unit-04-sampling-field-and-ethics.md)):** Small, noisy studies can only cross $p < 0.05$ when random luck happens to push their estimate *way* higher than reality (Type M exaggeration error). So when a bigger replication tests the same idea later, the inflated effect shrinks dramatically or disappears!
3. **$p$-Hacking & HARKing ([Unit 7](unit-07-inference-pitfalls-and-stress-testing.md)):** Unplanned wandering through the Garden of Forking Paths — peeking early, trying 15 subgroup splits, tweaking outlier rules — flooded journals with fragile false positives.
4. **Data Leakage & Silent Cleaning ([Unit 5](unit-05-data-hygiene-and-tidy-craft.md)):** Peeking at test splits or quietly deleting messy rows inflated performance on paper without working on new data.
5. **Missing Code, Data, and Materials:** For decades, papers didn't share their raw data or analysis scripts. When other scientists emailed to check a number, the spreadsheet was gone or the code no longer existed!

> [!WARNING]
> **Beware the Invisible File Drawer!** Never confuse *"Every published paper I found says YES!"* with *"Every experiment ever run said YES!"* When negative results stay locked in desk drawers, even pure random noise can look like 100% scientific consensus.

### The Plot Twist: How Science Fixed Its Own Craft
Here is the inspiring part: **the Replication Crisis is a success story of self-correction!** Over the past decade, the **Open Science Movement** upgraded experimental craft worldwide:
- Sharing **Open Data**, **Open Code**, and **Open Materials** by default so anyone can reproduce every number.
- Requiring **Pre-Registration** and **Registered Reports** (Section 8.3!) to shut down $p$-hacking and the File Drawer.
- Forming huge **Many-Labs Collaborations** where dozens of labs run the same well-powered experiment simultaneously around the globe.
- Treating careful **Replication Studies** and honest **Null Results** as valuable contributions instead of embarrassing failures!

> [!TIP]
> **Watch the File Drawer in Action!** Open the [Interactive Web Lab](../interactive/index.html) and launch **Lab 5: Replication & File-Drawer Simulator**. Dial down statistical power, turn up publication bias, and watch fake scientific "consensus" form right before your eyes — then watch how Open Science cures it!

---

## 8.3 Pre-Registration & Registered Reports: Calling Your Shot Before You Take It

According to baseball legend, Babe Ruth stepped up to home plate in the 1932 World Series, pointed straight at the distant center-field bleachers, and then crushed the very next pitch over that exact fence.

Notice why that moment became legendary: **he pointed BEFORE swinging.** Anyone can whack a ball randomly into left field and yell afterward, *"Yep, aimed right there!"*

In empirical research, calling your shot beforehand is called **Pre-Registration**. Before collecting (or inspecting!) your confirmatory data, you write down a short, time-stamped plan locking in five essentials:

| Pre-Registration Piece | What You Lock In Ahead of Time | Example (Flashcard Study) |
| :--- | :--- | :--- |
| **1. Sharp Hypothesis** | Your exact falsifiable prediction & direction ([Unit 1](unit-01-questions-and-operationalization.md)). | Spaced flashcards will beat cramming on 7-day vocabulary recall. |
| **2. Operational Metric** | Exact measurement tool, rubric, and units ([Unit 2](unit-02-measurement-error-and-uncertainty.md)). | Count of exact correct word meanings out of 20 (graded blind). |
| **3. Sample Size & Stopping Rule** | Exact target $n$ and when collection ends (defeats **Optional Stopping**!). | Recruit $n = 12$ classmates; stop at $12$ — zero peeking mid-study. |
| **4. Exclusion Criteria** | Objective rules for flagging broken trials *before* seeing outcomes (defeats **$p$-hacking**!). | Exclude a student only if absent on Day 7 or total study time differs by $> 2$ minutes. |
| **5. Primary Analysis Plan** | The exact main effect size, CI, and test (defeats **Forking Paths**!). | Paired mean difference (Spaced $-$ Cram), 95% CI, paired $t$-test & sign-flip permutation test. |

### Leveling Up: Registered Reports
What if journals judged studies purely on **how important the question is** and **how bulletproof the design is** — *before the results even exist*?

That is a **Registered Report**! Peer reviewers inspect and improve your Stage 1 plan (Question + Method + Power + Analysis). If the design is rock-solid, the journal promises **In-Principle Acceptance**: *no matter whether the final result is huge, tiny, or zero, we WILL publish it as long as you follow your plan faithfully!*

Think about how cleanly that solves TWO huge problems at once:
- Zero temptation to **$p$-hack** (you don't need $p < 0.05$ to get published!).
- Zero **File-Drawer Effect** (clean null results reach the public right alongside positive results!).

> [!IMPORTANT]
> **Pre-Registration Is a Plan, Not a Prison!**
> A common myth is that pre-registration bans creativity or stops you from reporting unexpected surprises. **Not true!** If you spot an awesome, unexpected pattern in your data, you should *absolutely* report it — you simply label it transparently as **"Exploratory Finding (not pre-registered)"** right below your pre-registered primary result!

#### Pause & Check Your Intuition #2
Ryan pre-registers an experiment testing whether standing vs. sitting affects typing speed. His pre-registered result shows almost no difference ($+0.4$ words/minute, 95% CI $[-1.2, +2.0]$). While exploring the data afterward, he notices that students who slept under 7 hours made twice as many typos in *both* conditions! What should Ryan do?
- **A)** Delete the sleep observation because it wasn't pre-registered.
- **B)** Secretly rewrite his pre-registration to claim he was testing sleep all along.
- **C)** Report the pre-registered standing-vs-sitting result first (even though it's null!), then share the sleep-and-typos pattern in a clearly labeled **"Exploratory Findings"** section as an idea for a future study.

<details>
<summary>Check your thinking</summary>

**C is 100% the gold standard!** Option A wastes a genuinely interesting scientific clue; Option B is HARKing (dishonest!). Option C gives readers the full truth: an honest confirmatory answer to your original question *plus* a clearly labeled exploratory lead for what to investigate next.

</details>

---

## 8.4 The Craft of the Lab Notebook & Reproducible Project Layout

Imagine opening a folder on your computer six months after finishing a school science project and finding this nightmare:

- `data.csv`
- `data_new.csv`
- `data_FIXED_final.csv`
- `data_FINAL_v3_ACTUALLY_FINAL_use_this_one.csv`
- `Untitled1.xlsx`

Which file has the raw measurements? Did you drop Student #4 in `v3` or `FIXED`? Were those heights in centimeters or inches?

Here is a universal law of research craft: **Your closest collaborator is Future-You six months from now — and Future-You has forgotten everything and doesn't answer emails!** Build every project so a smart stranger (or Future-You) can understand and re-run it from scratch in five minutes.

### Clean Reproducible Folder Architecture
Use this battle-tested layout for every experiment or data project you ever build:

```text
flashcard-memory-study/
├── README.md                     # Front door: goal, folder guide, how to run everything
├── docs/
│   ├── preregistration.md        # Time-stamped plan written BEFORE collecting data
│   └── lab-notebook.md           # Chronological journal: dates, setup, anomalies, decisions
├── data/
│   ├── raw/                      # SACRED & READ-ONLY! Never edit original files here!
│   │   └── 2026-12-12_trial01_raw.csv
│   └── processed/                # Tidy tables created ONLY by scripts from data/raw/
│       └── 2026-12-19_scores_tidy.csv
├── scripts/                      # Numbered, step-by-step cleaning & analysis code
│   ├── 01_clean_data.py
│   └── 02_analyze_results.py
├── notebooks/                    # Exploratory scratchpads & quick sanity plots
└── outputs/                      # Auto-generated charts, summary tables, final report
```

| Folder / File | The Golden Rule |
| :--- | :--- |
| **`README.md`** | Explains what the project tests, what every folder holds, and the exact commands to reproduce every number. |
| **`docs/`** | Holds your pre-registration, scoring rubric/SOP, data dictionary, and chronological lab notebook. |
| **`data/raw/`** | **Read-only vault** ([Unit 5](unit-05-data-hygiene-and-tidy-craft.md)). If you spill coffee or write a buggy script, raw data is still untouched! |
| **`data/processed/`** | Regenerable at any time by running `scripts/01_clean_data.py` on `data/raw/`. |
| **`scripts/`** | Clean, numbered scripts (`01_...`, `02_...`) that run top-to-bottom without hidden manual clicks. |
| **`notebooks/` & `outputs/`** | Keep messy exploration in `notebooks/`; save final charts and reports neatly in `outputs/`. |

### File Naming Hygiene (Three Simple Rules)
1. **Start with ISO-8601 dates (`YYYY-MM-DD`):** Name files `2026-12-12_trial01_raw.csv`, never `Dec12_trial.csv`. ISO dates automatically sort in true chronological order on every computer!
2. **No spaces or weird punctuation:** Use underscores or hyphens (`2026-12-19_scores_tidy.csv`) so scripts and terminals never choke on spaces.
3. **Ban `final_FINAL_v3_fixed` forever:** Use clean zero-padded versions (`v01`, `v02`) — or better yet, use Version Control!

### Four Computational Reproducibility Habits
1. **Version Control Mindset (Git as Video-Game Save-Points):** Think of Git commits like save-points before a boss battle. Each time you finish a clean milestone (*"Added blinding ID script"* or *"Added outlier sensitivity check"*), you save a dated snapshot with a short message. You can always look back at *what* changed, *when*, and *why* — and rewind safely if something breaks!
2. **Pin Random Seeds:** Whenever a script uses randomness (assigning randomized groups, shuffling a permutation test, or running a bootstrap), set an explicit seed like `random.seed(42)` at the top. Now anyone running your script tomorrow gets the *exact* same shuffle down to the last decimal!
3. **Record Software & Tool Versions:** Write down the exact tools you used (e.g., `Python 3.12.4`, `digital kitchen scale Model X (1 g resolution)`, `classroom timer v2.1`). Subtle updates can occasionally shift rounding or behavior.
4. **Write Self-Explanatory Lab Logs:** Every lab-notebook entry includes four quick bullets:
   - **Date & Time** (`2026-12-14 15:10`)
   - **Setup & Conditions** (room, temperature, instruments, calibration check)
   - **Anomalies Logged BEFORE Scoring** (*"Fire drill interrupted Student S09 for 4 minutes during Session 2 — flagged for sensitivity check"*)
   - **Exact Commands Run** (`python scripts/02_analyze_results.py --seed 42`)

#### Pause & Check Your Intuition #3
Spot **four reproducibility mistakes** in this student's project folder:
`My Science Project/` containing `raw data edited final v2.xlsx`, `plot_code.py` (uses `random.shuffle()` with no seed), `notes.txt` (empty), and a chart saved on the Desktop that was made by manually deleting two rows in Excel before plotting.

<details>
<summary>Check your thinking</summary>

1. **Edited raw data (`raw data edited final v2.xlsx`):** Violates the sacred Read-Only Raw Data rule AND uses spaces + `final v2` naming instead of `data/raw/YYYY-MM-DD_...csv`!
2. **Unpinned randomness:** Calling `random.shuffle()` without setting a fixed seed (`random.seed(...)`) means nobody can reproduce the exact same permutation/split result.
3. **Manual undocumented row deletion in Excel:** Invisible edits destroy provenance — cleaning/exclusions must happen inside a documented script (and be logged beforehand!).
4. **Empty `notes.txt` & scattered outputs:** No lab log, no data dictionary, no recorded tool versions, and outputs dumped on the Desktop instead of inside `outputs/` with a `README.md`.

</details>

---

## 8.5 Ryan's 10-Point Empirical Bullshit Detector (Evidence Audit Checklist)

Congratulations — you now know enough empirical craft to put on X-ray glasses whenever you see a bold headline, a TikTok health hack, a glowing product ad, a viral chart, or a formal scientific paper!

Keep this **10-Point Evidence Audit Checklist** in your pocket (and in the [Glossary & Cheat Sheet](../reference/glossary-and-cheat-sheet.md)):

| # | Question to Ask | Red Flag to Spot | Unit |
| :---: | :--- | :--- | :---: |
| **1** | **What is the exact operational metric?** | Fuzzy buzzwords (*"boosts brain energy!"*, *"makes skin glow!"*) with no clear, falsifiable measurement. | [Unit 1](unit-01-questions-and-operationalization.md) |
| **2** | **How reliable and calibrated was the measurement?** | Uncalibrated tools, fake precision (`4.38271 s` on a thumb stopwatch), or biased self-report questionnaires. | [Unit 2](unit-02-measurement-error-and-uncertainty.md) |
| **3** | **Compared to WHAT? Is there a fair control group?** | *"85% of users felt more focused!"* — with zero placebo or baseline control group to compare against. | [Unit 3](unit-03-experimental-design-core.md) |
| **4** | **Was it randomized & blinded — or could confounders/expectancy explain it?** | Observational correlation sold as causation (*"Coffee drinkers live longer!"*), or unblinded judges expecting a winner. | [Unit 3](unit-03-experimental-design-core.md) & [Unit 4](unit-04-sampling-field-and-ethics.md) |
| **5** | **Who was sampled — and who is missing?** | Tiny sample size, survivorship bias, angry-volunteer online polls, or claiming 12 college students represent all humans. | [Unit 4](unit-04-sampling-field-and-ethics.md) |
| **6** | **Is the data clean, tidy, and leak-free?** | Silent outlier deletions, missing values treated as `0`, or AI accuracy measured with train/test data leakage. | [Unit 5](unit-05-data-hygiene-and-tidy-craft.md) |
| **7** | **Does the chart show the whole honest distribution?** | Truncated y-axis exaggerating a 1% bump, cherry-picked dates, hidden data points, or ignored Simpson's Paradox subgroups. | [Unit 6](unit-06-eda-and-honest-visualization.md) |
| **8** | **Relative vs. Absolute size — and how wide is the uncertainty?** | *"DOUBLES your risk!"* (from $0.1\%$ to $0.2\%$), or a bare *"Statistically significant!"* with no effect size or 95% CI. | [Unit 7](unit-07-inference-pitfalls-and-stress-testing.md) |
| **9** | **Could this be $p$-hacking, peeking, multiple testing, or HARKing?** | 20 outcomes measured and only 1 lucky subgroup advertised; no pre-registration; suspiciously exact $p = 0.049$. | [Unit 7](unit-07-inference-pitfalls-and-stress-testing.md) & [Unit 8](unit-08-reproducibility-and-scientific-craft.md) |
| **10** | **Who funded it, what are the incentives, and has anyone replicated it?** | Company-funded single study with hidden data, potential file-drawer null trials, and zero independent replications. | [Unit 8](unit-08-reproducibility-and-scientific-craft.md) |

> [!TIP]
> **Be Skeptical, Never Cynical!**
> A cynic sneers *"Everything is fake!"* and learns nothing. A true scientist uses this checklist to **calibrate confidence** — asking *"How strong is this evidence, and what would make it even stronger?"* When a study passes all 10 checks, you have awesome reason to trust it!

#### Pause & Check Your Intuition #4
Run Ryan's 10-Point Detector on this real-sounding social-media ad:
> **"CLINICALLY PROVEN! TurboSleep Gummies BOOST MATH GRADES BY 100%! In a study funded by TurboSleep Inc., 10 volunteer students ate gummies before finals and felt 'way sharper' — and in an online survey of 500 buyers, the subgroup who also studied 3 extra hours doubled their chance of getting an A+ (from 1% to 2%, $p = 0.048$)!"**

Name at least **five** specific checklist red flags firing off here!

<details>
<summary>Check your thinking</summary>

Almost every alarm bell on the checklist is ringing!
- **#1 & #2 (Metric & Measurement):** *"Felt 'way sharper'"* is an unblinded, fuzzy self-report (Placebo + Expectancy!).
- **#3 & #4 (Control & Confounder):** Zero placebo control group! Plus *"the subgroup who also studied 3 extra hours"* is a gigantic **confounder** — the extra studying caused the grades, not the gummies!
- **#5 (Sampling):** Tiny $n = 10$ self-selected **volunteers** plus an unverified online buyer survey!
- **#8 (Relative vs. Absolute Risk):** *"BOOST BY 100% / doubled their chance"* hides that $1\% \rightarrow 2\%$ is only a **$+1$ percentage point** absolute change ($10$ extra students per $1{,}000$), with zero confidence interval shown!
- **#9 ($p$-Hacking / Subgroup Fishing):** Highlighting one convenient subgroup right at $p = 0.048$ screams Garden of Forking Paths!
- **#10 (Funding & Replication):** Funded by TurboSleep Inc. itself with zero independent replication!

</details>

---

## 8.6 Grand Capstone Walkthrough: From Curiosity to Reproducible Discovery

Now let's watch **all 8 units click together like clockwork** in one complete, realistic junior-high experiment from start to finish!

```mermaid
flowchart LR
    U1["1. Question & Metric (Unit 1)"] --> U2["2. Calibration & SOP (Unit 2)"]
    U2 --> U3["3. Crossover Design & Blinding (Unit 3)"]
    U3 --> U4["4. Power & Ethics (Unit 4)"]
    U4 --> U5["5. Raw Vault & Tidy CSV (Unit 5)"]
    U5 --> U6["6. Plot Every Point (Unit 6)"]
    U6 --> U7["7. Effect Size, CI & Stress-Test (Unit 7)"]
    U7 --> U8["8. Lab Log & Open Report (Unit 8)"]
```

### Stage 1 — Sharp Question & Operationalization ([Unit 1](unit-01-questions-and-operationalization.md))
- **Fuzzy curiosity:** *"Is cramming bad?"*
- **Sharp empirical question:** *"Holding total study time fixed at exactly 30 minutes, do three 10-minute spaced flashcard sessions (Days 1, 2, and 3) beat one single 30-minute cram session (Day 1) on 7-day vocabulary recall?"*
- **Operational metric:** Number of rare/unfamiliar vocabulary words translated accurately out of $20$ on an unannounced Day 7 quiz (ratio scale, $0$ to $20$).
- **Multiple working hypotheses:**
  - $H_1$: Spacing beats cramming (memory consolidation between days strengthens recall).
  - $H_0$: Equal total time ($30$ min vs. $30$ min) gives equal recall (zero difference).
  - $H_2$: Cramming beats spacing (unbroken deep focus works better than short 10-minute bursts).

### Stage 2 — Calibration, Reliability & SOP ([Unit 2](unit-02-measurement-error-and-uncertainty.md))
- Build **two difficulty-matched 20-word decks** (**Deck A** and **Deck B**) using uncommon English words (like *petrichor* or *apricity*) matched for syllable count and unfamiliarity.
- Write a crisp **Standard Operating Procedure (SOP)**: exact calibrated phone timer ($30\text{ min}$ total for both conditions), quiet study room, no extra review between Day 3 and Day 7, and a strict **scoring rubric** ($1 =$ exact core meaning, $0 =$ blank or wrong; two raters check 5 sample sheets together to confirm $>95\%$ inter-rater agreement!).

### Stage 3 — Clean Experimental Design, Blinding & Pilot ([Unit 3](unit-03-experimental-design-core.md))
- **Design:** **Randomized Within-Subjects Crossover Design (AB / BA counterbalanced)!**
  - Every student tries **BOTH** study methods — one on Deck A, the other on Deck B — so each student acts as their own control! That slashes student-to-student memory noise dramatically.
  - To defeat **order effects** and any tiny difference between Deck A and Deck B, flip a seeded randomizer (`seed = 42`) to assign half the students to **Order AB** (*Spaced = Deck A, Cram = Deck B*) and half to **Order BA** (*Cram = Deck A, Spaced = Deck B*).
- **Blinding:** Before Day 7 grading, a helper swaps each student's name and condition for a random 3-digit code (`ID-417`). Ryan grades every sheet **blind**, eliminating observer expectancy bias!
- **Mini-Pilot ($n = 2$ friends):** Catches two words on Deck B that friends already knew from a video game (ceiling effect risk!) — Ryan replaces those two words *before* the real study begins.

### Stage 4 — Sampling, Power & Ethics ([Unit 4](unit-04-sampling-field-and-ethics.md))
- **Sample & Power Plan:** Recruit **$n = 12$ volunteer seventh-grade classmates** ($6$ in Order AB, $6$ in Order BA). Because each student is paired with themselves, within-person SD of differences is typically modest (~$2$–$3$ words), giving solid power to detect a practically meaningful $+3$-word gain!
- **Ethics:** Informed student assent + teacher/parent permission; anonymous ID codes in all data files; zero impact on real school grades; everyone learns the honest results afterward!
- **External Validity Note:** Results speak directly to middle-schoolers memorizing vocabulary facts; generalizing to solving algebra proofs or high-school history essays will need future studies!

### Stage 5 — Data Hygiene & Tidy Craft ([Unit 5](unit-05-data-hygiene-and-tidy-craft.md))
- Lock the original unedited scores in `data/raw/2026-12-12_vocab_raw.csv` (**read-only!**).
- Script `scripts/01_clean_data.py` checks every validation rule: all scores are integers in $[0, 20]$, zero duplicate student IDs, missing absences coded as `NA` (never `0` — happily all $12$ students completed Day 7!), and saves the tidy paired table `data/processed/2026-12-19_scores_tidy.csv`.
- **Pre-scoring Lab-Log Note:** On Day 2, a surprise school fire drill paused Student `S09`'s second 10-minute Spaced session for 4 minutes. Ryan logs this in `docs/lab-notebook.md` **before** Day 7 grading and notes he will report results *both with and without `S09`*.

### Stage 6 — Exploratory Data Analysis & Honest Visuals ([Unit 6](unit-06-eda-and-honest-visualization.md))
Before computing a single $p$-value, inspect **every single student's raw paired scores**:

| Student ID | Order Group | Spaced Score (/20) | Cram Score (/20) | Paired Diff ($d = \text{Spaced} - \text{Cram}$) | Lab-Log Note |
| :---: | :---: | :---: | :---: | :---: | :--- |
| `S01` | AB | 16 | 12 | $+4$ | — |
| `S02` | AB | 15 | 11 | $+4$ | — |
| `S03` | AB | 18 | 12 | $+6$ | — |
| `S04` | AB | 13 | 14 | $-1$ | — |
| `S05` | AB | 15 | 11 | $+4$ | — |
| `S06` | AB | 17 | 13 | $+4$ | — |
| `S07` | BA | 16 | 13 | $+3$ | — |
| `S08` | BA | 19 | 12 | $+7$ | Largest individual gain |
| `S09` | BA | 12 | 12 | $0$ | Fire drill paused Session 2 (logged pre-scoring) |
| `S10` | BA | 16 | 13 | $+3$ | — |
| `S11` | BA | 14 | 10 | $+4$ | — |
| `S12` | BA | 15 | 11 | $+4$ | — |
| **Sum / Summary** | **6 AB, 6 BA** | **Sum $= 186$<br>Mean $= 15.50$** | **Sum $= 144$<br>Mean $= 12.00$** | **Sum $= +42$<br>Mean $= +3.50$ · Median $= +4.0$** | **10 of 12 gained; 1 tied; 1 dipped** |

Look what EDA reveals instantly:
- **Individual points tell a vivid story:** 10 out of 12 classmates recalled *more* words with spacing, 1 tied (`S09`, the fire-drill session!), and 1 did slightly better cramming (`S04`, $-1$).
- **Order-group / Simpson's Paradox check:**
  - Group AB mean difference: $\frac{4 + 4 + 6 - 1 + 4 + 4}{6} = \frac{21}{6} = +3.50$ words.
  - Group BA mean difference: $\frac{3 + 7 + 0 + 3 + 4 + 4}{6} = \frac{21}{6} = +3.50$ words.
  - Identical in *both* orders! No deck bias or order confounder!
- **Shape check:** Sorted differences are `-1, 0, 3, 3, 4, 4, 4, 4, 4, 4, 6, 7`. Mean ($+3.50$) and Median ($+4.0$) agree closely — no weird distortion hiding behind the average!

### Stage 7 — Inference, Effect Size & Stress-Testing ([Unit 7](unit-07-inference-pitfalls-and-stress-testing.md))
Now run the exact pre-registered calculations on the $n = 12$ paired differences:

1. **Raw Effect Size:** $\bar{d} = 15.50 - 12.00 = +3.50$ extra words recalled out of $20$ (an absolute jump of $+17.5$ percentage points!).
2. **Spread & Uncertainty of the Paired Differences:**
   - Sum of squared deviations from $\bar{d} = 3.50$: $(-4.5)^2 + (-3.5)^2 + (-0.5)^2 + (-0.5)^2 + 6(0.5)^2 + (2.5)^2 + (3.5)^2 = 53.0$.
   - Sample Standard Deviation: $s_d = \sqrt{\frac{53.0}{12 - 1}} = \sqrt{\frac{53.0}{11}} \approx 2.20$ words (exact $2.1950$).
   - Standard Error of the Mean Difference: $\text{SE}_d = \frac{s_d}{\sqrt{n}} = \frac{2.1950}{\sqrt{12}} \approx 0.63$ words (exact $0.6337$).
   - **Approximate 95% Confidence Interval ($\bar{d} \pm 2 \times \text{SE}_d$):** $3.50 \pm 2(0.6337) = [+2.23,\ +4.77]$ words. *(Using the exact $t$-multiplier for $\text{df} = 11$, $t_{0.975, 11} \approx 2.201$, gives an exact 95% CI of $[+2.11,\ +4.89]$ words — comfortably well above zero!)*
3. **Standardized Effect Size & Primary Test:**
   - Paired Cohen's $d_z = \frac{\bar{d}}{s_d} = \frac{3.50}{2.1950} \approx 1.59$ (a very large effect!).
   - Paired $t$-statistic: $t(11) = \frac{3.50}{0.6337} \approx 5.52$, two-sided $p = 0.00018 < 0.001$.
4. **Stress-Test 1 — Exact Sign-Flip Permutation Check (Zero Bell-Curve Assumptions!):**
   - If spacing had zero real effect, each student's difference would be just as likely positive as negative. Across all $2^{12} = 4{,}096$ possible random $+$ / $-$ sign flips of those 12 differences, only **$8$ out of $4{,}096$** produce a total as extreme as $|\text{sum}| \ge 42$, giving an exact two-sided permutation $p$-value of $p_{\text{perm}} = \frac{8}{4{,}096} \approx 0.0020$.
5. **Stress-Test 2 — Sensitivity Analysis (Does the Conclusion Survive Alternate Choices?):**
   - **Drop the single biggest gainer (`S08`, $+7$):** $n = 11$, sum $= 35$, Mean $= +3.18$ words, $s_d = 1.99$, $\text{SE} = 0.60$, approx 95% CI $[+1.98,\ +4.38]$ words. *Still huge and clearly positive!*
   - **Drop the fire-drill student (`S09`, $0$):** $n = 11$, sum $= 42$, Mean $= +3.82$ words, $s_d = 1.99$, $\text{SE} = 0.60$, approx 95% CI $[+2.62,\ +5.02]$ words. *Even stronger!*
   - **Use the Median instead of the Mean:** Median difference $= +4.0$ words. *Totally consistent!*

### Stage 8 — Pre-Registration, Lab Notebook & Reproducible Report (Unit 8!)
Finally, Ryan packages the entire project in the clean folder layout from Section 8.4 — with `docs/preregistration.md`, `docs/lab-notebook.md`, untouched `data/raw/`, seeded analysis scripts (`seed = 42`), and a crystal-clear one-page summary report:

> **Honest Conclusion:** *"In a pre-registered, counterbalanced, blind-graded crossover experiment with $n = 12$ seventh-graders, three 10-minute spaced flashcard sessions outperformed a single 30-minute cram session on 7-day vocabulary recall by **$+3.50$ words out of $20$** (approx. 95% CI $[+2.23, +4.77]$; exact $t$-based 95% CI $[+2.11, +4.89]$; paired $d_z = 1.59$; exact permutation $p = 0.0020$). Results were robust across both order groups, median analysis ($+4.0$ words), and sensitivity checks excluding the largest gainer ($+3.18$) or a pre-logged fire-drill trial ($+3.82$). **Limitation & Next Step:** This tested short-term vocabulary recall in one small classroom; we invite another class to **replicate** this protocol using our open materials and test whether it **generalizes** to math problem-solving!"*

Stop and admire that paragraph for a second. **That is real, world-class empirical science** — clear, humble, mathematically airtight, completely reproducible, and built with zero hand-waving!

---

## 8.7 5-Line Unit Recap & Your Empiricist Send-Off

1. **Know the Turing Way $2 \times 2$:** **Reproducible** (same data + same code), **Robust** (same data + different analysis), **Replicable** (new data + same protocol), and **Generalizable** (new data + new method/context).
2. **Understand why findings break:** Publication bias (the File-Drawer Effect), low power/Winner's Curse, $p$-hacking/HARKing, leakage, and missing materials fueled the Replication Crisis — and Open Science is fixing it.
3. **Call your shot beforehand:** Pre-registration locks in your hypothesis, metric, sample size, exclusions, and primary analysis — while still letting you share unexpected clues transparently as *Exploratory*.
4. **Build for Future-You:** Keep raw data read-only, organize clean project folders with ISO-8601 filenames, pin random seeds, track versions, and log anomalies *before* scoring.
5. **Carry X-ray vision everywhere:** Apply Ryan's 10-Point Empirical Bullshit Detector to stay constructively skeptical — and run every curiosity cleanly through the full 8-Unit empirical craft loop!

---

### You Did It, Ryan — All 8 Units Complete!
You now understand the entire discipline of **Empirical Data Craft & Experimental Practice** — not just as a pile of formulas, but as a living craft for turning messy reality into honest knowledge. Keep your skills razor-sharp here:
- **Play & Experiment:** Test **Lab 5: Replication & File-Drawer Simulator** and challenge yourself on the built-in **Mastery Quiz Trainer** in the [Interactive Web Lab](../interactive/index.html).
- **Run Real Investigations:** Complete **Lab 8: Your First Pre-Registered Reproducible Mini-Study** (and explore all 8 projects) in the [Hands-On Experiments Guide](../reference/hands-on-experiments.md).
- **Test Full Mastery:** Work through all problems and check your reasoning in the [Mastery Workbook & Solutions](../reference/mastery-workbook-and-solutions.md).
- **Quick Reference Anytime:** Bookmark the [Glossary & Cheat Sheet](../reference/glossary-and-cheat-sheet.md) or return to the [Course Roadmap](../00-START-HERE.md).
