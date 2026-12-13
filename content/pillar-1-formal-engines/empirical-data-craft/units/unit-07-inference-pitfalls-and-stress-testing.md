# Unit 7: Statistical Inference in Practice, Pitfalls & Stress-Testing

> **Part IV: From Data to Trustworthy Knowledge**
> **Where We Are:** [Course Roadmap](../00-START-HERE.md) · **Previous:** [Unit 6: Exploratory Data Analysis & Honest Visualization](unit-06-eda-and-honest-visualization.md) · **Next:** [Unit 8: Reproducibility, Lab Notebooks, Replication & Scientific Craft](unit-08-reproducibility-and-scientific-craft.md) · **Hands-On:** [Interactive Web Lab](../interactive/index.html)
> **Estimated Reading Time:** ~25–30 minutes (8 bite-sized chunks of 3–5 minutes each — pause whenever you like!)

---

You have asked a sharp question ([Unit 1](unit-01-questions-and-operationalization.md)), measured carefully ([Unit 2](unit-02-measurement-error-and-uncertainty.md)), built a fair, unbiased experiment ([Unit 3](unit-03-experimental-design-core.md) and [Unit 4](unit-04-sampling-field-and-ethics.md)), kept your data spotless ([Unit 5](unit-05-data-hygiene-and-tidy-craft.md)), and actually *looked* at every plot with your own eyes ([Unit 6](unit-06-eda-and-honest-visualization.md)).

Now comes the moment of truth: **What can you honestly claim your data proves — and how do you keep from fooling yourself?**

That question is the heart of **statistical inference**. And fair warning: this is where even Ph.D. scientists trip up if they rely on mechanical recipes instead of clear thinking. By the end of this unit, you will understand $p$-values better than most news reporters, spot statistical traps in seconds, and know how to stress-test your own results like a pro.

---

## 7.1 Beyond "Yes or No": Why Estimation Beats Binary Verdicts

Imagine you have brutal spring allergies, and a doctor hands you a brand-new pill. You ask: *"Does it actually help?"*

Suppose the doctor only flashes a green traffic light and says: **"YES! Statistically significant!"**

Would you immediately pay \$80 a month for it? Probably not! You would immediately ask two much smarter questions:
1. **How much does it help?** Does it cut my sneezes from 30 a day down to 5 — or from 30 down to 29.7?
2. **How sure are we about that number?** Could the true improvement be anywhere from 1 to 25 fewer sneezes (super noisy!), or is it tightly pinned between 18 and 22 fewer sneezes?

A bare **"Statistically Significant! (Yes/No)"** label throws away *both* of those answers! It turns rich scientific evidence into a crude on/off light switch.

Modern empirical craft favors **Estimation Thinking** over binary verdicts. Whenever you report a result, lead with two partners working side by side:
- **Effect Size (Point Estimate):** Your best numerical estimate of *how big* the difference or relationship is (e.g., "$+2.4\text{ m}$ farther flight").
- **Confidence Interval (Uncertainty Range):** The range of plausible values for the true effect, built using the Standard Error ($\text{SE}$) you learned in [Unit 2](unit-02-measurement-error-and-uncertainty.md) (roughly $\text{Estimate} \pm 2 \times \text{SE}$ for an approximate 95% confidence interval).

```mermaid
flowchart LR
    Q["Empirical Question"] --> E["Point Estimate (How big is the effect?)"]
    Q --> CI["95% Confidence Interval (How noisy is our estimate?)"]
    E --> D["Honest, Practical Conclusion"]
    CI --> D
```

Watch how much clearer four hypothetical paper-airplane experiments look when you see **Effect Size + 95% CI** instead of just "Significant? Yes/No":

| Study | Extra Distance (Point Estimate) | 95% Confidence Interval | Old "Yes/No" Label | What the Data *Actually* Tells You |
| :--- | :---: | :---: | :---: | :--- |
| **Study A** | $+2.40\text{ m}$ | $[+1.80,\ +3.00]\text{ m}$ | Significant | **Big AND precise.** Clearly a real, useful upgrade! |
| **Study B** | $+0.05\text{ m}$ ($5\text{ cm}$) | $[+0.03,\ +0.07]\text{ m}$ | Significant | **Real, yet tiny.** Zero is ruled out, but who cares about 5 cm? |
| **Study C** | $+2.10\text{ m}$ | $[-0.50,\ +4.70]\text{ m}$ | Not significant | **Too noisy to tell!** Could be huge ($+4.7\text{ m}$) or zero — collect more trials! |
| **Study D** | $+0.10\text{ m}$ | $[-0.20,\ +0.40]\text{ m}$ | Not significant | **Tightly pinned near zero.** Strong evidence there is no meaningful boost. |

Look at Studies C and D: a binary "Not significant" stamp treats them as identical — even though Study C says *"We don't know yet; there might be a massive effect!"* and Study D says *"We checked carefully; any real effect is tiny at best."*

> [!IMPORTANT]
> **What "95% Confidence" Actually Means:** A 95% confidence interval does **not** mean "there is a 95% chance the true number is bouncing around inside this box." The true value is fixed — it's our *interval* that varies from sample to sample! Think of a 95% CI like a ring-toss game where your throwing technique lands around the peg 95% of the time in the long run. On any single toss, the ring either captured the peg or missed — and you are using a 95%-reliable net.

