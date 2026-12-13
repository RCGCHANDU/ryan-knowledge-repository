# Unit 3: Designing Clean Experiments — Controls, Randomization & Blinding

> **Where We Are:** Part II — Designing Fair Tests · [Course Home](../00-START-HERE.md) · Previous: [Unit 2: Measurement Craft, Error, Calibration & Uncertainty](unit-02-measurement-error-and-uncertainty.md) · Next: [Unit 4: Sampling, Field Reality, Quasi-Experiments & Ethics](unit-04-sampling-field-and-ethics.md)

In Part I, you learned how to turn fuzzy curiosity into sharp questions and how to measure reality accurately without fooling yourself about precision. Now comes the heart of empirical science: **how do you design a test that actually proves *cause and effect*?**

Anyone can try something new, measure an outcome, and yell "It worked!" A real experimental craftsman knows that the universe is full of hidden trapdoors that make fake effects look real — and hide real effects under mountains of noise. In this unit, you will build the six master tools of clean experimental design.

---

## 3.1 Why Comparing Fairly Is Hard: Confounders ("The Invisible Third Actor")

*Reading time: ~4 minutes*

Every summer in beach towns, two numbers climb together like synchronized swimmers: **ice cream sales** and **drowning accidents**. In January, both are near zero. In July, both skyrocket.

Should cities ban vanilla cones to save swimmers? Of course not! Ice cream does not make people forget how to swim. An invisible third actor — **hot summer weather** — is pulling *both* strings at the same time. Hot weather makes more people buy ice cream, and hot weather makes more people go swimming (where drownings happen).

```mermaid
flowchart TD
    C["Hot Summer Weather (Invisible Confounder)"] --> A["Ice Cream Sales Rise"]
    C --> B["More People Swim and Drownings Rise"]
    A -. "Fake causal link (Spurious!)" .-> B
```

In experimental science, that sneaky third actor has a name: a **confounder** (or **confounding variable**).

> **Formal Definition — Confounder:** An outside variable that is connected to *both* the thing you changed (your **treatment** / independent variable) *and* the thing you measured (your **outcome** / dependent variable), tangling their effects together so you cannot tell which one actually caused the result.

Confounders don't just show up in weird trivia — they sabotage real experiments every single day:

- **Sunlight & Fertilizer:** Imagine you want to test whether a new "Super Fertilizer" makes bean plants grow faster. You put 5 fertilized pots on your sunny bedroom windowsill and 5 plain-water pots on your shady desk because the windowsill was full. Two weeks later, the fertilized plants are way taller. Was it the fertilizer, or was it the sunlight? They are completely tangled (**confounded**).
- **Time-of-Day Effects:** Suppose you test two study apps — Flashcard App A at 9:00 AM on Saturday when your brain is fresh, and Flashcard App B at 9:30 PM after soccer practice when you can barely keep your eyes open. App A wins easily. Did App A win, or did *being well-rested* win?

### Worked Example: How a Confounder Creates a Fake Miracle

Let's put simple numbers on the bean-plant story to see how badly a confounder distorts reality. Suppose:

- Every bean plant has a baseline growth of **$10\text{ cm}$** in two weeks.
- Sitting on the sunny windowsill adds **$+6\text{ cm}$** compared to the shady desk ($0\text{ cm}$).
- The **true effect** of Super Fertilizer is only **$+2\text{ cm}$**.

Look at what happens when all fertilized pots go on the sunny sill and all plain-water pots go on the shady desk:

| Group | Baseline | Sunlight Bonus | True Fertilizer Effect | Measured Growth |
| --- | :---: | :---: | :---: | :---: |
| **Fertilizer (Sunny Sill)** | $10\text{ cm}$ | $+6\text{ cm}$ | $+2\text{ cm}$ | **$18\text{ cm}$** |
| **Plain Water (Shady Desk)** | $10\text{ cm}$ | $0\text{ cm}$ | $0\text{ cm}$ | **$10\text{ cm}$** |
| **Apparent Difference** | — | $+6\text{ cm}$ | $+2\text{ cm}$ | **$+8\text{ cm}$** |

You measure an apparent boost of $18 - 10 = +8\text{ cm}$ — **four times bigger** than the true $+2\text{ cm}$ effect!

Even scarier: suppose Super Fertilizer is actually **100% useless** (true effect $= 0\text{ cm}$). The sunny fertilized pots *still* grow to $10 + 6 + 0 = 16\text{ cm}$, beating the shady pots ($10\text{ cm}$) by **$+6\text{ cm}$**! You would write a glowing science-fair poster praising magic water.

