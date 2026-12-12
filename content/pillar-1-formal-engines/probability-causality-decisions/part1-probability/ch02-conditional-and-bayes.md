# Chapter 2: Conditional Probability and Updating Your Beliefs (Bayes' Theorem)

> **Big Question:** If a medical test is **95% accurate** and your test comes back **positive**, why could there still be more than a **70% chance** you don't have the condition at all?
>
> **Reading Time:** ~15 minutes
>
> **What You Need First:** Chapter 1 (sample spaces, sets $\cap, \cup, A^c$, and the Complement Rule).

---

## 1. The 95%-Accurate Test Puzzle

Suppose a rare food allergy called **Z-allergy** affects **2% of middle-schoolers** (20 out of every 1,000 students). A clinic develops a quick cheek-swab test that is advertised as **"95% accurate"**:
- If you *truly have* Z-allergy, the test correctly flags **Positive** 95% of the time (and misses 5% of the time).
- If you are *healthy*, the test correctly says **Negative** 95% of the time (and raises a **false alarm** 5% of the time).

Now suppose every student at a 1,000-student school takes the swab as part of a routine screening, and one student's test comes back **Positive**.

Quick gut check: how likely is it that this student actually has Z-allergy? Most people — including many trained doctors when surveyed on similar problems — blurt out *"95%!"*

The true answer is **27.9%**. Almost three out of four students who test positive are completely healthy!

How can a 95%-accurate test be wrong 72% of the time when it says positive? Because **new evidence never lives in a vacuum — it updates what was likely *before* the evidence arrived**. In this chapter, we will master the math of clues, evidence, and belief updating.

---

## 2. Shrinking the Universe: Conditional Probability

Whenever you learn a new fact — *"the die landed on an even number"*, *"it rained this morning"*, or *"the test came back positive"* — every outcome that contradicts that fact instantly disappears. Your sample space $\Omega$ **shrinks** down to just the outcomes where the clue is true.

We write the probability of event $A$ **given that** event $B$ has happened as:

$$
P(A \mid B)
$$

Read the vertical bar `|` as **"given"** (think: *"zooming in on universe $B$"*).

Let's test this on a fair 6-sided die. Suppose someone rolls the die behind a screen and tells you one clue: *"It landed on an even number."* So event $B = \{2, 4, 6\}$ has happened. What is the probability you rolled a $6$ (event $A = \{6\}$)?

Before the clue, $P(A) = \frac{1}{6}$. After the clue, the outcomes $\{1, 3, 5\}$ are gone! Only 3 equally likely outcomes remain in our shrunken universe $\{2, 4, 6\}$, and 1 of them is `6`. So:

$$
P(A \mid B) = \frac{1}{3}
$$

Notice what we just divided: the part of $A$ that still survives inside $B$ (which is $A \cap B$) divided by the size of our new universe $B$. That gives the official definition of **conditional probability** (for any event $B$ with $P(B) > 0$):

$$
P(A \mid B) = \frac{P(A \cap B)}{P(B)}
$$

Check it on our die:
$$
P(A \mid B) = \frac{P(\{6\})}{P(\{2,4,6\})} = \frac{1/6}{3/6} = \frac{1}{3}
$$

### Flipping It Around: The Multiplication Rule

Multiply both sides of the conditional probability definition by $P(B)$, and you get the **Multiplication Rule** for the probability that *both* $A$ and $B$ happen:

$$
P(A \cap B) = P(B)\,P(A \mid B) = P(A)\,P(B \mid A)
$$

In plain English: to find the chance of *"A and B"*, take the chance of the first event, then multiply by the chance of the second event *given that the first one already happened*.

**Quick Example (Drawing without replacement):** A bag holds 3 red marbles and 7 blue marbles (10 total). You draw two marbles without putting the first one back. What is the probability *both* are red?
- First marble is red: $P(R_1) = \frac{3}{10}$.
- Given the first was red, only 2 red marbles and 9 total marbles remain: $P(R_2 \mid R_1) = \frac{2}{9}$.
- Multiply: $P(R_1 \cap R_2) = \frac{3}{10} \times \frac{2}{9} = \frac{6}{90} = \frac{1}{15} \approx 6.67\%$.