---

## 7.2 Effect Sizes Made Concrete: Raw Units, Cohen's $d$, and Risk Headlines

How do you communicate *"How big is it?"* clearly? Empiricists use three main tools, depending on what they are measuring.

### 1. Raw (Unstandardized) Effect Size
Whenever your units already make immediate real-world sense, **keep them!**
- *"The new wing fold added $+2.4\text{ m}$ of flight distance."*
- *"Spacing out study sessions added $+4.0$ points on a 100-point quiz."*
- *"The lighter running shoes shaved $-0.35\text{ s}$ off a 100-meter sprint."*

Raw units are king for practical decisions because a human immediately knows whether 4 points or 0.35 seconds matters to them.

### 2. Standardized Effect Size: Cohen's $d$
What if one school grades quizzes out of 20, another grades out of 100, and a third measures reaction time in milliseconds? You cannot directly compare "$+2$ quiz points" to "$-45\text{ ms}$."

To compare sizes across different scales, we measure the gap between two group averages in units of the typical spread (**pooled standard deviation**, $s_{\text{pooled}}$). That universal ruler is called **Cohen's $d$**:

$$d = \frac{\bar{x}_1 - \bar{x}_2}{s_{\text{pooled}}}$$

When the two groups have sample sizes $n_1$ and $n_2$ and sample standard deviations $s_1$ and $s_2$:

$$s_{\text{pooled}} = \sqrt{\frac{(n_1 - 1)s_1^2 + (n_2 - 1)s_2^2}{n_1 + n_2 - 2}}$$

(When $n_1 = n_2$, this simplifies nicely to $s_{\text{pooled}} = \sqrt{\frac{s_1^2 + s_2^2}{2}}$.)

**Worked Small-Number Example:**
Suppose Ryan compares two ways of preparing for a science quiz with $n_1 = 5$ students using **Active Recall Flashcards** and $n_2 = 5$ students **Re-reading Notes**:
- **Flashcards ($n_1 = 5$):** `77, 81, 85, 88, 89`
  - Mean: $\bar{x}_1 = \frac{77 + 81 + 85 + 88 + 89}{5} = \frac{420}{5} = 84.0$
  - Deviations from $84.0$: $-7, -3, +1, +4, +5$
  - Sum of squared deviations: $(-7)^2 + (-3)^2 + 1^2 + 4^2 + 5^2 = 49 + 9 + 1 + 16 + 25 = 100$
  - Sample variance: $s_1^2 = \frac{100}{5 - 1} = 25.0 \implies s_1 = \sqrt{25.0} = 5.0$
- **Re-reading ($n_2 = 5$):** `75, 76, 79, 83, 87`
  - Mean: $\bar{x}_2 = \frac{75 + 76 + 79 + 83 + 87}{5} = \frac{400}{5} = 80.0$
  - Deviations from $80.0$: $-5, -4, -1, +3, +7$
  - Sum of squared deviations: $(-5)^2 + (-4)^2 + (-1)^2 + 3^2 + 7^2 = 25 + 16 + 1 + 9 + 49 = 100$
  - Sample variance: $s_2^2 = \frac{100}{5 - 1} = 25.0 \implies s_2 = \sqrt{25.0} = 5.0$
- **Pooled SD:** $s_{\text{pooled}} = \sqrt{\frac{25.0 + 25.0}{2}} = \sqrt{25.0} = 5.0$
- **Cohen's $d$:**

$$d = \frac{84.0 - 80.0}{5.0} = \frac{4.0}{5.0} = 0.80$$

The flashcard group scored **$0.80$ standard deviations higher** than the re-reading group!

| Cohen's $d$ (Magnitude) | Rough Intuition | Everyday Visual |
| :---: | :---: | :--- |
| **$0.2$** | Small | Real, but subtle — the two groups overlap heavily; hard to spot with the naked eye. |
| **$0.5$** | Medium | Noticeable to a careful observer (roughly the average height gap between 14-year-olds and 18-year-olds). |
| **$0.8+$** | Large | Jumps off the page — the two groups have clearly shifted apart. |

> [!TIP]
> **Context Always Wins!** Statistician Jacob Cohen himself warned not to worship $0.2 / 0.5 / 0.8$ blindly. A cheap vaccine or safety tweak with $d = 0.1$ that saves 10,000 lives a year is *enormously* important, while a \$5,000 tutor program with $d = 0.2$ might not be worth the cost.

### 3. Relative Risk vs. Absolute Risk (How Headlines Scare You!)
Picture this viral headline scrolling across your feed:

> **"SHOCKING STUDY: EATING MIDNIGHT PICKLES DOUBLES YOUR RISK OF RARE TOE-TWITCH SYNDROME!"**

Sounds terrifying, right? Time to throw away the pickle jar? Hold on — look at the actual numbers behind the headline:
- **Without midnight pickles (baseline risk):** $1$ in $1{,}000$ people gets Toe-Twitch Syndrome $= 0.1\%$.
- **With midnight pickles (exposed risk):** $2$ in $1{,}000$ people gets Toe-Twitch Syndrome $= 0.2\%$.