> [!WARNING]
> **Correlation Is Not Causation:** Seeing two things move together (or seeing Group A beat Group B) proves nothing by itself until you rule out confounders. Every single tool in the rest of this unit exists to untangle cause from coincidence.

### Pause & Check Your Intuition #1

Ryan wants to test whether his new lightweight running shoes make him faster in the 100-meter dash. On Monday, he runs in his old shoes after a heavy lunch on a humid $32^\circ\text{C}$ afternoon and clocks $15.4\text{ s}$. On Tuesday morning at 8:00 AM in cool $18^\circ\text{C}$ air on an empty stomach, he runs in his new shoes and clocks $14.6\text{ s}$. Can he claim the new shoes save $0.8\text{ s}$? Name at least two confounders!

<details>
<summary>Check your thinking</summary>

No — he cannot credit the shoes! At least **three confounders** changed alongside the shoes:
1. **Temperature and humidity** ($32^\circ\text{C}$ humid vs. cool $18^\circ\text{C}$).
2. **Time of day and digestion** (right after a heavy lunch vs. fresh morning on an empty stomach).
3. **Practice / warm-up familiarity** (he already practiced the sprint once on Monday).

All of those advantages went to the new shoes, so their effects are completely tangled with the shoes' true effect.

</details>

---

## 3.2 Control Groups: Your Anchor to Reality

*Reading time: ~4 minutes*

Suppose you drink a bright blue "Focus Fizz" energy drink before a math quiz and score $88\%$. Did the drink boost your brainpower?

Without something to compare it to, $88\%$ tells you almost nothing. Maybe the quiz was unusually easy. Maybe you normally score $90\%$ and the drink actually *hurt* you! To measure an effect, you need an anchor — a **control group**.

> **Formal Definition — Control Group:** A comparison group that goes through the exact same procedures, environment, and measurements as the treatment group, *except* for the specific active ingredient being tested.

Beginners often think there is only one kind of control group ("the group that gets nothing"). Pros use **four distinct types of controls**, each answering a different scientific question:

| Control Type | What They Receive | What Question It Answers | Concrete Example |
| --- | --- | --- | --- |
| **Negative Control** | Nothing active (baseline / blank) | *"What happens naturally without the treatment?"* | Giving bean plants plain tap water instead of fertilizer; leaving one petri dish untreated. |
| **Positive Control** | A treatment **already known to work** | *"Is my experimental setup actually working and able to detect an effect?"* | Testing a new herbal soap against bacteria alongside a dish with **known rubbing alcohol**. |
| **Placebo / Sham Control** | A convincing fake with no active ingredient | *"Is the effect real physics/biology, or just the power of belief and ritual?"* | A sugar pill identical to a real pill; an unpowered "brain-wave headband" that lights up and hums like the real one. |
| **Active Control** | The **current best standard** treatment | *"Is our new method actually better than what people already use?"* | Comparing a new spaced-repetition study app against classic paper flashcards (instead of no studying at all!). |

### Why the Positive Control Is the Unsung Hero of Science

Most students know about negative controls and placebos — almost nobody thinks of **positive controls** until they get burned!

Imagine you invent a new cinnamon-oil spray to stop bread mold. You spray 5 slices with cinnamon oil (treatment) and 5 slices with plain water (negative control). After a week, **zero mold grows on ANY slice** — not even the water slices! Maybe your house was too dry, or the store-bought bread was packed with preservatives. Without a positive control (say, a moist preservative-free slice known to grow mold reliably), you might mistakenly think your spray prevented mold when in fact *your test couldn't grow mold at all*.

Similarly, if you test a brand-new battery charger and your multimeter reads $0\text{ V}$, testing a fresh store-bought AA battery ($1.5\text{ V}$) acts as your **positive control** — proving your meter isn't dead!