---

## 3. Splitting Into Cases: The Law of Total Probability

Sometimes you want the overall probability of an event $A$ (like *"the school bus arrives late"*), but you only know its probability under separate scenarios (like *"when it rains"* vs. *"when it's dry"*).

Suppose in your town:
- It rains on **30%** of mornings ($P(R) = 0.30$) and stays clear on **70%** ($P(R^c) = 0.70$).
- On rainy mornings, the school bus is late **50%** of the time: $P(\text{Late} \mid R) = 0.50$.
- On clear mornings, the bus is late only **10%** of the time: $P(\text{Late} \mid R^c) = 0.10$.

How often is the bus late overall? Draw a probability tree and add up all the branches that end in "Late":

```mermaid
flowchart LR
    Start["Morning"] -->|"0.30"| Rain["Rain (R)"]
    Start -->|"0.70"| Clear["Clear (R^c)"]
    Rain -->|"0.50"| RL["Rain and Late: 0.30 x 0.50 = 0.15"]
    Rain -->|"0.50"| RO["Rain and On Time: 0.30 x 0.50 = 0.15"]
    Clear -->|"0.10"| CL["Clear and Late: 0.70 x 0.10 = 0.07"]
    Clear -->|"0.90"| CO["Clear and On Time: 0.70 x 0.90 = 0.63"]
```

Because "Rain and Late" and "Clear and Late" cannot happen on the same morning (they are disjoint!), we simply add them:

$$
P(\text{Late}) = P(\text{Late} \mid R)P(R) + P(\text{Late} \mid R^c)P(R^c)
$$
$$
P(\text{Late}) = (0.50)(0.30) + (0.10)(0.70) = 0.15 + 0.07 = 0.22 = 22\%
$$

This "split into non-overlapping cases, weight each case by how often it happens, and add" recipe is the **Law of Total Probability**.

> **Level-Up Math (Optional Deep Dive):**
> More generally, if events $B_1, B_2, \dots, B_k$ form a **partition** of $\Omega$ (meaning they are pairwise disjoint and their union is all of $\Omega$, with $P(B_i) > 0$), then for any event $A$:
> $$P(A) = \sum_{i=1}^{k} P(A \mid B_i)\,P(B_i).$$
> Likewise, the **Chain Rule of Probability** extends the multiplication rule to $n$ events:
> $$P(A_1 \cap A_2 \cap \dots \cap A_n) = P(A_1)\,P(A_2 \mid A_1)\,P(A_3 \mid A_1 \cap A_2)\cdots P(A_n \mid A_1 \cap \dots \cap A_{n-1}).$$

---

## 4. Independence vs. Mutually Exclusive (Don't Confuse Them!)

Two events $A$ and $B$ are **independent** if learning that $B$ happened gives you **zero new information** about $A$. In symbols:

$$
P(A \mid B) = P(A)
$$

Plug $P(A \mid B) = P(A)$ into the Multiplication Rule $P(A \cap B) = P(B)P(A \mid B)$, and we get the cleanest test for independence (which even works when $P(A) = 0$ or $P(B) = 0$):

$$
P(A \cap B) = P(A)\,P(B)
$$

Mathematicians often write "$A$ is independent of $B$" using the double-perpendicular shorthand $A \perp\!\!\!\perp B$ (you will see this handy symbol again in Part II when we build causal graphs!).

For example, flipping a fair coin ($H$) and rolling a fair die ($6$) are independent ($H \perp\!\!\!\perp 6$): $P(H \cap 6) = \frac{1}{12} = \frac{1}{2} \times \frac{1}{6}$. Knowing the coin landed Heads tells you nothing about the die.