Watch how two completely different ways of reporting the *exact same numbers* tell totally different stories:
- **Relative Risk ($\text{RR}$):** $\text{RR} = \frac{0.2\%}{0.1\%} = 2.0$ — a $+100\%$ relative increase (*"DOUBLES YOUR RISK!"*).
- **Absolute Risk Increase ($\text{ARI}$):** $\text{ARI} = 0.2\% - 0.1\% = +0.1$ percentage points — only **$1$ extra person out of every $1{,}000$!**

You can also flip the absolute change upside down to get the **Number Needed to Harm ($\text{NNH}$)** (or **Number Needed to Treat, $\text{NNT}$**, for helpful treatments):

$$\text{NNH} = \frac{1}{0.001} = 1{,}000$$

That means $1{,}000$ people would have to eat midnight pickles just to cause **one** extra case! Meanwhile, if a disease's baseline risk jumped from $20\%$ to $40\%$, the Relative Risk would *still* be $2.0$ ("doubles your risk!"), yet the Absolute Risk Increase would be **$+20$ percentage points** ($200$ extra people per $1{,}000$ — two hundred times bigger in real life!).

> [!WARNING]
> **Headline Survival Rule:** Whenever you hear *"DOUBLES your risk!"*, *"SLASHES danger by 50%!"*, or *"300% more likely!"*, immediately ask: **"Relative to what baseline? What are the two absolute percentages?"** If an article hides the baseline risk, it is selling drama instead of clarity.

#### Pause & Check Your Intuition #1
Two ads compete for your attention:
- **Ad A (Energy Drink):** *"Cuts late-night spelling blunders by 50%!"* (Fine print: blunder rate dropped from $0.4\%$ of words to $0.2\%$ of words.)
- **Ad B (Practice Quiz Routine):** *"Boosts test pass rates by 25%!"* (Fine print: pass rate rose from $60\%$ of students to $75\%$ of students.)

Which one had the bigger *relative* percentage headline, and which one had the much bigger *absolute* real-world impact?

<details>
<summary>Check your thinking</summary>

- **Ad A** has the flashier *relative* headline ($50\%$ reduction, since $\frac{0.4\% - 0.2\%}{0.4\%} = 50\%$), **but** the *absolute* reduction is only **$0.2$ percentage points** ($2$ fewer blunders per $1{,}000$ words, $\text{NNT} = 500$ words!).
- **Ad B** has a smaller *relative* headline ($25\%$ relative boost, since $\frac{75\% - 60\%}{60\%} = 25\%$), **yet** the *absolute* impact is a massive **$+15$ percentage points** ($150$ more students passing out of every $1{,}000$!).
- **Lesson:** Relative percentages can make tiny effects look giant when the baseline is small. Always check the **absolute change**!

</details>

---

## 7.3 What a $p$-Value ACTUALLY Is (and the 5 Big Myths)

Imagine your friend challenges you to a coin-flip bet, and you suspect their coin is secretly weighted toward Heads. You borrow the coin, flip it **$10$ times**, and get **$9$ Heads and $1$ Tail**.

Whoa! Nine out of ten feels suspicious. Before accusing your friend of cheating, you ask a sharp statistical question:

> *"Suppose the coin is 100% fair — zero cheating at all. How often would pure random luck produce a result at least as extreme as 9 Heads out of 10?"*

Let's count it out with exact math!
- Every flip has $2$ equally likely outcomes, so $10$ flips have $2^{10} = 1{,}024$ possible sequences.
- How many sequences have $10$ Heads? Exactly **$1$**.
- How many sequences have $9$ Heads (meaning $1$ Tail in any of the $10$ spots)? Exactly **$10$**.
- So getting $9$ or $10$ Heads happens in $1 + 10 = 11$ ways.
- Because we care about extreme bias in *either* direction (a coin weighted to Tails could have given $9$ or $10$ Tails, another $11$ ways), the total "at least this extreme" outcomes are $11 + 11 = 22$ ways.

$$p\text{-value} = \frac{22}{1{,}024} \approx 0.0215 \quad (2.15\%)$$

**Congratulations — you just computed a genuine exact $p$-value!**

Here is the plain-English definition you should carve into stone:

> **The $p$-Value:** *If there were truly **NO effect at all** (the null hypothesis $H_0$ is true), the $p$-value is the probability that random chance alone would produce a result at least as extreme as the one we observed.*

In probability shorthand:

$$p = P(\text{data this extreme or more} \mid H_0\text{ is true})$$

Read that vertical bar $\mid$ as **"assuming..."** or **"given..."**. Notice the direction! A $p$-value starts by **assuming** $H_0$ is true and asks how surprising the *data* would be. It does **NOT** tell you $P(H_0\text{ is true} \mid \text{data})$!

> [!WARNING]
> **Watch Out for the Prosecutor's Fallacy (Flipping the Conditional)!**
> Mixing up $P(A \mid B)$ and $P(B \mid A)$ is one of the sneakiest logic traps in human history. Compare these two statements:
> - Probability a person is a U.S. citizen **given** they are President of the United States: **$100\%$**.
> - Probability a person is President of the United States **given** they are a U.S. citizen: **$0.0000003\%$** (about 1 in 330 million!).
>
> Flipping the order completely changes the meaning! In the exact same way, $P(\text{weird data} \mid \text{no effect})$ is **NOT** the same as $P(\text{no effect} \mid \text{weird data})$.

### The 5 Big $p$-Value Myths

