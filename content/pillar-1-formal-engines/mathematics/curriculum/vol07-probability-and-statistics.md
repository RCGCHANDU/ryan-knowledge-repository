# Volume 07: Probability, Statistics & Information — Taming Uncertainty

> **Big Idea:** Uncertainty is not the opposite of mathematics. With three simple axioms, a few core shapes, and a sharp way to update beliefs from evidence, we can measure chance, decode noisy data, predict random journeys, and even weigh information in bits.
> **Prerequisites:** Volume 01 (fractions, exponents, logarithms), Volume 02 (algebra and functions), Volume 04 (sets and combinatorics), Volume 05 (integrals for continuous curves), Volume 06 (matrices and eigenvalues for Chapters 7.5–7.6).
> **Estimated Pace:** 7 chapters at 1–2 sessions per chapter (about 2–3 weeks at a calm pace).

---

## Chapter 7.1: What Chance Actually Means — Sample Spaces, Axioms & Views of Probability

### The Big Picture

Most of the math you met in Volumes 01 through 06 lives in a world of total certainty. If you know a triangle's legs are $3$ and $4$, the hypotenuse is always $5$. If you drop a ball in a vacuum, calculus predicts its height to the millimeter.

Real life is rarely that polite. Will it rain tomorrow? Does a positive medical test mean a patient is actually sick? If you shuffle a deck of cards, what are the odds two aces sit next to each other? Probability is the branch of mathematics built to reason clearly when we do *not* know every detail in advance.

### Step-by-Step Exploration

#### Two Ways Mathematicians Think About Probability

Before writing a single formula, notice that people mean two different things when they say a number like "there is a $40\%$ chance":

| View | Core Question | Classic Example | Strength |
| :--- | :--- | :--- | :--- |
| **Frequentist** | If I repeat this exact experiment infinitely many times, what fraction of runs give this outcome? | Flipping a bent coin $10{,}000$ times and tracking the long-run share of heads. | Objective and grounded in repeatable experiments. |
| **Bayesian** | Given everything I know right now, what is my rational degree of belief that this claim is true? | "There is a $40\%$ chance a brand-new rocket design succeeds on its maiden launch." | Handles one-off events and updates cleanly as new evidence arrives. |

Notice that you cannot launch a maiden flight $10{,}000$ identical times, so the Bayesian view is indispensable for one-time decisions and updating beliefs. Meanwhile, for games of chance, factory quality control, and scientific trials, the frequentist view shines. The good news is that **both camps obey the exact same mathematical rules**.

#### Sample Spaces and Events

To tame randomness, we start by listing every single possible outcome of an experiment. That complete list is called the **sample space**, and any collection of outcomes we care about is called an **event**.

**Symbol Decoder:**
- $\Omega$ (capital Greek "Omega"): the **sample space** — the set of all possible elementary outcomes.
- $\omega \in \Omega$ (lowercase "omega"): one single outcome inside $\Omega$.
- $A \subseteq \Omega$: an **event** — a subset of outcomes (borrowing set notation from Volume 04).
- $P(A)$: the **probability** of event $A$, a number between $0$ and $1$.
- $A^c$: the **complement** of $A$ — every outcome in $\Omega$ that is *not* in $A$.
- $A \cup B$: "$A$ **or** $B$ (or both)" (union).
- $A \cap B$: "$A$ **and** $B$" (intersection).
- $\emptyset$: the **empty event** (impossible outcome).

For a single fair 6-sided die:

```text
Sample Space Omega = { 1, 2, 3, 4, 5, 6 }
                      +---------+---------+
Event A (even)     =  |   2, 4, 6         |  -> P(A) = 3/6 = 1/2
Event B (> 4)      =  |         5, 6      |  -> P(B) = 2/6 = 1/3
A and B (A n B)    =  |            6      |  -> P(A n B) = 1/6
A or B  (A u B)    =  |   2, 4, 5, 6      |  -> P(A u B) = 4/6 = 2/3
```

#### Kolmogorov's Three Simple Axioms

In 1933, Andrey Kolmogorov proved that the entire skyscraper of modern probability rests on just **three rules** (axioms):

1. **Non-negativity:** Every event has probability at least zero: $P(A) \ge 0$.
2. **Normalization:** Something in the sample space is guaranteed to happen: $P(\Omega) = 1$.
3. **Countable Additivity (for disjoint events):** If events $A_1, A_2, \dots$ have **no overlap** ($A_i \cap A_j = \emptyset$ whenever $i \ne j$ — called **mutually exclusive** or **disjoint**), then the probability that at least one occurs is the sum of their individual probabilities:
$$
P(A_1 \cup A_2 \cup \cdots) = P(A_1) + P(A_2) + \cdots
$$

For just two disjoint events $A$ and $B$, Axiom 3 says simply $P(A \cup B) = P(A) + P(B)$. Think of probability as $1$ kilogram of clay spread across the outcomes in $\Omega$: no piece has negative mass, total mass is $1$, and non-overlapping lumps add their weights.

#### Useful Rules Derived Directly From the Three Axioms

From those three rules alone, every basic probability identity follows cleanly:

- **Complement Rule:** Since $A$ and $A^c$ do not overlap and together make all of $\Omega$, Axiom 2 and Axiom 3 give $P(A) + P(A^c) = 1$, so:
$$
P(A^c) = 1 - P(A)
$$
- **Impossible Event:** Setting $A = \Omega$ gives $P(\emptyset) = 1 - P(\Omega) = 0$.
- **Bounds:** Since $P(A^c) \ge 0$, every event satisfies $0 \le P(A) \le 1$.
- **Inclusion-Exclusion (Two Events):** When $A$ and $B$ *do* overlap, adding $P(A) + P(B)$ double-counts the shared middle $A \cap B$. Subtracting it once fixes the count:
$$
P(A \cup B) = P(A) + P(B) - P(A \cap B)
$$

#### Worked Example: Rolling Two Fair Dice

Suppose Ryan rolls one red die and one blue die. Because each die has $6$ equally likely faces, the sample space $\Omega$ has $6 \times 6 = 36$ equally likely ordered pairs $(r, b)$ — treating the two dice as distinguishable keeps every outcome equally likely!

1. **What is $P(\text{sum} = 7)$?**
   List the pairs adding to $7$: $(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)$. There are $6$ pairs, so:
$$
P(\text{sum} = 7) = \frac{6}{36} = \frac{1}{6}
$$
2. **What is $P(\text{sum} \ge 10)$?**
   - Sum $10$: $(4,6), (5,5), (6,4)$ ($3$ outcomes).
   - Sum $11$: $(5,6), (6,5)$ ($2$ outcomes).
   - Sum $12$: $(6,6)$ ($1$ outcome).
   These three events are mutually exclusive, so by Axiom 3:
$$
P(\text{sum} \ge 10) = \frac{3 + 2 + 1}{36} = \frac{6}{36} = \frac{1}{6}
$$
3. **What is $P(\text{at least one } 6)$?**
   **Method A (Inclusion-Exclusion):** Let $R = \{\text{red is } 6\}$ ($6$ pairs) and $B = \{\text{blue is } 6\}$ ($6$ pairs). Their overlap $R \cap B = \{(6,6)\}$ has $1$ pair.
$$
P(R \cup B) = \frac{6}{36} + \frac{6}{36} - \frac{1}{36} = \frac{11}{36}
$$
   **Method B (Complement Shortcut):** The opposite of "at least one $6$" is "no $6$ on either die." There are $5 \times 5 = 25$ outcomes with no $6$, so:
$$
P(\text{at least one } 6) = 1 - \frac{25}{36} = \frac{11}{36}
$$
Both methods agree! Notice how fast the complement shortcut becomes whenever you hear the words **"at least one."**

### Watch Out: Common Traps

- **Assuming all outcomes in a careless list are equally likely.** If you list the possible sums of two dice as $\{2, 3, 4, \dots, 12\}$ ($11$ numbers), you might wrongly guess $P(\text{sum}=7) = 1/11$. In reality, $7$ can be built in $6$ ways while $2$ can only be built as $(1,1)$ — $7$ is six times as likely as $2$!
- **The Gambler's Fallacy.** If a fair coin lands heads $6$ times in a row, tails is *not* "overdue." The coin has no memory; flip $7$ still has probability $1/2$ for heads and $1/2$ for tails.
- **Forgetting to subtract the overlap.** Adding $P(A) + P(B)$ works *only* when $A$ and $B$ are mutually exclusive.

### Try It Yourself

1. **(Warm-up)** You draw one card uniformly at random from a standard $52$-card deck ($13$ hearts, $12$ face cards J/Q/K across the $4$ suits, including $3$ heart face cards). Find the probability the card is a heart **or** a face card.
   <details><summary>Hint</summary>

   Use Inclusion-Exclusion: $P(H \cup F) = P(H) + P(F) - P(H \cap F)$. How many cards are both hearts and face cards?

   </details>
   <details><summary>Step-by-Step Solution</summary>

   We have $P(H) = \frac{13}{52}$, $P(F) = \frac{12}{52}$, and $P(H \cap F) = \frac{3}{52}$ (Jack, Queen, King of hearts).
   By Inclusion-Exclusion:
   $$
   P(H \cup F) = \frac{13}{52} + \frac{12}{52} - \frac{3}{52} = \frac{22}{52} = \frac{11}{26} \approx 0.4231
   $$

   </details>

2. **(Core)** You roll **three** fair 6-sided dice. What is the exact probability of getting **at least one $6$**?
   <details><summary>Hint</summary>

   Do not count 1-six, 2-sixes, and 3-sixes separately! Flip the problem around with the Complement Rule: what is the probability of rolling *zero* sixes?

   </details>
   <details><summary>Step-by-Step Solution</summary>

   Total equally likely outcomes: $6^3 = 216$.
   Outcomes with **no** $6$ on any die: $5^3 = 125$.
   By the Complement Rule:
   $$
   P(\text{at least one } 6) = 1 - \frac{125}{216} = \frac{91}{216} \approx 0.4213
   $$

   </details>