> [!IMPORTANT]
> **Golden Rule of Controls:** A **negative control** protects you from false positives (claiming an effect when nothing happened). A **positive control** protects you from broken equipment and false negatives (missing a real effect because your detector wasn't working).

---

## 3.3 Randomization: The Superpower That Beats Even Invisible Confounders

*Reading time: ~5 minutes*

Now back to our bean plants — or 20 classmates testing a new memory trick. Suppose you try to split 20 students into Group A and Group B "fairly" by hand. You carefully make sure both groups have the same number of boys and girls, and the same average math grade.

Good job? Not quite! What about the confounders you **didn't think of** — or **couldn't see**?
- Which kids slept 9 hours last night vs. 5 hours?
- Which kids ate breakfast?
- Which kids are secretly excited to prove the memory trick works?
- Which kids sat near the front because they walked into class first?

Manual sorting can only balance variables you *know about*. Enter the greatest invention in experimental science (pioneered by R. A. Fisher in the 1920s): **Randomization**.

> **The Superpower of Randomization:** When you assign subjects to Treatment or Control using pure chance (a fair coin, shuffled cards, or a random-number generator), you break *every* systematic link between the treatment and outside variables. On average, randomization balances **BOTH the confounders you know about AND all the invisible confounders you never even imagined!**

Notice a subtle distinction: randomization doesn't guarantee two tiny groups are 100% identical on a single coin flip — it turns hidden *systematic bias* into honest *random noise* that obeys the $1/\sqrt{n}$ law from [Unit 2](unit-02-measurement-error-and-uncertainty.md)!

### Three Levels of Randomization Craft

```mermaid
flowchart TD
    S["All Experimental Units (e.g., 8 Plant Pots)"] --> M1["Simple Randomization"]
    S --> M2["Stratified Randomization"]
    S --> M3["Randomized Block / Matched Pairs"]
    M1 --> R1["Flip a coin for every pot (Fast, but small n can still be uneven)"]
    M2 --> R2["Group into Sunny vs. Shady first, then randomize 50/50 inside each group"]
    M3 --> R3["Pair side-by-side identical spots, flip a coin inside each pair (Slashes noise!)"]
```

1. **Simple Randomization:** Flip a fair coin (or shuffle all IDs) so every unit has an equal chance of Treatment or Control. Clean and unbiased — though with a tiny sample like $n = 8$, pure luck might still put 3 sunny pots in Treatment and only 1 in Control.
2. **Stratified Randomization:** First sort units into big categories (**strata**) you already know matter strongly — like 6th vs. 8th graders, or Sunny vs. Shady spots. Then randomize *inside each stratum* so both groups get an exact 50/50 balance!
3. **Randomized Block / Matched-Pairs Design:** Take the sharpest pairs of near-identical units you can build — identical twins, two halves of the same leaf, or two pots sitting side-by-side on the exact same inch of windowsill (each pair is a **block**). Flip a coin to assign one member of each pair to Treatment and its partner to Control.

### Worked Example: How Matched-Pair Blocking Slashes Noise by 20x!

Suppose Super Fertilizer genuinely adds **$+2.0\text{ cm}$** of growth. You have 4 spots on your porch with wildly different sunlight — from Full Sun down to Deep Shade — and you place **one matched pair of pots** side-by-side at each spot (8 pots total), flipping a coin inside each pair to decide which gets Fertilizer:

| Porch Spot (Block) | Control Pot ($\text{cm}$) | Fertilizer Pot ($\text{cm}$) | Pair Difference $d = \text{Fert} - \text{Control}$ |
| --- | :---: | :---: | :---: |
| **Pair 1 (Full Sun)** | $20.0$ | $22.4$ | **$+2.4\text{ cm}$** |
| **Pair 2 (Partial Sun)** | $15.8$ | $17.6$ | **$+1.8\text{ cm}$** |
| **Pair 3 (Bright Shade)** | $12.2$ | $14.4$ | **$+2.2\text{ cm}$** |
| **Pair 4 (Deep Shade)** | $8.0$ | $9.6$ | **$+1.6\text{ cm}$** |
| **Group Mean** | **$14.0\text{ cm}$** | **$16.0\text{ cm}$** | **$+2.0\text{ cm}$** |

Now watch the magic when we compute uncertainty (using the Standard Error tools from [Unit 2](unit-02-measurement-error-and-uncertainty.md)):

**Analysis A — Ignoring the pairs (treating the two columns as two separate unrelated groups):**
- Control mean $= \frac{20.0 + 15.8 + 12.2 + 8.0}{4} = \frac{56.0}{4} = 14.0\text{ cm}$.
  - Deviations from $14.0$: $+6.0,\; +1.8,\; -1.8,\; -6.0$.
  - Sample variance: $s_C^2 = \frac{36.00 + 3.24 + 3.24 + 36.00}{4 - 1} = \frac{78.48}{3} = 26.16$, so $s_C \approx 5.11\text{ cm}$.
- Fertilizer mean $= \frac{22.4 + 17.6 + 14.4 + 9.6}{4} = \frac{64.0}{4} = 16.0\text{ cm}$.
  - Deviations from $16.0$: $+6.4,\; +1.6,\; -1.6,\; -6.4$.
  - Sample variance: $s_F^2 = \frac{40.96 + 2.56 + 2.56 + 40.96}{4 - 1} = \frac{87.04}{3} \approx 29.01$, so $s_F \approx 5.39\text{ cm}$.
- Mean difference $= 16.0 - 14.0 = +2.0\text{ cm}$, but the unpaired Standard Error of that difference is enormous:

$$
\text{SE}_{\text{unpaired}} = \sqrt{\frac{s_C^2}{4} + \frac{s_F^2}{4}} = \sqrt{\frac{26.16}{4} + \frac{29.01}{4}} = \sqrt{6.54 + 7.25} = \sqrt{13.79} \approx 3.71\text{ cm}
$$

With $\text{SE} \approx 3.71\text{ cm}$, the approximate $95\%$ confidence interval is $2.0 \pm 2(3.71) = [-5.4\text{ cm},\; +9.4\text{ cm}]$. The huge sunlight swings completely drowned out the true $+2.0\text{ cm}$ signal!

**Analysis B — Using the Matched Pairs (subtracting out sunlight inside each block):**
- Look at the four pair differences: $d = [+2.4,\; +1.8,\; +2.2,\; +1.6]$.
- Mean pair difference: $\bar{d} = \frac{2.4 + 1.8 + 2.2 + 1.6}{4} = \frac{8.0}{4} = +2.0\text{ cm}$.
- Deviations from $2.0$: $+0.4,\; -0.2,\; +0.2,\; -0.4$.
- Sample variance of $d$: $s_d^2 = \frac{0.16 + 0.04 + 0.04 + 0.16}{4 - 1} = \frac{0.40}{3} \approx 0.1333$, so $s_d \approx 0.365\text{ cm}$.
- Paired Standard Error:

$$
\text{SE}_{\text{paired}} = \frac{s_d}{\sqrt{4}} = \frac{0.365}{2} \approx 0.18\text{ cm}
$$

Compare the two uncertainties on the **exact same 8 pots**:
- Unpaired $\text{SE} \approx 3.71\text{ cm}$ (signal completely buried!)
- Paired $\text{SE} \approx 0.18\text{ cm}$ (**over 20 times smaller!** Every single pair shows a clear, consistent $+1.6$ to $+2.4\text{ cm}$ boost!)

> [!TIP]
> **George Box's Golden Motto:** *"Block what you can, and randomize what you cannot!"* Pairing or blocking absorbs the big, obvious sources of noise you already know about (sunlight, age, baseline skill), and randomizing inside each block defeats every hidden confounder you don't know about.

### Pause & Check Your Intuition #2

A coach wants to test a new basketball shooting drill with 16 players. Instead of flipping a coin, she lets the first 8 players who arrive at practice try the new drill, and puts the last 8 players who arrive in the regular-drill control group. Why is this a bad idea? How could she use **stratified** or **matched-pair** randomization instead?

<details>
<summary>Check your thinking</summary>

The first 8 players to arrive at practice are probably the **most motivated, punctual, and dedicated** players on the team — a massive confounder! Even if the new drill does nothing, the early-arriving group will likely improve more.

**Better fix (Matched Pairs):** Rank all 16 players by their preseason free-throw percentage, pair #1 with #2, #3 with #4, ..., #15 with #16, and **flip a coin inside each pair** to decide who gets the new drill. That balances skill *and* balances hidden traits like motivation and sleep!

</details>

---

## 3.4 Blinding & Expectancy Effects: Fighting the Tricks Our Own Brains Play

*Reading time: ~4 minutes*

In Berlin in the early 1900s, a horse named **Clever Hans** amazed scientists and crowds across Europe. His trainer would ask, *"Hans, what is $3 + 5$?"* and Hans would tap his front hoof eight times — then stop. He could add, subtract, multiply, and even spell words using a letter board!

A panel of experts examined Hans and swore no trickery was happening. Then a sharp young psychologist named **Oskar Pfungst** ran a simple experiment. He tested Hans under two conditions:
1. The human questioner **knew** the answer and stood where Hans could see them: Hans got about $90\%$ right.
2. The human questioner **did not know** the answer (they pulled a hidden card without looking) *or* Hans wore blinders: Hans's accuracy crashed to **pure random guessing!**

Hans couldn't do math at all. He was an extraordinary reader of tiny, *unconscious* human body language! As Hans's hoof approached the right number, the questioner's posture subtly tensed; the split second Hans hit the right tap, the human relaxed a millimeter and breathed out — and Hans stopped tapping. Even when the questioners swore they stood still as statues, their own expectations leaked out!

### Four Psychological Ghosts That Haunt Unblinded Experiments

1. **Placebo Effect (Positive Expectancy):** Simply *believing* you received real medicine or a "super focus drink" triggers genuine brain-chemistry shifts (like endorphins reducing pain) or boosts your confidence and effort.
2. **Nocebo Effect (Negative Expectancy):** The evil twin of the placebo! Believing you got a substance with nasty side effects — or realizing you're stuck in the "boring control group" — can actually cause headaches, sluggishness, or half-hearted effort.
3. **Observer / Experimenter Expectancy Effect (The Clever Hans Effect):** When the researcher knows who got the "cool new method," they unconsciously stop the stopwatch $0.05\text{ s}$ earlier, smile warmer, give clearer hints, or grade borderline answers more generously.
4. **Hawthorne Effect:** People act differently simply because they know they are being watched and studied! If researchers walk into a classroom with clipboards to test new overhead lights, students sit up straighter and work harder on Day 1 — whether you make the lights brighter *or* dimmer! (This is another reason you need a control group that gets watched the exact same way.)

### The 3 Levels of Blinding (Masking)

To shut down expectancy ghosts, experimentalists use **blinding** (also called **masking** — keeping people from knowing which group is which until the work is locked in):

| Level of Blinding | Who Is Kept in the Dark? | Which Biases It Blocks | Everyday Example |
| --- | --- | --- | --- |
| **Single-Blind** | **Participants** only | Placebo & Nocebo effects | Students taste two identical-looking cups labeled `Cup A` and `Cup B`, not knowing which is the new recipe. |
| **Double-Blind** | **Participants AND the experimenter / measurer** | Placebo, Nocebo, AND Clever Hans / Experimenter Expectancy | A friend pours the cups in another room and seals the key (`A = Brand X`, `B = Brand Y`) in an envelope; the person handing out cups and recording scores has no idea either! |
| **Triple-Blind (Blinded Analysis)** | **Participants, measurer, AND the data analyst** | All of the above + unconscious data cherry-picking during analysis | The analyst receives a table labeled only `Group_1` and `Group_2`, cleans typos and runs every calculation first, and breaks the code seal *only at the very end*. |

> [!TIP]
> **What if you CANNOT blind participants?** You obviously know whether you are jogging outside or sitting on a couch — you can't take a "placebo jog"! Even then, you can almost always **blind the outcome grader** (the person scoring essays or measuring reaction times doesn't know who jogged) AND **blind the data analyst**. Blind every pair of eyes you possibly can!