| Myth (WRONG!) | Reality (TRUE!) |
| :--- | :--- |
| **Myth 1:** *"$p = 0.03$ means there is only a 3% chance the null hypothesis is true (and a 97% chance my theory is right)."* | **FALSE.** A $p$-value *assumes* the null is true; it never computes the probability that any hypothesis is true. If you test a totally impossible claim (like psychic telepathy), $p = 0.03$ is almost certainly a lucky fluke, NOT a 97% proof of telepathy! |
| **Myth 2:** *"$p = 0.03$ means there is only a 3% chance my result happened by mistake / will fail to replicate."* | **FALSE.** False-positive rates among published results also depend on statistical power ([Unit 4](unit-04-sampling-field-and-ethics.md)) and how often your hypothesis is plausible beforehand (we will see this dramatized in [Unit 8](unit-08-reproducibility-and-scientific-craft.md)!). |
| **Myth 3:** *"A smaller $p$-value means a bigger, more important effect."* | **FALSE.** A tiny, meaningless effect can get $p < 0.0001$ if the sample size $n$ is gigantic — as you'll see in Section 7.4! |
| **Myth 4:** *"$p = 0.049$ proves an effect is real, while $p = 0.051$ proves there is no effect."* | **FALSE.** There is no magic cliff at $0.05$! That cutoff is just an arbitrary historical convenience. As psychologists Rosnow and Rosenthal joked: *"Surely, God loves the .06 nearly as much as the .05."* |
| **Myth 5:** *"$p > 0.05$ proves the treatment has zero effect."* | **FALSE.** A large $p$-value often just means your study was too small or noisy to see the effect. **Absence of evidence is not evidence of absence!** |

---

## 7.4 Statistical Significance vs. Practical Significance

Think of sample size $n$ as the magnification power of a microscope. With a giant electron microscope, you can spot a speck of dust one-thousandth of a millimeter wide — it is *100% real* (statistically detectable!), yet completely harmless (practically tiny!). Conversely, with a blurry toy magnifying glass, you could miss an entire beetle crawling right past you.

Watch both extremes happen with exact numbers:

### Extreme 1: Giant Sample ($n = 100{,}000$), Tiny Useless Effect -> $p < 0.0001$!
Suppose a tech company tests changing a button's shade of blue on **$n = 100{,}000$ students** using a 10-point focus score ($\text{SD} = 1.0$). The average change is a microscopic **$+0.02$ points** (literally two-hundredths of a single point on a 10-point scale — completely unnoticeable to any human!).
- Standard Error: $\text{SE} = \frac{\text{SD}}{\sqrt{n}} = \frac{1.0}{\sqrt{100{,}000}} \approx 0.00316$
- How many SEs away from zero is $+0.02$? $z = \frac{0.02}{0.003162} \approx 6.32$
- Two-sided $p$-value: **$p \approx 0.00000000025$** (way smaller than $0.0001$!).

**"HIGHLY STATISTICALLY SIGNIFICANT ($p < 0.0001$)!"** screams the marketing slide — for a $+0.02$-point difference nobody will ever feel!

### Extreme 2: Tiny Sample ($n = 8$), Huge Real Effect -> $p = 0.20$!
Now suppose a teacher tries a genuinely awesome new study workshop on just **$n = 8$ students**. Their quiz scores jump by a huge **$+6.0$ points** on a 100-point test (more than half a letter grade!), with $\text{SD} = 12.0$ points of student-to-student variation.
- Standard Error: $\text{SE} = \frac{12.0}{\sqrt{8}} \approx 4.24$ points
- Test statistic (with $\text{df} = 8 - 1 = 7$): $t = \frac{6.0}{4.2426} \approx 1.41$
- Two-sided $p$-value: **$p = 0.20$**!

A robotic "significant/not significant" thinker would stamp **"FAILED — NO EFFECT"** and throw away a potentially fantastic teaching method! In reality, the study was simply **underpowered** ([Unit 4](unit-04-sampling-field-and-ethics.md)): **absence of evidence is not evidence of absence!**

### The $2 \times 2$ Reality Check

| | **Practically Important Effect Size** | **Practically Tiny Effect Size** |
| :--- | :--- | :--- |
| **Statistically Clear (Small $p$, CI excludes $0$)** | **Jackpot!** Real, detectable, and matters in real life. | **Microscope Trap!** Detectable only because $n$ was huge — don't overhype it. |
| **Statistically Unclear (Large $p$, CI includes $0$)** | **Inconclusive / Underpowered!** Promising lead — run a larger, cleaner follow-up study! | **Likely a Dud!** If the 95% CI is also tightly near zero, you can safely move on. |

#### Pause & Check Your Intuition #2
Compare two reports about two different reading apps:
1. **App Alpha:** Tested on $n = 50{,}000$ kids; improved reading scores by $+0.05$ points out of $100$ ($\text{SD} = 3.0$, $p = 0.0002$).
2. **App Beta:** Tested in a small pilot on $n = 10$ kids; improved reading scores by $+5.0$ points out of $100$ ($\text{SD} = 11.0$, $p = 0.18$).

A school principal says: *"App Alpha clearly works because $p = 0.0002$, and App Beta clearly failed because $p = 0.18$."* What would you politely tell the principal?

<details>
<summary>Check your thinking</summary>