3. **(Stretch)** Using only Kolmogorov's three axioms (no equally-likely assumption!), prove two facts for any events $A, B \subseteq \Omega$:
   (a) If $A \subseteq B$, then $P(A) \le P(B)$ (monotonicity).
   (b) $P(A \cup B) \le P(A) + P(B)$ (Boole's inequality / union bound).
   <details><summary>Hint</summary>

   For (a), split $B$ into two disjoint pieces: $A$ and the leftover part $B \setminus A$. For (b), use Inclusion-Exclusion and Axiom 1.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   **(a)** Since $A \subseteq B$, we can write $B = A \cup (B \setminus A)$, where $A$ and $B \setminus A$ are disjoint. By Axiom 3:
   $$
   P(B) = P(A) + P(B \setminus A)
   $$
   By Axiom 1, $P(B \setminus A) \ge 0$, which forces $P(A) \le P(B)$.

   **(b)** Split $A \cup B$ into two disjoint sets: $A$ and $B \setminus A$. By Axiom 3:
   $$
   P(A \cup B) = P(A) + P(B \setminus A)
   $$
   Since $B \setminus A \subseteq B$, part (a) guarantees $P(B \setminus A) \le P(B)$, so:
   $$
   P(A \cup B) \le P(A) + P(B)
   $$
   (Equivalently, from Inclusion-Exclusion $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ and $P(A \cap B) \ge 0$.)

   </details>

### Bridge Forward

Now that we can measure probabilities inside a fixed sample space $\Omega$, the real magic begins when new clues arrive and *shrink* $\Omega$. In Chapter 7.2 we learn how evidence updates probability through **conditional probability** and **Bayes' Theorem** — and later in Volume 08 (Chapter 8.6), you will see how Kolmogorov's axioms connect to Lebesgue's theory of measure.

---

## Chapter 7.2: Updating Your Mind — Conditional Probability, Independence & Bayes' Theorem

### The Big Picture

Suppose you roll a fair die under a cup. Before peeking, the chance it shows $6$ is $1/6$. Now a friend peeks under the cup and whispers, "It is an even number." Suddenly the odd outcomes $\{1, 3, 5\}$ vanish from reality, leaving only $\{2, 4, 6\}$, and the chance of a $6$ jumps from $1/6$ to $1/3$.

Every clue shrinks the sample space. Learning how to resize probabilities rigorously when clues arrive unlocks **Bayes' Theorem** — one of the most powerful tools in medicine, science, spam filtering, and everyday critical thinking.

### Step-by-Step Exploration

#### Conditional Probability: Zooming In on the Clue

**Symbol Decoder:**
- $P(A \mid B)$: read aloud as **"the probability of $A$ given $B$."** The vertical bar $\mid$ means "assuming we already know $B$ happened."

When $B$ happens, $B$ becomes our *new* sample space. The only ways $A$ can still happen are the outcomes inside the overlap $A \cap B$. Dividing that overlap by the size of our new universe $B$ gives the definition (valid whenever $P(B) > 0$):
$$
P(A \mid B) = \frac{P(A \cap B)}{P(B)}
$$

```text
Original Universe Omega (total probability = 1)
+--------------------------------------------------+
|         +---------------------+                  |
|         |   B (known true!)   |                  |
|    +----+-------+             |                  |
|    | A  | A n B |             |                  |
|    +----+-------+             |                  |
|         +---------------------+                  |
+--------------------------------------------------+
Once B is known, ignore everything outside B:
P(A | B) = (area of A n B) / (area of B).
```

Multiplying both sides by $P(B)$ immediately yields the **Multiplication Rule**:
$$
P(A \cap B) = P(A \mid B) P(B) = P(B \mid A) P(A)
$$

#### Independence vs. Mutual Exclusivity

Two events $A$ and $B$ are **independent** if knowing $B$ occurred gives you zero information about $A$: $P(A \mid B) = P(A)$ (when $P(B) > 0$). Plugging this into the Multiplication Rule gives the clean, symmetric definition that works even if a probability is $0$:
$$
A \text{ and } B \text{ are independent} \iff P(A \cap B) = P(A)\,P(B)
$$

Students very often confuse **independent** with **mutually exclusive**, yet they are almost opposites! If $A$ and $B$ both have positive probability and are mutually exclusive ($A \cap B = \emptyset$), then knowing $B$ happened tells you $A$ is *impossible* ($P(A \mid B) = 0 \ne P(A)$). Disjoint events are strongly **dependent**!

#### Law of Total Probability and Bayes' Theorem

Suppose we can split the universe cleanly into $A$ and $A^c$ (or into several disjoint cases $A_1, A_2, \dots, A_k$). Then any event $B$ splits into the part inside $A$ and the part inside $A^c$:
$$
P(B) = P(B \cap A) + P(B \cap A^c) = P(B \mid A)P(A) + P(B \mid A^c)P(A^c)
$$
This is the **Law of Total Probability**. Now divide the two forms of the Multiplication Rule, $P(A \mid B)P(B) = P(B \mid A)P(A)$, by $P(B)$ (for $P(B) > 0$). Out pops **Bayes' Theorem**:
$$
P(A \mid B) = \frac{P(B \mid A)\,P(A)}{P(B)} = \frac{P(B \mid A)\,P(A)}{P(B \mid A)P(A) + P(B \mid A^c)P(A^c)}
$$

In plain English:
- $P(A)$ is the **Prior** (your belief *before* seeing evidence $B$).
- $P(B \mid A)$ is the **Likelihood** (how expected evidence $B$ is if $A$ is true).
- $P(B)$ is the **Total Evidence** (how likely $B$ is overall, whether $A$ is true or false).
- $P(A \mid B)$ is the **Posterior** (your updated belief *after* seeing evidence $B$).

#### Worked Example 1: The Medical Test Base-Rate Fallacy

A rare condition affects $1\%$ of people ($P(D) = 0.01$). A screening test has two stats:
- **Sensitivity** (true positive rate): $99\%$ of sick people test positive, so $P(+ \mid D) = 0.99$.
- **Specificity** (true negative rate): $95\%$ of healthy people test negative, which means $5\%$ of healthy people get a **false positive**, so $P(+ \mid D^c) = 0.05$.

Ryan takes the test at random and gets a positive result. Most people — including many doctors! — guess there is a $95\%$ or $99\%$ chance he has the condition. Let us calculate the real number two ways.

**Way 1: A Concrete Town of $10{,}000$ People**

```text
                      10,000 people
                     /             \
              1% sick               99% healthy
            (100 people)           (9,900 people)
             /        \             /          \
        99% (+)     1% (-)      5% (+)       95% (-)
       99 true +   1 false -  495 false +  9,405 true -
```

Count everyone who tested positive: $99 + 495 = 594$ people. Out of those $594$ positive tests, only $99$ are genuinely sick!
$$
P(D \mid +) = \frac{99}{594} = \frac{1}{6} \approx 16.67\%
$$

**Way 2: Bayes' Theorem Directly**
$$
P(D \mid +) = \frac{0.99 \times 0.01}{0.99 \times 0.01 + 0.05 \times 0.99} = \frac{0.0099}{0.0099 + 0.0495} = \frac{0.0099}{0.0594} = \frac{99}{594} = \frac{1}{6} \approx 16.67\%
$$

Why is it only $16.67\%$ when the test looks so accurate? Because the condition is so rare ($1\%$) that the massive pool of $9{,}900$ healthy people produces five times as many false alarms ($495$) as the $100$ sick people produce true alarms ($99$). Ignoring how rare an event starts out is called the **base-rate fallacy** — and it is why doctors run a *second* confirmatory test!

#### Worked Example 2: The Monty Hall Problem Solved Cleanly

You are on a game show with $3$ closed doors. Behind one door is a car; behind the other two are goats.
1. You pick **Door 1**.
2. The host — who *knows* where the car is and *always* opens a goat door you did not pick (choosing equally at random if both unpicked doors hold goats) — opens **Door 3** and reveals a goat.
3. The host asks: "Do you stay with Door 1, or switch to Door 2?"

Most people think: "Two doors are left, so it must be $50\text{--}50$." That is wrong! Let us solve it both by simple counting and by Bayes' Theorem.

**Direct 3-Case Table (you always start by picking Door 1):**

| Car Location (prob $1/3$ each) | Which Door Host Opens | Result if You Stay (Door 1) | Result if You Switch |
| :--- | :--- | :--- | :--- |
| Door 1 | Door 2 or Door 3 (each with prob $1/2$) | **Win** | Lose |
| Door 2 | *Forced* to open Door 3 | Lose | **Win** |
| Door 3 | *Forced* to open Door 2 | Lose | **Win** |

Look at the last two columns: staying wins only when your first guess hit the car ($1/3$). Switching wins whenever your first guess hit a goat ($2/3$)!

**Bayes' Theorem Confirmation (given host opened Door 3, event $O_3$):**
Let $C_1, C_2, C_3$ be the events that the car is behind Door 1, 2, or 3, each with prior $1/3$.
- $P(O_3 \mid C_1) = 1/2$ (host can open Door 2 or Door 3).
- $P(O_3 \mid C_2) = 1$ (host cannot open your Door 1 or the car Door 2, so Door 3 is forced!).
- $P(O_3 \mid C_3) = 0$ (host never reveals the car).

By the Law of Total Probability:
$$
P(O_3) = \frac{1}{2}\cdot\frac{1}{3} + 1\cdot\frac{1}{3} + 0\cdot\frac{1}{3} = \frac{1}{6} + \frac{1}{3} = \frac{1}{2}
$$
Now apply Bayes' Theorem:
$$
P(C_2 \mid O_3) = \frac{P(O_3 \mid C_2)P(C_2)}{P(O_3)} = \frac{1 \cdot (1/3)}{1/2} = \frac{2}{3}, \qquad P(C_1 \mid O_3) = \frac{(1/2)\cdot(1/3)}{1/2} = \frac{1}{3}
$$

The host's **knowledge** poured information into your lap! When the car is behind Door 2, the host is *twice as likely* to open Door 3 ($100\%$) as when the car is behind Door 1 ($50\%$). Notice the subtle caveat: if a clueless host opened Door 3 *at random* and accidentally happened to reveal a goat, then $P(O_3 \text{ goat} \mid C_1) = P(O_3 \text{ goat} \mid C_2) = 1/2$, and *then* switching would truly be $50\text{--}50$.

### Watch Out: Common Traps

- **Confusion of the inverse (the Prosecutor's Fallacy).** $P(A \mid B)$ and $P(B \mid A)$ are completely different! The probability of having four legs given you are a dog is near $100\%$; the probability of being a dog given you have four legs is tiny (tables, cats, horses, beetles...).
- **Pairwise independence does not guarantee mutual independence.** Flip two fair coins. Let $A =$ "first coin is H," $B =$ "second coin is H," and $C =$ "both coins match." Each pair is independent ($P(A \cap C) = 1/4 = P(A)P(C)$), yet $P(A \cap B \cap C) = 1/4 \ne (1/2)^3 = 1/8$ because knowing $A$ and $B$ completely determines $C$!
- **Forgetting $P(B) > 0$.** Conditioning on an impossible event divides by zero and has no meaning.

### Try It Yourself

1. **(Warm-up)** You deal $2$ cards without replacement from a standard $52$-card deck. What is the probability that **both** cards are aces?
   <details><summary>Hint</summary>

   Use the Multiplication Rule: $P(A_1 \cap A_2) = P(A_1)\,P(A_2 \mid A_1)$. After one ace is removed, how many aces and how many total cards remain?

   </details>
   <details><summary>Step-by-Step Solution</summary>

   $P(A_1) = \frac{4}{52} = \frac{1}{13}$. Given the first card is an ace, $3$ aces remain among $51$ cards, so $P(A_2 \mid A_1) = \frac{3}{51} = \frac{1}{17}$.
   $$
   P(A_1 \cap A_2) = \frac{1}{13} \times \frac{1}{17} = \frac{1}{221} \approx 0.00452
   $$

   </details>

2. **(Core)** Return to the medical test from Worked Example 1 ($P(D)=0.01$, $P(+\mid D)=0.99$, $P(+\mid D^c)=0.05$). After the first positive test updated the probability to $P(D \mid +_1) = 1/6$, Ryan takes a **second** test that is conditionally independent of the first given his true health status, and it *also* comes back positive. What is his new probability of having the condition?
   <details><summary>Hint</summary>

   In Bayesian updating, yesterday's posterior ($1/6$) becomes today's prior! Plug prior $= 1/6$ and $1 - \text{prior} = 5/6$ into Bayes' Theorem.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   Using prior $P(D) = 1/6$ and $P(D^c) = 5/6$:
   $$
   P(D \mid +_1, +_2) = \frac{0.99 \cdot (1/6)}{0.99 \cdot (1/6) + 0.05 \cdot (5/6)} = \frac{0.99}{0.99 + 0.25} = \frac{0.99}{1.24} = \frac{99}{124} \approx 79.84\%
   $$
   Two independent positive tests shoot the probability from $1\%$ to $16.67\%$ to nearly $80\%$!

   </details>

3. **(Core)** Suppose $20\%$ of incoming emails are spam. The word "FREE" appears in $70\%$ of spam emails and in $5\%$ of legitimate emails. If an email contains the word "FREE," what is the exact probability it is spam?
   <details><summary>Hint</summary>

   Set $P(S) = 0.20$, $P(F \mid S) = 0.70$, and $P(F \mid S^c) = 0.05$, then apply Bayes' Theorem.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   $$
   P(S \mid F) = \frac{0.70 \times 0.20}{0.70 \times 0.20 + 0.05 \times 0.80} = \frac{0.14}{0.14 + 0.04} = \frac{0.14}{0.18} = \frac{7}{9} \approx 77.78\%
   $$

   </details>

4. **(Stretch)** Imagine a $100$-door Monty Hall game ($1$ car, $99$ goats). You pick Door $1$. The knowing host opens $98$ other doors, all showing goats, leaving only Door $1$ and Door $73$ closed. What is the probability the car is behind Door $73$? Explain intuitively why this extreme version destroys the "$50\text{--}50$" illusion.
   <details><summary>Hint</summary>

   What was the chance your initial pick (Door 1) had the car? Did the host's actions change the probability that Door 1 was right?

   </details>
   <details><summary>Step-by-Step Solution</summary>

   Your initial pick (Door $1$) had probability $1/100$ of holding the car, and the other $99$ doors collectively held probability $99/100$. Because the host *always* skips the car while opening $98$ goat doors among the other $99$, all $99/100$ of that probability concentrates onto the single surviving unpicked door — Door $73$!
   Thus $P(\text{car behind Door } 73) = \frac{99}{100} = 99\%$, while staying with Door $1$ wins only $1\%$ of the time.

   </details>

### Bridge Forward

Conditional probability powers everything ahead: updating models from data in **Bayesian statistics** (Chapter 7.5), stepping from today's state to tomorrow's in **Markov chains** (Chapter 7.6), and training probabilistic AI systems (Volume 10). Next, we turn messy real-world outcomes into numbers we can average and measure.

---

## Chapter 7.3: Random Variables, Expected Value & Spread

### The Big Picture

Coins give "Heads" or "Tails," weather gives "Rain" or "Sun," and cards give "Queen of Spades." You cannot multiply "Queen of Spades" by $3$ or take the average of "Rain" and "Sun." To unleash algebra and calculus on chance, mathematicians assign a **number** to every outcome in $\Omega$ — creating a **random variable** — and then ask two central questions: *Where is the center?* (expected value) and *How widely scattered are the outcomes?* (variance and standard deviation).

### Step-by-Step Exploration

#### What a Random Variable Actually Is

A **random variable** $X$ is not really "random" and not really an algebra "variable" — it is a **deterministic function** $X : \Omega \to \mathbb{R}$ that translates each random outcome $\omega$ into a real number. For instance, when rolling two dice, $X(r, b) = r + b$ translates $(3, 4)$ into the number $7$.

Random variables come in two main flavors:

1. **Discrete Random Variables** take countable, separated values (like $0, 1, 2, \dots$).
   - Described by a **Probability Mass Function (PMF)**: $p_X(x) = P(X = x)$, with $p_X(x) \ge 0$ and $\sum_x p_X(x) = 1$.
   - Its **Cumulative Distribution Function (CDF)** adds up all mass up to $x$: $F_X(x) = P(X \le x) = \sum_{t \le x} p_X(t)$.

2. **Continuous Random Variables** take values along a smooth continuum (like exact height, temperature, or waiting time).
   - Here a subtle shock happens: the chance of hitting one *exact* real number to infinite decimal places is zero ($P(X = 1.700000\ldots) = 0$)! Probability lives in **intervals** $[a, b]$, measured as **area under a curve**.
   - Described by a **Probability Density Function (PDF)** $f_X(x) \ge 0$ whose total area is $1$:
$$
\int_{-\infty}^{\infty} f_X(x)\,dx = 1, \qquad P(a \le X \le b) = \int_a^b f_X(x)\,dx
$$
   - Its **CDF** is $F_X(x) = P(X \le x) = \int_{-\infty}^x f_X(t)\,dt$. By the Fundamental Theorem of Calculus (Volume 05), wherever $f_X$ is continuous, **$f_X(x) = F_X'(x)$**!

```text
Discrete PMF (bars summing to 1)      Continuous PDF (area = 1)
  p(x)                                  f(x)
   |   #                                 |       _.-""-._
   |   #   #                             |     .'  ////  '.
   | # # # #                             |   .'   //////   '.
   +-----------> x                       +------[a//////b]----> x
     1 2 3 4                              P(a <= X <= b) = shaded area
```

#### Expected Value: The Balance Point

The **expected value** (or **mean**) $E[X]$, often written $\mu$ (Greek "mu"), is the weighted average of all possible values — physically, the exact point on the $x$-axis where the probability bars or PDF cardboard cutout would balance on your fingertip:
$$
\text{Discrete: } E[X] = \sum_x x\,p_X(x) \qquad \text{Continuous: } E[X] = \int_{-\infty}^{\infty} x\,f_X(x)\,dx
$$
(assuming the sum or integral converges absolutely, i.e., $\sum |x|p_X(x) < \infty$ or $\int |x|f_X(x)\,dx < \infty$).

#### The Superpower: Linearity of Expectation

For *any* random variables $X$ and $Y$ (with finite expectations) and constants $a, b, c \in \mathbb{R}$:
$$
E[aX + bY + c] = aE[X] + bE[Y] + c
$$

Pause and appreciate the miracle here: **Linearity of Expectation does NOT require $X$ and $Y$ to be independent!** Even if $X$ and $Y$ are tangled together in the most complicated way imaginable, the average of their sum is *always* the sum of their averages.

#### Worked Example 1: The Mixed-Up Backpacks Puzzle

Suppose $100$ students toss their $100$ distinct backpacks into a pile and each grabs one uniformly at random. On average, how many students end up holding their *own* backpack?

Computing the exact probability that $0, 1, 2, \dots, 100$ students match is a messy combinatorics headache because the matches are heavily **dependent** (if $99$ students got their own backpack, the $100$th student *must* also get theirs!). Instead, define **indicator variables** $I_1, I_2, \dots, I_{100}$ where:
$$
I_k = \begin{cases} 1 & \text{if student } k \text{ gets their own backpack}, \\ 0 & \text{otherwise.} \end{cases}
$$
For any single student $k$, all $100$ backpacks are equally likely, so $P(I_k = 1) = \frac{1}{100}$, which means $E[I_k] = 1 \cdot \frac{1}{100} + 0 \cdot \frac{99}{100} = \frac{1}{100}$. The total number of matches is $X = I_1 + I_2 + \cdots + I_{100}$. By Linearity of Expectation (dependence does not matter!):
$$
E[X] = E[I_1] + E[I_2] + \cdots + E[I_{100}] = \underbrace{\frac{1}{100} + \frac{1}{100} + \cdots + \frac{1}{100}}_{100 \text{ times}} = 1
$$
Whether there are $5$ students or $100$ or $1{,}000{,}000$, the expected number of students who get their own backpack is **always exactly $1$**!

#### Variance, Standard Deviation & Covariance

Two games can share the same mean $E[X] = 0$ — say, winning or losing \$1 vs. winning or losing \$10,000 — yet feel completely different. To measure **spread**, we average the *squared* distance from the mean $\mu = E[X]$ (squaring stops positive and negative gaps from canceling out!):
$$
\operatorname{Var}(X) = E\big[(X - \mu)^2\big]
$$

Expanding $(X - \mu)^2 = X^2 - 2\mu X + \mu^2$ and using Linearity of Expectation gives a fantastic computational shortcut:
$$
\operatorname{Var}(X) = E[X^2] - 2\mu E[X] + \mu^2 = E[X^2] - 2\mu^2 + \mu^2 = E[X^2] - (E[X])^2
$$
("mean of the squares minus square of the mean"). Because variance is in *squared* units (like square dollars), we take its square root to get the **standard deviation** $\sigma$ (Greek "sigma"):
$$
\sigma = \operatorname{SD}(X) = \sqrt{\operatorname{Var}(X)}
$$

Key rules for variance:
- **Shifting and Scaling:** $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$, and $\operatorname{SD}(aX + b) = |a|\operatorname{SD}(X)$. Adding a constant $b$ slides the whole distribution without changing its spread!
- **Sums of Random Variables:** In general,
$$
\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\operatorname{Cov}(X, Y)
$$
  where $\operatorname{Cov}(X, Y) = E[(X - \mu_X)(Y - \mu_Y)] = E[XY] - E[X]E[Y]$ is the **covariance** (positive when $X$ and $Y$ tend to rise together, negative when one rises as the other falls).
- **Crucial special case:** If $X$ and $Y$ are **independent** (or more generally uncorrelated, $\operatorname{Cov}(X,Y)=0$), then variances add cleanly:
$$
\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)
$$

#### Worked Example 2: Discrete Die & Continuous Triangle PDF

1. **Fair 6-sided die ($X \in \{1, 2, 3, 4, 5, 6\}$):**
   $$
   E[X] = \frac{1+2+3+4+5+6}{6} = \frac{21}{6} = 3.5
   $$
   $$
   E[X^2] = \frac{1^2+2^2+3^2+4^2+5^2+6^2}{6} = \frac{91}{6}
   $$
   $$
   \operatorname{Var}(X) = \frac{91}{6} - \left(\frac{7}{2}\right)^2 = \frac{91}{6} - \frac{49}{4} = \frac{182 - 147}{12} = \frac{35}{12} \approx 2.9167
   $$
   So $\sigma = \sqrt{35/12} \approx 1.708$.

2. **Continuous PDF $f(x) = 2x$ on $[0, 1]$ (and $0$ elsewhere):**
   First check total area: $\int_0^1 2x\,dx = \left[x^2\right]_0^1 = 1$. Valid!
   Note that at $x = 1$, $f(1) = 2 > 1$ — completely legal, because $f(x)$ is a *density* (probability per unit length), not a probability!
   $$
   E[X] = \int_0^1 x(2x)\,dx = \int_0^1 2x^2\,dx = \left[\frac{2}{3}x^3\right]_0^1 = \frac{2}{3}
   $$
   $$
   E[X^2] = \int_0^1 x^2(2x)\,dx = \int_0^1 2x^3\,dx = \left[\frac{1}{2}x^4\right]_0^1 = \frac{1}{2}
   $$
   $$
   \operatorname{Var}(X) = \frac{1}{2} - \left(\frac{2}{3}\right)^2 = \frac{1}{2} - \frac{4}{9} = \frac{1}{18}, \qquad \sigma = \frac{1}{3\sqrt{2}} \approx 0.2357
   $$

### Watch Out: Common Traps

- **Thinking $f_X(x)$ cannot exceed $1$.** A continuous PDF can be $2$, $10$, or $1{,}000$ on a narrow interval — only the *integral* (area) must equal $1$.
- **Thinking $E[X]$ must be a possible outcome.** A fair die has $E[X] = 3.5$, yet you will never see $3.5$ dots on a die face. Expected value is a long-run average, not a prediction of one single roll.
- **Adding variances without checking independence.** Unlike expectation, $\operatorname{Var}(X + X) = \operatorname{Var}(2X) = 4\operatorname{Var}(X)$, NOT $2\operatorname{Var}(X)$!
- **Assuming $E[g(X)] = g(E[X])$.** For nonlinear functions like $g(x) = x^2$, $E[X^2] = (E[X])^2 + \operatorname{Var}(X) > (E[X])^2$ whenever $X$ isn't constant!

### Try It Yourself

1. **(Warm-up)** A carnival game charges you to roll one fair 6-sided die. If you roll a $6$, you win \$12. If you roll a $4$ or $5$, you win \$3. If you roll $1, 2,$ or $3$, you win \$0. What ticket price makes this game completely fair (expected net profit equals \$0)?
   <details><summary>Hint</summary>

   Compute the expected payout $E[W] = \sum w \cdot P(W = w)$. A fair ticket price equals $E[W]$.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   $$
   E[W] = 12 \cdot \frac{1}{6} + 3 \cdot \frac{2}{6} + 0 \cdot \frac{3}{6} = 2 + 1 + 0 = 3
   $$
   A ticket price of **\$3** makes the game fair.

   </details>

2. **(Core)** You roll two **independent** fair 6-sided dice, $X_1$ and $X_2$, and take their sum $S = X_1 + X_2$. Using Worked Example 2 ($E[X_i] = 3.5$, $\operatorname{Var}(X_i) = 35/12$), find $E[S]$, $\operatorname{Var}(S)$, and $\operatorname{SD}(S)$. Then find $E[10\text{ dice}]$!
   <details><summary>Hint</summary>

   Expectations always add; because the dice are independent, variances also add (but standard deviations do *not* simply add — take the square root at the end!).

   </details>
   <details><summary>Step-by-Step Solution</summary>

   - $E[S] = E[X_1] + E[X_2] = 3.5 + 3.5 = 7$.
   - Since $X_1, X_2$ are independent, $\operatorname{Var}(S) = \frac{35}{12} + \frac{35}{12} = \frac{70}{12} = \frac{35}{6} \approx 5.8333$.
   - $\operatorname{SD}(S) = \sqrt{35/6} \approx 2.4152$ (notice this is $\sqrt{2}$ times the single-die SD, not $2$ times!).
   - For $10$ dice, $E[X_1 + \cdots + X_{10}] = 10 \times 3.5 = 35$.

   </details>

3. **(Core)** A continuous random variable $X$ has PDF $f(x) = 3x^2$ for $0 \le x \le 1$ (and $0$ otherwise). Find (a) its CDF $F(x)$ on $[0,1]$, (b) $P(X \le 1/2)$, (c) $E[X]$, and (d) $\operatorname{Var}(X)$.
   <details><summary>Hint</summary>

   Integrate $f(t)$ from $0$ to $x$ for $F(x)$; compute $E[X] = \int_0^1 x \cdot 3x^2\,dx$ and $E[X^2] = \int_0^1 x^2 \cdot 3x^2\,dx$.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   - **(a)** $F(x) = \int_0^x 3t^2\,dt = \left[t^3\right]_0^x = x^3$ for $0 \le x \le 1$ (with $F(x)=0$ for $x < 0$ and $F(x)=1$ for $x > 1$).
   - **(b)** $P(X \le 1/2) = F(1/2) = (1/2)^3 = \frac{1}{8}$.
   - **(c)** $E[X] = \int_0^1 3x^3\,dx = \left[\frac{3}{4}x^4\right]_0^1 = \frac{3}{4}$.
   - **(d)** $E[X^2] = \int_0^1 3x^4\,dx = \left[\frac{3}{5}x^5\right]_0^1 = \frac{3}{5}$, so:
     $$
     \operatorname{Var}(X) = \frac{3}{5} - \left(\frac{3}{4}\right)^2 = \frac{3}{5} - \frac{9}{16} = \frac{48 - 45}{80} = \frac{3}{80} = 0.0375
     $$

   </details>

4. **(Stretch)** Flip a fair coin $5$ times in a row. What is the expected number of **adjacent "HH" pairs**? (For example, `HHHTH` has two adjacent `HH` pairs: positions 1–2 and positions 2–3.)
   <details><summary>Hint</summary>

   Notice overlapping pairs are *not* independent — and that is why indicator variables plus Linearity of Expectation are pure magic! Define $I_k = 1$ if flips $k$ and $k+1$ are both Heads, for $k = 1, 2, 3, 4$.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   There are $4$ adjacent slots: $(1,2), (2,3), (3,4), (4,5)$. For each slot $k \in \{1,2,3,4\}$, let $I_k = 1$ if both flip $k$ and flip $k+1$ are Heads, else $0$.
   For any single slot, $P(I_k = 1) = \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$, so $E[I_k] = \frac{1}{4}$.
   Total adjacent `HH` pairs is $N = I_1 + I_2 + I_3 + I_4$. By Linearity of Expectation (even though $I_1$ and $I_2$ overlap and are dependent!):
   $$
   E[N] = E[I_1] + E[I_2] + E[I_3] + E[I_4] = \frac{1}{4} + \frac{1}{4} + \frac{1}{4} + \frac{1}{4} = 1
   $$

   </details>

### Bridge Forward

With PMFs, PDFs, expectation, and variance in hand, we are ready to meet the seven superstar probability distributions that govern nature and engineering — and uncover the Central Limit Theorem in Chapter 7.4.

---

## Chapter 7.4: The Distribution Zoo & The Magic of Averages (LLN & CLT)

### The Big Picture

You might think every random phenomenon in the universe needs its own brand-new probability formula. Remarkably, nature reuses the same handful of shapes over and over! Counting coin flips, waiting for a bus, tracking typos per page, and measuring human heights each create a signature distribution. Even more astonishingly, if you *average* almost any of them together, they all morph into one single iconic curve: the **Normal bell curve**.

### Step-by-Step Exploration

#### The Seven Famous Distributions (and the Stories That Build Them)

Never memorize a distribution as a dry formula — learn the **physical story** that generates it!

1. **Bernoulli($p$)** — *One yes/no trial.*
   Flip a coin that lands $1$ ("success") with probability $p$ and $0$ ("failure") with probability $1 - p$.
   - $E[X] = p$, and since $X^2 = X$ for $0$ and $1$, $\operatorname{Var}(X) = E[X^2] - (E[X])^2 = p - p^2 = p(1 - p)$.

2. **Binomial($n, p$)** — *How many successes in $n$ independent yes/no trials?*
   Write $X = B_1 + B_2 + \cdots + B_n$ as a sum of $n$ independent $\operatorname{Bernoulli}(p)$ trials. To get exactly $k$ successes, choose which $k$ trials succeed in $\binom{n}{k}$ ways (Volume 04), each with probability $p^k(1-p)^{n-k}$:
$$
P(X = k) = \binom{n}{k} p^k (1 - p)^{n-k}, \qquad k = 0, 1, \dots, n
$$
   By linearity of expectation and independence of variance, we get the mean and variance *instantly*:
$$
E[X] = np, \qquad \operatorname{Var}(X) = np(1 - p)
$$

3. **Geometric($p$)** — *How many independent trials until the FIRST success?*
   To succeed for the first time on trial $k \in \{1, 2, 3, \dots\}$, you must fail $k - 1$ times and then succeed once:
$$
P(X = k) = (1 - p)^{k-1} p, \qquad E[X] = \frac{1}{p}, \qquad \operatorname{Var}(X) = \frac{1 - p}{p^2}
$$
   The Geometric distribution is **memoryless**: if you have already failed $10$ times in a row, the remaining wait for your first success has the exact same distribution as starting fresh!

4. **Poisson($\lambda$)** — *How many rare, independent events happen in a fixed window?*
   Think of typos per page, meteors per hour, or soccer goals per match. Take $\operatorname{Binomial}(n, p)$ and slice an hour into $n \to \infty$ tiny milliseconds while keeping the average rate $\lambda = np$ fixed ($p = \lambda / n \to 0$). Using $\lim_{n\to\infty}(1 - \lambda/n)^n = e^{-\lambda}$ from Volume 05, the Binomial formula morphs into the Poisson PMF:
$$
P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}, \qquad k = 0, 1, 2, \dots, \qquad E[X] = \lambda, \qquad \operatorname{Var}(X) = \lambda
$$

