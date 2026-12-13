# Unit 4: Sampling, Field Reality, Quasi-Experiments & Ethics

> **Where We Are:** Part II — Designing Fair Tests · [Course Home](../00-START-HERE.md) · Previous: [Unit 3: Designing Clean Experiments](unit-03-experimental-design-core.md) · Next: [Unit 5: Data Architecture, Provenance, Tidy Data & Hygiene](unit-05-data-hygiene-and-tidy-craft.md)

In [Unit 3](unit-03-experimental-design-core.md), you learned how to run a razor-sharp experiment once subjects are in your lab. Now step outside the lab door into the real world, where four huge new questions hit you immediately:

1. **Who actually ended up in your dataset — and who got left out?**
2. **How big a sample do you need before your "microscope" can actually see the truth?**
3. **What do you do when you *cannot* ethically or physically flip a coin to randomize?**
4. **How do you make sure your research respects human beings and reports truth honestly?**

Let's master all four — one crisp bite at a time.

---

## 4.1 Who Made It Into Your Data? Population, Frame & The 5 Selection Biases

*Reading time: ~5 minutes*

Suppose you want to know: *"What fraction of students at Lincoln Middle School play video games more than 2 hours a day?"* You stand outside the Esports Club room after school and poll the first 30 kids who walk out. Every single number you record is accurate. Yet your conclusion — *"93% of our school games 2+ hours daily!"* — is hopelessly wrong.

Why? Because **who gets selected into your data** matters just as much as how you measure them. Always separate three nested layers:

```mermaid
flowchart TD
    P["Target Population (All 900 students at Lincoln Middle School)"] --> F["Sampling Frame (The 520 students who follow the school email newsletter)"]
    F --> S["Actual Sample (The 65 students who actually clicked and finished your survey)"]
```

- **Target Population:** Everyone you actually want to learn about.
- **Sampling Frame:** The real list or pool you actually draw from (already missing anyone not on the list!).
- **Actual Sample:** The specific individuals who end up giving you data.

Whenever the jump from **Population -> Frame -> Sample** systematically filters out certain kinds of people or cases, you suffer from **Selection Bias**. Meet its 5 most famous disguises:

### 1. Survivorship Bias (Abraham Wald & the WWII Bombers)

During World War II, military engineers inspected Allied bomber planes returning from missions over Europe. They mapped every bullet hole on a diagram and noticed thick clusters of holes across the **wings and tail**, but almost *zero* holes on the **engines and cockpit**. Their quick conclusion: *"Bolt heavy steel armor over the wings and tail where the bullets keep hitting!"*

Then mathematician **Abraham Wald** pointed out the invisible missing data: **they were only looking at the planes that survived the trip home!** Planes took hits everywhere at random. A plane shot in the wings could limp back to base and enter the dataset. A plane shot in the engines or cockpit crashed and **never made it into the sample**! Wald's legendary recommendation: **put armor where the bullet holes AREN'T.**

You see survivorship bias everywhere today: news articles celebrate three famous billionaire college dropouts while ignoring the tens of thousands of dropouts who struggled, and people say *"Old 1950s appliances were indestructible!"* because all the flimsy 1950s appliances broke and went to landfills decades ago!

### 2. Volunteer / Self-Selection Bias

Look at almost any online product review page: tons of 5-star raves, tons of 1-star furious rants, and barely any 3-star reviews. Why? Satisfied-enough customers ("this backpack works fine") rarely bother volunteering a review. Only people with extreme feelings select *themselves* into the sample.

### 3. Convenience Sampling

Interviewing whoever happens to be easiest to reach — your friends at your lunch table, or shoppers at a mall at 1:00 PM on a Tuesday (completely missing everyone at school or work!). Easy to collect, terrible at representing the whole population.

### 4. Non-Response Bias

Even if you pick 200 students using a spotless random lottery and email them a survey asking *"How many homework assignments did you miss this month?"*, trouble strikes if 60 overwhelmed students ignore the email! The 140 students who *did* respond are likely more organized — so your non-response quietly biases the average downward.

### 5. Berkson's / Collider Bias (The Sneakiest Trap of All!)

Sometimes selecting on a **combined outcome** creates a totally fake negative relationship between two things that are completely unrelated in reality!