Both parts of the principal's conclusion confuse **statistical significance** with **practical importance**:
1. **App Alpha** has $p = 0.0002$ ONLY because $n = 50{,}000$ shrinks the standard error to $\text{SE} = \frac{3.0}{\sqrt{50{,}000}} \approx 0.0134$ (giving $z \approx 3.73$). A $+0.05$-point improvement out of $100$ is virtually zero in real life — definitely not worth buying!
2. **App Beta** did *not* "prove failure." With only $n = 10$, the noise is large ($\text{SE} = \frac{11.0}{\sqrt{10}} \approx 3.48$, $t \approx 1.44$, $p \approx 0.18$). A $+5.0$-point jump is practically huge if real — it simply needs a properly powered follow-up experiment before deciding!

</details>

---

## 7.5 The Garden of Forking Paths & Researcher Degrees of Freedom

Imagine walking into a vast hedge maze with dozens of branching footpaths. Every time you analyze a dataset, you face a series of tiny, reasonable-looking choices:
- *Should I drop that one super-slow measurement as an outlier, or keep it?*
- *Should I compare the mean or the median?*
- *Should I split the results by grade level, or by morning vs. afternoon?*
- *Should I stop collecting data today, or gather 10 more trials?*

Statisticians Andrew Gelman and Eric Loken named this maze **The Garden of Forking Paths**, and researchers Joseph Simmons, Leif Nelson, and Uri Simonsohn called all those flexible choices **Researcher Degrees of Freedom**.

```mermaid
flowchart TD
    R["Raw Dataset"] --> F1{"Fork 1: Outliers?"}
    F1 -->|"Keep all"| F2A{"Fork 2: Metric?"}
    F1 -->|"Drop top 5%"| F2B{"Fork 2: Metric?"}
    F2A -->|"Mean"| S1["p = 0.14 (Not sig)"]
    F2A -->|"Median"| S2["p = 0.09 (Not sig)"]
    F2B -->|"Mean"| S3["p = 0.08 (Not sig)"]
    F2B -->|"Median (Afternoon only)"| S4["p = 0.03 (FOUND ONE!)"]
```

Here is the scary part: **you don't have to be dishonest to get fooled here!** Even a well-meaning scientist who tries a few tweaks until the numbers "make sense" has quietly ruined the math behind their $p$-value. Let's meet the **Four Big Inference Traps** hiding inside the garden.

### Trap 1: $p$-Hacking (Data Dredging)
**$p$-hacking** means trying many different analysis tweaks — swapping outcomes, testing different subgroups, adding or dropping covariates, changing outlier cutoffs — until one combination dips below $p < 0.05$, and then reporting *only* that lucky path as if it were your plan all along.

It is the statistical equivalent of flipping a fair coin 200 times until you finally film 6 Heads in a row, deleting the other 194 flips, and uploading a 10-second TikTok titled **"PROOF I HAVE TELEKINESIS!"**

### Trap 2: Optional Stopping (Peeking)
Suppose you run an experiment with zero real effect, and you promise yourself: *"I'll check the $p$-value after every 5 participants. If $p < 0.05$, I'll celebrate and stop! If $p \ge 0.05$, I'll keep collecting data."*

Why does **peeking** break the rules? Think of the average of pure noise as a wandering tightrope walker wobbling left and right around zero. Occasionally, by sheer luck, the wobble swings far enough to cross the $p < 0.05$ line — before drifting right back toward zero later. If you **peek and stop** the moment it crosses, you lock in every lucky wobble and never let future data pull it back!
- At a single fixed sample size ($n = 25$), pure noise triggers $p < 0.05$ just **$5\%$** of the time.
- If you peek every 5 participants up to $n = 25$ (5 looks), your false-positive rate jumps from $5\%$ to **$\sim 14\%$**!
- If you peek every 5 participants up to $n = 50$ (10 looks), it climbs to **$\sim 20\%$** — four times higher than advertised!

**Golden Rule:** Lock in your target sample size (or use a formal pre-planned sequential stopping rule) *before* looking at the results!

### Trap 3: Multiple Comparisons (The 20-Color Jelly Bean Problem!)
Inspired by Randall Munroe's legendary *xkcd* comic *"Significant,"* imagine someone suspects jelly beans cause acne. Scientists test jelly beans overall: no effect ($p > 0.05$). Someone says: *"Wait — maybe it's only a specific COLOR!"*

So the lab tests **20 different jelly bean colors** (red, blue, green, purple, ..., mauve), each at the standard $\alpha = 0.05$ cutoff — even though **NOT A SINGLE COLOR actually causes acne!**

Let's calculate the probability they still get a bogus "statistically significant!" headline by pure luck:
- On any *one* pure-noise test, the chance of avoiding a false alarm is $1 - 0.05 = 0.95$ ($95\%$).
- Across $20$ independent pure-noise tests, the chance that **ALL 20** avoid a false alarm is $0.95^{20} \approx 0.3585$ ($35.85\%$).
- Therefore, the chance of getting **AT LEAST ONE** false "discovery" purely by random luck is:

$$P(\text{at least 1 false positive}) = 1 - 0.95^{20} \approx 1 - 0.3585 = 0.6415 \approx 64.2\%$$

And on average, you *expect* $20 \times 0.05 = 1.0$ fake discovery every time you run the 20-color screen! Tomorrow's newspaper headline: **"GREEN JELLY BEANS LINKED TO ACNE ($p < 0.05$)!"**