5. **Uniform($a, b$)** — *Continuous total indifference across $[a, b]$.*
   A bus arrives anywhere between minute $a$ and minute $b$ with equal density. Since total area equals $1$, the flat rectangle has height $f(x) = \frac{1}{b-a}$ on $[a, b]$:
$$
E[X] = \frac{a + b}{2}, \qquad \operatorname{Var}(X) = \frac{(b - a)^2}{12}
$$

6. **Exponential($\lambda$)** — *Continuous waiting time until the next Poisson event.*
   If customers arrive at rate $\lambda$ per minute (Poisson), the probability that *zero* customers arrive in the first $t$ minutes is $P(T > t) = \frac{(\lambda t)^0 e^{-\lambda t}}{0!} = e^{-\lambda t}$. Therefore the CDF is $F(t) = 1 - e^{-\lambda t}$ for $t \ge 0$, and differentiating gives the PDF:
$$
f(t) = \lambda e^{-\lambda t} \quad (t \ge 0), \qquad E[T] = \frac{1}{\lambda}, \qquad \operatorname{Var}(T) = \frac{1}{\lambda^2}
$$
   It is the unique continuous **memoryless** distribution:
$$
P(T > s + t \mid T > s) = \frac{e^{-\lambda(s+t)}}{e^{-\lambda s}} = e^{-\lambda t} = P(T > t)
$$