**Worked Example — Why Short Players on an Elite Basketball Team Look Like Better Shooters:**
Imagine 100 middle schoolers where **Height** and **3-Point Shooting Skill** have **zero relationship** (completely independent):

| All 100 Students | Great 3-Point Shooter | Average Shooter | Total | % Great Shooters |
| --- | :---: | :---: | :---: | :---: |
| **Tall** | $10$ | $40$ | $50$ | **$20\%$** ($10/50$) |
| **Short** | $10$ | $40$ | $50$ | **$20\%$** ($10/50$) |

In the real school population, tall kids ($20\%$) and short kids ($20\%$) are equally likely to be great shooters.

Now suppose the varsity coach selects the team using one rule: **you make the team if you are Tall OR a Great 3-Point Shooter** (so the 40 Short + Average Shooters get cut). Look at the **60 players who made the team**:

| Varsity Team Only (60 Players) | Great 3-Point Shooter | Average Shooter | Team Total | % Great Shooters |
| --- | :---: | :---: | :---: | :---: |
| **Tall** | $10$ | $40$ | $50$ | **$20\%$** ($10/50$) |
| **Short** | $10$ | $0$ *(cut!)* | $10$ | **$100\%$** ($10/10$) |

Whoa!! Inside the team, **$100\%$ of short players** are elite shooters compared to only **$20\%$ of tall players**! Did being short *cause* awesome shooting? **No!** Making the team acted as a **collider** (a filter influenced by *both* height and shooting). Tall kids could make the team on height alone, whereas short kids could *only* survive the cut if they compensated with elite shooting!

> [!WARNING]
> **Spot the Collider:** Whenever you look ONLY inside a pre-filtered elite group (hospitalized patients, admitted college students, viral YouTubers, pro athletes), two helpful traits can suddenly look *negatively* correlated purely because having one trait lets you get in without the other!

### Pause & Check Your Intuition #1

A local newspaper puts a poll on its website asking *"Should our city spend \$2 million building a new skatepark?"* Over 1,400 people click and vote — $82\%$ vote "Yes!" The mayor says, *"1,400 is a huge sample, so the whole city clearly wants a skatepark!"* What two errors is the mayor making?

<details>
<summary>Check your thinking</summary>

1. **Volunteer / Self-Selection Bias (and Frame Bias):** Only people who visit that site and feel strongly enough to click — likely skaters and skatepark fans sharing the link in group chats — voted!
2. **Bigger $n$ Never Fixes Selection Bias:** Just like in [Unit 2](unit-02-measurement-error-and-uncertainty.md) where bigger $n$ never removes systematic measurement bias, polling $1,400$ (or $100,000$!) biased volunteers just gives you a super-precise estimate of the *wrong* group.

</details>

---

## 4.2 The Probability Sampling Toolkit: Four Fair Ways to Pick a Sample

*Reading time: ~3 minutes*

When you cook a pot of vegetable soup, you don't need to drink the entire pot to test if it needs salt — **one spoonful works, provided you stir the pot well first!** Probability sampling is how empirical craftsmen "stir the pot" so every member of the sampling frame has a known, nonzero chance of being picked.

| Sampling Method | How It Works | Concrete School Example ($N = 900$) | Biggest Strength | Watch-Out Trap |
| --- | --- | --- | --- | --- |
| **Simple Random Sampling (SRS)** | Every individual has an equal, independent chance (draw names from a hat or RNG). | Randomly pick 90 student ID numbers from the full 900-student roster. | Purest, simplest unbiased baseline. | With small $n$, pure luck can under-represent a small subgroup (e.g., 6th graders). |
| **Stratified Sampling** | Split population into key non-overlapping subgroups (**strata**), then take a random sample *inside each stratum*. | Split into 6th, 7th, and 8th grades (300 each) and randomly pick 30 students from each grade. | Guarantees fair representation of every subgroup and **reduces estimation noise**! | Requires knowing each person's stratum ahead of time. |
| **Cluster Sampling** | Divide population into natural groups (**clusters**), randomly pick a few *whole clusters*, and sample everyone inside them. | Randomly pick 3 homerooms (out of 30) and survey all 30 students in those 3 rooms. | Huge savings in travel, time, and cost in the field. | People inside the same cluster tend to be alike (e.g., same honors track), giving less independent info per person than SRS! |
| **Systematic Sampling** | Pick a random starting point $k$, then select every $m$-th item on a list. | Randomly pick #7 from 1–10, then survey students #7, #17, #27, ..., #897. | Super fast and spreads cleanly across an entire roster or assembly line. | **Periodic pattern trap!** If a list repeats every 10 rows (e.g., every 10th apartment is a penthouse), you sample 100% penthouses! |