**How real scientists guard against Multiple Comparisons:**
1. **Bonferroni Correction (The Strict Shield):** Divide your threshold $\alpha$ by the number of tests $m$, giving $\alpha_{\text{new}} = \frac{\alpha}{m}$. For 20 jelly bean colors: $\alpha_{\text{new}} = \frac{0.05}{20} = 0.0025$. Now the chance of *any* false alarm across all 20 tests drops to $1 - (1 - 0.0025)^{20} \approx 4.88\% \le 5\%$!
   - *Trade-off:* Super safe for small families of tests (say 5 to 20), but if you're scanning 20,000 genes, dividing by 20,000 makes the bar so ultra-strict ($0.0000025$) that you'll miss real discoveries!
2. **False Discovery Rate — FDR (The Smart Screening Net, e.g., Benjamini–Hochberg):** When testing thousands of candidates (genes, brain regions, website features), instead of demanding *"zero false alarms anywhere,"* FDR controls the **fraction of your flagged winners that are duds** (for instance, *"at most 5% of the 40 genes on my shortlist are false leads"*). It keeps your power high while still preventing your shortlist from filling up with noise!

### Trap 4: HARKing (Hypothesizing After the Results are Known)
Imagine a cowboy firing an arrow blindly into the side of a barn, walking over to where it landed, pulling out a paintbrush, and painting a bright red bullseye right around the arrow. *"Look! A bullseye!"*

That is the **Texas Sharpshooter Fallacy**, and in science it is called **HARKing** (**H**ypothesizing **A**fter the **R**esults are **K**nown). If you browse your data, spot a weird pattern (*"Whoa, left-handed seventh-graders scored higher on rainy Tuesdays!"*), and then write your report claiming *"Our hypothesis from the start was that rainy Tuesdays help left-handers,"* you just painted a bullseye around random noise!

> [!TIP]
> **Try It Yourself Right Now!** Open the [Interactive Web Lab](../interactive/index.html) and launch **Lab 3: P-Hacking & Multiple-Comparisons Casino**. Run 20 pure-noise jelly-bean tests, flip on the Bonferroni shield, and test optional stopping peeking with your own hands — seeing fake discoveries pop up out of thin air makes this unforgettable!

#### Pause & Check Your Intuition #3
A student wonders whether music genres improve math speed and runs **10 separate tests** (classical, jazz, rock, pop, lo-fi, ambient, metal, country, hip-hop, video-game soundtracks), each at $\alpha = 0.05$. Suppose *none* of the genres actually have any effect.
1. What is the probability of getting **at least one** fake $p < 0.05$ "winner" purely by chance?
2. If lo-fi music came back with $p = 0.03$, would it survive a **Bonferroni correction** across the 10 tests?

<details>
<summary>Check your thinking</summary>

1. Probability all 10 tests avoid a false alarm: $0.95^{10} \approx 0.5987$. So the probability of **at least one** false positive is $1 - 0.95^{10} \approx 1 - 0.5987 = 0.4013 \approx 40.1\%$ — over a 40% chance of fooling yourself!
2. With Bonferroni correction across $m = 10$ tests, the adjusted cutoff is $\alpha_{\text{new}} = \frac{0.05}{10} = 0.005$. Since $p = 0.03$ is way larger than $0.005$, lo-fi does **not** survive Bonferroni! Treat it as a fun exploratory clue to test fresh next time, NOT a proven winner.

</details>

---

## 7.6 Stress-Testing Your Results Like a Real Scientist

Before engineers open a suspension bridge to cars, they don't just cross their fingers — they try to **break it** in wind tunnels and load simulations. Great experimentalists treat their own findings the exact same way: *"Let me try every fair way to break my conclusion. If it still stands, now I can trust it!"*

Here are **four powerful stress-tests** you can use — no scary calculus required.

### 1. Permutation Tests (Shuffling to See Pure Chance!)
Suppose Ryan tests whether playing quiet nature sounds helps bean sprouts grow taller over 7 days:
- **Nature Sounds ($n = 4$):** `14, 15, 16, 15` cm $\implies \text{Mean} = 15.0\text{ cm}$
- **Silence ($n = 4$):** `11, 12, 13, 12` cm $\implies \text{Mean} = 12.0\text{ cm}$
- **Observed difference:** $15.0 - 12.0 = +3.0\text{ cm}$.

Ask the permutation question: *"If nature sounds did **literally nothing**, those 8 heights would have happened anyway — the group labels 'Sounds' and 'Silence' were just meaningless stickers!"*

So test that world directly!
1. Write all 8 heights (`14, 15, 16, 15, 11, 12, 13, 12`) on 8 index cards.
2. Shuffle the deck thoroughly and deal 4 cards to "Fake Sounds" and 4 cards to "Fake Silence."
3. Compute the fake difference ($\text{Fake Sounds Mean} - \text{Fake Silence Mean}$).
4. Repeat 1,000 times (or list every possible deal — for 8 cards split 4 vs. 4, there are exactly $\binom{8}{4} = 70$ possible deals!).

In our mini-example, out of all **70** possible ways to split those 8 plants into two groups of 4, only **$1$** split puts the four tallest plants in "Fake Sounds" (difference $= +3.0\text{ cm}$) and only **$1$** puts them in "Fake Silence" (difference $= -3.0\text{ cm}$). So the exact two-sided permutation $p$-value is:

$$p_{\text{perm}} = \frac{2}{70} \approx 0.0286$$

**Why permutation tests are awesome:** Zero bell-curve assumptions! You are simulating pure randomness right out of your own actual data!

### 2. Bootstrap Resampling (Feeling Uncertainty With a Hat!)
What if you want a 95% confidence interval for something tricky — like a **median**, a **ratio**, or a **correlation** — where textbook formulas get messy? Enter the **Bootstrap** (named after the tall tale of pulling yourself up by your own bootstraps!):
1. Put your $n$ observed measurements into a hat.
2. Draw one measurement out, write it down, and **put it right back into the hat** (*sampling with replacement*!). Repeat $n$ times to build one "bootstrap fake sample" of size $n$. (Some original values get picked twice; some get skipped.)
3. Compute your statistic (mean, median, difference — anything!) on that fake sample.
4. Repeat Steps 2–3 **$1{,}000$ times** on a computer.
5. Sort the $1{,}000$ fake estimates from smallest to largest. The range holding the middle 95% (from the **2.5th percentile** to the **97.5th percentile**) is your **Bootstrap 95% Confidence Interval**!

### 3. Sensitivity Analysis & Multiverse Checks
Remember the Garden of Forking Paths from Section 7.5? Instead of secretly picking the *one* path that flatters your hypothesis, **walk down ALL reasonable paths and show every one of them!**
- **Sensitivity Analysis:** Re-run your main calculation under reasonable alternative choices:
  - *What happens if we keep that weird outlier vs. drop it?* (Just like we promised in [Unit 5](unit-05-data-hygiene-and-tidy-craft.md)!)
  - *Does the result still hold if we use the **median** instead of the **mean**?*
  - *What if we shift a cleaning cutoff slightly?*
- **Multiverse Analysis:** Run *all* reasonable combinations of analysis choices (say, 24 defensible pipelines) and report the whole distribution of answers. If 23 out of 24 paths point to a solid $+3.5$-point benefit, your conclusion is **rock-solid**. If 23 paths show zero and only 1 lucky path shows $p = 0.04$, you just saved yourself from publishing a mirage!