7. **Normal / Gaussian($\mu, \sigma^2$)** — *The Universal Bell Curve.*
   Written $X \sim \mathcal{N}(\mu, \sigma^2)$ (where $\sim$ means "is distributed as"):
$$
f(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\!\left(-\frac{(x - \mu)^2}{2\sigma^2}\right)
$$
   (In Volume 08, Chapter 8.2, we will actually prove why that mysterious $\sqrt{2\pi}$ appears!)
   Any Normal random variable converts to the **Standard Normal** $Z \sim \mathcal{N}(0, 1)$ by subtracting its mean and dividing by its standard deviation: $Z = \frac{X - \mu}{\sigma}$. Every Normal bell curve obeys the **68–95–99.7 rule**:

```text
                       _.-"""-._
                     .'    |    '.
                    /      |      \       ~68.3% within +/- 1 sigma
                   /   |<--+-->|   \      ~95.4% within +/- 2 sigma
                 .'    |   |   |    '.    ~99.7% within +/- 3 sigma
             _.-'      |   |   |      '-._
        ----+----------+---+---+----------+-----> x
           mu-2s     mu-s  mu mu+s     mu+2s
```

#### Quick Reference Table of the Distribution Zoo

| Distribution | Type | Natural Story | Mean | Variance |
| :--- | :--- | :--- | :--- | :--- |
| $\operatorname{Bernoulli}(p)$ | Discrete | Single coin flip | $p$ | $p(1-p)$ |
| $\operatorname{Binomial}(n,p)$ | Discrete | Successes in $n$ flips | $np$ | $np(1-p)$ |
| $\operatorname{Geometric}(p)$ | Discrete | Flips until 1st success | $1/p$ | $(1-p)/p^2$ |
| $\operatorname{Poisson}(\lambda)$ | Discrete | Rare events per interval | $\lambda$ | $\lambda$ |
| $\operatorname{Uniform}(a,b)$ | Continuous | Equal chance on $[a,b]$ | $(a+b)/2$ | $(b-a)^2/12$ |
| $\operatorname{Exponential}(\lambda)$ | Continuous | Wait between Poisson events | $1/\lambda$ | $1/\lambda^2$ |
| $\mathcal{N}(\mu,\sigma^2)$ | Continuous | Sums of many small effects | $\mu$ | $\sigma^2$ |

#### Law of Large Numbers (LLN) & Central Limit Theorem (CLT)

Suppose $X_1, X_2, \dots, X_n$ are **i.i.d.** (**independent and identically distributed** — independent draws from the exact same distribution) with finite mean $\mu$ and finite nonzero variance $\sigma^2$. Look at their sample average $\bar{X}_n = \frac{X_1 + X_2 + \cdots + X_n}{n}$.

By linearity of expectation and independence of variance:
$$
E[\bar{X}_n] = \frac{n\mu}{n} = \mu, \qquad \operatorname{Var}(\bar{X}_n) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n}, \qquad \operatorname{SD}(\bar{X}_n) = \frac{\sigma}{\sqrt{n}}
$$