Now compare that to **mutually exclusive** (disjoint) events from Chapter 1, where $A \cap B = \emptyset$ and $P(A \cap B) = 0$.

People mix these two concepts up constantly! Here is the sharpest way to separate them forever:

- Suppose $P(A) > 0$ and $P(B) > 0$ — for example, $A$ = "die lands on 2" and $B$ = "die lands on 5".
- They are **mutually exclusive** (they cannot both happen).
- Are they independent? **NO! They are maximally dependent!** The instant I tell you $B$ happened (the die landed on 5), $P(A \mid B)$ crashes from $\frac{1}{6}$ straight down to **$0$**! Learning $B$ gave you *complete* information about $A$ (it ruled $A$ out).

| Property | Meaning | Formula | Can both be true (when $P(A), P(B) > 0$)? |
| :--- | :--- | :---: | :--- |
| **Independent** | Knowing $B$ doesn't change $A$'s chance | $P(A \cap B) = P(A)P(B)$ | **Never!** If $P(A)>0$ and $P(B)>0$, then $P(A)P(B) > 0$, whereas mutually exclusive requires $P(A \cap B) = 0$. |
| **Mutually Exclusive** | $A$ and $B$ can never happen together | $P(A \cap B) = 0$ | **Never!** (Unless one event has probability $0$.) |

> **Pause & Predict #1**
> You draw one card from a standard 52-card deck. Let $H$ = "the card is a Heart" and $K$ = "the card is a King." Are $H$ and $K$ mutually exclusive? Are they independent?
>
> <details>
> <summary>Check your thinking</summary>
>
> - **Mutually exclusive?** **No** — the King of Hearts is in both $H$ and $K$, so $P(H \cap K) = \frac{1}{52} \neq 0$.
> - **Independent?** Let's check!
>   - $P(H) = \frac{13}{52} = \frac{1}{4}$
>   - $P(K) = \frac{4}{52} = \frac{1}{13}$
>   - $P(H) \times P(K) = \frac{1}{4} \times \frac{1}{13} = \frac{1}{52}$
>   - And $P(H \cap K) = \frac{1}{52}$!
>
> They match! So $H$ and $K$ **are independent**: knowing a card is a King doesn't change the $\frac{1}{4}$ chance that it's a Heart.
>
> </details>

---

## 5. Cracking the Medical Test Puzzle: Bayes' Theorem Three Ways

Let's go straight back to the **Z-allergy cheek-swab test** from Section 1. We will solve it **three different ways** — starting with pure counting out of 1,000 students, then the classic formula, and finally the ultra-fast "odds" version used by detectives, doctors, and data scientists.

### Way 1: Natural Frequencies Out of 1,000 Students (Zero Formulas Needed!)

Forget percentages for a moment and picture **1,000 real students** standing in the school gym:

1. **Split by truth (the 2% base rate):**
   - $2\%$ of $1{,}000 = \mathbf{20}$ students truly have Z-allergy.
   - The remaining $1{,}000 - 20 = \mathbf{980}$ students are healthy.
2. **Swab the 20 students WITH Z-allergy (95% test positive):**
   - $95\%$ of $20 = 0.95 \times 20 = \mathbf{19}$ test **Positive** (*True Positives*).
   - $20 - 19 = \mathbf{1}$ tests **Negative** (*False Negative*).
3. **Swab the 980 HEALTHY students (5% false alarm rate):**
   - $5\%$ of $980 = 0.05 \times 980 = \mathbf{49}$ test **Positive** (*False Positives*).
   - $980 - 49 = \mathbf{931}$ test **Negative** (*True Negatives*).

Put all 1,000 students into one crystal-clear table:

| | Tests Positive ($+$) | Tests Negative ($-$) | Row Total |
| :--- | :---: | :---: | :---: |
| **Has Z-Allergy ($H$)** | **19** (True Positive) | 1 (False Negative) | **20** |
| **Healthy ($H^c$)** | **49** (False Positive) | 931 (True Negative) | **980** |
| **Column Total** | **68** | **932** | **1,000** |