---

## 3.5 Between-Subjects vs. Within-Subjects Designs (and Counterbalancing)

*Reading time: ~4 minutes*

Imagine you want to test whether classical music or total silence helps middle schoolers solve Sudoku puzzles faster. You face a fundamental design fork in the road:

- **Option 1 — Between-Subjects Design:** Split 30 students into two separate groups. Group 1 (15 kids) solves in silence; Group 2 (15 kids) solves with classical music. Each person tries **only one** condition.
- **Option 2 — Within-Subjects Design (Repeated Measures / Crossover):** Every single one of the 30 students solves one puzzle in silence *and* another puzzle with classical music. Each person acts as **their own control!**

Think about why Option 2 is so tempting: people vary *wildly* in Sudoku skill (one kid finishes in 2 minutes, another takes 14 minutes). In a Between-Subjects test, that huge person-to-person spread creates massive noise. In a Within-Subjects test, you compare Ryan-with-music directly to Ryan-in-silence — canceling out all baseline skill differences just like matched pairs!

### The Trap of Within-Subjects: Order & Carryover Effects

Wait — if everyone tries Silence first and Music second, what happens?
- **Learning / Practice Effect:** On Puzzle #2, everyone is warmed up and faster — making Music look artificially great!
- **Fatigue / Boredom Effect:** On Puzzle #2, everyone's brain is fried — making Music look artificially terrible!
- **Carryover Effect:** The first condition physically or mentally lingers into the second! If you test caffeine at 2:00 PM and decaf at 2:30 PM, the caffeine is *still zooming through your bloodstream* during the decaf test!