Watch what happens as $n$ grows:
1. **Law of Large Numbers (LLN):** The spread $\frac{\sigma}{\sqrt{n}}$ shrinks toward $0$, so the sample average $\bar{X}_n$ squeezes closer and closer to the true mean $\mu$! (In fact, LLN only needs a finite mean $\mu$.) Notice the rate: to cut uncertainty in **half**, you need **$4\times$** as many samples!
2. **Central Limit Theorem (CLT):** Even if the original distribution of each $X_i$ is completely non-Normal — flat like a die, lopsided like an Exponential, or two-humped — the standardized sample average converges in shape to the Standard Normal bell curve:
$$
Z_n = \frac{\bar{X}_n - \mu}{\sigma / \sqrt{n}} \;\xrightarrow{\;d\;}\; \mathcal{N}(0, 1) \quad \text{as } n \to \infty
$$

```text
1 Die (flat)          2 Dice Avg (tent)       10 Dice Avg (Bell Curve!)
  # # # # # #                 #                         _.-._
  # # # # # #               # # #                     .'  |  '.
  # # # # # #             # # # # #                 .'    |    '.
  1 2 3 4 5 6             1  3.5  6                1     3.5     6
```

Why does this happen? Because extreme highs and extreme lows require *almost every* trial to go the same direction at once (astronomically rare!), whereas averages near $\mu$ can be produced in millions of canceling combinations. You can watch this happen live with rolling dice in **Interactive Lab 5** of the Math Atlas!

#### Worked Examples

1. **Binomial & Poisson:**
   - *Binomial:* Flip a fair coin $5$ times. The probability of exactly $3$ heads is:
     $$
     P(X = 3) = \binom{5}{3}\left(\frac{1}{2}\right)^3\left(\frac{1}{2}\right)^2 = \frac{10}{32} = \frac{5}{16} = 0.3125
     $$
   - *Poisson:* A newspaper averages $\lambda = 2$ typos per page. The probability a page has **zero** typos is $P(X=0) = \frac{2^0 e^{-2}}{0!} = e^{-2} \approx 0.1353$. Therefore, the probability of *at least one* typo is $1 - e^{-2} \approx 0.8647$.

2. **Central Limit Theorem in Action:**
   Ryan rolls $n = 36$ fair dice and computes their average $\bar{X}_{36}$. From Chapter 7.3, each die has $\mu = 3.5$ and $\sigma = \sqrt{35/12} \approx 1.7078$.
   So $\bar{X}_{36}$ has mean $3.5$ and standard deviation (standard error):
   $$
   \operatorname{SD}(\bar{X}_{36}) = \frac{\sqrt{35/12}}{\sqrt{36}} = \frac{1.7078}{6} \approx 0.2846
   $$
   By the CLT, $\bar{X}_{36}$ is very close to $\mathcal{N}(3.5, 0.2846^2)$. What is the approximate probability that the average exceeds $4.07$? Notice $4.07 \approx 3.5 + 2(0.2846)$, which is $+2$ standard deviations above the mean. Since $95.4\%$ of a bell curve lies within $\pm 2\sigma$, the upper tail above $+2\sigma$ holds half of the remaining $4.6\%$, or roughly **$2.3\%$**!

### Watch Out: Common Traps

- **Misunderstanding the Law of Large Numbers.** If you start with $10$ heads in a row, the LLN does *not* force extra tails to show up to "cancel" them. Instead, those $10$ extra heads get *diluted* when you divide by $n = 1{,}000{,}000$ flips.
- **Forgetting CLT assumptions.** CLT requires **independent** (or weakly dependent) draws and **finite variance**. Heavy-tailed distributions with infinite variance — like the Cauchy distribution $f(x) = \frac{1}{\pi(1+x^2)}$ — violate CLT completely!
- **Two conventions for Geometric($p$).** Some textbooks count total trials until the first success ($\{1,2,3,\dots\}$, mean $1/p$), while others count *failures before* the first success ($\{0,1,2,\dots\}$, mean $(1-p)/p$). Always check whether $0$ is included.

### Try It Yourself

1. **(Warm-up)** A basketball player makes each free throw independently with probability $p = 0.6$. If she shoots $4$ free throws, what is the probability she makes **exactly $2$**?
   <details><summary>Hint</summary>

   Use $\operatorname{Binomial}(n=4, p=0.6)$ with $k = 2$: $\binom{4}{2}(0.6)^2(0.4)^2$.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   $\binom{4}{2} = 6$, $(0.6)^2 = 0.36$, $(0.4)^2 = 0.16$.
   $$
   P(X = 2) = 6 \times 0.36 \times 0.16 = 0.3456 \quad (34.56\%)
   $$

   </details>

2. **(Core)** Customers walk into a bakery following a Poisson process with an average of $\lambda = 3$ customers per $10$-minute period. What is the probability that **at most $1$** customer arrives in the next $10$ minutes? (Leave in terms of $e$, and give a decimal approximation using $e^{-3} \approx 0.0498$.)
   <details><summary>Hint</summary>

   "At most $1$" means $X = 0$ or $X = 1$. Add $P(X=0) + P(X=1)$.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   $$
   P(X \le 1) = P(X=0) + P(X=1) = \frac{3^0 e^{-3}}{0!} + \frac{3^1 e^{-3}}{1!} = e^{-3} + 3e^{-3} = 4e^{-3} \approx 0.1991
   $$

   </details>

3. **(Core)** The waiting time $T$ (in minutes) until the next shooting star follows an $\operatorname{Exponential}(\lambda = 0.2)$ distribution (mean wait $= 1/0.2 = 5$ minutes). You have already waited $3$ minutes with no luck. What is the probability your total wait exceeds $8$ minutes, i.e., $P(T > 8 \mid T > 3)$?
   <details><summary>Hint</summary>

   Apply the memoryless property of the Exponential distribution: $P(T > 3 + 5 \mid T > 3) = P(T > 5) = e^{-\lambda \cdot 5}$.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   By the memoryless property, waiting an *additional* $5$ minutes past minute $3$ has the exact same probability as waiting more than $5$ minutes from the start:
   $$
   P(T > 8 \mid T > 3) = P(T > 5) = e^{-0.2 \times 5} = e^{-1} \approx 0.3679
   $$

   </details>

4. **(Stretch)** You want to estimate the proportion of Heads $\hat{p} = \frac{X}{n}$ for a fair coin ($p = 0.5$) so tightly that the standard deviation of $\hat{p}$ is just $0.01$. How many flips $n$ do you need?
   <details><summary>Hint</summary>

   Each flip is $\operatorname{Bernoulli}(0.5)$ with $\sigma = \sqrt{0.5(1-0.5)} = 0.5$. Set $\operatorname{SD}(\hat{p}) = \frac{\sigma}{\sqrt{n}} = 0.01$ and solve for $n$.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   Each Bernoulli flip has $\sigma = \sqrt{0.5 \times 0.5} = 0.5$, so:
   $$
   \frac{0.5}{\sqrt{n}} = 0.01 \implies \sqrt{n} = \frac{0.5}{0.01} = 50 \implies n = 50^2 = 2{,}500 \text{ flips}
   $$
   Notice why pollsters love polls around $1{,}000\text{--}2{,}500$ people: to tighten the margin of error by a factor of $10$ more, you would need $250{,}000$ flips!

   </details>

### Bridge Forward

The Central Limit Theorem is the bridge between pure probability and real-world data science! Because sample averages are approximately Normal, we can now turn the camera around in Chapter 7.5 — inferring hidden truths from messy samples through **statistics**.

---

## Chapter 7.5: Reasoning From Data — Statistics, Inference, Hypothesis Testing & Regression

### The Big Picture

Probability moves from a **known model** to **predicted data**: "Knowing this coin is fair, how often do we see $68$ heads in $100$ flips?" **Statistics** runs that movie backward — from **observed data** to **unknown reality**: "I just saw $68$ heads in $100$ flips. Is this coin rigged, and roughly what is its true heads probability?"

### Step-by-Step Exploration

#### Descriptive vs. Inferential Statistics & Sampling Bias