Now look ONLY at the **Tests Positive** column (we shrank the universe to the 68 positive tests!):
- Out of **68** students who tested positive, only **19** actually have Z-allergy!
- The other **49** are false alarms from the massive crowd of 980 healthy students!

$$
P(\text{Z-Allergy} \mid +) = \frac{19}{68} \approx 0.2794 = 27.94\%
$$

Look how obvious that became once we used whole people! Even a tiny 5% false-alarm rate applied to 980 healthy people generates **49** false positives — more than *double* the **19** true positives! Ignoring how rare the condition was to begin with (2%) is called the **Base-Rate Fallacy**.

### Way 2: Bayes' Theorem Formula

Notice how our table actually computed $\frac{19}{68}$. Divide top and bottom by 1,000 and write it in symbols, letting $H$ = Hypothesis ("has Z-allergy") and $E$ = Evidence ("tested positive"):

$$
P(H \mid E) = \frac{P(E \mid H)\,P(H)}{P(E)} = \frac{P(E \mid H)\,P(H)}{P(E \mid H)\,P(H) + P(E \mid H^c)\,P(H^c)}
$$

Every piece has a memorable name:
- **$P(H)$ — Prior probability:** How likely was $H$ *before* seeing the evidence? ($0.02$)
- **$P(E \mid H)$ — Likelihood:** How likely is this evidence *if* $H$ is true? ($0.95$)
- **$P(E)$ — Total probability of the evidence:** All ways $E$ could occur (from the Law of Total Probability!).
- **$P(H \mid E)$ — Posterior probability:** Your updated belief *after* seeing the evidence!

Let's plug in the decimals and verify we get the exact same number:
1. Numerator: $P(+ \mid H)P(H) = 0.95 \times 0.02 = 0.019$
2. Denominator: $P(+) = (0.95)(0.02) + (0.05)(0.98) = 0.019 + 0.049 = 0.068$
3. Divide: $P(H \mid +) = \frac{0.019}{0.068} = \frac{19}{68} \approx 27.94\%$

Let's also check our **Rain and Late Bus** example from Section 3 backwards! Suppose you look out the window, see the bus arrive late, and ask: *"What is the probability it rained this morning?"*
$$
P(R \mid \text{Late}) = \frac{P(\text{Late} \mid R)\,P(R)}{P(\text{Late})} = \frac{0.50 \times 0.30}{0.22} = \frac{0.15}{0.22} = \frac{15}{22} \approx 68.18\%
$$
Before seeing the bus, rain had a $30\%$ chance. Seeing the bus arrive late flipped the direction of the arrow and boosted rain's probability to $68.2\%$!

### Way 3: The Odds & Bayes Factor Form (Fast Mental Updating!)

There is an even slicker version of Bayes' Theorem. Instead of writing probability as a fraction out of the total, write **odds** as the ratio of "for" to "against":

$$
\text{Odds}(H) = \frac{P(H)}{P(H^c)}
$$

If odds are $a : b$, the probability is simply $\frac{a}{a + b}$.

Divide Bayes' Theorem for $H$ by Bayes' Theorem for $H^c$ (the messy $P(E)$ denominator cancels completely!), and you get **Bayes' Rule in Odds Form**:

$$
\underbrace{\frac{P(H \mid E)}{P(H^c \mid E)}}_{\text{Posterior Odds}} = \underbrace{\frac{P(H)}{P(H^c)}}_{\text{Prior Odds}} \times \underbrace{\frac{P(E \mid H)}{P(E \mid H^c)}}_{\text{Bayes Factor (BF)}}
$$

The **Bayes Factor** measures the sheer strength of your clue: *"How many times more likely is this evidence if $H$ is true than if $H$ is false?"*

