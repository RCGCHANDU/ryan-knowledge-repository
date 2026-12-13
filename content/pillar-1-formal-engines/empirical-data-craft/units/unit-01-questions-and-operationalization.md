# Unit 1: Asking Sharp Empirical Questions & Operationalization

**Part I: Turning Reality Into Numbers** | Estimated reading time: ~20 minutes (6 short chunks)

> **Where We Are:** [Course Roadmap (`00-START-HERE.md`)](../00-START-HERE.md) | **Unit 1** | Next: [Unit 2: Measurement Craft, Error, Calibration & Uncertainty](unit-02-measurement-error-and-uncertainty.md)

Every great experiment is won or lost *before* you collect a single number. If your question is blurry—or if you measure the wrong stand-in—even a supercomputer cannot turn your data into a clear answer. In this unit, you will learn how empirical craftspeople sharpen vague curiosity into crisp, testable questions and honest measurements.

---

## 1. Empirical vs. Non-Empirical & Fuzzy Questions (~3 min)

Imagine two lunchtime debates:

1. *"Is chocolate ice cream better than vanilla?"*
2. *"Does music help you study?"*

Notice the hidden difference between them—and why *neither* one is ready for an experiment yet!

- **Non-empirical (value or taste) question:** *"Is chocolate better than vanilla?"* No thermometer, ruler, or stopwatch in the universe can settle pure personal preference. (You *could* turn it into an empirical question about people's preferences—*"Do more 7th graders at my school pick chocolate or vanilla when given a free scoop?"*—because now we can observe and count!)
- **Empirical question:** A question that can be answered by observing, counting, or measuring the real world.
- **Vague (fuzzy) empirical question:** *"Does music help you study?"* This *feels* scientific, yet it leaves four huge blanks: **Who** is studying? **What kind** of music (lyrics vs. instrumental lo-fi, loud vs. quiet) compared to **what** (silence)? **What** does "help" mean (memorizing vocabulary, solving algebra, or just feeling calmer)? And **when** do we check (right away or next week)?

Watch how a blurry curiosity transforms into a razor-sharp empirical question:

```mermaid
flowchart LR
    V["Fuzzy Curiosity: 'Does music help you study?'"] --> W["1. Population (Who?): 7th-grade students"]
    W --> C["2. Comparison (A vs. B): Instrumental lo-fi at 50 dB vs. silence"]
    C --> M["3. Outcome (How measured?): Score out of 20 vocab words"]
    M --> T["4. Timeframe: Recall tested 24 hours later"]
    T --> S["Sharp Empirical Question: Ready to test!"]
```

Let's sharpen three everyday curiosities side by side:

| Fuzzy Curiosity | Why It Is Untestable As Written | Sharp Empirical Question |
| :--- | :--- | :--- |
| "Does music help you study?" | Undefined music type, task, comparison, and meaning of "help." | "Among 7th graders studying 20 new vocabulary words for 10 minutes, does quiet instrumental lo-fi music (50 dB) produce higher 24-hour recall scores than silence?" |
| "Do heavier paper airplanes fly better?" | "Heavier" by how much? "Better" = farther, longer airtime, or straighter? | "Does adding one standard metal paperclip to the nose of a dart-fold paper airplane increase its mean horizontal flight distance (in meters) across 12 indoor throws?" |
| "Are energy drinks bad for sleep?" | Unclear amount, timing, comparison drink, and sleep measure. | "Does drinking 100 mg of caffeine at 4:00 PM increase the number of minutes it takes high-school volunteers to fall asleep that night compared to a caffeine-free drink?" |

> [!TIP]
> **The 4-Part Sharp Question Formula:** Before testing anything, check off **P-C-O-T**:
> **P**opulation (who/what?) + **C**omparison (A vs. B?) + **O**utcome (measured how?) + **T**imeframe/Context (when/where?).

### Pause & Check Your Intuition #1

Classify each question as **(A) Non-empirical**, **(B) Fuzzy empirical**, or **(C) Sharp empirical**—and sharpen any fuzzy one!

1. *"Should schools assign less homework because kids deserve more free time?"*
2. *"Do bigger water bottles make students drink more water?"*
3. *"Do tomato seedlings watered with 50 mL of tap water daily grow taller (in cm from soil surface to highest leaf tip) after 14 days than seedlings watered with 25 mL daily?"*

<details>
<summary>Check your thinking</summary>

1. **Non-empirical (value/policy question).** "Should" and "deserve" are value judgments. (An empirical piece *inside* it could test whether reducing homework by 30 minutes changes math test scores or average nightly sleep minutes.)
2. **Fuzzy empirical.** How much bigger? Compared to what? Over what time period? *Sharpened:* "Over 5 school days, do middle-schoolers carrying a 1-liter bottle consume more total milliliters of water during school hours than those carrying a 500 mL bottle?"
3. **Sharp empirical!** It specifies the subjects (tomato seedlings), comparison (50 mL vs. 25 mL daily), exact outcome (height in cm from soil to highest leaf tip), and timeframe (14 days).

</details>

---

## 2. Constructs vs. Operational Definitions — Making the Invisible Measurable (~3 min)

You cannot walk into a hardware store and buy a **Focus-O-Meter**, a **Plant Happiness Gauge**, or a **Fairness Ruler**. Ideas like *focus*, *fairness*, *plant vigor*, and *paper-airplane performance* are invisible concepts living in our minds.

- A **construct** is the abstract, real-world concept you truly care about (such as *focus*, *reading comprehension*, or *plant vigor*).
- An **operational definition** is the concrete, step-by-step measurement recipe you use to turn that construct into an observable number anyone could record the exact same way.

Here is the catch: **every construct can be operationalized in multiple ways, and different choices can pick different winners!**

| Invisible Construct | Operational Definition A | Operational Definition B | What Changes Between A and B? |
| :--- | :--- | :--- | :--- |
| **Paper-airplane performance** | Horizontal distance from launch line to first ground touch (in meters) | Time from release to ground touch ("hang time" in seconds) | A narrow dart wins **A**; a wide-winged glider wins **B**! |
| **Focus while studying** | Quiz score out of 20 after a 15-minute reading block | Number of times eyes leave the page during 15 minutes | **A** captures learning; **B** misses daydreaming while staring at a page. |
| **Plant vigor** | Stem height from soil to top tip after 14 days (in cm) | Total dry weight (biomass in grams) of leaves and stems after 14 days | A spindly, pale plant reaching for dim light can win **A** while losing **B**! |
| **Board-game fairness** | Difference in win rates between Player 1 and Player 2 over 200 matches | Percentage of players who rate the game 4+ out of 5 on "felt fair" | **A** measures objective symmetry; **B** measures perceived fairness. |

> [!IMPORTANT]
> **Operational definitions are not "right" or "wrong"—they are sharper or blurrier windows onto your construct.** Always state your operational definition openly so readers know *exactly* what your numbers actually represent.

---

## 3. Validity vs. Reliability — Measuring the Right Thing, Consistently (~4 min)

Suppose you invent a clever way to measure a classmate's *math ability*: you time how fast they can write the digit `8` twenty times, using an atomic clock accurate to 0.0001 s. If you test them Monday and Tuesday, you get almost the exact same time. Your measurement is wildly **consistent**—and completely **meaningless** for math ability!

That distinction splits measurement quality into two separate superpowers:

### Reliability = Consistency (Repeatability)
Does your measurement procedure give stable, repeatable results when nothing real has changed?

1. **Test-Retest Reliability:** Measuring the *same* person or object twice under the same conditions (e.g., Monday and Wednesday) gives closely matching numbers.
2. **Inter-Rater Reliability:** Two *different* judges scoring the same thing independently reach the same answer.
3. **Internal Consistency:** On a multi-question survey measuring one construct (say, 8 questions about *science confidence*), a student's answers align with each other instead of contradicting themselves randomly.

**Worked Mini-Example (Inter-Rater Reliability):**
Two judges independently grade 5 paper towels soaked in blue water as `Pass` (absorbs the full spill) or `Fail`:
- **Before writing an operational rubric:** Judges only agree on **2 out of 5** towels ($2 / 5 = 40\%$ agreement) because Judge 1 counts damp edges as a Fail while Judge 2 doesn't.
- **After writing a clear rule** (*"Pass = zero visible liquid puddle left on the plate after pressing the folded towel flat for 5 seconds"*): Judges agree on **5 out of 5** towels ($5 / 5 = 100\%$ agreement)!

### Validity = Measuring What You Actually Claim to Measure
Does your operational definition genuinely capture your target construct?

1. **Construct Validity:** Does the test truly measure the target concept—and not accidentally something else? *(If a math word problem uses obscure 12th-grade vocabulary, it might accidentally measure reading vocabulary instead of algebra!)*
2. **Content Validity:** Does the measurement cover the *whole* domain of the construct? *(A "World Geography Final" that only asks questions about Europe has poor content validity.)*
3. **Face Validity:** Does the measure at least *look* sensible on the surface? *(Asking "How many hours did you sleep?" has high face validity for sleep; asking your shoe size does not. Good sanity check, never enough by itself!)*
4. **Criterion Validity:** Does your score agree with a trusted real-world benchmark or future outcome? *(Do scores on a driving simulator predict fewer real-world parking mistakes?)*

```mermaid
flowchart TD
    M["Any Measurement Procedure"] --> R{"Reliable? (Consistent & Repeatable)"}
    R -->|"No (Noisy / Chaotic)"| LL["Low Reliability: Cannot be trusted (even if aimed right)"]
    R -->|"Yes (Steady & Repeatable)"| V{"Valid? (Measures the True Construct)"}
    V -->|"No (Wrong Target)"| HL["High Reliability, Low Validity: Consistently WRONG!"]
    V -->|"Yes (Right Target)"| HH["High Reliability + High Validity: Gold Standard!"]
```

> [!WARNING]
> **Reliability never guarantees validity!** A bathroom scale that always reads 5 kg too high—or a stopwatch timing how fast you write the digit `8` to measure "math genius"—is super reliable and completely off target. However, *terrible* reliability destroys validity: if your tool spits out random noise, it cannot accurately track anything.

### Pause & Check Your Intuition #2

A coach wants to measure "basketball skill" during tryouts, so she lines players up against a wall and measures each player's **height in centimeters** using a sturdy metal tape measure.

1. Is this measurement **high or low reliability**?
2. Is it **high or low construct validity** for basketball skill? Why?

<details>
<summary>Check your thinking</summary>

1. **Very high reliability!** Measure the same player twice (test-retest) or have two coaches measure them (inter-rater), and you will get nearly identical numbers within a millimeter or two.
2. **Low construct validity** for *basketball skill*. While height can be helpful in basketball, it completely misses dribbling, shooting accuracy, passing vision, defense, and teamwork. You are measuring *height* super reliably, not *skill*!

</details>

---

## 4. Proxy Metrics & Goodhart's Law — When Measures Get Gamed (~4 min)

Because constructs like *learning*, *viewer satisfaction*, or *public safety* are hard to measure directly, organizations pick an easy-to-count stand-in called a **proxy metric**.

Proxy metrics work great—right up until someone attaches a reward or punishment to them! Then one of the most famous laws in empirical craft kicks in:

> **Goodhart's Law:** *"When a measure becomes a target, it ceases to be a good measure."*
> *(Named after economist Charles Goodhart, phrased crisply by anthropologist Marilyn Strathern.)*

### Three Classic Ways Goodhart's Law Strikes

1. **The Cobra Effect (Historical Legend):** During colonial rule in Delhi, officials worried about venomous cobras and offered a cash bounty for every dead cobra turned in. At first, dead cobras poured in—victory! Then enterprising locals started *breeding* cobras in cages just to collect the bounty. When officials caught on and canceled the program, breeders released their now-worthless snakes—leaving the city with *more* cobras than before!
2. **Clickbait on Video Platforms:** Early platforms used **clicks** as a proxy for *viewer enjoyment*. Creators quickly realized that shocking, misleading thumbnails earned tons of clicks—even if viewers closed the video in annoyance 5 seconds later!
3. **Teaching to the Test:** When schools are judged solely by multiple-choice scores as a proxy for *deep understanding*, classes get pressured to drill test-taking shortcuts instead of teaching genuine thinking.

### Worked Small-Number Example: The Pizza Reading Contest

A middle school offers a pizza party to whichever homeroom reads the **"most books"** in one month (proxy for *reading growth*).

- **Class A** reads 4 thick novels of 300 pages each:

$$4 \times 300 = 1200 \text{ (total pages)}$$

- **Class B** notices the rule only counts *number of books*, so they blast through 25 tiny 12-page picture books:

$$25 \times 12 = 300 \text{ (total pages)}$$

Class B crushes the proxy metric (25 books vs. 4 books—over 6 times higher!) while reading only **one-quarter** as many pages ($300 / 1200 = 0.25$, or 25%).

> [!TIP]
> **How empirical craftspeople fight Goodhart's Law:** Never rely on one lone proxy metric when stakes are high. Pair your primary metric with a **guardrail metric** that catches gaming—like tracking *watch-time completion* alongside clicks, or *pages read + short summary* alongside book count!

### Pause & Check Your Intuition #3

A tech-support company wants to measure "helpful, efficient customer service," so it gives bonuses to support agents whose average phone call lasts **under 2 minutes**.

Predict how Goodhart's Law will break this metric, and invent **one guardrail metric** to defend against it.

<details>
<summary>Check your thinking</summary>

**How it breaks:** Agents start rushing callers off the phone, giving half-baked answers, or even "accidentally" hanging up at 1 minute 50 seconds so their average call time looks amazing—while angry customers have to call back three times!

**Good guardrail metrics:** Track **first-call resolution rate** (did the same customer have to call back within 7 days?) or a quick **post-call problem-solved rating**. Now hanging up early destroys the guardrail score!

</details>

---

## 5. Levels of Measurement (NOIR) — Why Not All Numbers Obey the Same Math (~4 min)

Suppose a basketball team has jerseys `#12` and `#24`. Is player `#24` "twice as much player" as `#12`? Of course not—and averaging their jersey numbers to get `#18` is total nonsense!

Now try a sneakier one: **Is a 20 °C spring afternoon "twice as hot" as a 10 °C chilly morning?**

Think before answering! Convert both temperatures to Fahrenheit:
- 10 °C = 50 °F
- 20 °C = 68 °F

Suddenly 68 is nowhere near twice 50! Convert to **Kelvin** (where 0 K truly means zero thermal motion—absolute zero):
- 10 °C = 283.15 K
- 20 °C = 293.15 K
- Ratio: $293.15 / 283.15 \approx 1.035$ — only about **3.5%** more thermal energy, NOT 100% more (double)!

Why did the ratio break in Celsius? Because **0 °C is an arbitrary bookmark** (where water happens to freeze), not a true "zero heat"!

Psychologist Stanley Smith Stevens organized all measurements into a four-rung ladder remembered by the acronym **NOIR** (*Nominal, Ordinal, Interval, Ratio*). Each rung keeps everything below it and unlocks one new mathematical superpower:

```mermaid
flowchart LR
    N["N: Nominal (Labels only — equal or not)"] --> O["O: Ordinal (+ Order / Rank)"]
    O --> I["I: Interval (+ Equal Spacing between steps)"]
    I --> R["R: Ratio (+ True Zero meaning 'none')"]
```

| Level | Core Property | Everyday Examples | Allowed Math | Classic Trap to Avoid |
| :--- | :--- | :--- | :--- | :--- |
| **Nominal** | Categories/names only (no rank) | Eye color, jersey numbers, fertilizer type (`A`, `B`, `C`), zip codes | Counts, percentages, mode (most frequent) | Averaging numeric codes (e.g., `1=Dog, 2=Cat, 3=Bird` for 4 dogs, 4 cats, 2 birds gives $(4 \times 1 + 4 \times 2 + 2 \times 3) / 10 = 1.8$ — "average pet = 1.8"!) |
| **Ordinal** | Ordered ranks, **unequal gaps** | 1st / 2nd / 3rd in a race, 1–5 star ratings, Mild / Medium / Hot | Median, percentiles, rank comparisons | Assuming gap from 1st to 2nd equals gap from 2nd to 3rd |
| **Interval** | Equal step sizes, **no true zero** | Celsius & Fahrenheit temperature, calendar years (`1000` vs. `2000`), IQ/SAT scores | Everything above + addition, subtraction, mean, SD | Saying "20 °C is twice as hot as 10 °C" |
| **Ratio** | Equal steps **and true zero** (`0` = none exists) | Flight distance (m), reaction time (ms), plant height (cm), Kelvin (K), quiz count | Everything above + **ratios** ("twice as far", "half as long") | Confusing a coded `0` (meaning "missing") with a real zero! |

**Worked Ordinal Gap Check (Why Ranks Hide Distance):**
In a 100-meter sprint:
- **1st place:** 12.0 s
- **2nd place:** 12.1 s
- **3rd place:** 18.5 s

On the **ordinal** rank scale, the gap from 1st to 2nd is 1 rank, and the gap from 2nd to 3rd is also 1 rank. On the **ratio** time scale, those gaps are $12.1 - 12.0 = 0.1$ s vs. $18.5 - 12.1 = 6.4$ s—**64 times wider** ($6.4 / 0.1 = 64$)!

> [!WARNING]
> **Digits do not automatically mean math!** Spreadsheets happily average zip codes (`90210`), jersey numbers, or Likert survey codes (`1 = Strongly Disagree` to `5 = Strongly Agree`) without warning you. Always check the NOIR level *before* computing an average or ratio.

---

## 6. Falsifiability, Multiple Working Hypotheses & Calling Your Shot (~4 min)

Suppose a friend declares: *"There is an invisible, silent, weightless dragon in my garage that gives off zero heat and phases right through every sensor."*

Sounds fun—until you ask: *"What observation could possibly prove there is NO dragon?"* If the answer is *"Nothing!"*, then the claim has stepped outside empirical science.

- **Falsifiability** (philosopher Karl Popper): A testable empirical claim must stick its neck out and specify **what evidence would prove it wrong**. If *every* possible experimental result can be spun as "See, my idea still works!", you are no longer testing reality.

Now watch a second, subtler mental trap: **falling in love with ONE favorite explanation.**

In 1890, geologist **T. C. Chamberlin** warned scientists about what happens when you adopt a single "pet hypothesis" like a favorite child: you unconsciously look for confirming evidence and explain away awkward clues. His antidote is called the **Method of Multiple Working Hypotheses**:

> Instead of defending *one* pet theory, act like a fair parent to **3 or 4 competing explanations at once**, and ask: *"What specific observation would separate them?"*

```mermaid
flowchart TD
    P["Observation: Group B's plants grew 4 cm taller"] --> T1["Trap: Single Pet Hypothesis"]
    T1 --> E1["'My new fertilizer is amazing!' (Ignores sunlight & water)"]
    P --> T2["Craft: Multiple Working Hypotheses"]
    T2 --> H1["H1: Fertilizer nutrients caused growth"]
    T2 --> H2["H2: Extra water mixed with fertilizer helped"]
    T2 --> H3["H3: Group B sat closer to the sunny window"]
    H1 --> D["Write Competing Predictions BEFORE Testing"]
    H2 --> D
    H3 --> D
    D --> X["Run a Decisive Test That Separates H1, H2, and H3"]
```

### Calling Your Shot BEFORE Collecting Data

Once you have competing hypotheses, **write down their exact predictions BEFORE you look at the data!** Look at how crisp this Prediction Matrix makes your next experiment:

| Competing Hypothesis | Prediction if We Give Both Groups Equal Water & Swap Window Spots |
| :--- | :--- |
| **H1 (Fertilizer works)** | Fertilized plants *still* grow taller than unfertilized plants. |
| **H2 (It was just extra water)** | Growth gap disappears once both groups get equal water. |
| **H3 (It was just the sunny window)** | Whichever group sits in the sunny spot wins, regardless of fertilizer! |

Writing predictions beforehand stops our sneaky human brain from saying afterward, *"Oh yeah, I totally expected that!"* (a trap you will learn to fight formally with **Pre-Registration** in [Unit 8](unit-08-reproducibility-and-scientific-craft.md)).

### Pause & Check Your Intuition #4

A soccer player insists: *"My lucky green socks make my team win! Whenever we win, that proves the socks work. Whenever we lose, it just proves the referee was unfair or the luck needed recharging."*

1. Why does this claim fail **falsifiability**?
2. Rewrite the curiosity about the socks into a **falsifiable** question with at least **two competing working hypotheses** if the player really *does* score more goals while wearing them.

<details>
<summary>Check your thinking</summary>

1. **Unfalsifiable:** Because both winning *and* losing are interpreted in a way that protects the claim, *no possible match outcome* could ever disprove the socks' magic.
2. **Falsifiable rewrite:** *"Across 20 penalty-kick sessions of 10 shots each (alternating green socks vs. plain white socks), do I score a higher percentage of goals wearing green socks?"*
   **Competing working hypotheses (if green socks actually win):**
   - **H1 (Confidence / Placebo boost):** Believing in the socks makes the player feel calmer and shoot more steadily.
   - **H2 (Physical grip / fit):** The green socks fit tighter inside the cleats and prevent slipping!
   - **H3 (Chance / Noise):** A tiny short-term streak happened purely by random luck (testable with more trials!).

</details>

---

## 5-Line Unit Recap

1. **Sharpen before testing:** Turn fuzzy curiosity into a sharp empirical question using **P-C-O-T** (Population, Comparison, Outcome, Timeframe).
2. **Operationalize openly:** Invisible **constructs** (focus, vigor, fairness) require concrete **operational definitions**, and different definitions can crown different winners.
3. **Consistency ≠ truth:** **Reliability** means steady repeatability; **validity** means measuring what you truly claim to measure—you need both.
4. **Watch out for Goodhart & NOIR:** Proxies get gamed when turned into high-stakes targets (**Goodhart's Law**), and a measurement's **NOIR** level dictates which math is legal.
5. **Stick your neck out fairly:** Keep claims **falsifiable**, juggle **Multiple Working Hypotheses**, and write down competing predictions *before* collecting data.

---

## Put Unit 1 Into Action

- **Hands-On Experiment (15–20 min):** Try **Lab 1: The Operationalization Challenge** in [Ryan's Home & School Empirical Lab Kit](../reference/hands-on-experiments.md) to build two competing definitions of a real-world trait and test inter-rater reliability!
- **Workbook Drills:** Tackle the Unit 1 Concept Checks and NOIR Scale Drill in the [Mastery Workbook & Solutions](../reference/mastery-workbook-and-solutions.md).
- **Quick Reference:** Bookmark the [Glossary & Decision Cheat Sheets](../reference/glossary-and-cheat-sheet.md) for instant lookups on Validity, Reliability, and NOIR scales.
- **Interactive App:** Try the Unit 1 questions inside the [Interactive Course Reader & Quiz Trainer](../interactive/index.html).

---

### Up Next

Now that you know how to ask a sharp question and define what to measure, a surprising reality awaits: **every single measurement you will ever take in the real world is slightly wrong.** Ready to learn how scientists measure error itself and tame uncertainty?

Continue to **[Unit 2: Measurement Craft, Error, Calibration & Uncertainty](unit-02-measurement-error-and-uncertainty.md)**.