- **Descriptive statistics** summarize the dataset sitting in front of you:
  - **Center:** sample mean $\bar{x} = \frac{1}{n}\sum_{i=1}^n x_i$, or **median** (the middle value when sorted — far more resistant to extreme outliers!).
  - **Spread:** sample variance $s^2 = \frac{1}{n-1}\sum_{i=1}^n (x_i - \bar{x})^2$ and sample standard deviation $s = \sqrt{s^2}$ (plus the interquartile range $\text{IQR} = Q_3 - Q_1$). Why divide by $n - 1$ instead of $n$? Because sample points hug their *own* sample mean $\bar{x}$ slightly tighter than the true population mean $\mu$; dividing by $n - 1$ (**Bessel's correction**) removes that downward bias so $E[s^2] = \sigma^2$.
- **Inferential statistics** reach *beyond* the sample to estimate or test claims about an unseen **population**.

Before touching any fancy formula, ask the single most important question in statistics: **How was the sample collected?** A huge biased sample is worse than a small random one!
- In 1936, *Literary Digest* surveyed $2.4$ million people and predicted a landslide win for Alf Landon — who lost badly — because their mailing list came from car registrations and telephone books during the Great Depression, skewing wealthy!
- **Survivorship bias:** During World War II, engineers saw bullet holes clustered on the wings and tails of returning bombers and wanted to armor those spots. Statistician Abraham Wald pointed out the hidden filter: they were only seeing planes that *survived*! The un-hit engines and cockpits were where a single bullet downed the plane.

#### Confidence Intervals

Suppose we draw an i.i.d. random sample of size $n$ from a population with unknown mean $\mu$ and known standard deviation $\sigma$ (or large $n \ge 30$ so we can approximate $\sigma \approx s$; for small $n$ with unknown $\sigma$, statisticians replace $z^*$ with a slightly wider **Student $t$-distribution** multiplier). By the CLT, $\bar{X}$ lands within $\pm 1.96\frac{\sigma}{\sqrt{n}}$ of $\mu$ about $95\%$ of the time. Reversing the inequality gives a **$95\%$ confidence interval**:
$$
\bar{x} \pm z^* \frac{\sigma}{\sqrt{n}} \qquad (\text{with } z^* \approx 1.96 \text{ for } 95\%)
$$

**What "$95\%$ confident" really means:** The true mean $\mu$ is a fixed number (not jumping in and out of our interval!). If we repeated the sampling procedure $100$ times, about $95$ of the resulting intervals would successfully trap $\mu$. Our confidence lives in the *method*.

#### Hypothesis Testing and $p$-Values

To test whether a surprising observation is real or just lucky noise, scientists run a structured courtroom trial:

1. **Null Hypothesis ($H_0$):** The boring default ("coin is fair, $p = 0.5$"; "new drug has zero effect").
2. **Alternative Hypothesis ($H_1$):** What you suspect ("coin is biased, $p \ne 0.5$").
3. **Test Statistic:** Measure how many standard errors your data sits away from $H_0$.
4. **$p$-Value:** Compute the probability of seeing data *at least as extreme* as yours, **assuming $H_0$ is true**:
$$
p\text{-value} = P(\text{data this extreme or more} \mid H_0 \text{ is true})
$$
5. **Decision Rule:** Choose a significance cutoff $\alpha$ *in advance* (often $\alpha = 0.05$). If $p < \alpha$, reject $H_0$ as statistically significant; otherwise, fail to reject $H_0$ (which means "insufficient evidence," *not* proof that $H_0$ is true!).

| Reality vs. Verdict | Fail to Reject $H_0$ | Reject $H_0$ |
| :--- | :--- | :--- |
| **$H_0$ is actually TRUE** | Correct decision | **Type I Error** (False Positive, rate $\alpha$) |
| **$H_0$ is actually FALSE** | **Type II Error** (False Negative, rate $\beta$) | Correct decision (Power $= 1 - \beta$) |

#### Worked Example 1: Testing a Suspicious Coin

Ryan flips a coin $n = 100$ times and observes $68$ heads ($\hat{p} = 0.68$). Is the coin fair?
- Set $H_0: p = 0.50$ and $H_1: p \ne 0.50$, with $\alpha = 0.05$.
- Under $H_0$, the sample proportion $\hat{p}$ has mean $0.50$ and standard error $\operatorname{SE}_0 = \sqrt{\frac{0.50(0.50)}{100}} = 0.05$.
- Compute the $z$-score:
$$
z = \frac{0.68 - 0.50}{0.05} = \frac{0.18}{0.05} = 3.6
$$
- A result $3.6$ standard errors from the mean has a two-sided $p$-value of $p \approx 0.00032$ (about $3$ in $10{,}000$!). Since $0.00032 < 0.05$, we reject $H_0$: strong evidence the coin is biased.
- What is a $95\%$ confidence interval for the coin's true $p$? Using $\widehat{\operatorname{SE}} = \sqrt{\frac{0.68(0.32)}{100}} \approx 0.04665$:
$$
0.68 \pm 1.96(0.04665) \approx 0.68 \pm 0.0914 = [0.589,\; 0.771]
$$
Notice $0.50$ lies completely outside $[0.589, 0.771]$ — matching our hypothesis test!

#### Linear Regression: Finding the Best-Fit Line

Suppose we have paired measurements $(x_1, y_1), \dots, (x_n, y_n)$ (say, hours studied vs. quiz score) and want the line $\hat{y} = mx + b$ that hugs the points most closely. In **Ordinary Least Squares (OLS)** regression, we choose slope $m$ and intercept $b$ to minimize the sum of squared vertical errors (**residuals**):
$$
S(m, b) = \sum_{i=1}^n \big(y_i - (mx_i + b)\big)^2
$$
Using calculus (setting partial derivatives to zero — Volume 05 and Volume 08!) or orthogonal projection (Volume 06!), the unique best-fit line has closed-form formulas:
$$
m = \frac{\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y})}{\sum_{i=1}^n (x_i - \bar{x})^2}, \qquad b = \bar{y} - m\bar{x}
$$
Notice that the line *always* passes through the center of mass $(\bar{x}, \bar{y})$! The strength and direction of the linear relationship is measured by **Pearson's correlation coefficient** $r \in [-1, 1]$:
$$
r = \frac{\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum_{i=1}^n (x_i - \bar{x})^2}\sqrt{\sum_{i=1}^n (y_i - \bar{y})^2}}
$$
Its square, $R^2 = r^2$, tells you what fraction of the variation in $y$ is explained by the linear relationship with $x$.

#### Worked Example 2: Hand-Computing a Regression Line

Fit a line to four points: $(1, 2), (2, 3), (3, 5), (4, 6)$.
- Means: $\bar{x} = \frac{1+2+3+4}{4} = 2.5$ and $\bar{y} = \frac{2+3+5+6}{4} = 4$.
- Build a clean table of deviations:

| $x_i$ | $y_i$ | $x_i - \bar{x}$ | $y_i - \bar{y}$ | $(x_i - \bar{x})^2$ | $(y_i - \bar{y})^2$ | $(x_i - \bar{x})(y_i - \bar{y})$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $1$ | $2$ | $-1.5$ | $-2$ | $2.25$ | $4$ | $3.0$ |
| $2$ | $3$ | $-0.5$ | $-1$ | $0.25$ | $1$ | $0.5$ |
| $3$ | $5$ | $+0.5$ | $+1$ | $0.25$ | $1$ | $0.5$ |
| $4$ | $6$ | $+1.5$ | $+2$ | $2.25$ | $4$ | $3.0$ |
| **Sum** | | **$0$** | **$0$** | **$5.00$** | **$10$** | **$7.0$** |

- Slope: $m = \frac{7}{5} = 1.4$.
- Intercept: $b = 4 - 1.4(2.5) = 4 - 3.5 = 0.5$.
- Best-fit line: **$\hat{y} = 1.4x + 0.5$**.
- Correlation: $r = \frac{7}{\sqrt{5 \times 10}} = \frac{7}{\sqrt{50}} \approx 0.990$, so $R^2 = \frac{49}{50} = 0.98$ ($98\%$ of variance explained!).

### Watch Out: Common Traps