> [!TIP]
> **Stratified vs. Cluster (Easy Memory Hook):**
> - **Stratified:** Take **SOME** from **ALL** groups (great for precision!).
> - **Cluster:** Take **ALL** from **SOME** groups (great for saving time and money!).

---

## 4.3 Sample Size & Statistical Power: How Strong Is Your Microscope?

*Reading time: ~4 minutes*

Imagine searching a drop of pond water for microscopic bacteria using a cheap plastic magnifying glass. You squint hard, see nothing, and announce: *"Aha! This pond has zero bacteria!"*

Ridiculous, right? Your tool wasn't strong enough to see something that small! In experiments, the strength of your "statistical microscope" is called **Statistical Power**.

> **Formal Definition — Statistical Power:** The probability that your study will successfully detect a real effect **when that effect truly exists**. Scientists usually aim for at least **$80\%$ power** (an 8-in-10 chance of catching a real effect).

To keep your terminology razor-sharp, look at the two ways any statistical test can go wrong:

| Reality vs. Your Conclusion | You Claim "No Real Effect" | You Claim "Real Effect Detected!" |
| --- | --- | --- |
| **No True Effect Exists** | Correct! ($1 - \alpha$, e.g., $95\%$) | **Type I Error ($\alpha$, False Positive / False Alarm)** — e.g., $5\%$ |
| **A True Effect Really Exists** | **Type II Error ($\beta$, False Negative / Missed Discovery)** — e.g., $20\%$ | **Correct Detection = Power ($1 - \beta$)** — e.g., $80\%$ |

Related to power is a practical planning question: **What is the Minimum Detectable Effect (MDE)?** Your MDE is the *smallest* real effect your planned study has a strong chance (say, $80\%$ power) of spotting. If a realistic tutoring program improves quiz scores by $+3$ points, but your tiny study has an MDE of $+12$ points, running that study is like hunting bacteria with a cereal-box magnifying glass!

### The 4 Levers of Statistical Power

How do you build a stronger microscope? You have exactly **four levers**:

1. **Larger True Effect Size (Stronger Signal):** A giant $+20$-point difference jumps off the page even with small $n$; a subtle $+1$-point nudge needs a much sharper microscope. (You can't fake nature's effect, though making your treatment crisp and consistent prevents watering the signal down!)
2. **Lower Measurement Noise (Cleaner Signal):** Remember [Unit 2](unit-02-measurement-error-and-uncertainty.md) and [Unit 3](unit-03-experimental-design-core.md)! Using a tight Standard Operating Procedure (SOP), calibrated tools, and **Matched-Pair Blocking** slashes random noise — giving you a giant power boost *without adding a single extra participant!*
3. **Bigger Sample Size ($n$):** More observations shrink your Standard Error by $1/\sqrt{n}$. To cut your MDE in half, you need **$4\times$ as many** observations!
4. **Significance Threshold ($\alpha$):** Loosening your false-alarm bar (say from $\alpha = 0.01$ to $\alpha = 0.05$) raises power — *but* lets in more false alarms. Good scientists keep $\alpha$ strict and gain power using Levers 2 and 3 instead.

> [!IMPORTANT]
> **Absence of Evidence Is NOT Evidence of Absence!** When a tiny, underpowered study ($n = 8$) reports *"no statistically significant difference,"* it does **not** prove the treatment doesn't work — it often just proves the microscope was too blurry to tell.

---

## 4.4 Why Underpowered Studies Are Doubly Dangerous: Winner's Curse, Type M & Type S

*Reading time: ~4 minutes*

Most people think running a tiny, noisy study has only one downside: you might miss a real discovery (a False Negative). **Wrong!** Underpowered studies are *doubly* dangerous — because on the rare occasions when they DO get lucky and cross the "statistically significant" line, **they wildly lie about how big the effect is — and can even flip its direction!**

