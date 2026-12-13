# 🧪 Ryan's Home & School Empirical Lab Kit

> **8 safe, zero-cost labs, one for each unit.** Each one turns a big idea from the course into something you can **see, touch, and measure** in 15–30 minutes, using stuff already lying around your house or classroom.

**Quick links:** [🏠 Start Here](../00-START-HERE.md) · [📖 Glossary & Cheat Sheets](glossary-and-cheat-sheet.md) · [🏋️ Mastery Workbook](mastery-workbook-and-solutions.md) · [💻 Interactive Web Lab](../interactive/index.html)

> [!IMPORTANT]
> **Safety first, always.**
> - No stoves, sharp knives, chemicals, or climbing on chairs or ladders. Ask an adult before any food or drink lab.
> - Only use foods that every taster already knows are safe for them (**check allergies!**).
> - Scissors are fine. Use them carefully and away from faces.
> - If anything feels unsafe, stop. Good science is never worth an injury.

---

## How Every Lab Works

Every lab follows the same 7-part rhythm, so you always know what comes next:

| Section | What it gives you |
|---|---|
| 🎯 **Goal** | The one big idea you're about to prove to yourself |
| 🧰 **Materials** | Safe household items only |
| ⏱️ **Time** | 15–30 minutes |
| 📋 **Protocol** | Numbered steps. Follow them like a recipe (that's your SOP!) |
| 📊 **Data Table** | A printable template. Copy it into your notebook or print the page |
| 🔍 **Analysis Guide** | Exactly what to calculate or sketch, with a worked example |
| 💡 **What This Proves** | The debrief: what you just discovered and why scientists care |

> [!TIP]
> Keep **one notebook** for all 8 labs. Write the date at the top of every entry, never erase (just cross out with a single line), and write down surprises. By Lab 8 you'll have a real scientist's lab notebook.

| Lab | Unit | Title | Time |
|---|---|---|---|
| [Lab 1](#lab-1-the-operationalization-challenge) | [Unit 1](../units/unit-01-questions-and-operationalization.md) | The Operationalization Challenge | 25 min |
| [Lab 2](#lab-2-ruler-drop-reaction-time--the-1sqrtn-law) | [Unit 2](../units/unit-02-measurement-error-and-uncertainty.md) | Ruler-Drop Reaction Time & the $1/\sqrt{n}$ Law | 25 min |
| [Lab 3](#lab-3-the-2x2-paper-helicopter-factorial-lab) | [Unit 3](../units/unit-03-experimental-design-core.md) | The 2 × 2 Paper Helicopter Factorial Lab | 30 min |
| [Lab 4](#lab-4-the-blind-taste-test--jar-sampling-audit) | [Unit 4](../units/unit-04-sampling-field-and-ethics.md) | The Blind Taste Test & Jar-Sampling Audit | 30 min |
| [Lab 5](#lab-5-messy-to-tidy-data-rescue) | [Unit 5](../units/unit-05-data-hygiene-and-tidy-craft.md) | Messy-to-Tidy Data Rescue | 25 min |
| [Lab 6](#lab-6-chart-lie-detector--regression-to-the-mean-dice-lab) | [Unit 6](../units/unit-06-eda-and-honest-visualization.md) | Chart Lie Detector & Regression-to-the-Mean Dice Lab | 25 min |
| [Lab 7](#lab-7-the-coin-flip-optional-stopping-trap--permutation-shuffle) | [Unit 7](../units/unit-07-inference-pitfalls-and-stress-testing.md) | The Coin-Flip Optional-Stopping Trap & Permutation Shuffle | 30 min |
| [Lab 8](#lab-8-your-first-pre-registered-reproducible-mini-study) | [Unit 8](../units/unit-08-reproducibility-and-scientific-craft.md) | Your First Pre-Registered Reproducible Mini-Study | 30 min (plan) + study |

---

## Lab 1: The Operationalization Challenge

*Pairs with [Unit 1: Asking Sharp Empirical Questions & Operationalization](../units/unit-01-questions-and-operationalization.md)*

### 🎯 Goal

Discover that **"Which paper towel is most absorbent?"** has no answer until you decide **exactly how to measure "absorbent"**, and that two reasonable recipes can disagree! You'll also test whether **eyeball ratings** are reliable between two people.

### 🧰 Materials

- 3 different paper towels or napkins (different brands, or paper towel vs. napkin vs. tissue), labeled **X, Y, Z**
- A ruler, scissors, and a pen
- A glass or bowl of water (a drop of food coloring makes it easier to see, but it's optional)
- A measuring cup or a kitchen medicine syringe/dosing cup with mL markings (or a tablespoon and a teaspoon)
- A plate or tray to catch drips
- A friend or family member as **Rater 2**

*(Alternative version: "Bounciest Ball" with 3 balls. Method A = bounce height from a 1 m drop. Method B = number of bounces before it stops. Same logic!)*

### ⏱️ Time: ~25 minutes

### 📋 Step-by-Step Protocol

**Part 1: Eyeball ratings (inter-rater reliability), 5 min**

1. Before any water touches anything, you and Rater 2 **separately** (no talking, no peeking at each other's paper) look at and feel each towel.
2. Each of you rates each towel's "absorbency" from **1 (terrible) to 5 (amazing)**. Write the ratings down privately.

**Part 2: Two competing operational definitions, 15 min**

3. Cut **two pieces from each towel**: a **10 cm × 10 cm square** (for Method A) and a **2 cm × 15 cm strip** (for Method B).
4. **Method A: "Water Held" (mL)**
   - Hold the square by one corner and dunk it fully in water for **10 seconds**.
   - Lift it out and let it drip for **10 seconds** (count "one-Mississippi…").
   - Squeeze it out completely into the empty measuring cup and read the mL (or count tablespoons/teaspoons).
5. **Method B: "Wicking Height" (mm)**
   - Hold the strip vertically so that **only the bottom 1 cm** touches the water surface.
   - Wait **60 seconds**, then measure (in mm) how far the wet line climbed above the water surface.
6. Do **2 trials** of each method for each towel (cut fresh pieces each time).

**Part 3: Measurement agreement, 5 min**

7. Have Rater 2 **independently** read one Method B wet line for each towel (without seeing your number). Compare the two readings.

### 📊 Printable Data Table Template

**Table 1A: Eyeball ratings (fill in separately!)**

| Towel | Rater 1 (1–5) | Rater 2 (1–5) | Agree exactly? (Y/N) | Within 1 point? (Y/N) |
|---|---|---|---|---|
| X | | | | |
| Y | | | | |
| Z | | | | |

**Table 1B: Measured absorbency**

| Towel | Method A trial 1 (mL) | Method A trial 2 (mL) | Method A mean (mL) | Method B trial 1 (mm) | Method B trial 2 (mm) | Method B mean (mm) | Rater 2's Method B reading (mm) |
|---|---|---|---|---|---|---|---|
| X | | | | | | | |
| Y | | | | | | | |
| Z | | | | | | | |

**Table 1C: Rankings (1 = best)**

| Towel | Rank by eyeball (Rater 1) | Rank by Method A | Rank by Method B |
|---|---|---|---|
| X | | | |
| Y | | | |
| Z | | | |

### 🔍 Analysis Guide

1. **Percent agreement** for eyeball ratings:
$$
\text{percent agreement} = \frac{\text{number of towels where you agree exactly}}{\text{number of towels}} \times 100\%
$$
   *Example:* you agree exactly on 1 of 3 towels → $1/3 \times 100\% \approx 33\%$. If you agree "within 1 point" on all 3, that's 100% loose agreement.
2. **Do Method A and Method B crown the same winner?** Compare the ranks in Table 1C. Often they **don't**: a thick, fluffy towel may *hold* the most water (Method A), while a thin one *wicks* fastest (Method B).
3. **Reliability check:** How different were your 2 trials for the same towel and method? A big gap means your recipe (SOP) needs tightening.
4. **Validity check:** Which method better matches what you **actually** care about, cleaning up a spilled glass of juice? Write one sentence defending your choice.

### 💡 What This Proves

- **A construct ("absorbency") is not a number until you operationalize it.** Two sensible recipes can give **different winners**. That isn't a mistake. It means they measure different aspects of the construct (capacity vs. speed).
- **Reliability ≠ validity.** Method B might give super-consistent readings (reliable) but still not capture "cleans up spills" (validity).
- **Eyeball judgments are noisy between people**, which is exactly why scientists write precise operational definitions and check inter-rater agreement.
- 🧠 **Goodhart alert:** if a paper-towel company were judged only on "wicking height", it could design towels that wick fast but hold little. The measure would stop being a good measure once it became the target!

---

## Lab 2: Ruler-Drop Reaction Time & The 1/sqrt(n) Law

*Pairs with [Unit 2: Measurement Craft, Error, Calibration & Uncertainty](../units/unit-02-measurement-error-and-uncertainty.md)*

### 🎯 Goal

Measure your reaction time with nothing but a ruler and gravity. Along the way you'll **spot a calibration offset** (bias), see **random noise** with your own eyes, learn the difference between **SD and SE**, and watch the SE **shrink** as you go from $n = 4$ to $n = 16$ measurements.

### 🧰 Materials

- A 30 cm ruler (wooden or plastic)
- A partner (the "Dropper")
- A table edge to rest your forearm on
- A pen, your notebook, and a calculator (or phone calculator)

### ⏱️ Time: ~25 minutes

### 📋 Step-by-Step Protocol (this is your SOP)

1. **Setup:** Sit with your forearm resting on a table and your hand sticking out past the edge. Hold your thumb and index finger open about 2 cm apart.
2. The Dropper holds the ruler vertically from the **top** end, with the **0 cm end at the bottom**, hanging between your open fingers.
3. 🔍 **Calibration check (important!):** Look closely at where the **top edge of your thumb** lines up before the drop. Is it exactly at **0 cm**? Many rulers have a blank margin before the 0 mark, and many people start with their fingers slightly up the ruler. Write down your **starting offset** (for example, "thumb top at 2 cm").
4. The Dropper waits a **random** delay before releasing (roll a die: 1 = wait 1 s, … 6 = wait 6 s) and does **not** give a countdown or any warning.
5. Catch the ruler as fast as you can. Read the cm mark at the **top edge of your thumb**. Record it.
6. **Pilot (warm-up):** Do **4 practice drops** first and record them in the pilot row. They are **not** analyzed, but they teach you the routine.
7. **Real data:** Do **16 recorded drops**. Keep everything identical: same hand, same posture, same Dropper.

### 📊 Printable Data Table Template

**Starting offset (thumb top before drop):** \_\_\_\_\_ cm  **Hand used:** \_\_\_\_\_  **Dropper:** \_\_\_\_\_  **Date:** \_\_\_\_\_

| Trial | Raw reading (cm) | Corrected = raw − offset (cm) | Reaction time (ms, from table below) |
|---|---|---|---|
| Pilot 1–4 | | *(not analyzed)* | |
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
| 7 | | | |
| 8 | | | |
| 9 | | | |
| 10 | | | |
| 11 | | | |
| 12 | | | |
| 13 | | | |
| 14 | | | |
| 15 | | | |
| 16 | | | |

**Conversion table: corrected distance (cm) → reaction time (ms)**, using $t = \sqrt{2d/g}$ with $d$ in meters and $g = 9.8\ \text{m/s}^2$:

| cm | ms | | cm | ms | | cm | ms |
|---|---|---|---|---|---|---|---|
| 5 | 101 | | 14 | 169 | | 23 | 217 |
| 6 | 111 | | 15 | 175 | | 24 | 221 |
| 7 | 120 | | 16 | 181 | | 25 | 226 |
| 8 | 128 | | 17 | 186 | | 26 | 230 |
| 9 | 136 | | 18 | 192 | | 27 | 235 |
| 10 | 143 | | 19 | 197 | | 28 | 239 |
| 11 | 150 | | 20 | 202 | | 29 | 243 |
| 12 | 156 | | 21 | 207 | | 30 | 247 |
| 13 | 163 | | 22 | 212 | | | |

*(For half-centimeters, take a value between the two neighbors.)*

### 🔍 Analysis Guide

**Step 1: Fix the bias first.** Subtract your starting offset from **every** raw reading **before** converting to ms. Example: your raw reading is 18 cm, but your thumb started at the 2 cm mark, so the ruler really fell only $18 - 2 = 16$ cm. That's **181 ms**, not 192 ms. The offset error affects **every single trial in the same direction**: that's systematic error!

**Step 2: Compute Mean, SD, SE, and the 95% CI for the first 4 trials, then for all 16.**

*Worked example (made-up times so you can check your method):*

**First 4 trials:** 180, 210, 190, 220 ms

- Mean $= (180 + 210 + 190 + 220)/4 = 800/4 = 200$ ms
- Deviations: $-20, +10, -10, +20$ → squares: $400, 100, 100, 400$ → sum $= 1000$
- $s = \sqrt{1000/3} = \sqrt{333.3} \approx 18.26$ ms
- $\text{SE} = 18.26/\sqrt{4} = 18.26/2 \approx 9.13$ ms
- 95% CI $\approx 200 \pm 2 \times 9.13 = 200 \pm 18.3$ → **about 181.7 to 218.3 ms**

**All 16 trials:** 180, 210, 190, 220, 200, 185, 215, 195, 205, 175, 225, 200, 190, 210, 195, 205 ms

- Sum $= 3200$, so Mean $= 3200/16 = 200$ ms
- Sum of squared deviations $= 3000$ → $s = \sqrt{3000/15} = \sqrt{200} \approx 14.14$ ms
- $\text{SE} = 14.14/\sqrt{16} = 14.14/4 \approx 3.54$ ms
- 95% CI $\approx 200 \pm 7.1$ → **about 192.9 to 207.1 ms**

| | $n = 4$ | $n = 16$ |
|---|---|---|
| Mean | 200 ms | 200 ms |
| SD (spread of individual catches) | 18.26 ms | 14.14 ms |
| SE (uncertainty of the mean) | 9.13 ms | 3.54 ms |
| 95% CI width | ≈ 36.5 ms | ≈ 14.1 ms |

> [!NOTE]
> The $1/\sqrt{n}$ law predicts that going from 4 to 16 trials **halves** the SE **if the SD stays the same**: $18.26/\sqrt{16} \approx 4.56$ ms. In the example, the SE dropped even more (to 3.54 ms) because the SD estimate itself changed. **With only 4 values, even the SD is wobbly!** Your own numbers will differ, but the SE should land roughly around half its $n = 4$ value.

**Step 3: Sketch a quick "trial number vs. ms" dot plot.** Do your times drift down (you're learning) or up (you're getting tired or bored)? A steady drift is a **systematic** effect hiding inside your "noise".

### 💡 What This Proves

- **Observation = Truth + Bias + Noise.** The starting offset is **bias** (it shifts every reading the same way). The trial-to-trial scatter is **noise**.
- **SD describes YOU (your catches vary); SE describes YOUR MEAN** (how well you've pinned down your typical reaction time).
- **The $1/\sqrt{n}$ Law:** 4× more trials ≈ ½ the SE. But **no number of trials fixes the 2 cm offset**. Only calibration does!
- **Resolution matters:** reading the ruler to the nearest 0.5 cm limits how finely you can know any single catch.

---

## Lab 3: The 2x2 Paper Helicopter Factorial Lab

*Pairs with [Unit 3: Designing Clean Experiments — Controls, Randomization & Blinding](../units/unit-03-experimental-design-core.md)*

### 🎯 Goal

Run a real **2 × 2 factorial experiment**: test **rotor length** (short vs. long) **and** **paperclip load** (0 vs. 2 clips) at the same time. You'll **randomize the drop order**, run a **pilot**, and calculate **two main effects plus an interaction effect**, the same toolkit engineers and drug researchers use.

### 🧰 Materials

- 4 sheets of plain printer paper
- Scissors, a ruler, and a pencil
- 4 small paperclips (all the same size)
- A phone stopwatch
- 12 small slips of paper (or index cards) and a cup or hat for shuffling
- A safe drop spot about **2 m** high: stand on the floor and hold the helicopter at arm's length overhead, or drop over a stair railing **with adult supervision**. **No standing on chairs!**

### ⏱️ Time: ~30 minutes

### 📋 Step-by-Step Protocol

**Build (10 min).** Make **4 helicopters** using this template (cut from a 5 cm-wide strip of paper):

```text
   ┌────┬────┐  ← top of strip
   │ R1 │ R2 │   Rotor blades: cut down the middle.
   │    │    │   SHORT version = 6 cm long, LONG version = 9 cm long
   ├────┴────┤  ← fold R1 forward, R2 backward (opposite directions)
   │  BODY   │   Body = 10 cm long (same for all four!)
   │         │   Fold the bottom 1 cm up twice to stiffen it
   └─────────┘   Clip version: slide 2 paperclips onto the body bottom
```

| Code | Rotor length | Paperclips |
|---|---|---|
| **H1** | Short (6 cm) | 0 |
| **H2** | Long (9 cm) | 0 |
| **H3** | Short (6 cm) | 2 |
| **H4** | Long (9 cm) | 2 |

**Pilot (5 min).**

1. Drop each helicopter **once** (4 pilot drops). Check: Does it spin? Can you start and stop the timer reliably? Is the drop height marked (for example, a piece of tape on the wall)?
2. Fix any procedure problems now (like how you hold it or how you start the timer). **Pilot times are not analyzed.** The pilot is for fixing the method, not for peeking at results!

**Randomize (2 min).**

3. Write **H1, H1, H1, H2, H2, H2, H3, H3, H3, H4, H4, H4** on 12 slips. Shuffle them in a cup and draw one at a time to set the **drop order**. Write that order in the "Run order" column below **before** you start dropping.

**Run (13 min).**

4. Drop each helicopter in the randomized order: same height, same release (blades horizontal, let go without pushing), same timer person. Start timing at release and stop when it touches the floor.
5. Record each time to **0.1 s** (hand-timing can't honestly do better than that!).

### 📊 Printable Data Table Template

**Table 3A: Raw runs (fill "Run order" from your shuffle FIRST)**

| Run # | Helicopter code (from shuffle) | Rotor | Clips | Flight time (s) | Notes (wobble? hit wall?) |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |
| 7 | | | | | |
| 8 | | | | | |
| 9 | | | | | |
| 10 | | | | | |
| 11 | | | | | |
| 12 | | | | | |

**Table 3B: Cell means (average of the 3 drops for each helicopter)**

| | **0 clips** | **2 clips** | Clip effect (2 − 0) |
|---|---|---|---|
| **Short rotor** | H1: \_\_\_ | H3: \_\_\_ | |
| **Long rotor** | H2: \_\_\_ | H4: \_\_\_ | |
| **Rotor effect (Long − Short)** | | | |

### 🔍 Analysis Guide

*Worked example (made-up cell means in seconds):*

| | **0 clips** | **2 clips** | Clip effect (2 − 0) |
|---|---|---|---|
| **Short rotor** | 1.8 | 1.4 | $1.4 - 1.8 = -0.4$ |
| **Long rotor** | 2.6 | 1.8 | $1.8 - 2.6 = -0.8$ |
| **Rotor effect (Long − Short)** | $2.6 - 1.8 = 0.8$ | $1.8 - 1.4 = 0.4$ | |

1. **Main effect of rotor** = average of the rotor effects $= (0.8 + 0.4)/2 = \mathbf{0.6\ s}$ (long rotors fly 0.6 s longer on average).
2. **Main effect of clips** = average of the clip effects $= (-0.4 + -0.8)/2 = \mathbf{-0.6\ s}$ (clips shorten flight by 0.6 s on average).
3. **Interaction** (difference of differences) = rotor effect with 2 clips − rotor effect with 0 clips $= 0.4 - 0.8 = \mathbf{-0.4\ s}$.
   - Check it the other way around: clip effect for long − clip effect for short $= -0.8 - (-0.4) = -0.4$ s ✅ (it always matches!).
   - **Meaning:** long rotors help **less** when the helicopter is weighed down.
4. **Draw an interaction plot:** put "clips (0, 2)" on the x-axis and flight time on the y-axis, then draw one line for short rotors and one for long rotors. **Parallel lines = no interaction. Non-parallel (or crossing) lines = interaction.**
5. **Noise check:** Look at the 3 drops inside each cell. If they vary by ±0.3 s, then a 0.1 s "effect" is not trustworthy, but a 0.6 s effect probably is.

### 💡 What This Proves

- **Factorial designs are efficient.** One 12-drop experiment answered **three** questions (rotor? clips? do they interact?). Testing one factor at a time would need more drops and would **completely miss** the interaction.
- **Randomizing the run order** protects you from hidden time trends: your timing improving, a draft from an open window, or the paper getting floppy. If you had dropped all H1s first, those trends would be confounded with "H1".
- **Pilots catch procedure bugs** before they wreck your real data.
- **Replicates (3 per cell)** let you see noise, so you can tell real effects from timing jitter.

---

## Lab 4: The Blind Taste Test & Jar-Sampling Audit

*Pairs with [Unit 4: Sampling, Field Reality, Quasi-Experiments & Ethics](../units/unit-04-sampling-field-and-ethics.md) (and blinding from [Unit 3](../units/unit-03-experimental-design-core.md))*

### 🎯 Goal

**Part A:** Run a **double-blind** taste test and discover how knowing the label ("name brand!") changes what people think they taste (**expectancy bias**).
**Part B:** Sample beans from a jar using **convenience**, **stratified**, and **random** scoops, and watch convenience sampling give a confidently **wrong** answer.

### 🧰 Materials

**Part A:**

- Two similar foods or drinks that are safe for every taster, for example **store-brand vs. name-brand crackers**, or **tap water vs. bottled water**
- Small identical cups or plates, a marker, and a coin
- 3 people: **Preparer**, **Server**, and **Taster** (rotate roles if you have more people)
- An envelope (to seal the secret code key)
- **Adult permission and an allergy check first!**

**Part B:**

- A clear jar or large container
- Dried beans in 3 colors (or coins: pennies, nickels, dimes). For example **100 white**, **60 brown/pinto**, and **40 black** beans (200 total). Count them as you pour!
- A tablespoon, two bowls, and a towel (to blindfold or just close your eyes)

### ⏱️ Time: ~30 minutes (15 min per part)

### 📋 Step-by-Step Protocol

**Part A: Double-blind taste test**

1. **Ethics first:** tell your Taster what will happen, that it's totally safe, and that they can stop any time. Get a "yes" (that's **informed consent**).
2. **Round 1, unblinded (labels visible):** Show the Taster both packages, let them try each one, and ask them to rate each from 1–5 for "tastiness". Record the ratings.
3. **Round 2, double-blind:** The **Preparer** (alone, in another room) does 10 trials. For each trial they flip a coin to decide which cup gets the name brand (heads = name brand on the **left**). They write the secret key, seal it in the envelope, and label the cups only with codes (like `7K` and `3Q`).
4. The **Server** (who does **not** know the key) brings each pair of cups to the Taster. The Taster says which one they think is the name brand, and also rates each 1–5. The Server writes down the answers.
5. After all 10 trials, open the envelope and mark each guess right or wrong.

**Part B: Jar-Sampling Audit**

6. **Build a layered "population":** pour the **white** beans in first, then the **brown**, then the **black** on top. **Don't shake.** (You know the truth: 50% white, 30% brown, 20% black.)
7. **Convenience sample:** scoop **one big tablespoon (~20 beans) straight off the top**. Count the colors. Put them back on top. Repeat 3 times.
8. **Stratified sample:** gently pour the jar into the two bowls in stages to keep three layers: about the top third of the jar into Bowl 1, the middle third into Bowl 2, and leave the bottom third in the jar. Take **7 beans from each** of the three layers (21 total) **without looking** at colors. Count them. Pour everything back in order. Repeat 3 times.
9. **Random sample:** pour everything into a bowl, **mix thoroughly** for 30 seconds, close your eyes, and pick **20 beans one at a time**, stirring between picks. Count them. Return them and remix. Repeat 3 times.

### 📊 Printable Data Table Template

**Table 4A: Taste test**

| Trial | Code on left | Code on right | Taster's guess for "name brand" (L/R) | Correct? (Y/N, fill after opening envelope) | Rating L (1–5) | Rating R (1–5) |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |
| 5 | | | | | | |
| 6 | | | | | | |
| 7 | | | | | | |
| 8 | | | | | | |
| 9 | | | | | | |
| 10 | | | | | | |

Unblinded ratings (Round 1): Name brand \_\_\_ / 5  Store brand \_\_\_ / 5

**Table 4B: Jar sampling (record % black beans in each sample; truth = 20%)**

| Method | Sample 1 (% black) | Sample 2 (% black) | Sample 3 (% black) | Average % black | Error vs. 20% |
|---|---|---|---|---|---|
| Convenience (top scoop) | | | | | |
| Stratified (7 per layer) | | | | | |
| Random (mixed, blind) | | | | | |

### 🔍 Analysis Guide

**Part A:**

1. **Did the ratings change when blind?** Compare the unblinded name-brand rating with the average blind rating of the cups that turned out to be name brand. A big drop suggests the **label** was doing the tasting!
2. **Could the Taster really tell?** If they were purely guessing, each trial is a 50/50 coin flip. Here is how likely each score is **by luck alone** out of 10:

| Correct out of 10 | Chance of scoring **at least** this by pure guessing |
|---|---|
| 5 or more | $638/1024 \approx 62.3\%$ |
| 6 or more | $386/1024 \approx 37.7\%$ |
| 7 or more | $176/1024 \approx 17.2\%$ |
| 8 or more | $56/1024 \approx 5.5\%$ |
| 9 or more | $11/1024 \approx 1.1\%$ |
| 10 | $1/1024 \approx 0.1\%$ |

   So **7/10 is not impressive** (it happens about 1 time in 6 by guessing). **9/10 or 10/10 is genuinely hard to fluke.**

**Part B:**

3. Compute "% black" for each sample: $\text{black count}/\text{sample size} \times 100\%$.
   *Example:* a top scoop with 19 black out of 20 → $19/20 \times 100\% = 95\%$ black, which is a massive overestimate (truth: 20%).
4. Compare the methods: **Convenience** samples are probably wrong **in the same direction every time** (that's **bias**, and repeating it doesn't help!). **Random** samples scatter **around** 20% (that's **noise**, and it shrinks with bigger samples). **Stratified** samples should land close to 20% with less scatter, because every layer is guaranteed to be represented.

### 💡 What This Proves

- **Expectancy bias is real.** Labels, prices, and beliefs change perception. That's why serious studies are **double-blind**: the Server can't accidentally give hints through tone or body language.
- **Small samples fool you.** 7/10 correct sounds impressive but happens about 17% of the time by luck.
- **Convenience sampling = systematic bias.** Scooping the top of the jar is like surveying only kids in the front hallway. A bigger biased scoop is still biased.
- **Random sampling is fair but noisy. Stratified sampling is fair and steadier.**
- **The sampling frame matters:** if the jar's bottom layer were unreachable, no sampling method could find those beans.

---

## Lab 5: Messy-to-Tidy Data Rescue

*Pairs with [Unit 5: Data Architecture, Provenance, Tidy Data & Hygiene](../units/unit-05-data-hygiene-and-tidy-craft.md)*

### 🎯 Goal

Rescue a real-looking **messy experiment log**. Find every problem, design a **tidy schema** and **data dictionary**, write a **cleaning-rules log**, and produce a clean dataset **without ever editing the raw data**. Then discover how a single cleaning decision can **flip a conclusion**!

### 🧰 Materials

- This page (the messy log is below)
- Paper and a pencil, **or** a spreadsheet app (Google Sheets, Excel, LibreOffice), **or** a plain text editor
- Highlighters in 3 colors (optional, but fun)

### ⏱️ Time: ~25 minutes

### 📜 The Raw Messy Log (RAW: do not edit!)

```text
PLANT GROWTH LOG -- bean sprouts, water vs sugar water
Date     Plant  Treatment     Height    Notes
Mar 1    A1     water         2.1cm
Mar 1    A2     Water         23mm
Mar 1    B1     sugar water   1.9 cm
Mar 1    B2     sugarwater    -999      cat knocked pot over
Mar 8    A1     water         4.0cm
Mar 8    A2     water         41 mm
Mar 8    B1     sugar water   3.2cm
Mar 8    B2     sugar water   2.9       forgot units??
Mar 15   A1     water         6.2 cm
Mar 15   A2     H2O           58mm
Mar 15   B1     sugar water   35.0 cm   wow huge!!
Mar 15   B2     sugar water   4.1cm
Mar 15   A1     water         6.2 cm
```

### 📋 Step-by-Step Protocol

1. **Protect the raw data.** If you're using a computer, copy the log into a file named `plant_log_RAW.txt`, then set it to read-only (right-click → Properties → Read-only). On paper, write "RAW: DO NOT EDIT" at the top and use a **separate** sheet for cleaning.
2. **Problem hunt (8 min).** Find **every** problem. Highlight unit problems in one color, label/typo problems in another, and suspicious values in a third. *(Hint: there are at least **7 different kinds** of problems.)*
3. **Design a tidy schema (5 min).** Decide your columns. Remember: **every variable a column, every observation a row, every value its own cell**, with **one unit** per column.
4. **Write a data dictionary** (name, meaning, units, type, allowed values, missing code).
5. **Write a cleaning-rules log**: number every rule (R1, R2, …), say **what** you changed and **why**.
6. **Build the tidy table** by applying your rules.
7. **Sensitivity analysis:** compute the average Day-14 height for each treatment under different decisions about the suspicious value (see the Analysis Guide).

### 📊 Printable Data Table Template

**Table 5A: Data dictionary**

| Column name | Meaning | Units | Type | Allowed values | Missing code |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |
| | | | | | |

**Table 5B: Cleaning-rules log**

| Rule # | Problem found | Rule applied | Rows affected | Why this is reasonable |
|---|---|---|---|---|
| R1 | | | | |
| R2 | | | | |
| R3 | | | | |
| R4 | | | | |
| R5 | | | | |
| R6 | | | | |
| R7 | | | | |

**Table 5C: Tidy dataset**

| plant_id | treatment | day | height_mm | flag | raw_value |
|---|---|---|---|---|---|
| | | | | | |

### 🔍 Analysis Guide

<details>
<summary>🔑 Answer key: problems found (try first!)</summary>

1. **Mixed units:** `cm` and `mm` in the same column.
2. **Inconsistent spacing/format:** `2.1cm` vs. `1.9 cm` vs. `41 mm`.
3. **Inconsistent treatment labels:** `water`, `Water`, `H2O`; `sugar water` vs. `sugarwater`.
4. **Sentinel value:** `-999` means "missing". If you average it, it ruins the mean!
5. **Missing unit:** `2.9` with no unit.
6. **Suspicious outlier:** B1 on Mar 15 = `35.0 cm`, while every other plant is 2–6 cm. Probably a slip (35 mm?), but you can't be sure!
7. **Duplicate row:** A1 on Mar 15 appears twice.
8. **Dates without a year,** and "Mar 1" is not a number you can compute growth time from. Use `day` = days since the start.
9. **Values and units jammed into one cell** (`2.1cm`). That breaks the "one value per cell" rule.

</details>

<details>
<summary>🔑 Answer key: a model data dictionary, rules log, and tidy table</summary>

**Data dictionary**

| Column | Meaning | Units | Type | Allowed values | Missing |
|---|---|---|---|---|---|
| `plant_id` | Unique plant label | — | text | A1, A2, B1, B2 | not allowed |
| `treatment` | Watering condition | — | text | `water`, `sugar_water` | not allowed |
| `day` | Days since start (Mar 1 = day 0) | days | integer | 0, 7, 14 | not allowed |
| `height_mm` | Soil surface to top of plant | mm | number | 0–300 | `NA` |
| `flag` | Quality note for this value | — | text | `ok`, `missing_event`, `unit_inferred`, `implausible` | — |
| `raw_value` | Exactly what was written in the raw log | — | text | anything | — |

**Cleaning-rules log**

| Rule | Rule applied | Rows affected |
|---|---|---|
| R1 | Standardize treatment labels: lowercase and trim spaces; `water`/`Water`/`H2O` → `water`; `sugar water`/`sugarwater` → `sugar_water` | A2 (Mar 1, Mar 15), B2 (Mar 1) |
| R2 | Split number from unit; convert all heights to **mm** (cm × 10) | all rows |
| R3 | Replace sentinel `-999` with `NA`; flag `missing_event` (note: "cat knocked pot over") | B2 Mar 1 |
| R4 | Value with missing unit (`2.9`): infer **cm** because 2.9 mm would be impossibly small next to B2's 41 mm a week later; record 29 mm; flag `unit_inferred` | B2 Mar 8 |
| R5 | Remove exact duplicate row (keep the first) | A1 Mar 15 (2nd copy) |
| R6 | Convert dates to `day` (Mar 1 = 0, Mar 8 = 7, Mar 15 = 14) | all rows |
| R7 | B1 Mar 15 `35.0 cm` = 350 mm is physically implausible (the other plants are under 65 mm); set `height_mm` = `NA` for the **primary** analysis, flag `implausible`, keep the raw value; test alternatives in a sensitivity analysis | B1 Mar 15 |

**Tidy table (12 rows: 4 plants × 3 days)**

| plant_id | treatment | day | height_mm | flag | raw_value |
|---|---|---|---|---|---|
| A1 | water | 0 | 21 | ok | 2.1cm |
| A2 | water | 0 | 23 | ok | 23mm |
| B1 | sugar_water | 0 | 19 | ok | 1.9 cm |
| B2 | sugar_water | 0 | NA | missing_event | -999 |
| A1 | water | 7 | 40 | ok | 4.0cm |
| A2 | water | 7 | 41 | ok | 41 mm |
| B1 | sugar_water | 7 | 32 | ok | 3.2cm |
| B2 | sugar_water | 7 | 29 | unit_inferred | 2.9 |
| A1 | water | 14 | 62 | ok | 6.2 cm |
| A2 | water | 14 | 58 | ok | 58mm |
| B1 | sugar_water | 14 | NA | implausible | 35.0 cm |
| B2 | sugar_water | 14 | 41 | ok | 4.1cm |

</details>

**Sensitivity analysis: average Day-14 height (mm)**

| Decision about B1's `35.0 cm` | Water mean | Sugar-water mean | Which looks better? |
|---|---|---|---|
| **Primary:** treat as `NA` | $(62 + 58)/2 = 60.0$ | $41/1 = 41.0$ | Water |
| **Sensitivity A:** assume a typo, really 35 mm | $60.0$ | $(35 + 41)/2 = 38.0$ | Water |
| **Sensitivity B:** take it literally, 350 mm | $60.0$ | $(350 + 41)/2 = 195.5$ | **Sugar water (by a mile!)** 😱 |

### 💡 What This Proves

- **Raw data is sacred.** You cleaned a **copy** and logged every rule, so anyone (including future you) can check, undo, or disagree with each decision. That's **provenance**.
- **Tidy data makes analysis possible.** Once every variable has its own column with one unit, averaging and plotting become one-click easy.
- **Sentinels and mixed units are silent killers.** Averaging `-999` or mixing 4.1 (cm) with 41 (mm) gives garbage without any error message.
- **One cleaning decision can flip the conclusion.** Taking `35.0 cm` literally makes sugar water look like a miracle grow formula. That's why outliers get **flagged and investigated, never silently deleted or silently kept**, and why you report a **sensitivity analysis**.
- Bonus lesson: with only **2 plants per group**, any conclusion is fragile anyway. (Power! See [Unit 4](../units/unit-04-sampling-field-and-ethics.md).)

---

## Lab 6: Chart Lie Detector & Regression-to-the-Mean Dice Lab

*Pairs with [Unit 6: Exploratory Data Analysis (EDA) & Honest Visualization](../units/unit-06-eda-and-honest-visualization.md)*

### 🎯 Goal

**Part A:** Prove **regression to the mean** with 3 dice. Extreme rolls are followed by ordinary rolls, even though the dice have no memory and nobody "fixed" anything.
**Part B:** Draw an **honest** and a **deceptive** chart of the **same** numbers and measure exactly how much the deceptive one lies.

### 🧰 Materials

- 3 ordinary six-sided dice (or a free dice app)
- Graph paper (or plain paper and a ruler)
- Two colored pencils

### ⏱️ Time: ~25 minutes

### 📋 Step-by-Step Protocol

**Part A: Dice (15 min)**

1. Roll all 3 dice and add them up. That's one **round**. The possible sums are 3–18, and the long-run average is **10.5**.
2. Roll **20 rounds** and record each sum in order. *(If you get fewer than 4 "extreme" rounds, keep going to 40 rounds. Extremes are rare: only about 18.5% of rounds.)*
3. Mark every **extreme round**: a sum **greater than 14** (15–18) is "HOT 🔥", and a sum **less than 7** (3–6) is "COLD 🧊".
4. For every extreme round, look at the **very next round's** sum and write it in the "next roll" column.

**Part B: Charts (10 min)**

5. Here are made-up weekly bake-sale earnings: **Week 1: \$48, Week 2: \$50, Week 3: \$51, Week 4: \$53.**
6. **Chart 1 (honest):** a bar chart with the y-axis starting at **\$0**, going up to \$60.
7. **Chart 2 (deceptive):** the same bars, but with the y-axis starting at **\$47** and going up to \$54.
8. Show both to someone **without** telling them the numbers. Ask: "How much did sales grow?"

### 📊 Printable Data Table Template

**Table 6A: Dice rounds**

| Round | Sum (3–18) | Extreme? (HOT > 14 / COLD < 7 / —) | Next round's sum (only if extreme) |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
| 7 | | | |
| 8 | | | |
| 9 | | | |
| 10 | | | |
| 11 | | | |
| 12 | | | |
| 13 | | | |
| 14 | | | |
| 15 | | | |
| 16 | | | |
| 17 | | | |
| 18 | | | |
| 19 | | | |
| 20 | | | |

**Table 6B: Summary**

| | Count | Average of the extreme rounds | Average of the NEXT rounds |
|---|---|---|---|
| HOT rounds (> 14) | | | |
| COLD rounds (< 7) | | | |
| All rounds | 20 | (overall average) | — |

### 🔍 Analysis Guide

**Part A: Regression to the mean**

1. Average the HOT rounds (they'll be around 15–16). Then average the rounds right **after** them. They should land near **10.5**, not near 15!
2. Do the same for COLD rounds (around 5–6). Their next rounds should also land near **10.5**.
3. **How rare are extremes?** Out of $6 \times 6 \times 6 = 216$ equally likely outcomes, exactly **20** give sums of 15–18 and exactly **20** give sums of 3–6. So each kind of extreme has probability $20/216 \approx 9.3\%$, and together $40/216 \approx 18.5\%$. In 20 rounds you expect about $20 \times 0.185 \approx 3.7$ extreme rounds.
4. **Imagine a "coach"** who yells at the dice after every COLD round and praises them after every HOT round. The coach would "discover" that yelling works (the next roll improves!) and praise backfires (the next roll gets worse!). Both are illusions. It's pure regression to the mean.

**Part B: Lie factor**

5. **Real change:** from \$48 to \$53 is $\$5/\$48 \approx 10.4\%$ growth.
6. **Visual change in Chart 2:** bar heights above the \$47 baseline are $48 - 47 = 1$ unit vs. $53 - 47 = 6$ units, so the last bar looks **6 times** as tall as the first (a "500% increase").
7. **Lie factor** (Edward Tufte's idea) = size of the effect shown ÷ size of the effect in the data $= 500\% / 10.4\% \approx 48$. The chart exaggerates the growth by about **48 times**!

### 💡 What This Proves

- **Regression to the mean is everywhere:** the "Sports Illustrated cover jinx", "the new medicine worked" (people try remedies when they feel worst, then naturally improve), and "punishment works better than praise". Any time you select something **because** it was extreme, expect it to look more ordinary next time. The fix is a **control group** that was also selected for being extreme.
- **Truncated bar axes lie.** Bars encode quantity by **length**, so a bar chart must start at zero. (Line charts may zoom in, but they should say so clearly.)
- Always ask: **"What's the baseline? What's the real percentage change?"**

---

## Lab 7: The Coin-Flip Optional-Stopping Trap & Permutation Shuffle

*Pairs with [Unit 7: Statistical Inference in Practice, Pitfalls & Stress-Testing](../units/unit-07-inference-pitfalls-and-stress-testing.md)*

### 🎯 Goal

**Part A:** Experience how **peeking at data and stopping when it "looks significant"** makes a perfectly fair coin look biased far more often than the promised 5%.
**Part B:** Run a **permutation test by hand** with 10 index cards and see what "a difference this big by pure chance" really means.

### 🧰 Materials

- 1 coin (or more coins and more friends to pool data)
- 10 index cards (or paper slips) and a pen
- Your notebook and a calculator

### ⏱️ Time: ~30 minutes (15 min per part)

### 📋 Step-by-Step Protocol

**Part A: The Optional-Stopping Trap**

1. A **run** = **30 flips** of a fair coin. Write each run as a string, like `HTTHHTHT…`.
2. Do **5 runs** (150 flips). Pool with friends or classmates if you can; more runs make the pattern clearer.
3. Now analyze **the same strings** in two ways:
   - 🧑‍🔬 **Honest Hannah** decided in advance to look **only once**, after flip 30. She declares "biased toward heads!" only if heads ≥ **20** of 30.
   - 👀 **Peeking Pete** checks the running heads count after **every** flip from flip 10 onward, and declares "biased!" the **first time** heads reaches the line in the table below. Then he stops.

**Peeking Pete's "significance line"** (the smallest heads count where a fair coin would get that many or more no more than 5% of the time, for that number of flips):

| Flips so far | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Heads needed** | 9 | 9 | 10 | 10 | 11 | 12 | 12 | 13 | 13 | 14 | 15 |

| Flips so far | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|
| **Heads needed** | 15 | 16 | 16 | 17 | 18 | 18 | 19 | 19 | 20 | 20 |

**Part B: Permutation shuffle**

4. Here is a tiny (made-up) experiment: growth in mm of 10 bean sprouts over a week.
   - **Group A (fertilizer):** 12, 14, 15, 16, 18 → mean = $75/5 = 15$
   - **Group B (plain water):** 10, 11, 13, 13, 13 → mean = $60/5 = 12$
   - **Observed gap** = $15 - 12 = 3$ mm
5. Write the 10 numbers on 10 index cards. **Is a 3 mm gap real, or could random assignment produce it by luck?**
6. Shuffle all 10 cards well and deal **5 into pile A** and **5 into pile B**. Add up pile A.
7. 🚀 **Speed trick:** all 10 cards add up to 135, so the gap is $(2 \times \text{pile A sum} - 135)/5$. That means **"gap ≥ 3" is the same as "pile A sum ≥ 75"**. You only need to add one pile!
8. Repeat **20 shuffles** and record each pile A sum and gap.

### 📊 Printable Data Table Template

**Table 7A: Coin runs**

| Run | 30-flip string | Total heads at flip 30 | Hannah: biased? (heads ≥ 20) | Pete: first flip where he hit the line (or "never") | Pete: biased? |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| **Total "biased" calls** | | | | | |

**Table 7B: Permutation shuffles**

| Shuffle | Pile A sum | Gap = (2 × sum − 135)/5 | Gap ≥ 3? (Y/N) |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
| 7 | | | |
| 8 | | | |
| 9 | | | |
| 10 | | | |
| 11 | | | |
| 12 | | | |
| 13 | | | |
| 14 | | | |
| 15 | | | |
| 16 | | | |
| 17 | | | |
| 18 | | | |
| 19 | | | |
| 20 | | | |
| **Count of "Y"** | | | |

### 🔍 Analysis Guide

**Part A:**

1. Count how many runs Hannah called "biased" and how many Pete did. Pete will **never** have fewer than Hannah: whenever Hannah calls it biased (20+ heads at flip 30), Pete hits his line too, at flip 30 or earlier.
2. **The long-run truth** (worked out exactly with math, or with thousands of simulated runs in the [Interactive Web Lab](../interactive/index.html)'s P-Hacking Casino):

| Analyst | Rule | Chance of calling a **fair** coin "biased" |
|---|---|---|
| 🧑‍🔬 Honest Hannah | Look once at flip 30, need ≥ 20 heads | ≈ **4.9%** ✅ (what "5% significance" promises) |
| 👀 Peeking Pete | Check every flip from 10 to 30 against the line | ≈ **10.9%** (more than double!) |
| 😬 Gut-feeling Gus | "Stop if heads ≥ 70% at any point from flip 5 onward" (flip 5 included) | ≈ **31.5%** (almost 1 in 3!) |

   With only 5 runs, your own counts will bounce around, so pool with friends. With 20 pooled runs, expect Hannah to flag about 1 run and Pete about 2.

**Part B:**

3. Count how many of your 20 shuffles gave a gap ≥ 3. Your estimated p-value $\approx \text{count}/20$.
4. **The exact answer:** there are 252 different ways to split 10 cards into two piles of 5, and exactly **7** of them give pile A a sum of 75 or more. So the exact one-sided p-value is $7/252 \approx 0.028$ (2.8%). (For a two-sided test, which counts gaps of 3 or more in **either** direction, it's $14/252 \approx 0.056$.)
5. So in 20 shuffles you expect only about $20 \times 0.028 \approx 0.6$ "Y"s. Seeing 0 or 1 is completely normal!

### 💡 What This Proves

- **Optional stopping is p-hacking in disguise.** Each peek is another chance for luck to cross the line. Same coin, same flips, but Pete's analysis rule more than **doubles** the false-alarm rate. **Fix:** decide $n$ in advance (and write it in your pre-registration!).
- **A p-value is a "how surprising under pure chance?" number.** The permutation test shows this physically: chance alone can create gaps, and the p-value is how often it creates one at least as big as yours.
- **One-sided vs. two-sided matters.** Decide which one you'll use **before** looking, or you're quietly cherry-picking.
- Even with $p \approx 0.03$, that's 5 plants per group. **Replicate it** before you believe it!

---

## Lab 8: Your First Pre-Registered Reproducible Mini-Study

*Pairs with [Unit 8: Reproducibility, Lab Notebooks, Replication & Scientific Craft](../units/unit-08-reproducibility-and-scientific-craft.md)*

### 🎯 Goal

Plan, pre-register, run, and document **your own** mini-study from start to finish, then **invite a friend to replicate it**. This is the capstone of the whole lab kit, and it's science-fair worthy!

### 🧰 Materials

- Your notebook (or a folder on a computer)
- Whatever your study needs. Pick something **safe and cheap**. Ideas:
  - ✈️ Does a paperclip on the nose change how far a paper airplane flies?
  - 🎾 Do balls bounce lower straight out of the fridge than at room temperature?
  - 🧊 Does an ice cube melt faster on a metal spoon or a plastic plate?
  - 🧠 Do people remember more words from a list read aloud or read silently?
  - 🌱 Do seeds sprout faster on a damp paper towel kept in the dark or in the light?
- A friend willing to be your **replicator**

### ⏱️ Time: ~30 minutes to plan and pre-register, then 30–60 minutes to run (can be split over days)

### 📋 Step-by-Step Protocol

1. **Pick a question** from the list (or invent your own) and fill in the **Pre-Registration Card** below. Be specific!
2. **Time-stamp it before collecting any data:** email it to a parent or teacher, or photograph it with today's date. **That's your pre-registration.** It proves you made your predictions **before** seeing the results.
3. **Set up your folder** using the folder tree below.
4. **Run a small pilot** (2–3 trials) to fix your procedure. Write down what you changed, and **don't count** pilot data.
5. **Run the real study exactly as pre-registered.** Record raw data straight into the raw data sheet. Log anything unexpected in your notebook **as it happens**.
6. **Analyze exactly as planned.** Anything extra you try afterward goes in a section labeled **"Exploratory (not pre-registered)"**.
7. **Write a one-page report**, then **hand your Pre-Registration Card and SOP to a friend** and ask them to replicate the study **without your help**. Compare results!

### 📊 Printable Templates

#### 🗂️ Template 8A: Pre-Registration Card

```text
================ PRE-REGISTRATION CARD ================
Title: ________________________________________________
Researcher: ____________   Date & time registered: _____________
Witness (who received the timestamped copy): ____________

1. RESEARCH QUESTION (one sentence):
   ____________________________________________________

2. HYPOTHESIS & PREDICTION (what result supports it? what refutes it?):
   Supports if: ________________________________________
   Refutes if:  ________________________________________

3. VARIABLES & OPERATIONAL DEFINITIONS:
   Treatment / factor (levels):  _______________________
   Outcome (exact measurement + units + instrument): ____
   Held constant (controls): ___________________________

4. DESIGN:
   [ ] Between-subjects  [ ] Within-subjects / crossover  [ ] Blocked
   Randomization method (coin / dice / shuffled cards): ___
   Blinding (who doesn't know what?): __________________

5. SAMPLE SIZE & STOPPING RULE:
   I will collect exactly n = ____ per condition, then STOP.
   Reason for this n: __________________________________

6. EXCLUSION RULES (decided now, not later!):
   A trial is excluded only if: ________________________

7. ANALYSIS PLAN:
   Main comparison: difference in [mean / median] of ____
   I'll report: mean, SD, SE, ~95% CI, and the effect size.
   Optional test: permutation test / sign count.

8. WHAT WOULD CHANGE MY MIND?
   ____________________________________________________
========================================================
```

#### 📓 Template 8B: Lab Notebook Page

```text
Date: __________  Time start: ______  Time end: ______
Session #: ____   Location: ____________  Conditions (temp, light...): ________

PLAN FOR TODAY:
-
WHAT I ACTUALLY DID (step by step, as it happens):
-
RAW OBSERVATIONS (numbers go in raw data file; notes here):
-
PROBLEMS / SURPRISES / DEVIATIONS FROM PLAN (and why):
-
IDEAS FOR NEXT TIME:
-
(Never erase. Cross out with one line and write the correction beside it.)
```

#### 📊 Template 8C: Raw Data Sheet (tidy from the start!)

| trial_id | run_order | condition | outcome_value | units | timestamp | notes |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |
| 5 | | | | | | |
| 6 | | | | | | |
| 7 | | | | | | |
| 8 | | | | | | |
| 9 | | | | | | |
| 10 | | | | | | |
| 11 | | | | | | |
| 12 | | | | | | |

#### 📁 Template 8D: Reproducible Folder Tree

```text
ryan-mini-study/
├── README.md                  ← what this study is, how to rerun it, who did what
├── 01-preregistration/
│   └── prereg-card.md         ← the timestamped card (never edited after registering!)
├── 02-protocol/
│   └── SOP.md                 ← step-by-step procedure a stranger could follow
├── 03-data-raw/               ← READ-ONLY original data (never edit!)
│   └── raw-data.csv
├── 04-data-clean/
│   ├── clean-data.csv
│   └── cleaning-rules-log.md  ← every change, numbered, with reasons
├── 05-analysis/
│   └── analysis-notes.md      ← pre-registered analysis first, exploratory after
├── 06-figures/
├── 07-notebook/
│   └── lab-notebook.md
└── 08-report/
    └── one-page-report.md
```

#### 🤝 Template 8E: Replication Invitation & Comparison

```text
Dear ____________,
Could you try to replicate my mini-study? Please use ONLY my
Pre-Registration Card and SOP (no help from me!). Write down
anything that was unclear, since that helps me improve my SOP.
Thank you!  — Ryan
```

| | My original study | Friend's replication |
|---|---|---|
| n per condition | | |
| Mean (condition 1) | | |
| Mean (condition 2) | | |
| Difference (effect) | | |
| ~95% CI of the difference | | |
| Same direction? (Y/N) | | |
| SOP steps that were unclear | | |

### 🔍 Analysis Guide

1. **Confirmatory first:** run **exactly** the analysis on your card and report it whether the result is exciting or boring.
2. **Report effect size and uncertainty:** "Paperclip planes flew 1.2 m shorter on average (95% CI roughly 0.4 to 2.0 m)" beats "it was significant".
3. **Exploratory second, clearly labeled:** "I also noticed that…" is great, as long as it's labeled as a new idea to test next time, not a finding.
4. **Turing Way check:** Can someone rerun your numbers from your raw data and get the same answer (**reproducible**)? Did your friend's new data agree (**replicable**)? Does a different reasonable analysis (median instead of mean) agree (**robust**)?
5. **Run the [10-Point Study Audit Card](glossary-and-cheat-sheet.md#b5-pre-experiment-launch-checklist--10-point-study-audit-card) on yourself.** Be your own toughest reviewer.

### 💡 What This Proves

- **Pre-registration protects you from fooling yourself.** You can't accidentally p-hack, HARK, or optionally stop when your plan is time-stamped in advance.
- **A "boring" result is still a real result.** Publishing it fights the **file-drawer effect**.
- **Reproducibility is designed in from day one** (raw folder, rules log, README). It isn't bolted on at the end.
- **Replication is the ultimate test.** If your friend can follow your SOP and get a similar answer, you've created **real knowledge**, not just a lucky afternoon. 🎉

---

**Where next?** Practice everything in the [🏋️ Mastery Workbook](mastery-workbook-and-solutions.md), look up any term in the [📖 Glossary & Cheat Sheets](glossary-and-cheat-sheet.md), try the simulations in the [💻 Interactive Web Lab](../interactive/index.html), or return to [🏠 Start Here](../00-START-HERE.md).