Watch how ridiculously fast this solves our Z-allergy test:
1. **Prior Odds:** $20$ sick to $980$ healthy $= \frac{20}{980} = \frac{1}{49}$ (odds of $1 : 49$).
2. **Bayes Factor of a positive swab:** $\text{BF} = \frac{P(+ \mid H)}{P(+ \mid H^c)} = \frac{0.95}{0.05} = \mathbf{19}$. A positive swab is $19\times$ more likely in someone with Z-allergy than in someone healthy!
3. **Posterior Odds:** $\frac{1}{49} \times 19 = \frac{19}{49}$ (odds of $19 : 49$).
4. **Convert back to probability:** $\frac{19}{19 + 49} = \frac{19}{68} \approx 27.94\%$!

**Superpower of Odds Form — Sequential Updating:** Suppose the doctor says, *"Wait, 28% isn't sure enough — let's run a second, completely independent cheek swab!"* And it comes back **Positive** *again*!

You don't have to start over! Your old posterior odds ($19:49$) become your new prior odds, and you simply multiply by the Bayes Factor ($\mathbf{19}$) one more time:
$$
\text{New Posterior Odds} = \frac{19}{49} \times 19 = \frac{361}{49}
$$
$$
P(H \mid +, +) = \frac{361}{361 + 49} = \frac{361}{410} \approx \mathbf{88.05\%}
$$
Two independent positive swabs shoot the probability from 2% $\to$ 27.94% $\to$ 88.05%! That's why doctors run confirmatory follow-up tests before diagnosing rare conditions.

> **Level-Up Math (Optional Deep Dive):**
> Take the logarithm of the odds form and multiplication turns into simple *addition* of **log-odds** (also called **logits**):
> $$\log\frac{P(H \mid E)}{P(H^c \mid E)} = \log\frac{P(H)}{P(H^c)} + \log\frac{P(E \mid H)}{P(E \mid H^c)}.$$
> Alan Turing used this exact additive log-odds score (measuring evidence in units called **decibans**) at Bletchley Park during World War II to crack the Enigma cipher, and modern logistic regression and spam filters still rely on it today.

---

## 6. Two Famous Probability Traps Cracked by Bayes

### Puzzle A: The Monty Hall Problem

You are on a game show facing **three closed doors**: Door 1, Door 2, and Door 3. Behind one door is a brand-new electric bike (the prize); behind the other two are goats.

1. You pick **Door 1** (still closed).
2. The host, Monty — who **knows** where the prize is and **always** opens a goat door you didn't pick — opens **Door 3** to reveal a goat.
3. Monty asks: *"Do you want to **stay** with Door 1, or **switch** to Door 2?"*

Almost everyone thinks: *"Two doors are left, so it's 50–50. Switching doesn't matter."*

**Wrong! Switching DOUBLES your chance of winning — from $\frac{1}{3}$ to $\frac{2}{3}$!**

Let's see why in **two ways** so it clicks deep in your bones.

**First, look at all 3 equally likely starting setups (you picked Door 1):**

| Where Is the Bike? | Probability | Door Monty Opens | Result if You STAY (Door 1) | Result if You SWITCH |
| :--- | :---: | :--- | :---: | :---: |
| Behind Door 1 | $1/3$ | Door 2 or Door 3 (picks one) | **WIN** | Lose |
| Behind Door 2 | $1/3$ | **Must** open Door 3 | Lose | **WIN** |
| Behind Door 3 | $1/3$ | **Must** open Door 2 | Lose | **WIN** |

You win by **staying** only if your very first blind guess was lucky ($\frac{1}{3}$). You win by **switching** whenever your first guess hit a goat ($\frac{2}{3}$) — because Monty clears away the *other* goat for you!

**Still don't quite feel it? Try the 100-Door Test!** Imagine there are **100 doors**: 1 bike and 99 goats. You pick Door 1 (a tiny $1\%$ chance of being right). Monty then walks down the stage and deliberately opens **98 goat doors**, leaving ONLY Door 1 and Door 74 closed. Would you stay with Door 1, or switch to Door 74?! Almost anyone would sprint straight to Door 74 — it absorbed the entire $99\%$ chance from the other 99 doors! Three doors is the exact same trick, just shrunk from $99/100$ to $2/3$.

