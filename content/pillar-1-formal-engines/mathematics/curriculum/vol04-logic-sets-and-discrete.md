# Volume 04: Logic, Proof, Sets & Discrete Mathematics — How Mathematicians Think

> **Big Idea:** Mathematics is not a pile of memorized formulas—it is a craft of airtight reasoning about structure, infinity, counting, networks, and computation.
> **Prerequisites:** Volumes 01–03 (integers, fractions, primes, basic algebra, functions, and geometric reasoning).
> **Estimated Pace:** 3–5 weeks at 30–45 minutes per day (one chapter every few days, lingering on proofs and puzzles).

---

## Chapter 4.1: The Rules of Reasoning — Propositional and Predicate Logic

### The Big Picture

Imagine your friend tells you: *"If it rains tomorrow, I will bring my umbrella."* The next day is bright and sunny, and your friend walks in carrying an umbrella anyway. Did your friend lie to you?

Of course not—the promise only said what would happen *if* it rained. Everyday English is full of fuzzy shortcuts like this, where "or" sometimes means "one or the other, not both" (as on a restaurant menu: soup or salad) and sometimes means "at least one" (as in "bring a jacket or a sweater"). Mathematics cannot afford that fuzziness. Before mathematicians prove anything about primes, shapes, or infinity, they agree on an exact grammar for truth called **logic**.

### Step-by-Step Exploration

#### 1. Propositions and the Four Core Connectives

A **proposition** is a declarative statement that is definitively either **True ($T$)** or **False ($F$)**—never both, and never a question or opinion.
- "$7$ is a prime number." (Proposition: $T$)
- "$2 + 2 = 5$." (Proposition: $F$)
- "Close the door!" (Not a proposition—it is a command.)
- "$x + 3 = 10$." (Not a proposition yet, because $x$ is unspecified.)

We represent propositions with capital letters like $P$ and $Q$, and combine them using **logical connectives**.

**Symbol Decoder:**
| Symbol | Read aloud as | Plain-English meaning |
| :--- | :--- | :--- |
| $\neg P$ | "not $P$" | Flips the truth value of $P$ (negation). |
| $P \land Q$ | "$P$ and $Q$" | True only when **both** $P$ and $Q$ are true (conjunction). |
| $P \lor Q$ | "$P$ or $Q$" | True when **at least one** of $P, Q$ is true — inclusive OR (disjunction). |
| $P \implies Q$ | "if $P$, then $Q$" | False **only** when $P$ is true and $Q$ is false (implication). |
| $P \iff Q$ | "$P$ if and only if $Q$" | True when $P$ and $Q$ have the **exact same** truth value (biconditional). |

We can inspect every possible combination of truth values in a **truth table**:

| $P$ | $Q$ | $\neg P$ | $P \land Q$ | $P \lor Q$ | $P \implies Q$ | $P \iff Q$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $T$ | $T$ | $F$ | $T$ | $T$ | $T$ | $T$ |
| $T$ | $F$ | $F$ | $F$ | $T$ | $F$ | $F$ |
| $F$ | $T$ | $T$ | $F$ | $T$ | $T$ | $F$ |
| $F$ | $F$ | $T$ | $F$ | $F$ | $T$ | $T$ |

Notice the last two rows of $P \implies Q$: whenever the hypothesis $P$ is False, the implication $P \implies Q$ is automatically **True**! Mathematicians call this **vacuous truth**. Think of $P \implies Q$ as a contract: *"If you mow the lawn ($P$), I will pay you \$20 ($Q$)."* The only way I break the contract is if you mow the lawn ($P = T$) and I refuse to pay ($Q = F$). If you never mow the lawn ($P = F$), I have not broken my promise whether I hand you \$20 or not.

#### 2. Contrapositive, Converse, and Inverse

From a single statement $P \implies Q$ ("If a number is divisible by $4$, then it is even"), we can build three close cousins:

- **Converse:** $Q \implies P$ ("If a number is even, then it is divisible by $4$.") — **False!** Try $6$.
- **Inverse:** $\neg P \implies \neg Q$ ("If a number is not divisible by $4$, then it is not even.") — **False!** Try $6$ again.
- **Contrapositive:** $\neg Q \implies \neg P$ ("If a number is not even, then it is not divisible by $4$.") — **True!**

This is not a coincidence. Let us check the truth table of $P \implies Q$ alongside its contrapositive $\neg Q \implies \neg P$:

| $P$ | $Q$ | $\neg Q$ | $\neg P$ | $P \implies Q$ | $\neg Q \implies \neg P$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $T$ | $T$ | $F$ | $F$ | $T$ | $T$ |
| $T$ | $F$ | $T$ | $F$ | $F$ | $F$ |
| $F$ | $T$ | $F$ | $T$ | $T$ | $T$ |
| $F$ | $F$ | $T$ | $T$ | $T$ | $T$ |

Every single row matches! Therefore, $P \implies Q$ and $\neg Q \implies \neg P$ are **logically equivalent** (written $\equiv$). Meanwhile, the converse and inverse are equivalent to *each other*, but **not** to the original implication.

Two other workhorse equivalences are **De Morgan's Laws** for logic:
$$\neg(P \land Q) \equiv (\neg P) \lor (\neg Q)$$
$$\neg(P \lor Q) \equiv (\neg P) \land (\neg Q)$$
In plain English: denying "I brought my hat AND my gloves" means "I forgot my hat OR I forgot my gloves (or both)." Denying "I had tea OR coffee" means "I had neither tea NOR coffee."

#### 3. Predicate Logic and Quantifiers

Propositional logic handles fixed statements, but most math talks about whole families of objects: *"Every even integer greater than $2$..."* or *"There exists a real number $x$ such that $x^2 = 2$."* A statement with a variable, like $P(x)$: "$x$ is prime," is called a **predicate**. To turn a predicate into a true-or-false claim, we specify a **domain** (the pool of allowed values for $x$) and attach a **quantifier**.

**Symbol Decoder:**
| Symbol | Read aloud as | Plain-English meaning |
| :--- | :--- | :--- |
| $\forall x$ | "for all $x$" / "for every $x$" | Universal quantifier (an upside-down **A** for "All"). |
| $\exists x$ | "there exists an $x$" | Existential quantifier (a backward **E** for "Exists"). |

**Worked Example 1 (Negating Quantifiers):**
What is the negation of *"Every bird can fly"* ($\forall x,\, F(x)$, where the domain is all birds)?
Many people mistakenly guess *"No bird can fly."* That is way too strong! To prove a universal claim false, you only need **one counterexample** (like a penguin):
$$\neg(\forall x,\, P(x)) \equiv \exists x,\, \neg P(x)$$
And to deny *"There exists a dragon in my garage"* ($\exists x,\, D(x)$), you must claim that *every* object fails to be a dragon:
$$\neg(\exists x,\, P(x)) \equiv \forall x,\, \neg P(x)$$

**Worked Example 2 (Order of Quantifiers Matters!):**
Let the domain be all integers $\mathbb{Z} = \{\dots, -2, -1, 0, 1, 2, \dots\}$. Compare:
1. $\forall x \in \mathbb{Z},\; \exists y \in \mathbb{Z} \text{ such that } x + y = 0$.
   Read left to right: *"Pick any integer $x$ first; then I can find a matching $y$ (namely $y = -x$) so $x + y = 0$."* **True!**
2. $\exists y \in \mathbb{Z} \text{ such that } \forall x \in \mathbb{Z},\; x + y = 0$.
   Read left to right: *"There is ONE single magic integer $y$ that cancels EVERY integer $x$ at the same time."* That would force $y = -x$ for both $x = 1$ and $x = 2$, which is impossible. **False!**

### Watch Out: Common Traps

1. **Confusing an implication with its converse.** Knowing "If $x = 3$, then $x^2 = 9$" does *not* tell you "If $x^2 = 9$, then $x = 3$" (since $x = -3$ works too!). Whenever a theorem says "if $P$ then $Q$," pause and check whether the reverse direction holds before using it backwards.
2. **Reading $\lor$ as exclusive OR.** In mathematics, "$P$ or $Q$" is true when *both* are true. The statement "$5 \ge 5$" means "$5 > 5 \lor 5 = 5$," which is True!
3. **Negating $P \implies Q$ incorrectly.** The negation of "If it rains, the ground is wet" is *not* "If it rains, the ground is dry." Look at the truth table: $P \implies Q$ is false in only one row ($P = T$ and $Q = F$). So $\neg(P \implies Q) \equiv P \land \neg Q$: "It rained, *and* the ground is not wet."

### Try It Yourself

1. **(Warm-up)** Build a truth table to verify De Morgan's first law: $\neg(P \land Q) \equiv (\neg P) \lor (\neg Q)$.
<details>
<summary>Hint</summary>

List all four $(P, Q)$ combinations: $(T,T), (T,F), (F,T), (F,F)$. Compute columns for $P \land Q$, $\neg(P \land Q)$, $\neg P$, $\neg Q$, and $(\neg P) \lor (\neg Q)$, then compare.

</details>
<details>
<summary>Step-by-Step Solution</summary>

| $P$ | $Q$ | $P \land Q$ | $\neg(P \land Q)$ | $\neg P$ | $\neg Q$ | $(\neg P) \lor (\neg Q)$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $T$ | $T$ | $T$ | $F$ | $F$ | $F$ | $F$ |
| $T$ | $F$ | $F$ | $T$ | $F$ | $T$ | $T$ |
| $F$ | $T$ | $F$ | $T$ | $T$ | $F$ | $T$ |
| $F$ | $F$ | $F$ | $T$ | $T$ | $T$ | $T$ |

The columns for $\neg(P \land Q)$ and $(\neg P) \lor (\neg Q)$ are $(F, T, T, T)$ in both cases, confirming logical equivalence.

</details>

2. **(Core)** For the statement *"If a quadrilateral is a square, then all four of its sides are equal,"* write its converse, inverse, and contrapositive, and label each as True or False.
<details>
<summary>Hint</summary>

Let $P$ = "the quadrilateral is a square" and $Q$ = "all four sides are equal." Remember a rhombus!

</details>
<details>
<summary>Step-by-Step Solution</summary>