### The Two Defenses: Counterbalancing & Washout Periods

1. **Counterbalancing (`AB / BA`):** Randomly assign half your participants to try **Silence first, then Music (`A -> B`)**, and the other half to try **Music first, then Silence (`B -> A`)**! Now practice and fatigue hit both conditions equally and cancel out!
   - What if you have **3 conditions** (`A`, `B`, `C`)? Use a **Latin Square**, where every condition appears once in every position (1st, 2nd, and 3rd):

| Participant Group | Trial 1 | Trial 2 | Trial 3 |
| --- | :---: | :---: | :---: |
| **Order Group 1** | `A` | `B` | `C` |
| **Order Group 2** | `B` | `C` | `A` |
| **Order Group 3** | `C` | `A` | `B` |

2. **Washout Period:** Leave a genuine recovery gap between conditions so the first treatment wears off completely (e.g., test caffeine on Monday and decaf on Thursday, not 20 minutes apart).

| Feature | Between-Subjects Design | Within-Subjects (Crossover) Design |
| --- | --- | --- |
| **Conditions per person** | Only 1 | All conditions |
| **Person-to-person noise** | High (needs more participants) | Very low (each person is their own twin!) |
| **Order / carryover risk** | None | High (must counterbalance + add washout!) |
| **Use when...** | A treatment **permanently changes** the subject (e.g., teaching a secret math trick, surgery, destroying a material). | Effects are **temporary and reversible** (e.g., tasting two drinks, testing two computer mice, background sound). |