**Verify with Bayes' Theorem (Odds Form):**
Let $H_1$ = "Bike behind Door 1", $H_2$ = "Bike behind Door 2", and $E$ = "Monty opens Door 3."
- Prior odds between Door 2 and Door 1: $\frac{P(H_2)}{P(H_1)} = \frac{1/3}{1/3} = 1 : 1$.
- Likelihoods of Monty opening Door 3:
  - If the bike is behind Door 1 ($H_1$), Monty can open Door 2 or Door 3, so $P(E \mid H_1) = \frac{1}{2}$.
  - If the bike is behind Door 2 ($H_2$), Monty is *forced* to open Door 3 (he can't open Door 1 or the bike door!), so $P(E \mid H_2) = 1$.
- Bayes Factor in favor of Door 2: $\frac{P(E \mid H_2)}{P(E \mid H_1)} = \frac{1}{1/2} = \mathbf{2}$.
- Posterior odds for Door 2 vs. Door 1: $1 \times 2 = 2 : 1 \implies P(H_2 \mid E) = \frac{2}{2+1} = \mathbf{\frac{2}{3}}$!

> **Pause & Predict #2**
> What if Monty did **NOT** know where the bike was, picked Door 3 completely at random from the remaining two doors, and *just by sheer luck* revealed a goat? Now what is the probability of winning if you switch to Door 2?
>
> <details>
> <summary>Check your thinking</summary>
>
> Now it really **IS** $\frac{1}{2}$ (50–50)!
>
> Check the Bayes Factor! If Monty picks randomly between Door 2 and Door 3 without knowing where the bike is:
> - Given $H_1$ (bike at 1): Monty opens Door 3 and reveals a goat with probability $\frac{1}{2}$.
> - Given $H_2$ (bike at 2): Monty opens Door 3 (instead of accidentally exposing the bike at Door 2!) with probability $\frac{1}{2}$.
> - Bayes Factor $= \frac{1/2}{1/2} = 1$! No advantage to switching!
>
> Notice the lesson: **how the evidence was generated matters just as much as the evidence itself.** Monty's *knowledge* is what made his door-opening informative!
>
> </details>

### Puzzle B: The Prosecutor's Fallacy

In a courtroom, swapping the two sides of the conditional bar `|` — confusing $P(E \mid H)$ with $P(H \mid E)$ — can send an innocent person to prison. That mistake is so notorious it has its own name: **the Prosecutor's Fallacy**.

**Worked Example:** A crime occurs in a big city with **1,000,001 residents** (1 true culprit and 1,000,000 innocent citizens). Police find a partial DNA sample at the scene and run a blind search across a citywide database. Suppose:
- The true culprit is guaranteed to match the sample: $P(\text{Match} \mid \text{Guilty}) = 1$.
- For any randomly chosen innocent person, the chance of an accidental partial DNA match is **1 in 100,000**: $P(\text{Match} \mid \text{Innocent}) = \frac{1}{100{,}000}$.

A suspect with no other evidence against them matches the database. At trial, the prosecutor declares: *"The chance an innocent person would match this DNA is only 1 in 100,000 — so there is a 99.999% chance this defendant is guilty!"*

**Spot the fallacy!** The prosecutor equated $P(\text{Match} \mid \text{Innocent}) = \frac{1}{100{,}000}$ with $P(\text{Innocent} \mid \text{Match})$. Let's use **natural frequencies** on the city of 1,000,001 people instead:
- Out of **1** true culprit: **1** person matches the DNA.
- Out of **1,000,000** innocent residents: $\frac{1}{100{,}000} \times 1{,}000{,}000 = \mathbf{10}$ innocent people are expected to match purely by coincidence!
- Total matching people in the city: $1 + 10 = \mathbf{11}$.

With no other evidence besides the blind database hit:
$$
P(\text{Guilty} \mid \text{Match}) = \frac{1}{11} \approx \mathbf{9.09\%}, \qquad P(\text{Innocent} \mid \text{Match}) = \frac{10}{11} \approx \mathbf{90.91\%}
$$

Wait — instead of being 99.999% guilty, a random database hit alone leaves a **90.9% chance the person is innocent**! (Check it with Bayes' odds form too: Prior odds $= 1 : 1{,}000{,}000$, Bayes Factor $= \frac{1}{1/100{,}000} = 100{,}000$, Posterior odds $= \frac{100{,}000}{1{,}000{,}000} = \frac{1}{10} \implies P(\text{Guilty} \mid \text{Match}) = \frac{1}{1+10} = \frac{1}{11}$.) That is why real forensic investigators pair DNA matches with independent evidence (motive, location, alibi) — and use full DNA profiles with random-match rates far rarer than 1 in a billion.

> **Pause & Predict #3**
> Explain in one clear sentence why $P(\text{Has 4 legs} \mid \text{Dog})$ and $P(\text{Dog} \mid \text{Has 4 legs})$ are totally different numbers.
>
> <details>
> <summary>Check your thinking</summary>
>
> $P(\text{Has 4 legs} \mid \text{Dog})$ is nearly $100\%$ (almost every dog has 4 legs), while $P(\text{Dog} \mid \text{Has 4 legs})$ is tiny (most four-legged things in the world — cats, horses, chairs, tables — are not dogs!). Swapping the two sides of `|` changes which universe you are zooming in on.
>
> </details>

---

## 7. Watch Out! Common Traps

1. **Swapping $P(A \mid B)$ and $P(B \mid A)$ (The Confusion of the Inverse).** Knowing *"if it's raining, clouds are likely"* does *not* mean *"if it's cloudy, rain is just as likely."* Always ask: *"Which event is the shrunken universe on the right side of the bar?"*
2. **Forgetting the Base Rate.** A super-accurate detector can still produce mostly false alarms when searching for something rare. Always sketch a quick "out of 1,000" table or multiply by prior odds!
3. **Confusing Independence with Mutually Exclusive.** Mutually exclusive events with positive probabilities are *never* independent — if one happens, it instantly kills the other's probability down to zero.
4. **Assuming independence when checking multiple clues.** Doubling up our cheek-swab Bayes Factor ($19 \times 19$) only worked because the second test was **independent** of the first. If both tests failed for the *exact same biological reason* (say, another harmless molecule in your mouth), the second test would not give a fresh factor of $19$.

---

## 8. Chapter Takeaways

- **Conditional probability** $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ shrinks the sample space to universe $B$, and rearranges into the **Multiplication Rule** $P(A \cap B) = P(B)P(A \mid B)$.
- The **Law of Total Probability** finds $P(A)$ by splitting $\Omega$ into disjoint scenarios and adding each scenario's weighted probability.
- **Independence** ($P(A \cap B) = P(A)P(B)$) means two events share zero information; **mutually exclusive** ($P(A \cap B) = 0$) means they cannot occur together.
- **Bayes' Theorem** flips conditional probabilities using the prior base rate — via natural-frequency tables out of 1,000, via $P(H \mid E) = \frac{P(E \mid H)P(H)}{P(E)}$, or via $\text{Posterior Odds} = \text{Prior Odds} \times \text{Bayes Factor}$ — protecting you from the Base-Rate Fallacy, Monty Hall's illusion, and the Prosecutor's Fallacy.

**Where we go next:** Until now, our events have mostly been yes-or-no labels like "Rain", "Heart", or "Positive Test." In **Chapter 3**, we turn random outcomes into *numbers* (**random variables**) so we can compute long-run averages, measure risk and wobble, and pull off astonishing shortcuts like Linearity of Expectation.