### Worked Example: How Tiny Studies Invent Giant Exaggerations

Suppose a new study app genuinely boosts math quiz scores by a modest, realistic **$+2.0$ points** (True Effect $= +2.0$).

Now suppose Ryan runs a very small, noisy study where the Standard Error of the difference between groups is huge: **$\text{SE} = 4.0$ points**.

Remember from [Unit 2](unit-02-measurement-error-and-uncertainty.md) that to look "statistically significant" (roughly $p < 0.05$, meaning the approximate $95\%$ confidence interval doesn't cross zero), your measured difference has to be at least **$2 \times \text{SE}$** away from zero:

$$
\text{Significance Threshold} \approx 2 \times \text{SE} = 2 \times 4.0 = \mathbf{\pm 8.0\text{ points}}
$$

Pause and stare at that number!
- The **true effect** is only **$+2.0$ points**.
- Any time the study measures $+1.5$, $+2.0$, $+3.5$, or even $+6.0$ points, it falls short of $+8.0$ and gets called *"not statistically significant."*
- The **ONLY** way this tiny study wins a "statistically significant positive!" badge is if random luck blows the measurement all the way up to **$+8.0$ points or higher**!
- Look at the distortion: $\frac{8.0}{2.0} = \mathbf{4\times}$! Every single "significant" positive finding from this tiny study is guaranteed to be **at least $4\times$ the true effect** (at least $300\%$ too big)!

And it gets even crazier:
- **Type M (Magnitude) Error — The Winner's Curse:** Because only extreme lucky spikes clear the significance bar, the "winning" published numbers systematically overestimate reality!
- **Type S (Sign) Error:** With $\text{SE} = 4.0$ around a true mean of $+2.0$, random noise can occasionally plunge all the way down to **$-8.5$ points** (past $-8.0$!). That "statistically significant" study would announce that a genuinely helpful app *horribly harms* students — getting the **sign** completely backwards!

Now watch what happens as you build a stronger microscope by increasing sample size $n$ (or slashing noise with matched-pair blocking):
- **$16\times$ larger $n$** (or $4\times$ lower noise): By the $1/\sqrt{n}$ law, $\text{SE}$ drops by $\sqrt{16} = 4\times$, from $4.0$ down to **$\text{SE} = 1.0$ point** $\rightarrow$ the significance threshold ($\approx \pm 2.0$) sits right on top of the true $+2.0$ effect $\rightarrow$ still only **$\approx 50\%$ power** (a coin flip!).
- **About $2\times$ more data again ($\approx 33\times$ the original $n$):** $\text{SE}$ drops to **$\approx 0.7$ points** $\rightarrow$ the threshold shrinks to **$\approx \pm 1.4$ points** $\rightarrow$ **$\approx 80\%$ power**! Now your study spots the true $+2.0$ effect reliably, estimates land cleanly near $+2.0$, and wrong-sign flips become essentially impossible.

> [!WARNING]
> **Sneak Peek at Unit 8:** When science magazines and TikTok headlines ONLY report the "statistically significant!" studies from tiny underpowered experiments, the public sees a hall of mirrors full of **Winner's Curse** exaggerations — which then "fail to replicate" when someone runs a bigger, cleaner study! (Try this yourself in [Interactive Lab 5](../interactive/index.html)!)

### Pause & Check Your Intuition #2

A tiny startup tests a new energy gum on just 10 volunteers ($\text{SE} = 3.0\text{ points}$ on a focus test). They celebrate a "statistically significant breakthrough of **$+7.0$ points!**" Even if the gum genuinely helps a tiny bit (say $+1.5$ points), why should you bet that a huge follow-up study with 400 people will find a much *smaller* boost than $+7.0$?

<details>
<summary>Check your thinking</summary>

Because of the **Winner's Curse (Type M Error)**! With $\text{SE} = 3.0$ points, the startup needed an observed jump of at least $2 \times 3.0 = +6.0$ points just to call it "significant." The only way a small $+1.5$-point true effect clears a $+6.0$ bar is with a huge burst of lucky random noise stacked on top. When a 400-person study shrinks the noise, that lucky tailwind disappears and the estimate settles back near the modest true value.

</details>

---

## 4.5 When You CANNOT Randomize: Quasi-Experiments & Observational Craft

*Reading time: ~6 minutes*

Randomized Controlled Trials (RCTs) are the gold standard of causal inference — **when you can run them.**

Often, you *can't*:
- **Ethics:** You cannot randomly force 500 teens to smoke cigarettes for 20 years to prove smoking causes lung cancer!
- **Physics & Scale:** You cannot flip a coin to give half of Earth's cities an earthquake or assign one country a new tax law!
- **Cost & Time:** Sometimes the event already happened in the past, and all you have are historical records.

Does empirical science give up? Never! When you cannot randomize, you reach for **Quasi-Experiments** — ingenious real-world designs that hunt for *natural* or *rule-based* fairness. Meet the 4 sharpest tools in the quasi-experimental toolkit:

### 1. Natural Experiments (Randomness Handed to You by Nature or History)

Sometimes luck, geography, or an accidental policy quirk splits people almost as cleanly as a coin flip!

**True Detective Legend — Dr. John Snow & the 1854 London Cholera Outbreak:**
In 1854, most doctors believed deadly cholera spread through smelly "bad air" (miasma). Physician **John Snow** suspected polluted drinking water instead. How could he prove it without poisoning anyone?

He discovered what he called *"The Grand Experiment"*: two rival water companies piped water to the **exact same South London neighborhoods** — literally alternating house by house down the same streets, with residents often not even knowing which company supplied their tap!
- **Southwark & Vauxhall Co.** pumped dirty, sewage-tainted water from downstream in the River Thames.
- **Lambeth Co.** had recently moved its intake pipe *upstream* into clean water.

Rich and poor, old and young, breathing the exact same air on the exact same streets — randomized by underground plumbing! Snow walked door-to-door counting deaths and found:
- **Southwark & Vauxhall houses:** **$315$ cholera deaths** per $10,000$ houses.
- **Lambeth houses:** only **$37$ cholera deaths** per $10,000$ houses!

That was more than an **$8.5\times$ difference** ($315 / 37 \approx 8.51$) — proving water carried cholera decades before anyone confirmed the bacterium under a microscope!

### 2. Difference-in-Differences (DiD)

Suppose **East Middle School** introduces a 15-minute morning reading block in Spring, and its average reading score jumps from **$70$** in Fall to **$78$** in Spring ($+8$ points). Did the reading block cause all $+8$ points?

Wait — kids naturally learn more between Fall and Spring, and maybe the Spring test was slightly easier! To subtract out those time trends, compare East Middle to a very similar nearby school — **West Middle School** — that did *not* add the reading block:

| School | Fall (Before) | Spring (After) | Change ($\text{After} - \text{Before}$) |
| --- | :---: | :---: | :---: |
| **East Middle (Added Reading Block)** | $70$ | $78$ | **$+8\text{ points}$** |
| **West Middle (No Change — Control)** | $65$ | $68$ | **$+3\text{ points}$** |
| **Difference-in-Differences (DiD)** | — | — | $(+8) - (+3) = \mathbf{+5\text{ points}}$ |

Cross-check it the other way! Before the program, East was ahead of West by $70 - 65 = +5$ points. After the program, East was ahead by $78 - 68 = +10$ points. The gap widened by $10 - 5 = \mathbf{+5\text{ points}}$ — exact match!

> [!WARNING]
> **The Parallel Trends Assumption:** DiD works ONLY if East and West would have moved along **parallel tracks** (both gaining $+3$ points) if East hadn't added the reading block. Always plot *earlier* semesters (e.g., last Fall and last Spring) to check whether the two schools were already moving in parallel beforehand!

### 3. Regression Discontinuity (RD)

Suppose a city awards a free Summer Coding Camp scholarship to every 8th grader who scores **$\ge 80$** on a math placement test, and rejects everyone scoring **$< 80$**.

You cannot fairly compare kids who scored $98$ against kids who scored $52$ — they were wildly different students to begin with! **Instead, zoom in right at the razor's edge: compare students who scored $79$ vs. students who scored $80$!**

A student who got $79$ and a student who got $80$ have practically identical math ability — separated by one lucky guess or one tiny slip. Right at the cutoff of $80$, the rule behaves like a **local randomized coin flip**! If students scoring $80$–$81$ suddenly jump ahead of students scoring $78$–$79$ in 9th-grade computer science (a visible "step" right at the cutoff), that jump isolates the causal effect of the Coding Camp. *(Watch-out trap: RD breaks if teachers secretly nudge favorite students from $79$ up to $80$!)*

### 4. Interrupted Time Series (ITS) & Matching / Stratification

- **Interrupted Time Series (ITS):** When there is no separate control group at all (say, an entire city changes its bus schedule on January 1), track the outcome over **many repeated time points before** the switch (e.g., 12 months of student tardy rates) to learn the existing trend and seasonal wiggle, then track 12 months **after** — checking for a sudden cliff-drop or slope shift right on January 1! *(Watch-out: make sure nothing else changed on January 1, like a new attendance policy!)*
- **Matching / Stratification:** Using observational records (say, kids who joined chess club vs. kids who didn't), pair each chess-club student with a non-chess student who matches on prior grades, age, and study hours. **Big caution:** Matching can only balance confounders you *measured and recorded* — hidden unmeasured confounders (like parent encouragement) can still sneak through!

### Bonus Field Reality: A/B Testing & Network Spillover (SUTVA)

Tech companies and websites run thousands of fast online randomized experiments called **A/B tests** (randomly showing half of users Layout A and half Layout B). Even online, a subtle field trap lurks: **Network Spillover (Interference)**.

Suppose a school runs an A/B test of a new "Homework Hint App" by randomly giving it to half the students in a homeroom (Group A) and not the other half (Group B). What happens within 5 minutes? Group A kids lean over and share hints with their Group B best friends! Or on a social network, if Group A gets a new "Challenge a Friend" button and challenges Group B users, Group B's behavior changes *because of Group A's treatment!*

This violates a foundational assumption called **SUTVA (Stable Unit Treatment Value Assumption)** — in plain English: **"No Spillover! One person's outcome must depend ONLY on their own treatment, not on what their neighbor got."** Whenever spillover is likely, randomize at the **cluster level** (whole schools or whole cities) instead of next-door friends!

```mermaid
flowchart TD
    Q1{"Can you randomly assign treatment?"} -- "Yes" --> Q2{"Could friends or neighbors spill effects onto each other?"}
    Q2 -- "No" --> A1["Individual or Blocked RCT (Gold Standard!)"]
    Q2 -- "Yes" --> A2["Cluster-Randomized Trial (Randomize whole classrooms or towns)"]
    Q1 -- "No (ethics, cost, or past event)" --> Q3{"What real-world structure exists?"}
    Q3 -- "Nature or policy coin flip" --> B1["Natural Experiment"]
    Q3 -- "Sharp score or age cutoff" --> B2["Regression Discontinuity (RD)"]
    Q3 -- "Before/after + similar control group" --> B3["Difference-in-Differences (DiD)"]
    Q3 -- "Long timeline before and after" --> B4["Interrupted Time Series (ITS)"]
```

### Pause & Check Your Intuition #3

Match each real-world scenario to the smartest quasi-experimental tool (Natural Experiment, DiD, RD, or Cluster RCT):
1. A school library gives a free e-reader to every student whose reading-benchmark score falls strictly below $60$, and wants to know if the e-reader helped borderline students improve.
2. One state bans smartphones in classrooms starting in Fall 2026; a neighboring state with matching test trends does not.
3. You want to test a "viral study-streak sharing feature" on a homework app where friends motivate each other inside the same school.

<details>
<summary>Check your thinking</summary>

1. **Regression Discontinuity (RD):** Compare students right below $60$ (say $58$–$59$, who got the e-reader) with virtually identical students right above $60$ ($60$–$61$, who missed the cutoff).
2. **Difference-in-Differences (DiD):** Subtract the neighboring state's before-to-after change from the smartphone-ban state's before-to-after change (after checking their pre-2026 trends were parallel!).
3. **Cluster-Randomized Trial:** Because friends share streaks with each other (**network spillover / SUTVA violation**!), randomizing individual students inside the same school contaminates the control group. Randomize entire schools instead!

</details>

---

## 4.6 Internal Validity vs. External Validity: Lab Purity vs. The Messy Real World

*Reading time: ~3 minutes*

Suppose you run a spotless, double-blind, matched-pair lab experiment proving that chewing mint gum boosts memory scores by $+12\%$ among 40 volunteers sitting alone in silent soundproof booths memorizing lists of 3-letter nonsense codes (`XQP`, `MTR`).

Your experiment has rock-solid **Internal Validity** — inside that soundproof booth, mint gum genuinely caused the $+12\%$ boost.

Then a 7th-grade history teacher hands out mint gum in a loud classroom right before a real essay exam — and scores don't budge at all! What broke? **External Validity!**

| Dimension | Plain-English Question | Protected By... | Classic Threat |
| --- | --- | --- | --- |
| **Internal Validity** | *"Did the treatment REALLY cause the effect inside THIS study?"* | Control groups, randomization, blinding, blocking, clean SOPs. | Confounders, Clever Hans expectancy, order/carryover effects. |
| **External Validity** | *"Will this result still hold for OTHER people, places, and real-life settings?"* | Diverse probability sampling, realistic tasks, multi-site replication. | **WEIRD samples**, artificial lab tasks, narrow contexts. |

Two vital sub-concepts every empirical detective watches for:
- **Ecological Validity:** Does the lab test actually resemble real life? Memorizing nonsense syllables in a dark cubicle has low ecological validity compared to studying a real textbook at a kitchen table.
- **WEIRD Samples:** Behavioral scientists coined a famous wake-up acronym noting that for decades, huge numbers of psychology studies tested mostly **W**estern, **E**ducated, **I**ndustrialized, **R**ich, **D**emocratic college undergraduates (often 19-year-old psych majors earning extra credit!) — and then wrote headlines claiming *"Humans behave like X!"* Always ask: *"Who was actually in this sample, and who wasn't?"*

> [!TIP]
> **Which Comes First?** Think of Internal Validity as building a sturdy engine, and External Validity as driving the car across different roads and weather. If a study has terrible *internal* validity (it's confounded!), generalizing a fake result to the whole world is useless. Nail **internal validity first**, then earn **external validity** by testing across diverse people and real-world environments!

---

## 4.7 Experimental Ethics & Data Respect: Science Serves People

*Reading time: ~4 minutes*

You can master every control group, blocking trick, and quasi-experiment in the universe — and still fail as a scientist if you forget the most important rule of all: **people are human beings, not data points.**

Historically, painful mistakes taught the scientific community that good intentions are not enough. Today, human research around the world rests on **three core ethical pillars** (laid out in the landmark *Belmont Report*):

1. **Respect for Persons (Informed Consent & Assent):**
   - Never trick or pressure people into a study. Tell them clearly what they will do, how long it takes, any risks, and that **they can stop at any moment with zero penalty**.
   - For minors (kids and teens under 18), researchers need *both* a parent or guardian's written permission (**Informed Consent**) *and* the student's own voluntary "yes" (**Assent**). Even if a parent says yes, a kid always has the right to say no!
2. **Beneficence ("Do No Harm" & Maximize Good):**
   - Design your study to minimize physical, emotional, or social risk (no embarrassing public rankings, no unsafe household chemicals, no sleep-deprivation stunts!).
   - In medical and field trials, if early monitoring shows a treatment is clearly hurting participants — or is so overwhelmingly lifesaving that withholding it from the control group would be cruel — **you stop the experiment early** to protect people.
3. **Justice (Fair Burden & Fair Benefit):**
   - Never test risky treatments on one vulnerable group while giving the benefits only to a privileged group. Both the effort and the rewards of research should be shared fairly.

### Two Everyday Data-Ethics Habits You Can Practice Starting Today

Even in a middle-school science fair or a home survey, practice two gold-standard habits:

- **Privacy & Anonymization:** Never store classmates' real names next to sensitive data (quiz scores, sleep hours, stress ratings). Assign random ID codes (`S001`, `S002`, ...) and keep any name-to-ID key locked separately — or better yet, never collect names at all! Also watch for **accidental re-identification**: in a class of 25 students, a row labeled *"Age 13, plays tuba, left-handed"* reveals exactly who it is even without a name!
- **Ethical Reporting (Never Bury Inconvenient Truths):** Suppose you spend three weeks testing your favorite "Brain-Boost Music" hypothesis and discover the difference is $0.0\text{ points}$ — or it even slightly *hurt* focus. **Report it honestly!** Hiding "boring" null results or unwelcome outcomes misleads everyone who comes after you — and in medicine, burying negative drug trials literally puts patients in danger. A clean null result is a genuine scientific discovery!

> [!TIP]
> **Ryan's 60-Second Pre-Study Ethics Check:**
> 1. Did every participant (and a parent, if under 18) freely agree after hearing what the study involves?
> 2. Could anyone get physically hurt, stressed, or publicly embarrassed?
> 3. Are names removed so nobody can trace sensitive answers back to a specific classmate?
> 4. Do I promise right now to report the results honestly even if my hypothesis turns out completely wrong?

### Pause & Check Your Intuition #4

Devon wants to test whether "public competition" boosts math speed. Without telling his classmates they are in an experiment, he secretly records everyone's quiz scores, posts a ranked "Top 5 & Bottom 5" leaderboard with students' initials on the hallway wall, and plans to delete the experiment if competition doesn't win. Identify **three ethical violations** in Devon's plan and explain how to redesign it ethically!

<details>
<summary>Check your thinking</summary>

1. **Violates Respect for Persons (No Consent / Assent):** Classmates were secretly enrolled without knowing or having the chance to decline.
2. **Violates Beneficence & Privacy:** Posting a "Bottom 5" hallway leaderboard with initials causes public embarrassment — and initials in a small class easily re-identify classmates!
3. **Violates Ethical Reporting:** Planning to throw away the results if his favorite idea fails creates reporting bias (the file-drawer problem).

**Ethical Redesign:** Ask classmates (with teacher/parent permission) to voluntarily opt in, test *private* self-competition ("try to beat your own previous score!") vs. anonymous team averages instead of public shaming, store scores under anonymous IDs, and report whatever the numbers show!

</details>

---

## 5-Line Unit Recap

1. **Selection biases** (Survivorship, Volunteer, Convenience, Non-Response, and Berkson's/Collider bias) poison your sample *before* analysis even begins — and bigger $n$ never fixes a biased sample!
2. **Probability sampling** (SRS, Stratified, Cluster, Systematic) gives you fair, transparent ways to represent a population cleanly.
3. **Statistical Power** is the strength of your microscope; boost it with bigger $n$ and lower noise (blocking + clean SOPs), never by pretending "not significant" proves zero effect.
4. **Underpowered studies are doubly dangerous:** they miss real discoveries *and* trigger the **Winner's Curse** (wild Type M exaggeration) and even **Type S** (wrong-sign) errors whenever they get lucky!
5. When RCTs are impossible, **Quasi-Experiments** (Natural Experiments, DiD, RD, ITS) plus **cluster randomization** (for spillover/SUTVA), careful **external-validity** checks, and **ironclad ethics** (Consent/Assent, Beneficence, Justice, Privacy, Honest Reporting) keep your science trustworthy and humane.

---

## Put It Into Practice

- **Interactive Web Labs:** Revisit [Interactive Lab 2: Confounder Buster & Randomization Studio](../interactive/index.html), then jump into **[Interactive Lab 5: Replication & File-Drawer Simulator](../interactive/index.html)** — crank sample size $n$ down and watch the **Winner's Curse** blow up published effects right before your eyes!
- **Hands-On Experiment:** Run **Lab 4: The Blind Taste Test & Jar-Sampling Audit** in [Hands-On Experiments](../reference/hands-on-experiments.md) to experience double-blinding and compare convenience vs. stratified vs. random sampling with your own hands!
- **Workbook & Quick Reference:** Practice DiD tables, survivorship-bias detective cases, and design challenges in [Mastery Workbook & Solutions](../reference/mastery-workbook-and-solutions.md), and grab the complete Study Design Decision Table in [Glossary & Cheat Sheet](../reference/glossary-and-cheat-sheet.md).

**Part II Complete!** You now know how to design fair experiments, sample fairly, avoid low-power mirages, and protect people ethically. Ready for **Part III: Data Craft** — where raw measurements start pouring in and you learn to keep your datasets spotless, tidy, and leak-free? Head straight to **[Unit 5: Data Architecture, Provenance, Tidy Data & Hygiene](unit-05-data-hygiene-and-tidy-craft.md) ->**