### Pause & Check Your Intuition #3

Which design — **Between-Subjects** or **Within-Subjects (Counterbalanced)** — should you pick for each experiment?
1. Testing whether a bright yellow highlight color or plain black text is easier to read quickly on a tablet screen.
2. Testing whether teaching students a secret "mental multiplication shortcut" improves their math speed compared to standard multiplication.

<details>
<summary>Check your thinking</summary>

1. **Within-Subjects (Counterbalanced):** Reading font color leaves no permanent change! Each student can read two different passages of equal difficulty — half read Yellow then Black (`AB`), half read Black then Yellow (`BA`). Comparing each student against themselves removes huge differences in reading speed.
2. **Between-Subjects:** Once you teach someone a clever multiplication shortcut, **they cannot unlearn it!** The knowledge carries over permanently into the control test, so a crossover design breaks. You must randomly split students into two separate groups (and ideally pair them by prior math grade first!).

</details>

---

## 3.6 Factorial Designs ($2 \times 2$): Why "Change One Thing at a Time" Misses the Magic

*Reading time: ~5 minutes*

Almost every elementary science class teaches the rule **"Change only ONE variable at a time!"** — scientists call this **OFAT (One-Factor-at-a-Time)**.

OFAT is great training wheels, **but real-world variables constantly team up!**
- Pour baking soda into a cup: nothing happens.
- Pour vinegar into a cup: nothing happens.
- Combine baking soda *and* vinegar: **volcano eruption!**

If you only tested one ingredient at a time while holding the other at zero, you would conclude that *neither* baking soda nor vinegar causes fizzing!

To catch teamwork between variables, experimentalists use a **$2 \times 2$ Factorial Design**: testing **2 factors** (each at 2 settings, such as Off/On or Low/High) across all **4 possible combinations** in a single unified experiment.

### Worked Example: Paper Airplane Wingtips $\times$ Nose Weight (Synergy!)

Suppose Ryan wants to maximize his paper airplane's flight distance (in meters). He suspects two modifications might help:
- **Factor A (Wing Fold):** Flat Wings vs. Upward Wingtips (small folded flaps at the wing edges)
- **Factor B (Nose Weight):** $0$ Paperclips vs. $1$ Paperclip on the nose

He builds all **4 combinations**, throws them in randomized order (10 throws each in a calm school gym), and computes each combination's mean flight distance:

| | **0 Paperclips (No Weight)** | **1 Paperclip (Weighted Nose)** | **Row Average (Factor A)** |
| --- | :---: | :---: | :---: |
| **Flat Wings** | $4.0\text{ m}$ | $5.0\text{ m}$ | **$(4.0 + 5.0)/2 = 4.5\text{ m}$** |
| **Upward Wingtips** | $4.4\text{ m}$ | **$7.8\text{ m}$** | **$(4.4 + 7.8)/2 = 6.1\text{ m}$** |
| **Column Average (Factor B)** | **$(4.0 + 4.4)/2 = 4.2\text{ m}$** | **$(5.0 + 7.8)/2 = 6.4\text{ m}$** | — |

Look closely at the three separate discoveries hidden inside this tiny 4-number table!

**1. Main Effect of Upward Wingtips (overall average impact of Factor A):**
- Average across both clip settings: $6.1 - 4.5 = \mathbf{+1.6\text{ m}}$.
- Check via each column: at $0$ clips, wingtips add $4.4 - 4.0 = +0.4\text{ m}$; at $1$ clip, wingtips add $7.8 - 5.0 = +2.8\text{ m}$. Average of $+0.4$ and $+2.8$ is $\frac{0.4 + 2.8}{2} = +1.6\text{ m}$.