- **Converse ($Q \implies P$):** "If all four sides of a quadrilateral are equal, then it is a square." **False** — a non-square rhombus (tilted diamond) has four equal sides without $90^\circ$ angles.
- **Inverse ($\neg P \implies \neg Q$):** "If a quadrilateral is not a square, then its four sides are not all equal." **False** — a non-square rhombus again breaks this.
- **Contrapositive ($\neg Q \implies \neg P$):** "If a quadrilateral does not have four equal sides, then it is not a square." **True** — logically equivalent to the original true statement.

</details>

3. **(Stretch)** Write the logical negation of the statement *"For every real number $\epsilon > 0$, there exists a positive integer $n$ such that $\frac{1}{n} < \epsilon$."* (You will meet statements just like this in calculus and analysis!)
<details>
<summary>Hint</summary>

Push the $\neg$ past each quantifier one at a time: $\forall$ flips to $\exists$, $\exists$ flips to $\forall$, and the inequality $<$ flips to $\ge$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

Start with:
$$\forall \epsilon > 0,\; \exists n \in \mathbb{Z}^+ \text{ such that } \frac{1}{n} < \epsilon.$$
Negating step by step:
1. Flip $\forall \epsilon > 0$ to $\exists \epsilon > 0$.
2. Flip $\exists n \in \mathbb{Z}^+$ to $\forall n \in \mathbb{Z}^+$.
3. Negate $\frac{1}{n} < \epsilon$ to $\frac{1}{n} \ge \epsilon$.

Result: *"There exists a real number $\epsilon > 0$ such that for every positive integer $n$, $\frac{1}{n} \ge \epsilon$."* (Notice the original statement is True, and this negation is False—you can always pick $n > 1/\epsilon$.)

</details>

### Bridge Forward

Quantified statements like the Stretch exercise above are the exact language of rigorous limits in **Volume 08 (Real Analysis)**, while the truth-table algebra we just built is literally the circuit design behind computer processors and the formal logic foundations explored in **Volume 10**.

---

## Chapter 4.2: The Five Master Proof Methods

### The Big Picture

In science, you test an idea by running experiments. In mathematics, checking a million examples is *never* enough to be certain a pattern holds forever. Consider the formula $n^2 + n + 41$: plug in $n = 0, 1, 2, \dots, 39$ and you get forty prime numbers in a row ($41, 43, 47, 53, \dots, 1601$)! Yet at $n = 40$, $40^2 + 40 + 41 = 41^2 = 1681$ is composite.

How do mathematicians become 100% certain a statement holds for *infinitely many* cases? They construct a **proof**—a chain of airtight logical steps starting from agreed definitions and axioms. Almost every proof in mathematics is built from five master blueprints.

### Step-by-Step Exploration

#### Method 1: Direct Proof

To prove $P \implies Q$ directly, assume $P$ is true, unwrap the definitions, and follow valid algebra and logic straight to $Q$.

**Worked Example 1:** *Prove that the sum of any two odd integers is even.*
- **Definition check:** An integer $k$ is *even* if $k = 2m$ for some integer $m$, and *odd* if $k = 2m + 1$ for some integer $m$.
- **Proof:** Suppose $a$ and $b$ are odd integers. Then there exist integers $m$ and $n$ such that $a = 2m + 1$ and $b = 2n + 1$. (Notice we use *different* letters $m$ and $n$, because $a$ and $b$ might not be equal!) Adding them:
  $$a + b = (2m + 1) + (2n + 1) = 2m + 2n + 2 = 2(m + n + 1).$$
  Since $m + n + 1$ is an integer, $a + b$ is twice an integer, so $a + b$ is even. $\square$