### 4. Ablation Studies, Negative-Control Outcomes & Residual Checks
- **Ablation Study ("Remove One Piece at a Time"):** Suppose Ryan builds a "Mega Study Routine" combining (A) flashcards + (B) mint chewing gum + (C) a standing desk, and quiz scores jump by $+12$ points. Which piece actually did the work? Run an **ablation study** — remove *one* component at a time:
  - Drop the standing desk $\implies$ gain stays $+11.5$ points (probably wasn't the desk!).
  - Drop the mint gum $\implies$ gain stays $+11.8$ points (wasn't the gum!).
  - Drop the flashcards $\implies$ gain collapses to $+0.5$ points! **Aha — the flashcards were the real engine!** (Engineers and AI researchers use ablation studies constantly to prove which ingredient truly matters.)
- **Negative-Control Outcomes ("The Canaries in the Coal Mine"):** Run your exact same analysis pipeline on an outcome your treatment *physically could not affect* — for example, checking whether a new math app "improves" students' shoe size or *last year's* art grades! If your analysis finds a "statistically significant effect" on a negative-control outcome, **STOP!** That proves a hidden confounder or bug is lurking in your setup.
- **Residual Checks ("Listen to the Leftovers"):** Whenever you fit a model or trend line, compute the leftovers: $\text{Residual} = \text{Observed} - \text{Predicted}$. Plot those residuals (just like in [Unit 6](unit-06-eda-and-honest-visualization.md)). If they look like random, evenly scattered static around zero, your model fits cleanly. If they bend into a smiley-face curve or fan out like a megaphone, your model missed an important real pattern!

| Stress-Test Tool | Core Question It Answers | Red Flag to Watch For |
| :--- | :--- | :--- |
| **Permutation Test** | *"What does pure label-shuffling noise look like?"* | Many random shuffles easily match or beat your observed gap. |
| **Bootstrap CI** | *"How much does my estimate wobble across resamples?"* | Wide interval crossing zero or huge skew across bootstrap draws. |
| **Sensitivity / Multiverse** | *"Does my answer survive reasonable alternate choices?"* | Conclusion vanishes the moment you use median or keep 1 outlier. |
| **Ablation Study** | *"Which exact ingredient actually caused the gain?"* | Removing your "star feature" doesn't shrink the benefit at all! |
| **Negative Control & Residuals** | *"Is a hidden bug or confounder creating a fake signal?"* | Treatment "affects" an impossible outcome, or residuals form a clear curve. |

---

## 7.7 Exploratory vs. Confirmatory Craft: Two Modes, Both Essential

Wait — after hearing all those warnings about $p$-hacking, HARKing, and forking paths, you might wonder: *"Are we NEVER allowed to poke around in data and notice cool surprises?"*

**NO WAY!** Science *needs* creative curiosity! Almost every great discovery started with someone noticing something weird they hadn't expected (like Alexander Fleming spotting mold killing bacteria in a messy petri dish!).

The secret is never banning exploration — it is **strictly separating TWO essential modes of scientific work**:

1. **Exploratory Mode (The Detective):**
   - *Goal:* Discover clues, generate fresh hypotheses, spot anomalies, plot everything ten different ways!
   - *Rules:* Freedom to roam! Wander the Garden of Forking Paths as much as you want.
   - *Honesty Rule:* Anything you find here is a **promising hypothesis**, NOT a confirmed fact. Any $p$-value generated during exploration is just a rough clue, not courtroom proof.
2. **Confirmatory Mode (The Courtroom Trial):**
   - *Goal:* Put one specific, locked-in hypothesis on strict trial.
   - *Rules:* The question, metric, sample size, and analysis plan are frozen *before* looking at the confirmatory data (either brand-new data or a strictly untouched holdout split — see [Unit 5](unit-05-data-hygiene-and-tidy-craft.md)!).
   - *Honesty Rule:* Because you didn't shop around for a winning path, your effect size, confidence interval, and $p$-value mean exactly what they say!

```mermaid
flowchart LR
    EX["Exploratory Mode (Detective: plot freely, hunt clues)"] --> LOCK["Lock In Plan (Pick 1 sharp hypothesis + analysis rules)"]
    LOCK --> FRESH["Collect Fresh Data (or Untouched Holdout Split)"]
    FRESH --> CONF["Confirmatory Mode (Courtroom: honest CI + p-value)"]
    CONF --> NEW["New Questions & Surprises"]
    NEW --> EX
```

Notice how the two modes fuel each other in an endless loop! Exploration brings creativity; confirmation brings discipline. The ONLY sin is doing detective work and then dressing it up in a courtroom robe.

#### Pause & Check Your Intuition #4
Classify each of these three scenarios as **Exploratory**, **Confirmatory**, or **Disguised Exploration (HARKing)** — and say what the honest next step should be:
- **Scenario A:** Maya locks in her plan to test whether warm water dissolves sugar faster than cold water using 20 trials, collects the data, and computes the exact planned mean difference and 95% CI.
- **Scenario B:** Devon runs a survey on sleep and grades, tries 12 subgroups out of curiosity, notices that 8th-grade soccer players who sleep before 9:30 p.m. had slightly higher math scores ($p = 0.04$), and writes in his lab log: *"Interesting unplanned lead — worth testing in a fresh study next month!"*
- **Scenario C:** Devon takes that exact same $p = 0.04$ subgroup finding and writes on his science-fair poster: *"Hypothesis: Soccer players sleeping before 9:30 p.m. score higher in math. Confirmed ($p = 0.04$)!"*

<details>
<summary>Check your thinking</summary>

- **Scenario A — Confirmatory!** The plan was locked in *before* the data, so the estimate and CI are completely honest.
- **Scenario B — Healthy Exploratory!** Devon roamed the data creatively, found a fun lead, and labeled it transparently as an unplanned hypothesis to test on fresh data next time. Gold-star scientific craft!
- **Scenario C — Disguised Exploration (HARKing)!** Devon fired 12 arrows, painted a bullseye around the one that hit $p = 0.04$, and pretended it was confirmatory. Honest fix: label it clearly as exploratory AND test it on a fresh sample before claiming confirmation.

</details>

---

## 7.8 5-Line Unit Recap & Next Steps

1. **Estimate, don't just stamp "Yes/No":** Always pair an **Effect Size** (raw units, Cohen's $d$, or absolute risk change) with a **95% Confidence Interval** so everyone sees both size and uncertainty.
2. **Know what $p$ truly means:** A $p$-value is $P(\text{data this extreme} \mid H_0\text{ is true})$ — never the probability your hypothesis is right, never the size of the effect, and $p > 0.05$ never proves zero effect.
3. **Separate statistical from practical significance:** Giant $n$ makes tiny useless differences "significant" ($p < 0.0001$), while tiny $n$ can hide huge real gains ($p = 0.20$).
4. **Guard against the Garden of Forking Paths:** $p$-hacking, optional stopping (peeking), uncorrected multiple comparisons ($1 - 0.95^{20} \approx 64.2\%$ false alarms!), and HARKing all create fake discoveries out of pure noise.
5. **Stress-test and separate your modes:** Use permutation tests, bootstraps, sensitivity/multiverse checks, ablations, and negative controls — and keep creative **Exploration** clearly separated from locked-in **Confirmation**.

### Practice & Apply Unit 7
- **Play Live:** Launch **Lab 3: P-Hacking & Multiple-Comparisons Casino** in the [Interactive Web Lab](../interactive/index.html) to watch 20-color jelly-bean false positives and optional stopping unfold in real time!
- **Test Your Skills:** Work through the Unit 7 problems in the [Mastery Workbook & Solutions](../reference/mastery-workbook-and-solutions.md) and review formulas in the [Glossary & Cheat Sheet](../reference/glossary-and-cheat-sheet.md).
- **Try a Real Experiment:** Run **Lab 7: The Coin-Flip Optional-Stopping Trap & Permutation Shuffle** in the [Hands-On Experiments Guide](../reference/hands-on-experiments.md) to physically experience peeking inflation and index-card permutation shuffling at home.

**Ready for the grand finale?** In **[Unit 8: Reproducibility, Lab Notebooks, Replication & Scientific Craft](unit-08-reproducibility-and-scientific-craft.md)**, we zoom out to how entire communities of scientists turn individual experiments into lasting, trustworthy knowledge — plus walk step-by-step through a complete capstone experiment uniting ALL 8 units!