**2. Main Effect of 1 Paperclip (overall average impact of Factor B):**
- Average across both wing shapes: $6.4 - 4.2 = \mathbf{+2.2\text{ m}}$.
- Check via each row: with Flat Wings, the clip adds $5.0 - 4.0 = +1.0\text{ m}$; with Wingtips, the clip adds $7.8 - 4.4 = +3.4\text{ m}$. Average of $+1.0$ and $+3.4$ is $\frac{1.0 + 3.4}{2} = +2.2\text{ m}$.

**3. The Interaction Effect (The Magic Synergy Bonus!):**
- If the two factors simply added together independently without teaming up, what should **Upward Wingtips + 1 Paperclip** fly?

$$
\text{Pure Additive Prediction} = 4.0 + \underbrace{0.4}_{\text{wingtips alone}} + \underbrace{1.0}_{\text{clip alone}} = 5.4\text{ m}
$$

- What did it *actually* fly? **$7.8\text{ m}$!**
- That extra **$7.8 - 5.4 = +2.4\text{ m}$** is the **Interaction Effect (Synergy Gap)**! You get the exact same $+2.4\text{ m}$ by asking: *"How much bigger is the Wingtips boost WITH a paperclip ($+2.8\text{ m}$) than WITHOUT a paperclip ($+0.4\text{ m}$)?"* Answer: $2.8 - 0.4 = +2.4\text{ m}$!
- Physically, it makes total sense: the nose clip stops the plane from pitching upward and stalling, while the wingtips stop it from rolling sideways — **together**, it slices straight across the gym!

**Why OFAT would have completely missed the $7.8\text{ m}$ champion:** If Ryan followed "change one thing at a time," starting with Flat Wings + $0$ clips ($4.0\text{ m}$), he might test Wingtips first ($4.4\text{ m}$ — barely $+0.4\text{ m}$, easily lost in noise!), say *"Wingtips don't really help, forget 'em,"* and then only test $1$ clip on Flat Wings ($5.0\text{ m}$). He would stop at $5.0\text{ m}$ and **never discover the $7.8\text{ m}$ design!**

### The Other Kind of Interaction: Cancellation (Antagonism)

Not all interactions are friendly teamwork — sometimes a factor **helps** under one setting and **hurts** under another! Look at a quick $2 \times 2$ plant experiment testing **Fertilizer $\times$ Watering**:

| | **Dry Soil** | **Watered Soil** | **Row Average** |
| --- | :---: | :---: | :---: |
| **No Fertilizer** | $10\text{ cm}$ | $14\text{ cm}$ | $12\text{ cm}$ |
| **With Fertilizer** | $6\text{ cm}$ | $22\text{ cm}$ | $14\text{ cm}$ |
| **Effect of Fertilizer** | **$-4\text{ cm}$ (burns dry roots!)** | **$+8\text{ cm}$ (supercharges growth!)** | **Main Effect: $+2\text{ cm}$** |

Look at the danger of reading only the Main Effect ($14 - 12 = +2\text{ cm}$): saying *"Fertilizer adds $+2\text{ cm}$ on average"* hides the entire story! On dry soil it *kills* growth ($-4\text{ cm}$), while on watered soil it *explodes* growth ($+8\text{ cm}$) — a massive $8 - (-4) = +12\text{ cm}$ interaction swing!

> [!IMPORTANT]
> **How to Spot an Interaction Instantly:** Ask one simple question: *"Does the effect of Factor A stay roughly the same across both settings of Factor B, or does it change dramatically?"* If the gap changes size — or flips sign — you have an **interaction effect**, and you must always report *both* factors together!

---

## 3.7 Pilot Studies & Dry Runs: Rehearse Before Opening Night

*Reading time: ~3 minutes*

No musician walks onto a stage in front of 10,000 fans without a soundcheck. No aerospace engineer launches a brand-new rocket without firing the engines on a test stand first. Yet beginners routinely spend weeks designing an experiment, recruit 40 classmates, run the whole thing — and realize halfway through that their timer glitches, their quiz is way too easy, or nobody understood Instruction #3!

Real experimentalists **always** run a **Pilot Study (Dry Run)** first: a mini rehearsal of the entire experiment on 3 to 5 test units (or 2 friends) before launching the real study.