*(The little square $\square$ is the mathematician's quiet full stop meaning "proof complete.")*

#### Method 2: Proof by Contrapositive

Sometimes $P \implies Q$ feels awkward to attack head-on, while its logically equivalent twin $\neg Q \implies \neg P$ falls apart effortlessly.

**Worked Example 2:** *Let $n$ be an integer. Prove that if $n^2$ is even, then $n$ is even.*
- Why not direct? Starting from $n^2 = 2k$ forces you to take a square root $n = \sqrt{2k}$, which leaves the neat world of integers.
- Switch to the contrapositive: *"If $n$ is odd, then $n^2$ is odd."*
- **Proof:** Suppose $n$ is odd. Then $n = 2k + 1$ for some integer $k$. Squaring both sides:
  $$n^2 = (2k + 1)^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1.$$
  Since $2k^2 + 2k$ is an integer, $n^2$ is odd. Having proved the contrapositive, the original statement must be true. $\square$

#### Method 3: Proof by Contradiction

To prove a statement $S$, suppose for the sake of argument that $S$ is **false** ($\neg S$), and follow valid logic until you hit an impossibility—like $1 = 0$, or a number being both even and odd. Since a true assumption can never imply a falsehood, $\neg S$ must be false, so $S$ is true! (You already saw this in Volume 01 to prove $\sqrt{2}$ is irrational.)

**Worked Example 3 (Euclid's Proof of Infinitely Many Primes, ~300 BCE):**
*Theorem: There are infinitely many prime numbers.*
- **Proof:** Suppose, for contradiction, that there are only *finitely many* primes. Call the complete list $p_1, p_2, \dots, p_k$.
- Construct the number
  $$N = (p_1 \cdot p_2 \cdots p_k) + 1.$$
- Since $N \ge 2 + 1 = 3 > 1$, by the Fundamental Theorem of Arithmetic (Volume 01), $N$ must have at least one prime divisor $q$.
- Because our list supposedly contained *every* prime, $q$ must be one of $p_1, p_2, \dots, p_k$.
- Therefore $q$ divides the product $p_1 p_2 \cdots p_k$, AND $q$ divides $N = (p_1 p_2 \cdots p_k) + 1$.
- Hence $q$ must divide their difference: $N - p_1 p_2 \cdots p_k = 1$.
- But no prime number divides $1$! Contradiction. Therefore, no finite list can contain all primes—there are infinitely many primes. $\square$

*(Subtle note: Notice we did **not** claim $N$ itself must be prime! Indeed, $2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 + 1 = 30031 = 59 \times 509$ is composite—yet its prime factors $59$ and $509$ are still brand-new primes missing from the list!)*

#### Method 4: Mathematical Induction (Falling Dominoes)

Imagine an infinite line of dominoes numbered $1, 2, 3, \dots$. How can you guarantee that *every single domino* falls? You only need to check two things:

```text
  [1] ---> [2] ---> [3] ---> ... ---> [k] ---> [k+1] ---> ...
   ^                                   ^         ^
Base Case:                       Inductive Step:
Domino 1 falls!                  IF domino k falls, THEN domino k+1 falls!
```

1. **Base Case:** Prove the statement $P(1)$ is true.
2. **Inductive Step:** Assume $P(k)$ is true for an arbitrary integer $k \ge 1$ (this assumption is called the **Inductive Hypothesis**), and prove that $P(k+1)$ *must* follow.

Once both hold, domino $1$ knocks down $2$, which knocks down $3$, and so on forever!

**Worked Example 4:** *Prove that for every positive integer $n \ge 1$,*
$$1 + 2 + 3 + \dots + n = \frac{n(n+1)}{2}.$$
- **Base Case ($n = 1$):** Left side is $1$. Right side is $\frac{1(1+1)}{2} = 1$. Matches!
- **Inductive Hypothesis:** Assume that for some integer $k \ge 1$,
  $$1 + 2 + \dots + k = \frac{k(k+1)}{2}.$$
- **Inductive Step (prove for $k+1$):** Add $(k+1)$ to the sum up to $k$, and substitute the inductive hypothesis:
  $$
  \begin{aligned}
  (1 + 2 + \dots + k) + (k+1) &= \frac{k(k+1)}{2} + (k+1) \\
  &= \frac{k(k+1) + 2(k+1)}{2} \\
  &= \frac{(k+1)(k+2)}{2}.
  \end{aligned}
  $$
  That is the exact formula with $n$ replaced by $k+1$! By mathematical induction, the formula holds for all positive integers $n \ge 1$. $\square$

#### Method 5: The Pigeonhole Principle

If $n + 1$ pigeons fly into $n$ pigeonholes, then at least one hole must contain **at least $2$ pigeons**. More generally, if $N$ objects are placed into $k$ boxes, at least one box contains at least $\lceil N / k \rceil$ objects (where $\lceil x \rceil$, the **ceiling** of $x$, means rounding $x$ *up* to the next integer).

This sounds almost laughably obvious—until you see what it unlocks.

**Worked Example 5:** *Five points are placed anywhere inside (or on the boundary of) a $2 \times 2$ square. Prove that at least two of the points are at distance at most $\sqrt{2}$ from each other.*
- **Proof:** Slice the $2 \times 2$ square into four smaller $1 \times 1$ squares:
```text
+-----+-----+
| 1x1 | 1x1 |   Each sub-square is a "pigeonhole" (4 holes).
+-----+-----+   The 5 points are "pigeons".
| 1x1 | 1x1 |   By Pigeonhole Principle, some 1x1 square holds >= 2 points!
+-----+-----+
```
- The farthest apart two points can possibly be inside a $1 \times 1$ square is opposite corners, whose distance by the Pythagorean theorem is $\sqrt{1^2 + 1^2} = \sqrt{2}$.
- Since at least one of the four $1 \times 1$ squares contains at least two of our five points, those two points are at distance $\le \sqrt{2}$. $\square$

### Watch Out: Common Traps

1. **Using the same dummy variable twice in a direct proof.** If $a$ and $b$ are two odd numbers, writing $a = 2k+1$ and $b = 2k+1$ secretly forces $a = b$! Always introduce fresh letters ($2m+1$ and $2n+1$).
2. **Assuming what you want to prove (circular reasoning).** In induction, you do *not* assume $P(n)$ is true for all $n$—you assume it for one fixed $k$ only to prove the implication $P(k) \implies P(k+1)$.
3. **Forgetting the transition from $n=1$ to $n=2$ in induction!** There is a famous fake proof that "all horses are the same color": take $k+1$ horses, remove the last horse (remaining $k$ match by IH), remove the first horse (remaining $k$ match by IH), so the overlapping middle horses force the first and last to match! Where does it break? At $k=1 \to k+1=2$: with only $2$ horses, removing the first leaves $\{H_2\}$ and removing the last leaves $\{H_1\}$—there is **no overlap**!

### Try It Yourself

1. **(Warm-up — Direct Proof)** Prove that if $n$ is an odd integer, then $n^2 - 1$ is divisible by $4$ (in fact, even divisible by $8$!).
<details>
<summary>Hint</summary>

Write $n = 2k + 1$ and factor $n^2 - 1$ completely. Look at the product $k(k+1)$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

Let $n = 2k + 1$ for some integer $k$. Then:
$$n^2 - 1 = (2k+1)^2 - 1 = (4k^2 + 4k + 1) - 1 = 4k^2 + 4k = 4k(k+1).$$
This immediately proves $n^2 - 1$ is divisible by $4$. Better yet, $k$ and $k+1$ are two consecutive integers, so one of them must be even! Therefore $k(k+1) = 2m$ for some integer $m$, giving $n^2 - 1 = 8m$, which is divisible by $8$. $\square$

</details>

2. **(Core — Mathematical Induction)** Prove by induction that for every integer $n \ge 1$, the sum of the first $n$ odd positive integers equals $n^2$:
$$1 + 3 + 5 + \dots + (2n - 1) = n^2.$$
<details>
<summary>Hint</summary>

Check $n = 1$. Then assume the sum up to $2k - 1$ equals $k^2$, and add the next odd number, which is $2(k+1) - 1 = 2k + 1$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

- **Base Case ($n = 1$):** Left side is $2(1) - 1 = 1$. Right side is $1^2 = 1$. Holds!
- **Inductive Hypothesis:** Assume $1 + 3 + \dots + (2k - 1) = k^2$ for some integer $k \ge 1$.
- **Inductive Step:** Add the $(k+1)$-th odd number, $2(k+1) - 1 = 2k + 1$, to both sides:
  $$1 + 3 + \dots + (2k - 1) + (2k + 1) = k^2 + 2k + 1 = (k+1)^2.$$
By mathematical induction, the identity holds for every integer $n \ge 1$. $\square$

</details>

3. **(Core — Pigeonhole Principle)** Suppose you pick any $6$ integers (positive, negative, or zero). Prove that at least two of them have a difference that is divisible by $5$.
<details>
<summary>Hint</summary>

What are the possible remainders when an integer is divided by $5$? Use those remainders as the pigeonholes!

</details>
<details>
<summary>Step-by-Step Solution</summary>

When any integer is divided by $5$, the remainder (in $\{0, 1, 2, 3, 4\}$) has only $5$ possible values. Treat these $5$ remainders as $5$ pigeonholes and our $6$ chosen integers as $6$ pigeons.

By the Pigeonhole Principle, at least two of the $6$ integers—call them $a$ and $b$—leave the exact same remainder $r$ when divided by $5$. Thus $a = 5q_1 + r$ and $b = 5q_2 + r$ for some integers $q_1, q_2$. Subtracting them:
$$a - b = (5q_1 + r) - (5q_2 + r) = 5(q_1 - q_2),$$
which is divisible by $5$. $\square$

</details>

4. **(Stretch — Contrapositive / Contradiction)** Prove that $\log_2 3$ is an irrational number.
<details>
<summary>Hint</summary>

Use proof by contradiction. Suppose $\log_2 3 = a/b$ with positive integers $a$ and $b$ (why can we assume both are positive?). Rewrite in exponential form and look at parity (even vs. odd)!

</details>
<details>
<summary>Step-by-Step Solution</summary>

Since $2^1 = 2 < 3 < 4 = 2^2$, we know $1 < \log_2 3 < 2$, so $\log_2 3 > 0$.

Suppose for contradiction that $\log_2 3$ is rational. Then $\log_2 3 = \frac{a}{b}$ for some *positive* integers $a, b \ge 1$. Rewriting in exponential form:
$$2^{a/b} = 3.$$
Raise both sides to the $b$-th power:
$$2^a = 3^b.$$
Since $a \ge 1$, the left side $2^a$ is **even**. Since $b \ge 1$, the right side $3^b$ is a product of odd numbers, hence **odd**. An integer cannot be both even and odd—contradiction! Therefore $\log_2 3$ is irrational. $\square$

</details>

### Bridge Forward

Every theorem in the rest of this book—from the Fundamental Theorem of Calculus in **Volume 05** to properties of vector spaces in **Volume 06** and the unsolvability theorems in **Volume 10**—relies on these five proof strategies. You now have the mathematician's core toolkit.

---

## Chapter 4.3: Naive Set Theory — The Lego Bricks of Mathematics

### The Big Picture

If you look under the hood of almost any branch of modern mathematics—geometry, calculus, probability, or algebra—everything is built out of one shockingly simple ingredient: **sets**. A set is just a well-defined collection of distinct objects, called **elements** (or members). Order does not matter, and duplicates do not count: $\{1, 2, 3\}$, $\{3, 1, 2\}$, and $\{1, 1, 2, 3\}$ are all the exact same set.

### Step-by-Step Exploration

#### 1. Describing Sets and Subsets

We write sets in two ways:
- **Roster notation** (listing elements): $A = \{2, 4, 6, 8\}$.
- **Set-builder notation** (giving a rule): $B = \{x \in \mathbb{Z} \mid x \text{ is even and } 1 \le x \le 9\}$, read *"the set of all integers $x$ such that $x$ is even and between $1$ and $9$."* Notice $A = B$.

**Symbol Decoder:**
| Symbol | Meaning | Example |
| :--- | :--- | :--- |
| $x \in A$ | "$x$ is an element of $A$" | $4 \in \{2, 4, 6\}$ |
| $x \notin A$ | "$x$ is not an element of $A$" | $5 \notin \{2, 4, 6\}$ |
| $\emptyset$ or $\{\}$ | The **empty set** (contains zero elements) | $\{x \in \mathbb{R} \mid x^2 = -1\} = \emptyset$ |
| $A \subseteq B$ | "$A$ is a **subset** of $B$" (every element of $A$ is in $B$) | $\{2, 4\} \subseteq \{2, 4, 6\}$ |
| $A \subset B$ | "$A$ is a **proper subset** of $B$" ($A \subseteq B$ and $A \neq B$) | $\{2, 4\} \subset \{2, 4, 6\}$ |
| $|A|$ | **Cardinality** (number of elements in finite set $A$) | $|\{2, 4, 6\}| = 3$, $|\emptyset| = 0$ |

Two sets $A$ and $B$ are **equal** ($A = B$) if and only if $A \subseteq B$ **and** $B \subseteq A$. Also, the empty set $\emptyset$ is a subset of *every* set $A$—vacuously true, because there is no element in $\emptyset$ that fails to belong to $A$!

#### 2. Set Operations and Venn Diagrams

Inside some agreed background universe $U$, we combine sets $A$ and $B$ in four ways:
- **Union ($A \cup B$):** Everything in $A$, or in $B$, or in both: $\{x \mid x \in A \lor x \in B\}$.
- **Intersection ($A \cap B$):** Everything in *both* $A$ and $B$: $\{x \mid x \in A \land x \in B\}$. If $A \cap B = \emptyset$, we call $A$ and $B$ **disjoint**.
- **Set Difference ($A \setminus B$):** Elements in $A$ that are *not* in $B$: $\{x \mid x \in A \land x \notin B\}$.
- **Complement ($A^c$):** Everything in the universe $U$ outside $A$: $U \setminus A$.

```text
   Universe U
  +-----------------------------------------+
  |        ______         ______            |
  |       /  A   \       /  B   \           |
  |      |        \_____/        |          |
  |      |  A \ B | A∩B | B \ A  |          |
  |      |        /-----\        |          |
  |       \______/       \______/           |
  |                                         |
  |   Outside both circles = (A ∪ B)^c      |
  +-----------------------------------------+
```

Notice how set operations mirror logic from Chapter 4.1! In fact, **De Morgan's Laws** reappear immediately for sets:
$$(A \cup B)^c = A^c \cap B^c \qquad \text{and} \qquad (A \cap B)^c = A^c \cup B^c.$$
Check the diagram: being outside the union of $A$ and $B$ is the exact same region as being outside $A$ *and* outside $B$.

#### 3. Power Sets and Cartesian Products

Two powerful ways to build *bigger* sets from old ones:

1. **The Power Set $\mathcal{P}(A)$** is the set of **all subsets** of $A$ (including $\emptyset$ and $A$ itself).
   - **Worked Example 1:** Let $A = \{a, b, c\}$. Its subsets are:
     - Size $0$: $\emptyset$
     - Size $1$: $\{a\},\, \{b\},\, \{c\}$
     - Size $2$: $\{a, b\},\, \{a, c\},\, \{b, c\}$
     - Size $3$: $\{a, b, c\}$
     So $\mathcal{P}(A)$ has $1 + 3 + 3 + 1 = 8 = 2^3$ elements.
   - **General Rule:** If $|A| = n$, then $|\mathcal{P}(A)| = 2^n$. Why? To build a subset of $A$, walk down the list of $n$ elements and make an independent **yes/no** choice ($2$ choices) for each one: $2 \times 2 \times \dots \times 2 = 2^n$.

2. **The Cartesian Product $A \times B$** (named after René Descartes) is the set of all **ordered pairs** $(a, b)$ with $a \in A$ and $b \in B$:
   $$A \times B = \{(a, b) \mid a \in A \text{ and } b \in B\}.$$
   - **Worked Example 2:** If $A = \{1, 2\}$ and $B = \{x, y, z\}$, then
     $$A \times B = \{(1,x), (1,y), (1,z), (2,x), (2,y), (2,z)\}.$$
     Notice $|A \times B| = |A| \cdot |B| = 2 \cdot 3 = 6$. And unlike sets, **order matters** in ordered pairs: $(1, 2) \neq (2, 1)$, so generally $A \times B \neq B \times A$. The familiar coordinate plane $\mathbb{R}^2$ from Volume 02 and 03 is literally the Cartesian product $\mathbb{R} \times \mathbb{R}$!

### Watch Out: Common Traps

1. **Confusing $\in$ (element of) with $\subseteq$ (subset of).** For $A = \{1, 2, 3\}$:
   - $2 \in A$ is **True**, while $2 \subseteq A$ is **False** ($2$ is a number, not a set of elements from $A$).
   - $\{2\} \subseteq A$ is **True**, while $\{2\} \in A$ is **False** (unless $\{2\}$ itself was explicitly listed inside $A$, as in $\{\{2\}, 3\}$).
2. **Thinking $\emptyset$ and $\{\emptyset\}$ are the same.** $\emptyset$ is an empty box ($|\emptyset| = 0$). $\{\emptyset\}$ is a box *containing* one empty box ($|\{\emptyset\}| = 1$)! Similarly, $\mathcal{P}(\emptyset) = \{\emptyset\}$ has size $2^0 = 1$, not $0$.
3. **Why this chapter is called *naive* set theory.** In 1901, Bertrand Russell asked: if you can freely form a set out of *any* rule, consider $R = \{S \mid S \notin S\}$, the "set of all sets that do not contain themselves." Does $R \in R$? If yes, then by definition $R \notin R$; if no, then by definition $R \in R$! That paradox forced mathematicians to build careful axioms for sets (ZFC), which you will explore in Volume 10. For everyday finite and mathematical sets, naive set theory works smoothly.

### Try It Yourself

1. **(Warm-up)** Let $U = \{1, 2, 3, 4, 5, 6, 7, 8\}$, $A = \{1, 2, 3, 4\}$, and $B = \{3, 4, 5, 6\}$. Compute $A \cup B$, $A \cap B$, $A \setminus B$, and $(A \cup B)^c$.
<details>
<summary>Hint</summary>

Check each number from $1$ to $8$ against the definitions of union, intersection, difference, and complement in $U$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

- $A \cup B = \{1, 2, 3, 4, 5, 6\}$.
- $A \cap B = \{3, 4\}$.
- $A \setminus B = \{1, 2\}$ (in $A$, not in $B$).
- $(A \cup B)^c = U \setminus (A \cup B) = \{7, 8\}$. (Notice $A^c = \{5,6,7,8\}$ and $B^c = \{1,2,7,8\}$, so $A^c \cap B^c = \{7, 8\}$, confirming De Morgan's Law!)

</details>

2. **(Core)** Write out every element of $\mathcal{P}(\{1, 2\})$ and $\mathcal{P}(\mathcal{P}(\{1\}))$. How many elements does each have?
<details>
<summary>Hint</summary>

First find $\mathcal{P}(\{1\})$, which has $2^1 = 2$ elements. Then treat those two elements as items to form subsets of!

</details>
<details>
<summary>Step-by-Step Solution</summary>

- $\mathcal{P}(\{1, 2\}) = \{\emptyset,\, \{1\},\, \{2\},\, \{1, 2\}\}$, which has $2^2 = 4$ elements.
- First, $\mathcal{P}(\{1\}) = \{\emptyset,\, \{1\}\}$ (size $2$). Now list all subsets of this 2-element set:
  $$\mathcal{P}(\mathcal{P}(\{1\})) = \{\emptyset,\; \{\emptyset\},\; \{\{1\}\},\; \{\emptyset, \{1\}\}\},$$
  which has $2^2 = 4$ elements.

</details>

3. **(Stretch)** Prove using element-chasing that for any sets $A, B, C$:
$$A \cap (B \cup C) = (A \cap B) \cup (A \cap C).$$
<details>
<summary>Hint</summary>

To prove two sets are equal, show each is a subset of the other: pick an arbitrary $x \in \text{LHS}$ and prove $x \in \text{RHS}$, then do the reverse.

</details>
<details>
<summary>Step-by-Step Solution</summary>

- **($\subseteq$):** Let $x \in A \cap (B \cup C)$. Then $x \in A$, and $x \in B \cup C$ (meaning $x \in B$ or $x \in C$).
  - Case 1: If $x \in B$, then $x \in A$ and $x \in B$, so $x \in A \cap B \subseteq (A \cap B) \cup (A \cap C)$.
  - Case 2: If $x \in C$, then $x \in A$ and $x \in C$, so $x \in A \cap C \subseteq (A \cap B) \cup (A \cap C)$.
  In both cases, $x \in (A \cap B) \cup (A \cap C)$.
- **($\supseteq$):** Let $x \in (A \cap B) \cup (A \cap C)$. Then either $x \in A \cap B$ or $x \in A \cap C$.
  - If $x \in A \cap B$, then $x \in A$ and $x \in B$ (hence $x \in B \cup C$), so $x \in A \cap (B \cup C)$.
  - If $x \in A \cap C$, then $x \in A$ and $x \in C$ (hence $x \in B \cup C$), so $x \in A \cap (B \cup C)$.
Since each side is a subset of the other, $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$. $\square$

</details>

### Bridge Forward

Sets and Cartesian products immediately give us the language for **functions** in Chapter 4.4, **sample spaces and events** in **Volume 07 (Probability)**, **vector spaces** in **Volume 06**, and **topological spaces** in **Volume 09**.

---

## Chapter 4.4: Functions as Mappings and Cantor's Sizes of Infinity

### The Big Picture

How can you tell whether there are more chairs or more people in a giant stadium *without counting*? Simple: tell everyone to sit down! If every person gets a chair and no chair is left empty, there are the exact same number of people and chairs.

In the 1870s, Georg Cantor used that exact "sit-down pairing" idea on **infinite sets**—and uncovered one of the most astonishing discoveries in human history: **infinity comes in different sizes**, and some infinities are strictly larger than others!

### Step-by-Step Exploration

#### 1. Functions: Injective, Surjective, Bijective

In Volume 02, you met functions as machines turning numbers into numbers. In full generality, a **function** $f : A \to B$ is a rule assigning **every** element of the **domain** $A$ to **exactly one** element of the **codomain** $B$. (The subset of $B$ that actually gets hit is called the **range** or **image** of $f$.)

Three words describe how cleanly $f : A \to B$ pairs up the two sets:

- **Injective (one-to-one):** Different inputs always go to different outputs ($a_1 \neq a_2 \implies f(a_1) \neq f(a_2)$). No two arrows collide!
- **Surjective (onto):** Every element of the codomain $B$ gets hit by at least one arrow (range $=$ codomain). No lonely targets in $B$!
- **Bijective (one-to-one correspondence):** Both injective AND surjective. Every input pairs with a unique partner in $B$, with zero collisions and zero leftovers.

```text
  Injective (not onto)     Surjective (not 1-1)     Bijective (perfect match!)
   A         B              A         B              A         B
   1 ------> a              1 ------> a              1 ------> a
   2 ------> b              2 ------> b              2 ------> b
             c              3 ------^                3 ------> c
```

Only **bijective** functions have a clean inverse function $f^{-1} : B \to A$ obtained by reversing every arrow. And by Cantor's definition, two sets $A$ and $B$ (finite *or* infinite!) have the **same cardinality** ($|A| = |B|$) if and only if there exists a bijection $f : A \to B$.

#### 2. Countable Infinity and Hilbert's Grand Hotel

A set is **countably infinite** if it can be put in bijection with the natural numbers $\mathbb{N} = \{1, 2, 3, 4, \dots\}$—meaning you can list all its elements in an endless numbered sequence without missing anyone. Cantor called this size $\aleph_0$ (read *"aleph-null"*).

Now imagine **Hilbert's Grand Hotel**, which has infinitely many rooms numbered $1, 2, 3, 4, \dots$, and **every room is currently full**.
- **Puzzle 1: One new guest arrives.** Can the manager fit them in? Yes! Ask every guest in room $n$ to move to room $n + 1$. Room $1$ opens up, and nobody is kicked out!
- **Puzzle 2: An infinitely long bus carrying infinitely many new guests arrives.** Can they all fit? Yes! Ask every current guest in room $n$ to move to room $2n$ (the even rooms). That leaves all infinitely many odd rooms ($1, 3, 5, 7, \dots$) completely empty for the new bus!

This proves something wild: the set of positive even integers $\{2, 4, 6, \dots\}$ has the **exact same size** as all of $\mathbb{N}$ via the bijection $f(n) = 2n$! What about all integers $\mathbb{Z}$ (including $0$ and negatives)? Just interleave them:
$$1 \mapsto 0,\quad 2 \mapsto 1,\quad 3 \mapsto -1,\quad 4 \mapsto 2,\quad 5 \mapsto -2,\quad 6 \mapsto 3,\quad \dots$$
Every integer gets a unique natural-number ticket, so $|\mathbb{Z}| = |\mathbb{N}| = \aleph_0$!

#### 3. Wait—Are Even the Fractions Countable?!

Between any two fractions there are infinitely many more fractions, so $\mathbb{Q}$ (all rational numbers) feels *way* denser than $\mathbb{N}$. Surely $\mathbb{Q}$ is bigger?

Cantor proved it is **not**! Arrange every positive fraction $p/q$ in an infinite grid (row = numerator $p$, column = denominator $q$) and walk along the diagonals in a snake pattern, **skipping** any fraction whose value has already appeared (like $2/2 = 1/1$ or $2/4 = 1/2$):

```text
      q=1   q=2   q=3   q=4
p=1:  1/1 -> 1/2   1/3 -> 1/4 ...
            /    ^     /
p=2:  2/1  [2/2] 2/3  [2/4] ...
       |   /     /
p=3:  3/1  3/2  [3/3] ...
       ^  /
p=4:  4/1 ...
```

Following the diagonals gives a complete, duplicate-free list of all positive rationals:
$$1,\; \frac{1}{2},\; 2,\; 3,\; \frac{1}{3},\; \frac{1}{4},\; \frac{2}{3},\; \frac{3}{2},\; 4,\; \dots$$
Every positive fraction $p/q$ sits on diagonal $p + q$ and is reached after finitely many steps! Interleaving $0$ and the negative fractions just as we did for $\mathbb{Z}$ shows $|\mathbb{Q}| = |\mathbb{N}| = \aleph_0$.

#### 4. Cantor's Diagonalization Proof: The Reals Are Uncountable!

At this point you might wonder if *every* infinite set has size $\aleph_0$. Cantor proved **no**: even the real numbers just inside the open interval $(0, 1)$ are **uncountable**—no numbered list can ever hold them all!

**Theorem (Cantor, 1891):** *There is no bijection between $\mathbb{N}$ and the open interval $(0, 1)$ of real numbers.*

**Proof (by contradiction):**
Suppose someone hands you a supposedly complete numbered list of every real number in $(0, 1)$, written in decimal form:
```text
r_1 = 0. [3] 1  4  1  5  9 ...
r_2 = 0.  5 [5] 5  5  5  5 ...
r_3 = 0.  1  2 [8] 0  4  7 ...
r_4 = 0.  7  0  2 [5] 9  1 ...
r_5 = 0.  4  8  1  6 [2] 3 ...
 ...
```
Now build a brand-new decimal number $d = 0.d_1 d_2 d_3 d_4 d_5 \dots$ by marching down the boxed **diagonal** digits and deliberately disagreeing with every single row:
- If the $n$-th digit of $r_n$ is **not** $5$, set $d_n = 5$.
- If the $n$-th digit of $r_n$ **is** $5$, set $d_n = 6$.

In the sample list above, the diagonal digits are $3, 5, 8, 5, 2, \dots$, so our rebel number begins:
$$d = 0.56565\dots$$

Why is $d$ guaranteed to break the list?
1. Because $d$ uses *only* the digits $5$ and $6$, it never ends in endless $0$s or endless $9$s. That matters! Remember that $0.4999\dots = 0.5000\dots$ are two spellings of the same number—by using only $5$s and $6$s, $d$ has a **unique** decimal representation, and clearly $0 < d < 1$.
2. Can $d$ equal $r_1$? No—they differ in the 1st decimal place! Can $d$ equal $r_2$? No—they differ in the 2nd decimal place! In general, for *every* $n \ge 1$, $d$ differs from $r_n$ in the $n$-th decimal place.

So $d \in (0, 1)$ is completely missing from the list—contradiction! No matter how cleverly you try to list the real numbers, diagonalization always constructs a missing real number. Thus $|\mathbb{R}| > |\mathbb{N}|$. $\square$

In fact, Cantor proved even more: for **any** set $A$ (finite or infinite), $|\mathcal{P}(A)| > |A|$. That means there is an endless tower of larger and larger infinities:
$$|\mathbb{N}| < |\mathcal{P}(\mathbb{N})| < |\mathcal{P}(\mathcal{P}(\mathbb{N}))| < \dots$$

### Watch Out: Common Traps

1. **Forgetting to specify domain and codomain when testing injectivity/surjectivity.** Look at $f(x) = x^2$:
   - As $f : \mathbb{R} \to \mathbb{R}$: neither injective ($f(-2) = f(2)$) nor surjective (no real $x$ gives $-1$).
   - As $f : [0, \infty) \to [0, \infty)$: **bijective!** The formula alone is not enough—the domain and codomain matter.
2. **Forgetting $0.4999\dots = 0.5000\dots$ in diagonalization.** If you flip digits between $0$ and $9$, your constructed number might accidentally equal a listed number written with the other tail (like $0.5000\dots$ vs $0.4999\dots$). Choosing digits from $\{5, 6\}$ avoids this trap cleanly.
3. **Treating $\infty$ as an ordinary number.** Statements like "$\infty - \infty = 0$" are meaningless. Hilbert's Hotel shows that removing infinitely many guests (all odd rooms) can still leave infinitely many guests (all even rooms), or zero guests (if you remove every room).

### Try It Yourself

1. **(Warm-up)** Decide whether each function $f : \mathbb{Z} \to \mathbb{Z}$ is injective, surjective, both (bijective), or neither:
   (a) $f(n) = n + 5$, (b) $f(n) = 2n$, (c) $f(n) = n^2$.
<details>
<summary>Hint</summary>

For injectivity, test whether $f(n_1) = f(n_2)$ forces $n_1 = n_2$. For surjectivity, pick an arbitrary target integer $m \in \mathbb{Z}$ and check whether $f(n) = m$ always has an *integer* solution $n$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

- **(a) $f(n) = n + 5$:** **Bijective.** Injective because $n_1 + 5 = n_2 + 5 \implies n_1 = n_2$. Surjective because for any $m \in \mathbb{Z}$, $n = m - 5 \in \mathbb{Z}$ gives $f(n) = m$.
- **(b) $f(n) = 2n$:** **Injective, NOT surjective.** Injective because $2n_1 = 2n_2 \implies n_1 = n_2$. Not surjective because odd integers like $m = 3$ have no integer solution to $2n = 3$.
- **(c) $f(n) = n^2$:** **Neither.** Not injective since $f(-2) = f(2) = 4$. Not surjective since no integer satisfies $n^2 = -1$ (or $n^2 = 2$).

</details>

2. **(Core)** Suppose Hilbert's Grand Hotel is completely full, and **three** infinitely long buses arrive at the same time (each carrying guests numbered $1, 2, 3, \dots$). Give an explicit room-assignment rule that fits all existing guests plus all three buses with no collisions!
<details>
<summary>Hint</summary>

Instead of multiplying existing room numbers by $2$, multiply by $4$! That partitions the rooms by their remainder modulo $4$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

Move every current guest from room $n$ to room $4n$ (rooms $4, 8, 12, \dots$). Now seat the three new buses using the remaining remainders modulo $4$:
- Bus 1, guest $k \mapsto$ room $4k - 3$ (rooms $1, 5, 9, \dots$).
- Bus 2, guest $k \mapsto$ room $4k - 2$ (rooms $2, 6, 10, \dots$).
- Bus 3, guest $k \mapsto$ room $4k - 1$ (rooms $3, 7, 11, \dots$).

Every positive integer has a unique remainder in $\{0, 1, 2, 3\}$ modulo $4$, so every room gets exactly one person and nobody collides!

</details>

3. **(Stretch)** Show that the open interval $(0, 1)$ has the **exact same cardinality** as the entire real number line $\mathbb{R}$ by finding an explicit bijection $f : (0, 1) \to \mathbb{R}$.
<details>
<summary>Hint</summary>

Think of a trigonometric function from Volume 03 whose graph stretches smoothly from $-\infty$ to $+\infty$ over an interval of width $\pi$, like $\tan(\theta)$ on $(-\pi/2, \pi/2)$!

</details>
<details>
<summary>Step-by-Step Solution</summary>

First map $x \in (0, 1)$ linearly onto $(-\frac{\pi}{2}, \frac{\pi}{2})$ using $\theta(x) = \pi\left(x - \frac{1}{2}\right)$.
Then apply tangent:
$$f(x) = \tan\left(\pi\left(x - \frac{1}{2}\right)\right).$$
As $x$ increases strictly from $0$ to $1$, $\pi(x - \frac{1}{2})$ increases strictly from $-\frac{\pi}{2}$ to $+\frac{\pi}{2}$, and $\tan$ increases strictly and continuously from $-\infty$ to $+\infty$. It has an explicit inverse $f^{-1}(y) = \frac{1}{\pi}\arctan(y) + \frac{1}{2} \in (0, 1)$ for every $y \in \mathbb{R}$. Thus $f$ is a bijection, proving $|(0, 1)| = |\mathbb{R}|$!

</details>

### Bridge Forward

Bijections return as **isomorphisms** in **Volume 06 (Linear Algebra)** and **Volume 09 (Abstract Algebra)**, while Cantor's diagonal trick reappears in **Volume 10** to prove Alan Turing's Halting Problem—that there are mathematically well-defined problems no computer can ever solve!

---

## Chapter 4.5: Combinatorics — The Art of Counting Without Listing

### The Big Picture

How many 4-digit PIN codes exist? Easy: $10{,}000$. Now how many different 5-card poker hands can be dealt from a standard 52-card deck? Listing them one by one would take months, because there are $2{,}598{,}960$ of them. **Combinatorics** is the art of counting huge sets cleanly by exploiting structure and symmetry instead of brute force.

### Step-by-Step Exploration

#### 1. The Addition and Multiplication Rules

Two humble rules power almost all of counting:
- **Addition Rule:** If task A can be done in $m$ ways, task B in $n$ ways, and they **cannot happen at the same time** (disjoint choices), then "A *or* B" can be done in $m + n$ ways.
- **Multiplication Rule:** If a process has step 1 with $m$ choices, and for *every* choice of step 1 there are $n$ choices for step 2, then doing step 1 *and* step 2 can be done in $m \times n$ ways.

Example: With $3$ shirts and $4$ pairs of pants, you have $3 \times 4 = 12$ outfits (Multiplication Rule). If you can instead wear either one of $3$ jackets *or* one of $2$ raincoats (not both), you have $3 + 2 = 5$ outerwear choices (Addition Rule).

#### 2. Factorials, Permutations (Order Matters), and Combinations (Order Doesn't)

**Symbol Decoder:**
- **$n!$ ("$n$ factorial"):** The product of all integers from $1$ to $n$: $n! = n(n-1)(n-2)\cdots 2 \cdot 1$. By convention, **$0! = 1$**—which keeps the rule $n! = n(n-1)!$ consistent at $n = 1$ ($1! = 1 \cdot 0!$) and matches the fact that there is exactly $1$ way to arrange zero objects (do nothing).

Suppose $10$ runners enter a race, and we award Gold, Silver, and Bronze medals. Here **order matters**:
- Gold: $10$ choices. Silver: $9$ remaining choices. Bronze: $8$ remaining choices.
- Total medal podiums: $10 \times 9 \times 8 = 720$.

In general, the number of ordered arrangements (**permutations**) of $k$ objects chosen from $n$ distinct objects is:
$$P(n, k) = n(n-1)\cdots(n-k+1) = \frac{n!}{(n-k)!}.$$

Now change the question: instead of Gold/Silver/Bronze, we simply pick $3$ of the $10$ runners to form an **unranked** committee. Here **order does not matter**—picking (Alex, Bea, Chen) is the exact same committee as (Chen, Alex, Bea). Every single committee of $3$ people was counted $3! = 6$ times in our ordered list of $720$ podiums! Dividing out that $3!$-fold overcounting gives:
$$\frac{720}{3!} = \frac{720}{6} = 120.$$

In general, the number of unordered subsets (**combinations**) of size $k$ chosen from $n$ distinct objects is written $\binom{n}{k}$ (read **"$n$ choose $k$"**):
$$\binom{n}{k} = \frac{P(n, k)}{k!} = \frac{n!}{k!(n-k)!}.$$

#### 3. Pascal's Triangle and the Binomial Theorem

Arrange the numbers $\binom{n}{k}$ in a triangle (row $n = 0, 1, 2, \dots$; entry $k = 0, 1, \dots, n$):

```text
Row 0:              1
Row 1:            1   1
Row 2:          1   2   1
Row 3:        1   3   3   1
Row 4:      1   4   6   4   1
Row 5:    1   5  10  10   5   1
```

Every interior number is the sum of the two numbers directly above it (for instance, $10 = 4 + 6$). That is **Pascal's Identity**:
$$\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}.$$
Why is it true? Give a one-sentence **combinatorial proof**! Suppose you are picking a team of $k$ players from $n$ people, and Ryan is one of those $n$ people. Every valid team either:
- **Includes Ryan:** then you still need $k-1$ more teammates from the remaining $n-1$ people $\implies \binom{n-1}{k-1}$ teams; OR
- **Excludes Ryan:** then you need all $k$ teammates from the remaining $n-1$ people $\implies \binom{n-1}{k}$ teams.
By the Addition Rule, the total is their sum! No messy factorial algebra needed.

Now expand $(x + y)^3 = (x+y)(x+y)(x+y)$. To build a term like $x^1 y^2$, you pick $y$ from $2$ of the $3$ parentheses and $x$ from the remaining $1$ parenthesis—there are $\binom{3}{2} = 3$ ways to do that! This gives the **Binomial Theorem**:
$$(x + y)^n = \sum_{k=0}^{n} \binom{n}{k} x^{n-k} y^k.$$
Look at the magic when you plug in $x = 1$ and $y = 1$:
$$2^n = (1 + 1)^n = \binom{n}{0} + \binom{n}{1} + \binom{n}{2} + \dots + \binom{n}{n}.$$
Each row of Pascal's triangle sums to $2^n$—confirming once again that an $n$-element set has $2^n$ total subsets (Chapter 4.3)!

#### 4. The Principle of Inclusion-Exclusion (PIE)

What if two sets *do* overlap? If you simply add $|A| + |B|$, every element in the overlap $A \cap B$ gets counted twice. Subtract the overlap once to fix it:
$$|A \cup B| = |A| + |B| - |A \cap B|.$$
For three sets $A, B, C$, adding singles overcounts pairs; subtracting pairs removes the triple overlap $A \cap B \cap C$ *three* times (leaving it counted $3 - 3 = 0$ times!), so we add it back once:
$$|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |A \cap C| - |B \cap C| + |A \cap B \cap C|.$$

**Worked Example:** *How many integers from $1$ to $60$ are divisible by $2$, $3$, or $5$?*
Let $A, B, C$ be the multiples of $2, 3, 5$ in $\{1, \dots, 60\}$.
- Singles: $|A| = \frac{60}{2} = 30$, $|B| = \frac{60}{3} = 20$, $|C| = \frac{60}{5} = 12$.
- Pairs (LCMs $6, 10, 15$): $|A \cap B| = \frac{60}{6} = 10$, $|A \cap C| = \frac{60}{10} = 6$, $|B \cap C| = \frac{60}{15} = 4$.
- Triple (LCM $30$): $|A \cap B \cap C| = \frac{60}{30} = 2$.
By Inclusion-Exclusion:
$$|A \cup B \cup C| = (30 + 20 + 12) - (10 + 6 + 4) + 2 = 62 - 20 + 2 = 44.$$
(Bonus check: that leaves $60 - 44 = 16$ integers up to $60$ coprime to $60$, which matches Euler's totient $\phi(60) = 60(1 - \frac{1}{2})(1 - \frac{1}{3})(1 - \frac{1}{5}) = 16$!)

### Watch Out: Common Traps

1. **Forgetting whether order matters.** Always ask: *"If I swap two of my chosen items, does that count as a new outcome?"* President/VP? Yes (permutation). Two pizza toppings? No (combination).
2. **Accidental double-counting.** Suppose you ask: "How many 5-card hands have at least one Ace?" If you try "pick 1 of the 4 Aces, then pick 4 of the remaining 51 cards" ($4 \times \binom{51}{4}$), you count a hand with two Aces *twice*! Instead, use the **complement**: Total hands minus hands with ZERO Aces = $\binom{52}{5} - \binom{48}{5}$.
3. **Confusing $(x+y)^n$ with $x^n + y^n$.** The middle binomial terms never vanish when $x, y \neq 0$ and $n \ge 2$!

### Try It Yourself

1. **(Warm-up)** A club has $8$ members. (a) In how many ways can it choose a President, Vice President, and Treasurer (all distinct people)? (b) In how many ways can it choose an unranked 3-person cleanup team?
<details>
<summary>Hint</summary>

Part (a) is a permutation $P(8, 3)$; part (b) is a combination $\binom{8}{3}$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

- **(a)** $P(8, 3) = 8 \times 7 \times 6 = 336$ ways.
- **(b)** $\binom{8}{3} = \frac{8 \times 7 \times 6}{3 \times 2 \times 1} = \frac{336}{6} = 56$ ways.

</details>

2. **(Core)** Use the Binomial Theorem to find the coefficient of $x^3 y^2$ in the expansion of $(2x - y)^5$.
<details>
<summary>Hint</summary>

In $(a + b)^5$ with $a = 2x$ and $b = -y$, pick the term where $a$ is raised to the $3$rd power and $b$ to the $2$nd power. Watch the minus sign!

</details>
<details>
<summary>Step-by-Step Solution</summary>

By the Binomial Theorem, the term with $(2x)^3 (-y)^2$ is:
$$\binom{5}{2} (2x)^3 (-y)^2 = 10 \cdot (8x^3) \cdot (y^2) = 80 x^3 y^2.$$
The coefficient is $80$. (Note: $\binom{5}{2} = \binom{5}{3} = 10$, and $(-1)^2 = +1$.)

</details>

3. **(Core)** In a survey of $50$ students, $32$ play soccer, $25$ play basketball, and $8$ play neither sport. How many students play **both** soccer and basketball?
<details>
<summary>Hint</summary>

First find $|S \cup B|$ using the $8$ students who play neither, then plug into $|S \cup B| = |S| + |B| - |S \cap B|$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

Since $8$ of the $50$ students play neither sport, the number playing at least one sport is $|S \cup B| = 50 - 8 = 42$.
By Inclusion-Exclusion:
$$42 = 32 + 25 - |S \cap B| \implies 42 = 57 - |S \cap B| \implies |S \cap B| = 15.$$
So $15$ students play both sports.

</details>

4. **(Stretch)** Prove that for any integer $n \ge 1$, the alternating sum of any row of Pascal's triangle is zero:
$$\binom{n}{0} - \binom{n}{1} + \binom{n}{2} - \dots + (-1)^n \binom{n}{n} = 0.$$
What does this say about the number of even-sized subsets versus odd-sized subsets of an $n$-element set?
<details>
<summary>Hint</summary>

Choose clever values for $x$ and $y$ in the Binomial Theorem $(x+y)^n = \sum_{k=0}^n \binom{n}{k} x^{n-k} y^k$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

Plug $x = 1$ and $y = -1$ into the Binomial Theorem (for $n \ge 1$):
$$0 = 0^n = (1 + (-1))^n = \sum_{k=0}^{n} \binom{n}{k} 1^{n-k} (-1)^k = \binom{n}{0} - \binom{n}{1} + \binom{n}{2} - \dots + (-1)^n \binom{n}{n}.$$
Moving the negative terms to the other side shows that the sum of $\binom{n}{k}$ for even $k$ equals the sum of $\binom{n}{k}$ for odd $k$! That means every nonempty finite set has **exactly as many even-sized subsets as odd-sized subsets** ($2^{n-1}$ of each). $\square$

</details>

### Bridge Forward

Combinations and the Binomial Theorem are the foundation of **Probability and the Binomial Distribution** in **Volume 07**, and we will immediately use the Binomial Theorem in **Volume 05** to prove the Power Rule for derivatives!

---

## Chapter 4.6: Graph Theory — Bridges, Networks, Trees, and Colors

### The Big Picture

In 1736, residents of the city of Königsberg (now Kaliningrad) loved a Sunday-afternoon puzzle: the Pregel River split the city into two islands and two riverbanks connected by **seven bridges**. Could you take a walk that crosses **every single bridge exactly once**?

```text
           North Bank (N)
         /   |       \
       b1   b2        b5
       /     |         \
  Island A --b6-- Island B
       \     |         /
       b3   b4        b7
         \   |       /
           South Bank (S)
```

Leonhard Euler solved the puzzle by throwing away everything that did not matter—the river width, the bridge lengths, the street map—and collapsing each landmass into a single dot (**vertex**) and each bridge into a connecting line (**edge**). In doing so, he invented **Graph Theory**, the mathematics of networks!

### Step-by-Step Exploration

#### 1. Vertices, Edges, Degrees, and Euler's Bridges

A **graph** $G = (V, E)$ consists of a set of **vertices** (nodes) $V$ and a set of **edges** $E$ joining pairs of vertices. (In a *simple* graph, there are no self-loops and at most one edge between any two vertices; Königsberg is a *multigraph* because two bridges join the same pair of landmasses.)

The **degree** of a vertex $v$, written $\deg(v)$, is the number of edge-ends touching $v$.

**The Handshaking Lemma (Degree Sum Formula):**
Every edge has exactly $2$ endpoints, so summing the degrees of all vertices counts every edge twice:
$$\sum_{v \in V} \deg(v) = 2|E|.$$
Immediate gem: because $2|E|$ is always even, **every finite graph has an even number of odd-degree vertices!** (At any party, the number of people who shook an odd number of hands must be even.)

Now solve Königsberg! Whenever a walk *passes through* an intermediate vertex, it enters via one unused edge and leaves via another unused edge—using up edges in **pairs** ($2$ at a time). Therefore, every intermediate vertex must have an **even** degree! Only the start and end vertices are allowed to have odd degrees (and if you start and end at the same spot, *every* vertex must have even degree).

Check the degrees in Königsberg:
- $\deg(N) = 3$, $\deg(S) = 3$, $\deg(B) = 3$, $\deg(A) = 5$.
- There are **four** odd-degree vertices! Since an Eulerian walk (visiting every edge once) can have at most **two** odd-degree vertices (start and finish), the Königsberg walk is **mathematically impossible!**

In general, for a connected graph (ignoring isolated vertices):
- An **Eulerian circuit** (closed loop using every edge once) exists $\iff$ **all** vertices have even degree.
- An **Eulerian trail** (open path using every edge once) exists $\iff$ **exactly $0$ or $2$** vertices have odd degree.

#### 2. Trees and Planar Graphs

A **tree** is a connected graph with **no cycles** (no closed loops). Think of family trees, river deltas, or folder hierarchies on a computer.

**Theorem:** *Every finite tree with $|V| \ge 1$ vertices has exactly $|E| = |V| - 1$ edges.*
Why? Start with $1$ vertex and $0$ edges ($0 = 1 - 1$). Every time you attach a new vertex to keep the graph connected without creating a cycle, you must add *exactly one* new edge connecting it to the existing tree! Adding $k$ vertices adds $k$ edges, preserving $|E| = |V| - 1$.

Now imagine drawing a graph on a flat sheet of paper so that **no two edges cross**. A graph that can be drawn this way is called **planar**. Such a drawing slices the paper into flat regions called **faces** ($F$)—crucially including the giant **unbounded outer region** surrounding the whole drawing!

**Euler's Planar Formula:** For every **connected** planar graph drawn without crossings,
$$V - E + F = 2.$$
Let us verify it on a square with one diagonal:
```text
  A-------B
  | \  F2 |    Vertices V = 4 (A, B, C, D)
  |  \    |    Edges    E = 5 (4 sides + 1 diagonal)
  | F1 \  |    Faces    F = 3 (triangle F1, triangle F2, and outer region F3)
  D-------C    Check: V - E + F = 4 - 5 + 3 = 2!
```
Why does $V - E + F = 2$ always hold? Build any connected planar drawing starting from a **spanning tree** of its $V$ vertices!
1. For a tree: $E = V - 1$ and there are no cycles, so there is only $F = 1$ face (the outer plane). Check: $V - (V - 1) + 1 = 2$!
2. Now add back the remaining edges of the planar graph one by one. Because the graph is already connected, each new non-crossing edge connects two existing vertices and **splits one existing face into two**, increasing $E$ by $1$ and $F$ by $1$. So $V - E + F$ changes by $0 - 1 + 1 = 0$—it stays locked at $2$ forever!

#### 3. Graph Coloring and Shortest Paths

**Graph Coloring:** Suppose you want to color every vertex of a graph so that no two vertices connected by an edge share the same color. The smallest number of colors needed is the **chromatic number** $\chi(G)$.
- A tree with $\ge 2$ vertices needs only $2$ colors (just alternate colors level by level!).
- A triangle ($K_3$) needs $3$ colors.
- **Map Coloring:** Turning countries into vertices and shared borders into edges produces a planar graph. The famous **Four Color Theorem** (proved in 1976 with computer verification) guarantees that **every planar map can be colored with at most $4$ colors**! (And graph coloring is not just for maps—it models exam scheduling, where two exams with a shared student cannot be scheduled in the same time slot!)

**Shortest Paths:** How does GPS find the fastest route from your house to school?
- If all edges have **equal length** (unweighted), use **Breadth-First Search (BFS)**: ripple outward from the start vertex layer by layer—first all nodes at distance $1$, then distance $2$, then distance $3$. The first time you touch the destination, you have the shortest path!
- If edges have **non-negative weights** (like travel times in minutes), use **Dijkstra's Algorithm**: keep track of the best known distance to every vertex (start $= 0$, all others $= \infty$). Repeatedly lock in the unvisited vertex $u$ with the **smallest** current distance, and check whether going through $u$ gives a shorter route to any of its neighbors!

**Worked Example (Dijkstra's Algorithm):** Find the shortest path from $S$ to $T$:
```text
        4
    S ----- A
    |     / |
  2 |  1/   | 5
    |  /    |
    B ----- T
        7
```
1. Start: $d(S)=0$, $d(A)=\infty, d(B)=\infty, d(T)=\infty$. Lock $S$: update $d(A) = 4$ (via $S$), $d(B) = 2$ (via $S$).
2. Smallest unlocked is $B$ (distance $2$). Lock $B$:
   - To $A$ via $B$: $2 + 1 = 3 < 4$! Update $d(A) = 3$ (via $S \to B \to A$).
   - To $T$ via $B$: $2 + 7 = 9$. Update $d(T) = 9$.
3. Smallest unlocked is $A$ (distance $3$). Lock $A$:
   - To $T$ via $A$: $3 + 5 = 8 < 9$! Update $d(T) = 8$ (via $S \to B \to A \to T$).
4. Lock $T$ at distance **$8$**. Notice the shortest path $S \to B \to A \to T$ ($2 + 1 + 5 = 8$) has *more hops* than $S \to A \to T$ ($9$) or $S \to B \to T$ ($9$), yet smaller total weight!

### Watch Out: Common Traps

1. **Forgetting the outer face in Euler's Formula.** If you count only the interior polygons of a square ($V=4, E=4$), you get $4 - 4 + 1 = 1$. Including the unbounded outside gives $F = 2$ and $4 - 4 + 2 = 2$. Also remember Euler's formula requires the graph to be **connected** (two separate triangles have $V=6, E=6, F=3 \implies V-E+F = 3$).
2. **Running Dijkstra's algorithm on negative edge weights.** Dijkstra locks in the closest unvisited node assuming future detours can only *add* distance. If a negative-weight edge exists later, a "locked" node could actually have a cheaper sneaky route!
3. **Confusing Eulerian paths (visit every *edge* once) with Hamiltonian paths (visit every *vertex* once).** Eulerian paths have an instant degree test; finding a Hamiltonian path turns out to be dramatically harder (see Chapter 4.7!).

### Try It Yourself

1. **(Warm-up)** Can a simple graph have $5$ vertices with degrees $4, 3, 3, 2, 1$? Why or why not?
<details>
<summary>Hint</summary>

Check the Handshaking Lemma! What is the sum of the degrees?

</details>
<details>
<summary>Step-by-Step Solution</summary>

Sum the degrees: $4 + 3 + 3 + 2 + 1 = 13$. By the Handshaking Lemma, $\sum \deg(v) = 2|E|$ must be **even**. Since $13$ is odd (there are three odd-degree vertices), no such graph can exist!

</details>

2. **(Core)** A connected planar graph has $8$ vertices and $12$ edges (think of a cube projected flat onto paper!). How many faces—including the outer face—must its planar drawing have?
<details>
<summary>Hint</summary>

Plug $V = 8$ and $E = 12$ directly into Euler's formula $V - E + F = 2$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

$$V - E + F = 2 \implies 8 - 12 + F = 2 \implies -4 + F = 2 \implies F = 6.$$
It has $6$ faces (matching the $6$ faces of a 3D cube: $5$ inner faces plus $1$ outer face)!

</details>

3. **(Stretch)** Using Euler's formula, prove that the **complete graph $K_5$** ($5$ vertices, with an edge between *every* pair of vertices) is **non-planar**—it is impossible to draw $K_5$ flat without edges crossing!
<details>
<summary>Hint</summary>

First count $V$ and $E = \binom{5}{2}$ for $K_5$. If $K_5$ were planar, find $F$ from $V - E + F = 2$. Then use the fact that in a simple planar graph with $E \ge 3$, every face is bounded by at least $3$ edges, while each edge borders at most $2$ faces (so $3F \le 2E$).

</details>
<details>
<summary>Step-by-Step Solution</summary>

For $K_5$, $V = 5$ and $E = \binom{5}{2} = 10$.
Suppose for contradiction that $K_5$ can be drawn flat without crossings. Since $K_5$ is connected, Euler's formula gives:
$$F = 2 - V + E = 2 - 5 + 10 = 7.$$
Because $K_5$ is a simple graph (no self-loops or double edges), every face boundary must be a walk of at least $3$ edges. Summing the number of boundary edge-sides over all $F$ faces gives at least $3F$. On the other hand, each of the $E$ edges has only $2$ sides, so it can contribute at most $2$ to this total. Hence:
$$3F \le 2E.$$
Plug in $F = 7$ and $E = 10$: $3(7) = 21 \le 20 = 2(10)$ — **false!** Contradiction. Therefore $K_5$ is non-planar. $\square$

</details>

### Bridge Forward

Euler's invariant $V - E + F = 2$ is your first glimpse of **Topology** (Volume 09), where the number $V - E + F$ becomes the **Euler characteristic** distinguishing spheres ($\chi = 2$) from donuts/tori ($\chi = 0$)! Meanwhile, graphs represented as adjacency matrices connect straight into **Volume 06 (Linear Algebra)** and Google's PageRank algorithm.

---

## Chapter 4.7: Discrete Algorithms, Recurrences & The P vs. NP Mystery

### The Big Picture

Suppose you are searching for a friend's name in a sorted phonebook of $1{,}000{,}000$ entries. Method A flips one page at a time from the start—up to $1{,}000{,}000$ checks. Method B opens right to the middle, checks whether your friend comes before or after, throws away half the book, and repeats—at most **$20$ checks**!

Notice that Method B does not win because you have a faster computer; it wins because its *mathematical growth rate* crushes Method A as the input size $n$ gets huge. This is the heart of **algorithm analysis**.

### Step-by-Step Exploration

#### 1. Big-O Notation: Measuring Growth, Not Seconds

Timing an algorithm in seconds depends on your laptop's speed. Instead, mathematicians count how the number of basic steps $T(n)$ scales with the input size $n$, ignoring constant multipliers and tiny lower-order terms.

**Symbol Decoder:**
- **$T(n) = O(f(n))$** (read **"$T(n)$ is Big-O of $f(n)$"**): For sufficiently large $n$, $T(n)$ grows **no faster than** a constant multiple of $f(n)$. Formally, there exist positive constants $C$ and $n_0$ such that $|T(n)| \le C \cdot f(n)$ for all $n \ge n_0$.

For example, $T(n) = 3n^2 + 100n + 50$ is $O(n^2)$: when $n$ is huge, $3n^2$ dominates $100n + 50$, and we drop the constant $3$. Look at the staggering gap between growth classes:

| Big-O Class | Name | Example Algorithm | Steps for $n = 10$ | Steps for $n = 1{,}000$ |
| :--- | :--- | :--- | :---: | :---: |
| $O(1)$ | Constant | Looking up array item #5 | $1$ | $1$ |
| $O(\log_2 n)$ | Logarithmic | Binary search in sorted list | $\approx 3$ | $\approx 10$ |
| $O(n)$ | Linear | Finding max of unsorted list | $10$ | $1{,}000$ |
| $O(n \log_2 n)$ | Linearithmic | Merge sort | $\approx 33$ | $\approx 10{,}000$ |
| $O(n^2)$ | Quadratic | Checking all pairs of items | $100$ | $1{,}000{,}000$ |
| $O(2^n)$ | Exponential | Listing all subsets of $n$ items | $1{,}024$ | $\approx 1.07 \times 10^{301}$ |

At $n = 1{,}000$, $2^{1000}$ vastly exceeds the number of atoms in the observable universe ($\approx 10^{80}$)! That is why computer scientists treat polynomial time ($O(n^k)$) as "efficient" and exponential time ($O(2^n)$) as a brick wall.

Why is **binary search** $O(\log_2 n)$? Every comparison cuts the remaining search range in half: $n \to \frac{n}{2} \to \frac{n}{4} \to \dots \to 1$. After $k$ steps, the size is $\frac{n}{2^k} \approx 1$, which means $2^k \approx n$, or $k \approx \log_2 n$. (Since $2^{20} = 1{,}048{,}576$, one million names take at most $20$ splits!)

#### 2. Recursion and Recurrence Relations

A **recursive** algorithm solves a big problem by calling itself on smaller copies of the *exact same* problem. Its runtime satisfies a **recurrence relation**.

**Worked Example 1 (The Tower of Hanoi):**
You have $n$ disks of different sizes stacked on Peg A (largest on bottom) and want to move the entire tower to Peg C, moving one disk at a time and never placing a larger disk onto a smaller one. How many moves $T(n)$ does it take?
1. Move the top $n - 1$ disks from A to spare Peg B: takes $T(n-1)$ moves.
2. Move the single largest disk from A to C: takes $1$ move.
3. Move the $n - 1$ disks from B onto C: takes $T(n-1)$ moves.

This gives the recurrence:
$$T(1) = 1, \qquad T(n) = 2T(n - 1) + 1 \quad (n \ge 2).$$
Compute the first few values: $T(1) = 1$, $T(2) = 3$, $T(3) = 7$, $T(4) = 15$, $T(5) = 31$. They are all one less than a power of $2$: **$T(n) = 2^n - 1$**!
Let us verify by induction (Chapter 4.2):
- Base case $n=1$: $2^1 - 1 = 1 = T(1)$.
- Inductive step: Assume $T(k) = 2^k - 1$. Then $T(k+1) = 2(2^k - 1) + 1 = 2^{k+1} - 2 + 1 = 2^{k+1} - 1$. $\square$

So Tower of Hanoi is $O(2^n)$—for $64$ disks, $2^{64} - 1 \approx 1.84 \times 10^{19}$ moves (over 500 billion years at one move per second!).

**Worked Example 2 (Merge Sort and the Recursion Tree):**
To sort $n$ numbers (suppose $n = 2^k$), **Merge Sort** splits the list into two halves of size $n/2$, recursively sorts each half, and zips the two sorted halves together in $n$ steps:
$$T(n) = 2T\!\left(\frac{n}{2}\right) + n, \qquad T(1) = 1.$$
Draw the **recursion tree** of work at each level:
```text
Level 0:           [ n ]                  -> work = n
                  /     \
Level 1:       [n/2]   [n/2]              -> work = n/2 + n/2 = n
               /   \   /   \
Level 2:    [n/4] ... [n/4]               -> work = 4 * (n/4) = n
              ...
Level k:    [1] [1] ... [1]  (n leaves)   -> work = n * 1 = n
```
How many levels are there? We halve $n$ until we reach $1$, so $k = \log_2 n$ halvings ($k + 1 = \log_2 n + 1$ levels total). Each level does total work $n$! Therefore:
$$T(n) = n(\log_2 n + 1) = n \log_2 n + n = O(n \log n).$$
That beats simple $O(n^2)$ sorting by a factor of $\sim 100{,}000$ when sorting a million items!

#### 3. A Million-Dollar Teaser: P vs. NP

Think about a giant $100 \times 100$ Sudoku puzzle. Finding a solution from scratch can feel impossibly slow. Yet if a friend hands you a filled-in grid and claims "I solved it!", checking every row, column, and box takes only seconds.

Computer scientists turned this contrast—**finding a solution** versus **checking a proposed solution**—into the deepest open question in computer science:
- **P (Polynomial Time):** The class of yes/no decision problems that a standard computer can **solve** from scratch in polynomial time $O(n^k)$ for some fixed exponent $k$. (Examples: sorting, shortest path, checking if a graph is 2-colorable.)
- **NP (Nondeterministic Polynomial Time):** The class of yes/no decision problems where, whenever the answer is "YES," there exists a short proof ("certificate") that a standard computer can **verify** in polynomial time. (Examples: Sudoku, checking if a graph can be 3-colored, or asking if a tour through $n$ cities visits every city with total length $\le L$.)

Clearly **$\text{P} \subseteq \text{NP}$**: if you can solve a problem quickly, you can certainly verify an answer quickly (just re-solve it!). The million-dollar question (one of the seven Millennium Prize Problems) is:

> **Does $\text{P} = \text{NP}$, or is $\text{P} \neq \text{NP}$?**

In plain English: *Is every problem whose solution is fast to check also fast to solve?* Most mathematicians and computer scientists strongly suspect $\text{P} \neq \text{NP}$—that creative discovery really is harder than verification—yet after over 50 years of effort, nobody has found a proof either way!

### Watch Out: Common Traps

1. **Thinking "NP" stands for "Non-Polynomial"!** It does **not**—NP stands for *Nondeterministic Polynomial*. In fact, every easy problem in P is *also* inside NP!
2. **Ignoring the hidden constant in Big-O for small inputs.** Big-O describes behavior as $n \to \infty$. An algorithm taking $1000n$ steps is $O(n)$, while one taking $n^2$ steps is $O(n^2)$—yet for $n = 10$, $n^2 = 100$ beats $1000n = 10{,}000$!
3. **Forgetting base cases in recurrences.** Without $T(1) = 1$, a recurrence like $T(n) = 2T(n-1) + 1$ has infinitely many solutions (e.g., $T(n) = c \cdot 2^n - 1$ for any constant $c$).

### Try It Yourself

1. **(Warm-up)** Rank the following growth rates from slowest-growing (fastest algorithm) to fastest-growing (slowest algorithm) as $n \to \infty$:
   $$n^2,\quad 100n,\quad 2^n,\quad 5\log_2 n,\quad n \log_2 n,\quad 1000.$$
<details>
<summary>Hint</summary>

Ignore constant multipliers and recall the Big-O hierarchy: constant $<$ log $<$ linear $<$ linearithmic $<$ polynomial $<$ exponential.

</details>
<details>
<summary>Step-by-Step Solution</summary>

From slowest-growing to fastest-growing:
$$1000 \;\;<\;\; 5\log_2 n \;\;<\;\; 100n \;\;<\;\; n\log_2 n \;\;<\;\; n^2 \;\;<\;\; 2^n.$$
(In Big-O terms: $O(1) < O(\log n) < O(n) < O(n\log n) < O(n^2) < O(2^n)$.)

</details>

2. **(Core)** Consider the recurrence $a_1 = 2$ and $a_n = 3a_{n-1}$ for $n \ge 2$. Compute $a_2, a_3, a_4$, guess a closed-form formula for $a_n$, and prove it by induction.
<details>
<summary>Hint</summary>

Watch how many times $2$ gets multiplied by $3$ when going from index $1$ to index $n$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

- Values: $a_1 = 2$, $a_2 = 6$, $a_3 = 18$, $a_4 = 54$.
- Guess: $a_n = 2 \cdot 3^{n-1}$.
- **Proof by induction:**
  - Base case ($n = 1$): $2 \cdot 3^{1-1} = 2 \cdot 1 = 2 = a_1$.
  - Inductive step: Assume $a_k = 2 \cdot 3^{k-1}$ for some $k \ge 1$. Then:
    $$a_{k+1} = 3 a_k = 3 \cdot (2 \cdot 3^{k-1}) = 2 \cdot 3^k = 2 \cdot 3^{(k+1)-1}.$$
  Hence $a_n = 2 \cdot 3^{n-1}$ for all $n \ge 1$. $\square$

</details>

3. **(Stretch)** Suppose an algorithm solves a problem of size $n$ by dividing it into $4$ subproblems of size $n/2$ and spending $n$ steps combining the answers: $T(n) = 4T(n/2) + n$, with $T(1) = 1$ (assume $n = 2^k$). Sketch the recursion tree and find the exact sum of work across all levels. What is its Big-O complexity?
<details>
<summary>Hint</summary>

At level $j$ (from $j = 0$ to $k = \log_2 n$), there are $4^j$ subproblems, each of size $n/2^j$. Multiply them to get the work at level $j$, then sum the resulting geometric series!

</details>
<details>
<summary>Step-by-Step Solution</summary>

At level $j$ ($0 \le j \le k$, where $2^k = n$):
- Number of nodes: $4^j$.
- Work per node: $n / 2^j$.
- Total work at level $j$: $4^j \cdot \frac{n}{2^j} = n \cdot 2^j$.

Sum over all levels $j = 0, 1, \dots, k$:
$$T(n) = n \sum_{j=0}^{k} 2^j = n(2^{k+1} - 1) = n(2n - 1) = 2n^2 - n.$$
(Check $n = 1$: $2(1)^2 - 1 = 1$. Check $n = 2$: $T(2) = 4(1) + 2 = 6$, and $2(4) - 2 = 6$. Check $n = 4$: $T(4) = 4(6) + 4 = 28$, and $2(16) - 4 = 28$!)
Therefore, $T(n) = O(n^2)$.

</details>

### Bridge Forward

You have now mastered discrete mathematics—the world of sharp steps, sets, logic, graphs, and algorithms. Next, in **Volume 05 (Calculus)**, we cross from discrete steps into the smooth, continuous world of motion and change; in **Volume 06 (Linear Algebra)**, we solve recurrences like Fibonacci in closed form using eigenvalues; and in **Volume 10 (Foundations & Frontiers)**, we return to P vs. NP, Turing machines, and the absolute limits of logic and computation!