- **Misreading a $p$-value.** $p = 0.03$ does **NOT** mean "$H_0$ has a $3\%$ chance of being true!" That is the confusion of the inverse from Chapter 7.2: $p = P(\text{data} \mid H_0)$, not $P(H_0 \mid \text{data})$.
- **$p$-hacking and the multiple comparisons trap.** If you test $20$ totally useless jelly-bean colors for acne links at $\alpha = 0.05$, you expect $20 \times 0.05 = 1$ color to flash "statistically significant!" purely by chance. Testing dozens of ideas and publishing only the lucky winner destroys science (which is why researchers use stricter cutoffs like the Bonferroni correction $\alpha / m$ and pre-register studies).
- **Correlation $\ne$ Causation.** Ice cream sales and shark attacks correlate strongly ($r > 0.8$). Does ice cream attract sharks? No — a hidden **confounding variable** (hot summer weather!) drives both! Even trickier is **Simpson's Paradox**, where a positive trend inside every subgroup *reverses* when groups are lumped together unevenly.
- **Blindly trusting $r$ without plotting.** Four radically different datasets (**Anscombe's Quartet** — a clean line, a curved parabola, a line with one wild outlier, and a vertical cluster) can share the *exact same* mean, variance, regression line, and $r$! Always plot your data.

### Try It Yourself

1. **(Warm-up)** Five friends report the number of books they read this summer: $4, 6, 7, 7, 26$. Compute the sample mean $\bar{x}$, the median, and the sample standard deviation $s$. Which measure of center better represents a "typical" friend here?
   <details><summary>Hint</summary>

   Remember to divide by $n - 1 = 4$ for sample variance $s^2$. Watch how the single outlier $26$ pulls the mean away from the cluster!

   </details>
   <details><summary>Step-by-Step Solution</summary>

   - Mean: $\bar{x} = \frac{4+6+7+7+26}{5} = \frac{50}{5} = 10$.
   - Median (middle of the sorted list): **$7$**.
   - Deviations from $10$: $-6, -4, -3, -3, +16$.
   - Sum of squared deviations: $36 + 16 + 9 + 9 + 256 = 326$.
   - Sample variance: $s^2 = \frac{326}{5 - 1} = \frac{326}{4} = 81.5$, so $s = \sqrt{81.5} \approx 9.03$.
   - The **median ($7$)** represents a typical friend much better; $4$ out of $5$ friends read fewer than the mean of $10$!

   </details>

2. **(Core)** A school randomly samples $n = 64$ students on a standardized math test and finds a sample mean of $\bar{x} = 82$. Assume the population standard deviation is $\sigma = 16$. Construct a $95\%$ confidence interval for the school's true mean score $\mu$ (use $z^* = 1.96$).
   <details><summary>Hint</summary>

   Compute the standard error $\sigma / \sqrt{n}$, multiply by $1.96$, and add/subtract from $\bar{x} = 82$.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   Standard error: $\frac{\sigma}{\sqrt{n}} = \frac{16}{\sqrt{64}} = \frac{16}{8} = 2$.
   Margin of error: $1.96 \times 2 = 3.92$.
   $95\%$ confidence interval:
   $$
   82 \pm 3.92 = [78.08,\; 85.92]
   $$

   </details>

3. **(Core)** Compute the OLS linear regression line $\hat{y} = mx + b$ and $R^2$ for the four data points $(0, 1), (1, 2), (2, 5), (3, 6)$.
   <details><summary>Hint</summary>

   $\bar{x} = 1.5$ and $\bar{y} = 3.5$. Build the deviation table for $x_i - 1.5$ and $y_i - 3.5$.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   Deviations:
   - $x - 1.5$: $-1.5, -0.5, +0.5, +1.5 \implies \sum (x_i - \bar{x})^2 = 2.25 + 0.25 + 0.25 + 2.25 = 5$.
   - $y - 3.5$: $-2.5, -1.5, +1.5, +2.5 \implies \sum (y_i - \bar{y})^2 = 6.25 + 2.25 + 2.25 + 6.25 = 17$.
   - Cross products: $(-1.5)(-2.5) + (-0.5)(-1.5) + (0.5)(1.5) + (1.5)(2.5) = 3.75 + 0.75 + 0.75 + 3.75 = 9$.

   Therefore:
   $$
   m = \frac{9}{5} = 1.8, \qquad b = 3.5 - 1.8(1.5) = 3.5 - 2.7 = 0.8 \implies \hat{y} = 1.8x + 0.8
   $$
   And $R^2 = \frac{9^2}{5 \times 17} = \frac{81}{85} \approx 0.9529$ ($r \approx 0.976$).

   </details>

4. **(Stretch)** Suppose a researcher runs $14$ completely independent hypothesis tests at $\alpha = 0.05$, and in reality **every single null hypothesis is true** (there are zero real effects!). What is the probability of getting **at least one** false positive ($p < 0.05$) by pure luck?
   <details><summary>Hint</summary>

   Use the Complement Rule from Chapter 7.1! What is the probability that a single test gives *no* false positive, and that *all $14$* give no false positive?

   </details>
   <details><summary>Step-by-Step Solution</summary>

   Each individual test avoids a false positive with probability $1 - 0.05 = 0.95$. Because the $14$ tests are independent, the chance *all $14$* avoid a false positive is $0.95^{14} \approx 0.4877$.
   Therefore:
   $$
   P(\text{at least one false positive}) = 1 - 0.95^{14} \approx 1 - 0.4877 = 0.5123 \quad (51.2\%)
   $$
   With just $14$ unadjusted tests, you have better than a coin-flip chance of "discovering" a fake effect!

   </details>

### Bridge Forward

So far, our trials were mostly independent snapshots. What happens when chance evolves step-by-step through *time*, where tomorrow's probabilities depend on today's state? That leads straight to **Markov chains** in Chapter 7.6 — and connects directly to gradient optimization and machine learning in Volumes 08 and 10.

---

## Chapter 7.6: Memoryless Journeys — Markov Chains, Random Walks & Steady States

### The Big Picture

Weather tomorrow is not independent of weather today — a sunny Tuesday makes a sunny Wednesday far more likely than a stormy Tuesday does. Yet once you know *today's* weather, knowing what happened last Tuesday adds almost no extra information. A random process that hops from state to state where **the future depends only on the present, not the past**, is called a **Markov chain**.

### Step-by-Step Exploration

#### The Markov Property & Transition Matrices

Formally, a sequence of random states $X_0, X_1, X_2, \dots$ satisfies the **Markov property** if for every step $t$:
$$
P(X_{t+1} = j \mid X_t = i,\; X_{t-1} = i_{t-1}, \dots, X_0 = i_0) = P(X_{t+1} = j \mid X_t = i)
$$

We pack every one-step jump probability $P_{ij} = P(\text{move from state } i \text{ to state } j)$ into a **transition matrix** $P$. In this book, we use the **row-stochastic convention**:
- Row $i$ lists where you can jump *from* state $i$, so **every row sums to $1$** and all entries are $\ge 0$.
- A probability distribution over states at step $t$ is a **row vector** $\pi^{(t)} = (\pi_1^{(t)}, \pi_2^{(t)}, \dots)$ whose entries sum to $1$.
- One step forward is simply matrix multiplication from Volume 06:
$$
\pi^{(t+1)} = \pi^{(t)} P
$$
- Taking $k$ steps forward simply multiplies by $P$ again and again:
$$
\pi^{(t+k)} = \pi^{(t)} P^k
$$
That means entry $(i, j)$ of the matrix power $P^k$ is literally the probability of traveling from state $i$ to state $j$ in **exactly $k$ steps**! (Why? Because summing $P_{im} P_{mj}$ over every intermediate stop $m$ is both matrix multiplication and the Law of Total Probability!)

#### Stationary (Steady-State) Distributions

If you run a well-behaved Markov chain for a long time, the probabilities often settle down to an unchanging equilibrium $\pi$ — called a **stationary distribution** — where taking one more step leaves the probabilities completely unchanged:
$$
\pi P = \pi \qquad \text{with } \sum_i \pi_i = 1, \quad \pi_i \ge 0
$$
Look closely at $\pi P = 1 \cdot \pi$: from Volume 06, a stationary distribution is literally a **left eigenvector of $P$ with eigenvalue $\lambda = 1$**!

#### Worked Example: Sunny and Rainy Weather

Suppose a town's weather follows a 2-state Markov chain — State 1: **Sunny (S)**, State 2: **Rainy (R)**:
- If today is Sunny, tomorrow is Sunny with probability $0.8$ and Rainy with probability $0.2$.
- If today is Rainy, tomorrow is Sunny with probability $0.4$ and Rainy with probability $0.6$.

```text
          0.8                             0.6
        +-----+                         +-----+
        v     |          0.2            |     v
      ( Sunny ) ----------------------> ( Rainy )
        ^                                   |
        +-----------------------------------+
                         0.4
```

Its row-stochastic transition matrix is:
$$
P = \begin{pmatrix} 0.8 & 0.2 \\ 0.4 & 0.6 \end{pmatrix}
$$

1. **If today is Sunny, what is the probability it is Sunny $2$ days from now?**
   Compute $P^2$:
   $$
   P^2 = \begin{pmatrix} 0.8 & 0.2 \\ 0.4 & 0.6 \end{pmatrix}\begin{pmatrix} 0.8 & 0.2 \\ 0.4 & 0.6 \end{pmatrix}
   = \begin{pmatrix} 0.8(0.8) + 0.2(0.4) & 0.8(0.2) + 0.2(0.6) \\ 0.4(0.8) + 0.6(0.4) & 0.4(0.2) + 0.6(0.6) \end{pmatrix}
   = \begin{pmatrix} 0.72 & 0.28 \\ 0.56 & 0.44 \end{pmatrix}
   $$
   Entry $(1, 1)$ says $P(\text{Sunny in 2 days} \mid \text{Sunny today}) = 0.72$ ($72\%$). Notice both paths: $\text{S}\to\text{S}\to\text{S}$ ($0.64$) plus $\text{S}\to\text{R}\to\text{S}$ ($0.08$).

2. **What is the long-run fraction of Sunny vs. Rainy days?**
   Solve $\pi P = \pi$ for $\pi = (\pi_S, \pi_R)$ with $\pi_S + \pi_R = 1$:
   $$
   \begin{cases}
   0.8\pi_S + 0.4\pi_R = \pi_S \implies 0.4\pi_R = 0.2\pi_S \implies \pi_S = 2\pi_R \\
   \pi_S + \pi_R = 1 \implies 2\pi_R + \pi_R = 1 \implies \pi_R = \frac{1}{3},\; \pi_S = \frac{2}{3}
   \end{cases}
   $$
   Quick check: $(\frac{2}{3}, \frac{1}{3}) \begin{pmatrix} 0.8 & 0.2 \\ 0.4 & 0.6 \end{pmatrix} = \left(\frac{1.6+0.4}{3}, \frac{0.4+0.6}{3}\right) = \left(\frac{2}{3}, \frac{1}{3}\right)$! In the long run, the town is Sunny $2/3$ of all days and Rainy $1/3$ of all days, regardless of whether Day $0$ started sunny or rainy!

#### Random Walks, Absorbing States & Google PageRank

- **Simple Symmetric 1D Random Walk:** Start at $S_0 = 0$ on the number line. At each tick, flip a fair coin: move $+1$ (Heads) or $-1$ (Tails). After $n$ steps, $S_n = \xi_1 + \xi_2 + \cdots + \xi_n$, where each step $\xi_k \in \{-1, +1\}$ has $E[\xi_k] = 0$ and $\operatorname{Var}(\xi_k) = E[\xi_k^2] - 0 = 1$.
  - Mean position: $E[S_n] = 0$.
  - Variance and typical spread: $\operatorname{Var}(S_n) = n \implies \operatorname{SD}(S_n) = \sqrt{n}$.
  That famous **$\sqrt{n}$ law** governs pollen grains jiggling in water (Brownian motion), heat spreading through a metal rod, and stock-price noise!
- **Absorbing States & Ergodicity:** Not every chain settles to one unique steady state independent of its start. If a state has $P_{ii} = 1$ (like running out of money in "Gambler's Ruin"), it is an **absorbing state** — once you enter, you never leave! By contrast, a finite chain that is **irreducible** (every state can eventually reach every other state) and **aperiodic** (doesn't get trapped bouncing in a strict rigid rhythm) always converges to a **unique** stationary distribution from *any* starting state.
- **Google PageRank:** Imagine a random web surfer clicking outgoing links on the internet (with a small random "teleport" probability to keep the chain irreducible and aperiodic!). The stationary probability $\pi_i$ of landing on webpage $i$ is its **PageRank** — a giant Markov steady-state calculation!

### Watch Out: Common Traps

- **Row-stochastic vs. column-stochastic matrices.** Some linear algebra books write transition vectors as *columns* ($\mathbf{v}^{(t+1)} = M \mathbf{v}^{(t)}$), where every **column** sums to $1$ ($M = P^T$). Always check first whether rows or columns sum to $1$!
- **Assuming every Markov chain converges to its stationary distribution.** A periodic 2-state swap chain $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ has stationary distribution $(0.5, 0.5)$, yet if you start at $(1, 0)$ you bounce forever $(1,0) \to (0,1) \to (1,0) \to \cdots$ and never converge!
- **Thinking $E[S_n] = 0$ means a random walk stays near $0$.** After $10{,}000$ steps, the average is $0$, yet a typical walker has wandered around $\pm\sqrt{10{,}000} = \pm 100$ steps away from the origin!

### Try It Yourself

1. **(Warm-up)** Every morning Ryan commutes by **Bike (B)** or **Bus (U)**. If he bikes today, tomorrow he bikes with probability $0.7$ and takes the bus with probability $0.3$. If he takes the bus today, tomorrow he bikes with probability $0.5$ and takes the bus with probability $0.5$. Write the transition matrix $P$ and compute $P^2$. If he bikes Monday, what is the probability he bikes Wednesday?
   <details><summary>Hint</summary>

   Order the states (B, U). Row 1 is $(0.7, 0.3)$ and Row 2 is $(0.5, 0.5)$. Multiply $P \times P$ and read entry $(1,1)$.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   $$
   P = \begin{pmatrix} 0.7 & 0.3 \\ 0.5 & 0.5 \end{pmatrix}
   $$
   $$
   P^2 = \begin{pmatrix} 0.7(0.7)+0.3(0.5) & 0.7(0.3)+0.3(0.5) \\ 0.5(0.7)+0.5(0.5) & 0.5(0.3)+0.5(0.5) \end{pmatrix}
   = \begin{pmatrix} 0.64 & 0.36 \\ 0.60 & 0.40 \end{pmatrix}
   $$
   Starting on Bike Monday, the probability of biking Wednesday ($2$ steps later) is **$0.64$** ($64\%$).

   </details>

2. **(Core)** Find the unique stationary distribution $\pi = (\pi_B, \pi_U)$ for Ryan's Bike/Bus commute chain in Exercise 1.
   <details><summary>Hint</summary>

   Set $\pi P = \pi$ to relate $\pi_B$ and $\pi_U$, and use $\pi_B + \pi_U = 1$.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   From the first column of $\pi P = \pi$:
   $$
   0.7\pi_B + 0.5\pi_U = \pi_B \implies 0.5\pi_U = 0.3\pi_B \implies \pi_U = \frac{3}{5}\pi_B
   $$
   Using $\pi_B + \pi_U = 1$:
   $$
   \pi_B + \frac{3}{5}\pi_B = 1 \implies \frac{8}{5}\pi_B = 1 \implies \pi_B = \frac{5}{8} = 0.625, \qquad \pi_U = \frac{3}{8} = 0.375
   $$
   In the long run, Ryan bikes $62.5\%$ of days and takes the bus $37.5\%$ of days.

   </details>

3. **(Stretch)** For a simple symmetric 1D random walk starting at $S_0 = 0$:
   (a) What is the exact probability of returning to the origin after $4$ steps, $P(S_4 = 0)$?
   (b) What is the standard deviation of position after $100$ steps, $\operatorname{SD}(S_{100})$?
   (c) Explain briefly why the 2-state chain $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ has $\pi = (0.5, 0.5)$ as a stationary distribution, yet fails to converge to $\pi$ if started in state $1$.
   <details><summary>Hint</summary>

   For (a), returning to $0$ in $4$ steps requires exactly $2$ steps of $+1$ and $2$ steps of $-1$ (a Binomial count!). For (b), recall $\operatorname{Var}(S_n) = n$.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   - **(a)** You must take $2$ right steps and $2$ left steps out of $4$ steps. There are $\binom{4}{2} = 6$ ways out of $2^4 = 16$ equally likely paths:
     $$
     P(S_4 = 0) = \frac{6}{16} = \frac{3}{8} = 0.375
     $$
   - **(b)** $\operatorname{Var}(S_{100}) = 100 \implies \operatorname{SD}(S_{100}) = \sqrt{100} = 10$.
   - **(c)** Check stationarity: $(0.5, 0.5)\begin{pmatrix}0&1\\1&0\end{pmatrix} = (0.5, 0.5)$, so it *is* stationary. However, starting at $(1, 0)$, the sequence alternates $(1,0), (0,1), (1,0), (0,1), \dots$ forever because the chain is **periodic** (period $2$).

   </details>

### Bridge Forward

If you shrink the step size and time tick of a random walk to zero in just the right way, it transforms into **Brownian motion** — whose probability density obeys the **Heat Equation** you will meet in Volume 08 (Chapter 8.5)! First, let us finish Volume 07 by turning probability into the science of pure information.

---

## Chapter 7.7: Information Theory — Measuring Surprise in Bits

### The Big Picture

In 1948, engineer and mathematician Claude Shannon asked a bold question that founded the entire digital age: *Can you measure "information" with a number, the way a scale measures mass?* His answer was brilliant in its simplicity: **information is resolved surprise**. If a friend tells you "the sun rose this morning," you learn almost nothing ($0$ surprise). If they tell you "my lottery ticket won the jackpot," you learn a mountain of information!

### Step-by-Step Exploration

#### Measuring Surprise With Logarithms

Suppose event $x$ has probability $p(x) > 0$. What properties should its **surprise** (or **self-information**) $I(x)$ satisfy?
1. A certain event ($p = 1$) carries **zero** surprise: $I(1) = 0$.
2. Rarer events carry **more** surprise: smaller $p \implies$ larger $I$.
3. **Additivity for independent events:** If two independent events happen together with probability $p(x, y) = p(x)\,p(y)$, the total surprise must simply **add**: $I(x, y) = I(x) + I(y)$!

Remember Volume 01? There is only one family of smooth functions that converts multiplication into addition: **logarithms**! Using base $2$ measures surprise in **bits** (binary yes/no questions):
$$
I(x) = -\log_2 p(x) = \log_2\!\left(\frac{1}{p(x)}\right)
$$

Check how natural the numbers are:
- Fair coin landing Heads ($p = 1/2$): $I = \log_2(2) = 1$ bit (one yes/no question!).
- Fair 8-sided die landing on $5$ ($p = 1/8$): $I = \log_2(8) = 3$ bits (you can pinpoint any of $8$ outcomes in $3$ yes/no splits!).
- Certain outcome ($p = 1$): $I = \log_2(1) = 0$ bits.

#### Shannon Entropy: Expected Surprise

Before observing a discrete random variable $X$, how much surprise do you expect to feel *on average*? Take the expected value of $I(X)$! That quantity is **Shannon Entropy**, denoted $H(X)$:
$$
H(X) = E[I(X)] = -\sum_x p(x)\log_2 p(x)
$$
(With the standard convention $0\log_2 0 = 0$, justified because $\lim_{p \to 0^+} p\log_2 p = 0$ — impossible outcomes contribute zero average surprise.)

For a single coin with heads probability $p$, the **binary entropy** $H_b(p) = -p\log_2 p - (1-p)\log_2(1-p)$ traces a clean symmetric arch:

```text
H(p) in bits
1.0 +               _.-"""-._            <-- Fair coin (p = 0.5): max uncertainty = 1 bit
    |            .-'         '-.
0.5 +          .'               '.
    |        .'                   '.
0.0 +-------+-----------------------+----> p
   0.0     0.25        0.5        0.75   1.0
  (Always T)                      (Always H)
```

- When $p = 0$ or $p = 1$, there is zero mystery: $H = 0$ bits.
- Uncertainty peaks at $p = 0.5$ ($H = 1$ bit). More generally, among all distributions on $n$ outcomes, the **uniform** distribution ($p_i = 1/n$) maximizes entropy at $\log_2 n$ bits!

#### Worked Example: Compression & Shannon's Limit

Suppose a weather sensor sends four symbols — `A`, `B`, `C`, `D` — with probabilities:
$$
P(\text{A}) = \frac{1}{2}, \qquad P(\text{B}) = \frac{1}{4}, \qquad P(\text{C}) = \frac{1}{8}, \qquad P(\text{D}) = \frac{1}{8}
$$
A naive fixed-length binary code (`00`, `01`, `10`, `11`) spends **$2$ bits per symbol**. Can we do better? Let us compute the Shannon entropy first:
$$
H(X) = \frac{1}{2}\log_2(2) + \frac{1}{4}\log_2(4) + \frac{1}{8}\log_2(8) + \frac{1}{8}\log_2(8)
= \frac{1}{2}(1) + \frac{1}{4}(2) + \frac{1}{8}(3) + \frac{1}{8}(3)
= 0.5 + 0.5 + 0.375 + 0.375 = 1.75 \text{ bits}
$$

**Shannon's Source Coding Theorem** proves that no lossless compression scheme can average fewer than $H(X) = 1.75$ bits per symbol! Can we hit $1.75$ bits exactly? Give short codes to common symbols and longer codes to rare ones (a **prefix-free** code, where no codeword is the start of another, so messages decode with zero ambiguity!):
- `A` $\to$ `0` ($1$ bit)
- `B` $\to$ `10` ($2$ bits)
- `C` $\to$ `110` ($3$ bits)
- `D` $\to$ `111` ($3$ bits)

Average codeword length: $\frac{1}{2}(1) + \frac{1}{4}(2) + \frac{1}{8}(3) + \frac{1}{8}(3) = \mathbf{1.75}$ **bits/symbol** — right on Shannon's theoretical speed limit! This exact principle (via Huffman and arithmetic coding) shrinks `.zip` files, PNG images, and internet traffic every second.

#### A Glimpse of Cross-Entropy & KL Divergence

What if reality follows distribution $P$, but you mistakenly build your code assuming distribution $Q$? Then outcome $x$ gets a codeword of length $-\log_2 Q(x)$, so your average bits spent is the **cross-entropy**:
$$
H(P, Q) = -\sum_x P(x)\log_2 Q(x)
$$
The **extra bits wasted** by your wrong belief $Q$ is the **Kullback–Leibler (KL) divergence**:
$$
D_{\mathrm{KL}}(P \| Q) = H(P, Q) - H(P) = \sum_x P(x)\log_2\!\left(\frac{P(x)}{Q(x)}\right)
$$
By a classic result called **Gibbs' inequality**, $D_{\mathrm{KL}}(P \| Q) \ge 0$ always, with equality if and only if $P = Q$. Modern neural networks (Volume 10) learn to classify images and predict the next word in a sentence by adjusting their weights to shrink cross-entropy — literally minimizing wasted surprise!

### Watch Out: Common Traps

- **Confusing Shannon entropy with "meaningfulness."** A page of completely random keyboard gibberish has *higher* Shannon entropy than a Shakespeare sonnet, because every next letter is maximally unpredictable! Entropy measures *unpredictability*, not human importance.
- **Treating KL divergence as a symmetric distance.** In general, $D_{\mathrm{KL}}(P \| Q) \ne D_{\mathrm{KL}}(Q \| P)$, so KL divergence is a directional "surprise penalty," not a geometric distance!
- **Forgetting the logarithm base.** Base $2$ gives **bits**; natural log ($\ln$, base $e$) gives **nats** (common in calculus and machine learning). The two differ only by the constant factor $\ln 2 \approx 0.693$.

### Try It Yourself

1. **(Warm-up)** Compute the Shannon entropy (in bits) of:
   (a) A fair $8$-sided die.
   (b) A rigged coin with $P(\text{H}) = 1/4$ and $P(\text{T}) = 3/4$ (use $\log_2 3 \approx 1.585$).
   <details><summary>Hint</summary>

   For (a), all $8$ probabilities equal $1/8$, so each contributes $-\frac{1}{8}\log_2(1/8) = \frac{3}{8}$. For (b), compute $-\frac{1}{4}\log_2(1/4) - \frac{3}{4}\log_2(3/4)$ and recall $\log_2(3/4) = \log_2 3 - 2$.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   - **(a)** $H = 8 \times \left(\frac{1}{8} \log_2 8\right) = \log_2 8 = \mathbf{3\text{ bits}}$.
   - **(b)**
     $$
     H = \frac{1}{4}\log_2(4) + \frac{3}{4}\log_2\!\left(\frac{4}{3}\right) = \frac{1}{4}(2) + \frac{3}{4}(2 - \log_2 3) = 0.5 + 0.75(2 - 1.585) \approx 0.5 + 0.3113 = \mathbf{0.811\text{ bits}}
     $$
     Notice $0.811 < 1$ bit because knowing the coin favors Tails reduces uncertainty!

   </details>

2. **(Core)** A three-symbol source emits `X`, `Y`, `Z` with probabilities $P(\text{X}) = 1/2$, $P(\text{Y}) = 1/4$, and $P(\text{Z}) = 1/4$. Calculate the exact Shannon entropy $H$ and design a prefix-free binary code whose average length hits $H$ exactly.
   <details><summary>Hint</summary>

   Use $\log_2(2) = 1$ and $\log_2(4) = 2$. Assign a 1-bit code to the $1/2$ symbol and 2-bit codes to the two $1/4$ symbols.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   $$
   H = \frac{1}{2}(1) + \frac{1}{4}(2) + \frac{1}{4}(2) = 0.5 + 0.5 + 0.5 = \mathbf{1.5\text{ bits}}
   $$
   Optimal prefix-free code: `X` $\to$ `0` ($1$ bit), `Y` $\to$ `10` ($2$ bits), `Z` $\to$ `11` ($2$ bits).
   Check average length: $\frac{1}{2}(1) + \frac{1}{4}(2) + \frac{1}{4}(2) = 1.5$ bits/symbol! (No codeword is a prefix of another.)

   </details>

3. **(Stretch)** Let $P = (1/2, 1/2)$ (fair coin) and $Q = (1/4, 3/4)$ (rigged coin). Compute both $D_{\mathrm{KL}}(P \| Q)$ and $D_{\mathrm{KL}}(Q \| P)$ in bits (using $\log_2 3 \approx 1.5850$) to see directly that KL divergence is **not** symmetric!
   <details><summary>Hint</summary>

   Plug into $D_{\mathrm{KL}}(A \| B) = A_1\log_2(A_1/B_1) + A_2\log_2(A_2/B_2)$ in both directions.

   </details>
   <details><summary>Step-by-Step Solution</summary>

   - **Direction 1:**
     $$
     D_{\mathrm{KL}}(P \| Q) = \frac{1}{2}\log_2\!\left(\frac{1/2}{1/4}\right) + \frac{1}{2}\log_2\!\left(\frac{1/2}{3/4}\right)
     = \frac{1}{2}\log_2(2) + \frac{1}{2}\log_2\!\left(\frac{2}{3}\right)
     = \frac{1}{2}(1) + \frac{1}{2}(1 - \log_2 3)
     = 1 - \frac{\log_2 3}{2} \approx 1 - 0.7925 = \mathbf{0.2075\text{ bits}}
     $$
   - **Direction 2:**
     $$
     D_{\mathrm{KL}}(Q \| P) = \frac{1}{4}\log_2\!\left(\frac{1/4}{1/2}\right) + \frac{3}{4}\log_2\!\left(\frac{3/4}{1/2}\right)
     = \frac{1}{4}(-1) + \frac{3}{4}(\log_2 3 - 1)
     = \frac{3}{4}\log_2 3 - 1 \approx 1.1887 - 1 = \mathbf{0.1887\text{ bits}}
     $$
   Both are strictly positive (confirming Gibbs' inequality), and $0.2075 \ne 0.1887$, proving KL divergence is asymmetric!

   </details>

### Bridge Forward

You have now tamed uncertainty — from three axioms of probability to Bayes' Theorem, the Central Limit Theorem, statistical inference, Markov chains, and Shannon's bits. In **Volume 08**, we return to the smooth, continuous world at full power: 3D multivariable calculus (where you will finally derive the $\sqrt{2\pi}$ in the Normal bell curve!), differential equations and chaos, Fourier transforms for waves and signals, and the rigorous foundations of Real and Complex Analysis. Later, **Volume 09** brings finite fields and error-correcting codes to protect Shannon's bits from noise, while **Volume 10** unites probability, information theory, and calculus to explain modern AI.