```mermaid
flowchart LR
    A["Draft Protocol and SOP"] --> B["Mini Pilot Study (3 to 5 runs)"]
    B --> C{"Did anything break or look weird?"}
    C -- "Yes (almost always!)" --> D["Fix gear, instructions, or difficulty"]
    D --> B
    C -- "No (clean and smooth!)" --> E["Lock Final Protocol and Start Fresh Main Study"]
```

### Four Disasters a 15-Minute Pilot Catches Early

1. **Equipment & Logistics Bugs:** Your phone screen auto-locks mid-trial, your paper helicopter gets blown sideways by an air vent, or measuring one participant takes 12 minutes instead of 2 minutes.
2. **Ceiling & Floor Effects:** Remember instrument limits from [Unit 2](unit-02-measurement-error-and-uncertainty.md)? If your "focus test" has 10 questions and both pilot friends easily score $10/10$ in silence (**ceiling effect**), then *even a genius study method cannot raise the score above $10/10$!* Your pilot reveals you need a harder 20-question test before wasting 30 classmates' time.
3. **Unclear Instructions:** Watching someone try your experiment reveals every confusing sentence instantly — things that seemed "obvious" inside your own head.
4. **Estimating Noise for Sample Size Planning:** Even 5 pilot runs give you a rough sense of how noisy your measurements are (rough SD), which you'll use in [Unit 4](unit-04-sampling-field-and-ethics.md) to figure out how many participants you actually need!

> [!WARNING]
> **Never Mix Pilot Data Into Your Main Results!** If you tweaked your instructions, changed the quiz difficulty, or moved away from the air vent after your pilot, those pilot numbers came from a *different experiment*. Keep pilot data safely labeled in a `pilot/` folder and start your real experiment with a fresh, clean data sheet.

### Pause & Check Your Intuition #4

Maya plans a study comparing two typing tutorials with 30 classmates. Before recruiting everyone, she runs a quick 2-person pilot and notices: (a) her typing test passage is so short that both testers finish in 18 seconds with zero mistakes, and (b) Tester #2 didn't realize capitalization counted. What specific design flaw did she catch in (a), and should she keep those 2 friends' scores in her final 30-person dataset after she lengthens the passage?

<details>
<summary>Check your thinking</summary>

In (a), Maya caught a classic **ceiling effect** (zero errors and ultra-short duration leave no room to measure improvement between the two tutorials!). In (b), she caught an **unclear instruction / SOP flaw**.

After lengthening the passage and clarifying capitalization, she must **NOT** include those 2 pilot scores in her final dataset — they took a completely different, shorter test under different instructions!

</details>

---

## 5-Line Unit Recap

1. **Confounders** are invisible third actors linked to both treatment and outcome; left uncontrolled, they invent fake miracles or mask real effects.
2. **Control groups** anchor reality: use **negative** (baseline), **positive** (proves your setup works!), **placebo/sham** (isolates belief), and **active** (beats current best) controls strategically.
3. **Randomization** balances *both* known and unknown confounders — and **blocking / matched pairs** slashes noise dramatically ("block what you can, randomize what you cannot!").
4. **Blinding** (Single, Double, and Triple/Blinded Analysis) defeats Placebo, Nocebo, Hawthorne, and Clever Hans experimenter-expectancy effects.
5. **Counterbalancing** rescues Within-Subjects designs from order effects, **$2 \times 2$ Factorial designs** uncover synergy and cancellation interactions that OFAT misses, and **Pilot Studies** catch broken gear and ceiling effects before launch.

---

## Put It Into Practice

- **Interactive Web Lab:** Launch [Interactive Lab 2: Confounder Buster & Randomization Studio](../interactive/index.html) to watch an Observational study get fooled by sunny windows, watch Simple Randomization remove bias, and watch Matched-Pair Blocking crush noise right before your eyes!
- **Hands-On Experiment:** Build real paper helicopters and discover main effects and interaction effects in **Lab 3: The $2 \times 2$ Paper Helicopter Factorial Lab** inside [Hands-On Experiments](../reference/hands-on-experiments.md).
- **Workbook & Quick Reference:** Practice $2 \times 2$ interaction math and flaw-spotting in [Mastery Workbook & Solutions](../reference/mastery-workbook-and-solutions.md), and keep the Design Decision Table handy in [Glossary & Cheat Sheet](../reference/glossary-and-cheat-sheet.md).

**Ready for the next step?** You now know how to build a spotless experiment inside a lab. Next, we step out into the messy real world — where samples can be biased, tiny studies exaggerate wildly, randomization is sometimes impossible, and ethics come first: **[Unit 4: Sampling, Field Reality, Quasi-Experiments & Ethics](unit-04-sampling-field-and-ethics.md) ->**
