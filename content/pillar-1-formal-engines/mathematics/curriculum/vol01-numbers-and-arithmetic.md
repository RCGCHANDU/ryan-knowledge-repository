# Volume 01: Numbers, Arithmetic, and the Hidden Patterns of Counting

> **Big Idea:** Every number system humanity ever invented—from tally marks to negatives, fractions, logarithms, clock math, irrationals, and complex numbers—was born to solve a real puzzle when older numbers ran out of room.
> **Prerequisites:** Everyday arithmetic with whole numbers (addition, subtraction, multiplication, division) and curiosity about *why* the rules work.
> **Estimated Pace:** 6 chapters, roughly 1 to 2 weeks at a relaxed pace (1 chapter every couple of days, working through the exercises with pencil and paper).

---

## Chapter 1.1: Counting, Place Value, and Hidden Bases

### The Big Picture

Imagine you are a shepherd thousands of years ago trying to keep track of $472$ sheep. If you draw one scratch on a clay tablet for every sheep, you will run out of clay—and nobody can tell $472$ scratches from $473$ scratches at a glance. Even inventing a brand-new symbol for every single number fails quickly, because you would have to memorize thousands of symbols just to go shopping.

Humanity solved this problem with one of the greatest inventions in history: **positional notation**, better known as **place value**. Instead of inventing endless symbols, you pick a small bundle size (called a **base**), create a handful of digit symbols, and let a digit's *position* tell you how big its bundle is. Once you see how place value really works, you also unlock the secret language of every computer on Earth: **binary**.

### Step-by-Step Exploration

#### Why Base-10? Ten Fingers and Bundles of Bundles

Most of the modern world counts in **base-10** (the **decimal** system) for a wonderfully unglamorous anatomical reason: humans have ten fingers. We use ten digit symbols: $0, 1, 2, 3, 4, 5, 6, 7, 8, 9$.

When we count past $9$, we do not invent a new symbol for ten. Instead, we bundle those ten ones into **one ten**, write `1` in the next column to the left, and put `0` in the ones column to show zero loose ones remain: `10`. Bundle ten tens and you get one hundred ($10^2 = 100$); bundle ten hundreds and you get one thousand ($10^3 = 1{,}000$).

```text
Number: 4,705 in Base-10

  Place Value:   10^3 (1000)   10^2 (100)   10^1 (10)   10^0 (1)
                 +----------+  +---------+  +--------+  +-------+
  Digits:        |    4     |  |    7    |  |   0    |  |   5   |
                 +----------+  +---------+  +--------+  +-------+
  Contribution:     4,000    +     700    +     0     +     5    = 4,705
```

In **expanded form**, we write:

$$
4{,}705 = 4 \times 10^3 + 7 \times 10^2 + 0 \times 10^1 + 5 \times 10^0
$$

> **Symbol Decoder:** A small subscript at the bottom right of a number tells you which base it is written in. For example, $45_{10}$ means "$45$ in base-10," while $101_2$ means "the digits `1`, `0`, `1` read in base-2" (not one hundred and one!). When no subscript appears, base-10 is assumed.

#### The Quiet Genius of Zero as a Placeholder

Look at the digit `0` in $4{,}705$. You might think zero represents "nothing," so why bother writing it? Try erasing it: `4,705` collapses into `475`, shrinking the number by more than four thousand!

Zero's first job in mathematics was being a **placeholder**—an empty chair keeping the `7` in the hundreds column and the `4` in the thousands column. Ancient Roman numerals (`MMXXVI`) had no zero placeholder and needed new letters (`V`, `X`, `L`, `C`, `D`, `M`) as numbers grew, which made multiplying large numbers a headache. Indian mathematicians perfected positional zero around the 5th–7th centuries CE, and through Islamic scholarship it reshaped arithmetic worldwide.

#### A Glimpse of Binary: How Computers Count with Two Digits

Nothing in the laws of nature forces us to bundle by tens. If humans had evolved with only two fingers (or, like a computer chip, with electrical switches that can only be **OFF** $= 0$ or **ON** $= 1$), we would bundle by **twos**.

That system is **base-2**, or **binary**. Every column to the left is worth **double** the column before it: $1, 2, 4, 8, 16, 32, 64, \dots$ (the powers of $2$).

```text
Reading 10110_2 (Binary -> Base-10)

  Place Value:   2^4 (16)   2^3 (8)   2^2 (4)   2^1 (2)   2^0 (1)
                 +------+   +-----+   +-----+   +-----+   +-----+
  Switches:      |  1   |   |  0  |   |  1  |   |  1  |   |  0  |
                 | (ON) |   |(OFF)|   | (ON)|   | (ON)|   |(OFF)|
                 +------+   +-----+   +-----+   +-----+   +-----+
  Value:           16    +     0   +     4   +     2   +     0    = 22
```

So $10110_2 = 22_{10}$. Even the text you are reading right now is stored inside computer memory as long rows of binary digits (called **bits**, short for *binary digits*).

#### Worked Example: Converting $45_{10}$ into Binary

**Goal:** Write $45$ (base-10) in base-2.

**Method 1 (Greedy powers of 2):** List the powers of $2$ that fit inside $45$: $32, 16, 8, 4, 2, 1$.
1. Does $32$ fit in $45$? Yes (`1`). Remainder: $45 - 32 = 13$.
2. Does $16$ fit in $13$? No (`0`). Remainder stays $13$.
3. Does $8$ fit in $13$? Yes (`1`). Remainder: $13 - 8 = 5$.
4. Does $4$ fit in $5$? Yes (`1`). Remainder: $5 - 4 = 1$.
5. Does $2$ fit in $1$? No (`0`). Remainder stays $1$.
6. Does $1$ fit in $1$? Yes (`1`). Remainder: $1 - 1 = 0$.

Collecting the bits from left ($32$) to right ($1$) gives $45_{10} = 101101_2$.

**Check:** $1(32) + 0(16) + 1(8) + 1(4) + 0(2) + 1(1) = 32 + 8 + 4 + 1 = 45$.

**Method 2 (Repeated division by 2):** Keep dividing by $2$ and recording each remainder (which tells you the current rightmost bit):
- $45 \div 2 = 22$ remainder **$1$** (ones place)
- $22 \div 2 = 11$ remainder **$0$** (twos place)
- $11 \div 2 = 5$ remainder **$1$** (fours place)
- $5 \div 2 = 2$ remainder **$1$** (eights place)
- $2 \div 2 = 1$ remainder **$0$** (sixteens place)
- $1 \div 2 = 0$ remainder **$1$** (thirty-twos place)

Reading the remainders from bottom to top yields $101101_2$—the exact same answer!

### Watch Out: Common Traps

- **Reading binary as base-10:** Never pronounce $101_2$ as "one hundred and one." Say "one-zero-one in base two." Its value is $4 + 0 + 1 = 5$.
- **Forgetting the $b^0 = 1$ column:** The rightmost whole-number digit is always in the ones place ($10^0 = 1$ or $2^0 = 1$), not the base's first power ($10^1$ or $2^1$).
- **Reversing the division-by-2 remainders:** The *first* remainder you get when dividing by $2$ is whether the number is odd or even—so it belongs at the *right* end (the ones bit), not the left end!
- **Using an illegal digit for a base:** Base-$b$ only uses digits from $0$ up to $b - 1$. You can never have a digit `2` in binary, or a digit `5` in base-5.

### Try It Yourself

1. **(Warm-up)** Write $30{,}842$ in expanded power-of-$10$ form. Explain in one sentence how the number's value changes if you delete the digit `0`.

<details>
<summary>Hint</summary>

Count positions from the right starting at $10^0 = 1$, so the leftmost digit `3` sits in the $10^4$ column.

</details>

<details>
<summary>Step-by-Step Solution</summary>

The five columns from left to right are $10^4, 10^3, 10^2, 10^1, 10^0$:

$$
30{,}842 = 3 \times 10^4 + 0 \times 10^3 + 8 \times 10^2 + 4 \times 10^1 + 2 \times 10^0
$$

If you delete the `0`, the number becomes $3{,}842$, shifting the `3` from the ten-thousands place ($30{,}000$) down to the thousands place ($3{,}000$)—a loss of $27{,}000$.

</details>

2. **(Core)** Convert $110011_2$ to base-10, and convert $73_{10}$ to base-2.

<details>
<summary>Hint</summary>

For $110011_2$, label the six columns from right to left as $1, 2, 4, 8, 16, 32$. For $73_{10}$, the largest power of $2$ less than or equal to $73$ is $64$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

**Part 1 ($110011_2 \to$ base-10):**

$$
110011_2 = 1(32) + 1(16) + 0(8) + 0(4) + 1(2) + 1(1) = 32 + 16 + 2 + 1 = 51_{10}
$$

**Part 2 ($73_{10} \to$ base-2):**
Subtract powers of $2$ starting from $64$:
- $73 - 64 = 9$ (bit for $64$ is `1`)
- $32 > 9$ (`0`), $16 > 9$ (`0`)
- $9 - 8 = 1$ (bit for $8$ is `1`)
- $4 > 1$ (`0`), $2 > 1$ (`0`)
- $1 - 1 = 0$ (bit for $1$ is `1`)

So $73_{10} = 1001001_2$. Check: $64 + 8 + 1 = 73$.

</details>

3. **(Stretch)** Imagine an alien species with 5 fingers total, who count in **base-5** using digits $0, 1, 2, 3, 4$. What base-10 number is $234_5$? And what is the largest 3-digit base-5 number, expressed in base-10?

<details>
<summary>Hint</summary>

In base-5, the three place-value columns from right to left are $5^0 = 1$, $5^1 = 5$, and $5^2 = 25$. What is the largest single digit allowed in base-5?

</details>

<details>
<summary>Step-by-Step Solution</summary>

For $234_5$:

$$
234_5 = 2 \times 5^2 + 3 \times 5^1 + 4 \times 5^0 = 2(25) + 3(5) + 4(1) = 50 + 15 + 4 = 69_{10}
$$

The largest single digit in base-5 is $4$, so the largest 3-digit base-5 number is $444_5$:

$$
444_5 = 4(25) + 4(5) + 4(1) = 100 + 20 + 4 = 124_{10}
$$

Notice a lovely pattern: $124 = 125 - 1 = 5^3 - 1$, just like $999_{10} = 10^3 - 1$ and $111_2 = 2^3 - 1 = 7$!

</details>

### Bridge Forward

Binary digits (`0` and `1`) are more than a clever way to count: in **Volume 04 (Logic, Sets, and Discrete Mathematics)**, they become `FALSE` and `TRUE` in Boolean logic, powering every circuit in your phone and laptop. And when we revisit expanded form $4x^3 + 7x^2 + 0x + 5$ in **Volume 02 (Algebra)**, you will discover that every base-10 number is actually a polynomial evaluated at $x = 10$!

---

## Chapter 1.2: Zero, Negative Numbers, and the Full Number Line

### The Big Picture

If you only use numbers to count physical apples in a basket, subtracting $7$ from $3$ looks like nonsense: you cannot pull $7$ apples out of a basket holding only $3$. For centuries, even brilliant European mathematicians dismissed negative numbers as "absurd" or "fictitious."

Yet in real life, you meet numbers below zero all the time: a winter temperature dropping $7^\circ\text{C}$ from $3^\circ\text{C}$ to $-4^\circ\text{C}$, an elevator descending below the lobby into basement level $-2$, or spending \$7 when you only have \$3 in your pocket (leaving a debt of \$4). Numbers do not merely measure *how much*—they also measure **which direction**.

### Step-by-Step Exploration

#### The Number Line and Additive Inverses

Picture a straight road stretching endlessly in both directions, with $0$ marked as home base. Positive numbers march to the right; negative numbers march to the left.

```text
  <----+----+----+----+----+----+----+----+----+----+----+---->
      -5   -4   -3   -2   -1    0   +1   +2   +3   +4   +5
        <--- moving left (-)           moving right (+) --->
```

> **Symbol Decoder:** We call the whole numbers with negatives included the **integers**, written with a double-struck letter $\mathbb{Z}$ (from the German word *Zahlen*, meaning "numbers"): $\mathbb{Z} = \{\dots, -3, -2, -1, 0, 1, 2, 3, \dots\}$. The counting numbers $\{1, 2, 3, \dots\}$ are the **natural numbers** $\mathbb{N}$.

Every number $a$ has an **opposite** (or **additive inverse**), written $-a$, sitting the exact same distance from $0$ on the opposite side. Adding a number and its opposite always brings you straight back to zero:

$$
a + (-a) = 0
$$

For instance, $5 + (-5) = 0$, and the opposite of $-5$ is $-(-5) = 5$.

#### Adding and Subtracting on the Number Line

Think of every addition or subtraction as a walk:
- **Adding a positive** moves **right**: $-3 + 5 = 2$.
- **Adding a negative** moves **left**: $3 + (-7) = -4$.
- **Subtracting a number** is the exact same thing as **adding its opposite**:

$$
a - b = a + (-b)
$$

That immediately explains why subtracting a negative moves you **right**:

$$
-2 - (-6) = -2 + 6 = 4
$$

In plain English: if you owe \$2 (balance $-2$) and a friend cancels a \$6 debt you owed them (removing $-6$), you just got \$6 richer, landing at $+4$.

#### Why Does Negative $\times$ Negative $=$ Positive?

This trips almost everyone up at first, because textbooks often bark "just memorize it!" Let's never settle for "because I said so." There are two completely satisfying reasons why $(-1) \times (-1) = +1$: a **pattern reason** and a **rule-preservation proof**.

**Reason 1: Watching the Pattern.** Fix the second number at $-2$ and step the first number down by $1$ each row:

| Multiplication | Result | What happens each step? |
| :--- | :---: | :--- |
| $3 \times (-2)$ | $-6$ | Starting point |
| $2 \times (-2)$ | $-4$ | Goes UP by $2$ |
| $1 \times (-2)$ | $-2$ | Goes UP by $2$ |
| $0 \times (-2)$ | $0$ | Goes UP by $2$ |
| $(-1) \times (-2)$ | $+2$ | Keeps going UP by $2$! |
| $(-2) \times (-2)$ | $+4$ | Keeps going UP by $2$! |

Visually, multiplying by $-1$ **flips** a number across $0$ on the number line (a $180^\circ$ half-turn). Flip once from $+1$ and you land on $-1$. Flip a *second* time and you land right back on $+1$!

**Reason 2: The Distributive-Law Proof.** Mathematics demands that the **distributive property**, $x(y + z) = xy + xz$, works for *all* numbers, not just positives. Watch what happens if we accept that rule and start from $1 + (-1) = 0$:

1. Multiply both sides by $-1$:
   $$(-1) \cdot \big(1 + (-1)\big) = (-1) \cdot 0 = 0$$
2. Distribute the $-1$ across the parentheses:
   $$(-1)(1) + (-1)(-1) = 0$$
3. Since $(-1)(1) = -1$:
   $$-1 + (-1)(-1) = 0$$
4. Add $1$ to both sides:
   $$(-1)(-1) = 1$$

There was zero guesswork! If $(-1)(-1)$ equaled $-1$ instead, the distributive law would shatter and arithmetic would contradict itself. And once $(-1)(-1) = 1$, for any positive numbers $a$ and $b$:

$$
(-a)(-b) = (-1)(a)(-1)(b) = (-1)(-1)(ab) = 1 \cdot ab = ab
$$

#### Worked Example: Respecting Signs and Parentheses

**Evaluate:** $-4^2 + (-4)^2 - (-3)(-5) + 2(-7)$.

Let's unpack each piece carefully before combining:
1. $-4^2$: Exponents happen *before* a leading minus sign! This means $-(4^2) = -16$, NOT $+16$.
2. $(-4)^2$: Here the parentheses trap the minus sign inside the square, so $(-4)(-4) = +16$.
3. $-(-3)(-5)$: First multiply $(-3)(-5) = +15$. With the subtraction sign in front, this term is $-15$.
4. $2(-7) = -14$.

Now combine from left to right:

$$
-16 + 16 - 15 + (-14) = 0 - 15 - 14 = -29
$$

### Watch Out: Common Traps

- **Misapplying "two negatives make a positive" to addition:** Two negatives make a positive when you *multiply* or *divide*, like $(-5)(-3) = +15$. When you *add* two debts, you just get a bigger debt: $-5 + (-3) = -8$, NOT $+8$!
- **Forgetting parentheses on negative bases:** $-3^2 = -9$, while $(-3)^2 = +9$. Always ask: "Is the minus sign inside the parentheses being squared, or sitting outside waiting?"
- **Thinking $-x$ is always negative:** The minus sign means "the opposite of $x$." If $x = -5$, then $-x = -(-5) = +5$, which is positive!

### Try It Yourself

1. **(Warm-up)** A research submarine rests at an elevation of $-120\text{ m}$ (below sea level). It dives $45\text{ m}$ deeper, then ascends $90\text{ m}$. What is its new elevation?

<details>
<summary>Hint</summary>

Diving deeper means subtracting $45$ (adding $-45$), and ascending means adding $90$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

Start at $-120$:

$$
-120 - 45 + 90 = -165 + 90 = -75
$$

The submarine's new elevation is $-75\text{ m}$ (75 meters below sea level).

</details>

2. **(Core)** Evaluate carefully: $(-2)^3 - (-3)^2 + (-4)(-5) - 2^3$.

<details>
<summary>Hint</summary>

Compute all powers and products first. Remember $(-2)^3 = (-2)(-2)(-2)$ has three negative factors, while $(-3)^2$ has two.

</details>

<details>
<summary>Step-by-Step Solution</summary>

Evaluate each term separately:
- $(-2)^3 = (-2)(-2)(-2) = 4(-2) = -8$
- $(-3)^2 = (-3)(-3) = 9$
- $(-4)(-5) = 20$
- $2^3 = 8$

Substitute back into the expression:

$$
-8 - 9 + 20 - 8 = -17 + 20 - 8 = 3 - 8 = -5
$$

</details>

3. **(Stretch)** Using the distributive law (just as we proved $(-1)(-1) = 1$), prove that $(-a) \cdot b = -(ab)$ for *any* numbers $a$ and $b$. Start from the fact that $(a + (-a)) \cdot b = 0$.

<details>
<summary>Hint</summary>

Distribute $b$ across $a + (-a)$, then ask what you must add to $ab$ to get $0$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

Begin with $a + (-a) = 0$ and multiply both sides by $b$:

$$
\big(a + (-a)\big) \cdot b = 0 \cdot b = 0
$$

Apply the distributive property on the left-hand side:

$$
ab + (-a)b = 0
$$

Subtract $ab$ from both sides (or note that the unique additive inverse of $ab$ is $-(ab)$):

$$
(-a)b = -(ab)
$$

This proves that pulling a minus sign outside a product always works, no matter what $a$ and $b$ are.

</details>

### Bridge Forward

Treating numbers as signed steps along a line is the seed of **vectors** in **Volume 03 (Geometry)** and **Volume 06 (Linear Algebra)**—where arrows can point in any direction in 2D, 3D, or even 100 dimensions. And the proof we just ran using the distributive law and additive inverses is your very first taste of **ring axioms** in **Volume 09 (Abstract Algebra)**!

---

## Chapter 1.3: Fractions, Ratios, Proportions, and Decimals

### The Big Picture

Integers let us count whole steps forward and backward, yet life refuses to come only in whole pieces. Share $3$ pizzas evenly among $4$ friends, scale a pancake recipe from $6$ people to $10$, or compare who is a better free-throw shooter ($7$ out of $10$ versus $11$ out of $15$): suddenly you need numbers *between* the integers.

Fractions, ratios, and decimals are not three separate topics to cram into your head. They are three costumes worn by the exact same idea: **comparison by division**.

### Step-by-Step Exploration

#### Fractions as Division and Equivalent Forms

The fraction $\frac{a}{b}$ (where $b \neq 0$) means two completely equivalent things:
1. Cut $1$ whole into $b$ equal pieces and take $a$ of them.
2. Divide $a$ wholes equally among $b$ groups: $a \div b$.

Why does $\frac{2}{3} = \frac{4}{6} = \frac{6}{9}$? Because multiplying top and bottom by the same nonzero number $k$ is really multiplying the fraction by $\frac{k}{k} = 1$, and multiplying by $1$ never changes a number's value!

```text
  2/3:  [########|########|        ]   (2 of 3 equal thirds)
  4/6:  [####|####|####|####|    |    ] (4 of 6 equal sixths — exact same length!)
```

This explains the biggest contrast in fraction arithmetic:
- **Adding or subtracting fractions** requires a **common denominator**, because you can only add pieces of the *same size*. Adding $\frac{5}{6} + \frac{3}{8}$ means converting both into twenty-fourths:
  $$\frac{5}{6} + \frac{3}{8} = \frac{5 \cdot 4}{6 \cdot 4} + \frac{3 \cdot 3}{8 \cdot 3} = \frac{20}{24} + \frac{9}{24} = \frac{29}{24}$$
- **Multiplying fractions** needs *no* common denominator: taking $\frac{a}{b}$ *of* $\frac{c}{d}$ splits each $d$-th into $b$ sub-pieces (making $bd$ pieces per whole) and keeps $ac$ of them:
  $$\frac{a}{b} \times \frac{c}{d} = \frac{ac}{bd}$$

#### Why "Invert and Multiply" Works for Fraction Division

Almost every student learns "keep, change, flip" for dividing fractions—and almost nobody is told *why* it works. Look at $\frac{3}{4} \div \frac{2}{5}$. Write that division as one giant fraction:

$$
\frac{\frac{3}{4}}{\frac{2}{5}}
$$

How can we make the ugly denominator $\frac{2}{5}$ turn into a clean $1$? Multiply it by its **reciprocal** $\frac{5}{2}$, because $\frac{2}{5} \cdot \frac{5}{2} = \frac{10}{10} = 1$. To keep the overall value unchanged, we must multiply *both* the top and bottom by $\frac{5}{2}$ (which is just multiplying by $1$):

$$
\frac{\frac{3}{4}}{\frac{2}{5}} = \frac{\frac{3}{4} \cdot \frac{5}{2}}{\frac{2}{5} \cdot \frac{5}{2}} = \frac{\frac{3}{4} \cdot \frac{5}{2}}{1} = \frac{3}{4} \cdot \frac{5}{2} = \frac{15}{8}
$$

No magic incantation—just multiplying by $1$ in disguise! Intuitively, $2 \div \frac{1}{4} = 8$ because eight quarter-pizzas fit inside $2$ whole pizzas, and $2 \times \frac{4}{1} = 8$.

#### Ratios, Proportions, and Why Cross-Multiplication Works

A **ratio** compares two quantities, like $2\text{ cm}$ on a map to $15\text{ km}$ of real road (written $2 : 15$ or $\frac{2}{15}$). A **proportion** states that two ratios are equal:

$$
\frac{a}{b} = \frac{c}{d} \quad (b \neq 0,\; d \neq 0)
$$

If two towns are $7\text{ cm}$ apart on that map, how many kilometers $d$ separate them? Set up the proportion $\frac{2}{15} = \frac{7}{d}$. Multiply both sides by both denominators ($15d$) to clear the fractions:

$$
2d = 7 \times 15 = 105 \implies d = \frac{105}{2} = 52.5\text{ km}
$$

That shortcut—$ad = bc$—is called **cross-multiplication**, and it is nothing more than clearing denominators by multiplying both sides by $bd$.

#### Decimals: Base-10 Fractions Beyond the Ones Place

Extending place value to the right of the ones column creates **decimals**. Each step to the right divides by $10$: tenths ($\frac{1}{10}$), hundredths ($\frac{1}{100}$), thousandths ($\frac{1}{1{,}000}$).

$$
0.375 = \frac{3}{10} + \frac{7}{100} + \frac{5}{1{,}000} = \frac{375}{1{,}000} = \frac{3}{8}
$$

> **Symbol Decoder:** A bar over digits, called a **vinculum**, means that block repeats forever: $0.\overline{3} = 0.3333\dots$ and $0.\overline{27} = 0.272727\dots$.

When you convert a fraction $\frac{p}{q}$ (in lowest terms) to a decimal by long division, only two things can happen:
1. It **terminates** (stops cleanly), which happens precisely when $q$ has only $2$s and $5$s as prime factors (the prime factors of $10$), like $\frac{3}{8} = 0.375$ or $\frac{7}{20} = 0.35$.
2. It **repeats forever** in a loop, because dividing by $q$ only leaves $q - 1$ possible nonzero remainders—so eventually a remainder *must* repeat! For example, $\frac{1}{3} = 0.\overline{3}$ and $\frac{3}{11} = 0.\overline{27}$.

#### Worked Example: Turning Repeating Decimals Back into Fractions

**Goal:** Write $x = 0.\overline{27} = 0.272727\dots$ as a simplified fraction.

Since the repeating block has **2 digits**, multiply $x$ by $10^2 = 100$ so the infinite tails line up identically:

$$
\begin{aligned}
100x &= 27.272727\dots \\
x &= \phantom{2}0.272727\dots
\end{aligned}
$$

Subtracting the second equation from the first cancels the infinite tails cleanly, leaving $99x = 27$. Divide by $99$ and simplify by $9$:

$$
x = \frac{27}{99} = \frac{3}{11}
$$

Try that exact same trick on $x = 0.\overline{9} = 0.9999\dots$: $10x - x = 9 \implies 9x = 9 \implies x = 1$. That surprises almost everyone at first, yet $0.\overline{9}$ really *is* equal to $1$—because if two numbers were different, their average would sit strictly between them, and there is no room to squeeze any decimal between $0.9999\dots$ and $1$!

### Watch Out: Common Traps

- **Adding numerators and denominators straight across:** $\frac{1}{2} + \frac{1}{3}$ is NOT $\frac{2}{5}$! Notice $\frac{2}{5} = 0.4$ is actually *smaller* than $\frac{1}{2} = 0.5$ alone. Common denominator first: $\frac{3}{6} + \frac{2}{6} = \frac{5}{6}$.
- **Dividing by zero:** Why is $\frac{5}{0}$ undefined? Division asks "what times $0$ equals $5$?" Nothing does—every number times $0$ is $0$. And $\frac{0}{0}$ is *indeterminate* because *every* number times $0$ equals $0$, so no unique answer exists.
- **Canceling terms instead of factors:** You can cancel common *multipliers* ($\frac{2 \cdot x}{2 \cdot 3} = \frac{x}{3}$), NEVER pieces being added! $\frac{2 + 5}{2}$ is $\frac{7}{2} = 3.5$, NOT $5$.

### Try It Yourself

1. **(Warm-up)** Compute $\frac{7}{12} - \frac{3}{8}$ and $\frac{5}{9} \div \frac{10}{27}$, leaving each answer in lowest terms.

<details>
<summary>Hint</summary>

For the subtraction, the smallest common denominator of $12$ and $8$ is $24$. For the division, multiply by the reciprocal of $\frac{10}{27}$ and cancel common factors before multiplying.

</details>

<details>
<summary>Step-by-Step Solution</summary>

**Subtraction:** Convert both fractions to twenty-fourths:

$$
\frac{7}{12} - \frac{3}{8} = \frac{14}{24} - \frac{9}{24} = \frac{5}{24}
$$

**Division:** Invert the divisor and multiply:

$$
\frac{5}{9} \div \frac{10}{27} = \frac{5}{9} \times \frac{27}{10} = \frac{5 \cdot 27}{9 \cdot 10} = \frac{1 \cdot 3}{1 \cdot 2} = \frac{3}{2}
$$

</details>

2. **(Core)** A pancake recipe for $6$ pancakes uses $\frac{3}{4}$ cup of milk and $1\frac{1}{2}$ cups of flour. How much milk and flour do you need to make $10$ pancakes at the exact same ratio?

<details>
<summary>Hint</summary>

Find the scaling factor from $6$ pancakes to $10$ pancakes ($\frac{10}{6} = \frac{5}{3}$), convert $1\frac{1}{2}$ into the improper fraction $\frac{3}{2}$, and multiply both ingredients by $\frac{5}{3}$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

The scale factor is $\frac{10}{6} = \frac{5}{3}$.

- **Milk:** $\frac{3}{4} \times \frac{5}{3} = \frac{5}{4} = 1\frac{1}{4}$ cups.
- **Flour:** $1\frac{1}{2} = \frac{3}{2}$, so $\frac{3}{2} \times \frac{5}{3} = \frac{5}{2} = 2\frac{1}{2}$ cups.

</details>

3. **(Stretch)** Express the repeating decimal $0.1\overline{6} = 0.16666\dots$ as a fraction in lowest terms.

<details>
<summary>Hint</summary>

Here only the `6` repeats, not the `1`. Multiply $x$ by $10$ to push the non-repeating `1` to the left of the decimal point, and multiply $x$ by $100$ to shift one full repeating cycle, then subtract!

</details>

<details>
<summary>Step-by-Step Solution</summary>

Let $x = 0.16666\dots$. Then:

$$
\begin{aligned}
100x &= 16.6666\dots \\
10x &= \phantom{1}1.6666\dots
\end{aligned}
$$

Subtracting the second equation from the first cancels the repeating tails, giving $90x = 15$. Divide both sides by $90$ and reduce by $15$:

$$
x = \frac{15}{90} = \frac{1}{6}
$$

Quick check: $1 \div 6 = 0.16666\dots$. Exact!

</details>

### Bridge Forward

In **Volume 02 (Algebra)**, proportions turn into straight-line graphs with constant **slope**, and repeating decimals like $0.\overline{3}$ become your first example of an **infinite geometric series**. In **Volume 07 (Probability and Statistics)**, ratios and fractions become the language of chance—measuring what fraction of equally likely outcomes match the event you care about.

---

## Chapter 1.4: Exponents, Roots, and Logarithms Demystified

### The Big Picture

Addition repeated over and over gave us multiplication ($3 + 3 + 3 + 3 = 4 \times 3$). What happens when you repeat *multiplication* over and over? Suppose a single bacterium splits into two every hour: $2, 4, 8, 16, 32, \dots$. After just $30$ hours there are over a **billion** bacteria!

That rocket-speed engine is called **exponentiation**. Because it links three numbers together—a **base** $b$, an **exponent** $y$, and a **result** $x$ in $b^y = x$—there are two different ways to run the engine backward: **roots** (when you want the unknown base) and **logarithms** (when you want the unknown exponent). Once you see all three sitting side by side, logarithms lose all their mystery.

### Step-by-Step Exploration

#### Exponent Laws and Extending Beyond Counting Numbers

For a positive integer $n$, $a^n$ means multiply $a$ by itself $n$ times. Counting how many factors of $a$ sit in a row immediately proves the three core **exponent laws**:

1. **Product rule:** $a^m \cdot a^n = a^{m+n}$ (putting $m$ copies of $a$ next to $n$ copies gives $m+n$ copies).
2. **Power-of-a-power rule:** $(a^m)^n = a^{mn}$ ($n$ groups of $m$ copies gives $mn$ copies).
3. **Quotient rule** (for $a \neq 0$): $\frac{a^m}{a^n} = a^{m-n}$ (canceling $n$ factors from $m$ factors).

Now comes a gorgeous mathematical move. What could $a^0$, $a^{-2}$, or $a^{1/2}$ possibly mean? You cannot multiply $a$ by itself "zero times" or "half a time" literally! Instead, mathematicians ask: *what values MUST they have so the exponent laws NEVER break?*

- **Zero exponent ($a \neq 0$):** By the quotient rule, $a^0 = a^{3-3} = \frac{a^3}{a^3} = 1$. Every nonzero number to the $0$-th power is $1$:
  $$a^0 = 1 \quad (a \neq 0)$$
- **Negative exponents ($a \neq 0$):** Each time the exponent drops by $1$, you *divide* by $a$. Stepping down from $2^3 = 8 \to 2^2 = 4 \to 2^1 = 2 \to 2^0 = 1 \to 2^{-1} = \frac{1}{2} \to 2^{-2} = \frac{1}{4}$:
  $$a^{-n} = \frac{1}{a^n} \quad (a \neq 0)$$
  A negative exponent does NOT make a number negative—it flips the base into a reciprocal!
- **Fractional exponents (for $a > 0$):** What should $a^{1/2}$ be so that $(a^{1/2})^2 = a^{(1/2)\cdot 2} = a^1 = a$? A number whose square is $a$—that is the **square root**, $\sqrt{a}$! Likewise, $(a^{1/n})^n = a$, so $a^{1/n} = \sqrt[n]{a}$, and in general (for positive $a$):
  $$a^{m/n} = \left(\sqrt[n]{a}\right)^m = \sqrt[n]{a^m}$$

> **Symbol Decoder:** The radical sign $\sqrt{x}$ (for $x \ge 0$) always means the **principal (nonnegative) square root** of $x$. So $\sqrt{9} = 3$, NOT $\pm 3$ (even though the equation $x^2 = 9$ has *two* solutions, $x = 3$ and $x = -3$). The cube root $\sqrt[3]{x}$ asks what cubed gives $x$, and works for negative numbers too: $\sqrt[3]{-8} = -2$ because $(-2)^3 = -8$.

#### Worked Example: Taming Negative and Fractional Exponents

**Evaluate:** (a) $\dfrac{(2^3 \cdot 2^{-5})^2}{2^{-6}}$ and (b) $27^{-2/3}$.

- **(a)** Inside the parentheses, add exponents: $2^3 \cdot 2^{-5} = 2^{3 + (-5)} = 2^{-2}$. Square it by multiplying exponents: $(2^{-2})^2 = 2^{-4}$. Finally, subtract the bottom exponent:
  $$\frac{2^{-4}}{2^{-6}} = 2^{-4 - (-6)} = 2^2 = 4$$
- **(b)** First handle the negative exponent by flipping into a fraction, then take the cube root *before* squaring (keeps the numbers small!):
  $$27^{-2/3} = \frac{1}{27^{2/3}} = \frac{1}{\left(\sqrt[3]{27}\right)^2} = \frac{1}{3^2} = \frac{1}{9}$$

#### Logarithms: "What Exponent Did I Use?"

Many high school students freeze when they see $\log_2(32)$, assuming it is some exotic alien function. Let's demystify it in one sentence:

> **$\log_b(x)$ literally asks: "What exponent do I put on base $b$ to get $x$?"**

That's the whole definition! For any positive base $b \neq 1$ and any positive number $x > 0$:

$$
\log_b(x) = y \quad \Longleftrightarrow \quad b^y = x
$$

> **Symbol Decoder:** The double arrow $\Longleftrightarrow$ means "is completely equivalent to" (if one side is true, the other side is true). Read $\log_b(x)$ aloud as "log base $b$ of $x$." Two common shorthands: $\log(x)$ without a written base usually means base $10$ (the **common logarithm**), and $\ln(x)$ means base $e \approx 2.71828$ (the **natural logarithm**, which we meet in Chapter 1.6).

Look at how powers, roots, and logarithms are simply three viewpoints on the exact same relationship $2^5 = 32$:

| Tool | Equation | Question Being Asked | Answer |
| :--- | :---: | :--- | :---: |
| **Exponent** | $2^5 = \text{?}$ | Multiply $2$ by itself $5$ times. | $32$ |
| **Root** | $\sqrt[5]{32} = \text{?}$ | What **base** raised to the $5$th power gives $32$? | $2$ |
| **Logarithm** | $\log_2(32) = \text{?}$ | What **exponent** on $2$ gives $32$? | $5$ |

Let's read a few logarithms out loud using the question "what exponent?":
- $\log_2(32) = 5$, because $2^5 = 32$.
- $\log_{10}(0.001) = -3$, because $10^{-3} = \frac{1}{1{,}000} = 0.001$.
- $\log_9(3) = \frac{1}{2}$, because $9^{1/2} = \sqrt{9} = 3$.
- $\log_b(1) = 0$, because $b^0 = 1$ for every valid base $b$.

#### Why Logarithms Turn Multiplication into Addition

Because logarithms *are* exponents, every exponent law flips into a logarithm law! Suppose $u = \log_b(x)$ and $v = \log_b(y)$, meaning $b^u = x$ and $b^v = y$. Multiply them:

$$
xy = b^u \cdot b^v = b^{u + v}
$$

Asking "what exponent on $b$ gives $xy$?" gives $u + v$. That proves the three **logarithm laws** (valid for $b > 0, b \neq 1, x > 0, y > 0$):

1. **Product rule:** $\log_b(xy) = \log_b(x) + \log_b(y)$
2. **Quotient rule:** $\log_b\!\left(\frac{x}{y}\right) = \log_b(x) - \log_b(y)$
3. **Power rule:** $\log_b(x^k) = k \cdot \log_b(x)$

Before electronic calculators existed, astronomers and engineers multiplied huge 10-digit numbers by looking up their logarithms in books, *adding* them, and looking up the result in reverse—turning hours of error-prone multiplication into seconds of addition! Even today, scientists use logarithmic scales (like the **Richter scale** for earthquakes and **decibels** for sound) whenever quantities span huge ranges, because each $+1$ step multiplies intensity by $10$.

#### Worked Example: Combining Logarithms Without a Calculator

**Evaluate:** $\log_6(4) + \log_6(9)$.

Neither $4$ nor $9$ is a clean integer power of $6$ on its own. Watch what happens when we apply the product rule in reverse:

$$
\log_6(4) + \log_6(9) = \log_6(4 \times 9) = \log_6(36) = 2
$$

Because $6^2 = 36$, the exact sum is $2$!

### Watch Out: Common Traps

- **Distributing exponents or roots over addition:** $(3 + 4)^2 = 7^2 = 49$, NOT $3^2 + 4^2 = 25$. Likewise, $\sqrt{9 + 16} = \sqrt{25} = 5$, NOT $\sqrt{9} + \sqrt{16} = 7$. Powers and roots distribute over *multiplication and division*, NEVER over addition or subtraction.
- **Confusing $\log_b(x + y)$ with $\log_b(x) + \log_b(y)$:** Addition *outside* the log corresponds to multiplication *inside*: $\log_b(x) + \log_b(y) = \log_b(xy)$. There is no simplification for $\log_b(x + y)$.
- **Taking the logarithm of zero or a negative number (in the reals):** A positive base $b$ raised to *any* real exponent is strictly positive ($b^y > 0$). So $\log_2(0)$ and $\log_2(-8)$ do not exist as real numbers.
- **What about $0^0$?** Two rules collide: $a^0 = 1$ wants $0^0 = 1$, while $0^n = 0$ wants $0^0 = 0$. In combinatorics and polynomials it is often defined as $1$ by convention, while in calculus limits $0^0$ is an indeterminate form—so always state $a \neq 0$ for the general law $a^0 = 1$.

### Try It Yourself

1. **(Warm-up)** Evaluate $16^{3/4}$, $5^{-2}$, and $\log_3(81)$.

<details>
<summary>Hint</summary>

For $16^{3/4}$, take the 4th root of $16$ first, then cube it. For $\log_3(81)$, ask: "$3$ to what power equals $81$?"

</details>

<details>
<summary>Step-by-Step Solution</summary>

- $16^{3/4} = \left(\sqrt[4]{16}\right)^3 = 2^3 = 8$ (since $2^4 = 16$).
- $5^{-2} = \frac{1}{5^2} = \frac{1}{25}$.
- $\log_3(81) = 4$, because $3^4 = 3 \times 3 \times 3 \times 3 = 81$.

</details>

2. **(Core)** Evaluate $\log_2(48) - \log_2(3)$ and $32^{-3/5}$ without a calculator.

<details>
<summary>Hint</summary>

Use the quotient rule $\log_b(x) - \log_b(y) = \log_b(x/y)$ on the first problem. For the second, note that $32 = 2^5$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

**First expression:**

$$
\log_2(48) - \log_2(3) = \log_2\!\left(\frac{48}{3}\right) = \log_2(16) = 4 \quad (\text{since } 2^4 = 16)
$$

**Second expression:**

$$
32^{-3/5} = \frac{1}{32^{3/5}} = \frac{1}{\left(\sqrt[5]{32}\right)^3} = \frac{1}{2^3} = \frac{1}{8}
$$

</details>

3. **(Core)** On the base-10 Richter scale, an earthquake of magnitude $M$ produces a wave amplitude proportional to $10^M$. How many times larger is the wave amplitude of a magnitude $7$ earthquake compared to a magnitude $5$ earthquake? What about magnitude $6.5$ compared to magnitude $5.5$?

<details>
<summary>Hint</summary>

Divide the larger power of $10$ by the smaller power of $10$ using the quotient rule $10^a / 10^b = 10^{a-b}$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

- **Magnitude $7$ vs. Magnitude $5$:**
  $$\frac{10^7}{10^5} = 10^{7-5} = 10^2 = 100\text{ times larger!}$$
- **Magnitude $6.5$ vs. Magnitude $5.5$:**
  $$\frac{10^{6.5}}{10^{5.5}} = 10^{6.5 - 5.5} = 10^1 = 10\text{ times larger!}$$

Every $+1$ step on the Richter scale multiplies wave amplitude by $10$, and $+2$ steps multiply it by $100$.

</details>

4. **(Stretch)** Prove the logarithm power rule $\log_b(x^k) = k \log_b(x)$ (for $b > 0, b \neq 1, x > 0$) using only the definition of a logarithm and the exponent law $(b^y)^k = b^{ky}$.

<details>
<summary>Hint</summary>

Give $\log_b(x)$ a short name, say $y = \log_b(x)$. Rewrite that equation in exponential form, then raise both sides to the $k$-th power.

</details>

<details>
<summary>Step-by-Step Solution</summary>

Let $y = \log_b(x)$. By the definition of a logarithm, this means:

$$
b^y = x
$$

Raise both sides to the $k$-th power and use the power-of-a-power rule:

$$
x^k = (b^y)^k = b^{ky}
$$

Now translate $b^{ky} = x^k$ back into logarithm language ("what exponent on $b$ gives $x^k$?"):

$$
\log_b(x^k) = ky
$$

Since $y = \log_b(x)$, we conclude $\log_b(x^k) = k\log_b(x)$.

</details>

### Bridge Forward

In **Volume 02 (Algebra)**, you will graph $y = b^x$ and $y = \log_b(x)$ as mirror-image inverse functions. In **Volume 05 (Calculus)**, the base-$e$ exponential $e^x$ and natural log $\ln(x)$ turn out to be the crown jewels of growth and change, and in **Volume 07 (Probability and Statistics)**, logarithms measure **information** and **entropy** in bits!

---

## Chapter 1.5: Clock Math, Primes, and the Building Blocks of Integers

### The Big Picture

Suppose it is 10:00 right now. What time will it be $50$ hours from now? You do not say "60 o'clock"—you wrap around the 12-hour clock and land right on 12:00. Without even realizing it, you just did **modular arithmetic**.

At the exact same time, whole numbers hide a secret atomic structure. Just as every molecule in chemistry is built out of indivisible elements from the periodic table, every whole number greater than $1$ is built by multiplying **prime numbers**. Together, modular arithmetic and prime numbers power modern internet encryption, protecting every message and credit card you ever send online.

### Step-by-Step Exploration

#### Modular Arithmetic ("Clock Math")

In **modular arithmetic** with modulus $n$ (a positive integer $n \ge 1$), numbers wrap around whenever they hit a multiple of $n$. Only the *remainder* after dividing by $n$ matters.

```text
                12 (0)
             11    |    1
          10       |       2
         9 --------+-------- 3      10 + 50 = 60
          8        |       4        60 = 5 * 12 + 0  --> lands on 12 (0)!
             7     |    5
                   6
```

> **Symbol Decoder:** We write $a \equiv b \pmod{n}$ (read "$a$ is **congruent** to $b$ modulo $n$") to mean that $a$ and $b$ leave the exact same remainder when divided by $n$—equivalently, $n$ divides their difference $a - b$ evenly. For example, $17 \equiv 5 \pmod{12}$ because $17 - 5 = 12$ is a multiple of $12$. We also write $a \bmod n$ for the remainder itself (e.g., $17 \bmod 12 = 5$).

What makes clock math ridiculously useful is that **addition, subtraction, and multiplication play nicely with remainders**. If $a \equiv a' \pmod{n}$ and $b \equiv b' \pmod{n}$, then:

$$
a + b \equiv a' + b' \pmod{n} \qquad \text{and} \qquad a \cdot b \equiv a' \cdot b' \pmod{n}
$$

You can reduce big numbers *before* multiplying! Look at two classic superpowers this gives you:

- **Calendar shortcut:** What day of the week is $100$ days after Tuesday? Days cycle modulo $7$. Since $100 = 14 \times 7 + 2$, we have $100 \equiv 2 \pmod{7}$. Two days after Tuesday is **Thursday**.
- **Last digit of $7^{20}$:** The last digit of a base-10 number is just its remainder modulo $10$. Notice $7^2 = 49 \equiv -1 \pmod{10}$ (since $49$ is $1$ shy of $50$). Therefore:
  $$7^{20} = (7^2)^{10} \equiv (-1)^{10} = 1 \pmod{10}$$
  Without ever computing the 17-digit number $7^{20}$, you know with 100% certainty its last digit is $1$!
- **Why the "add the digits" divisibility rule for $9$ (and $3$) works:** Because $10 \equiv 1 \pmod{9}$, every power of $10$ satisfies $10^k \equiv 1^k = 1 \pmod{9}$. So a number like $4{,}705$ satisfies:
  $$4{,}705 = 4(10^3) + 7(10^2) + 0(10) + 5 \equiv 4(1) + 7(1) + 0(1) + 5 = 16 \equiv 7 \pmod{9}$$
  A number is divisible by $9$ if and only if the sum of its digits is divisible by $9$!

#### Primes, Composites, and the Sieve of Eratosthenes

A **prime number** is an integer greater than $1$ whose only positive divisors are $1$ and itself: $2, 3, 5, 7, 11, 13, 17, 19, 23, 29, \dots$. An integer greater than $1$ that has other positive divisors is called **composite** (like $4 = 2 \times 2$ or $15 = 3 \times 5$). Notice $2$ is the only even prime—every larger even number is divisible by $2$.

Over 2,200 years ago, the Greek mathematician **Eratosthenes** invented a fast way to sift out all primes up to any limit (here up to $30$): cross out $1$, circle $2$ and cross out all bigger multiples of $2$, circle the next surviving number ($3$) and cross out its bigger multiples, and repeat!

```text
Sieve of Eratosthenes (1 to 30): [p] = prime,  . = crossed out

   .   [2]  [3]   .   [5]   .   [7]   .    .    .
  [11]  .  [13]   .    .    .  [17]   .  [19]   .
   .    .  [23]   .    .    .    .    .  [29]   .
```

#### The Fundamental Theorem of Arithmetic

Take any integer $\ge 2$, say $360$, and split it into factors until every branch ends at a prime:

```text
          360
         /   \
       36     10
      /  \   /  \
     4    9 2    5
    / \  / \
   2  2 3   3       ==>  360 = 2^3 * 3^2 * 5
```

No matter *how* you split $360$ first ($18 \times 20$, $9 \times 40$, or $2 \times 180$), you ALWAYS finish with the exact same collection of prime atoms: three $2$s, two $3$s, and one $5$.

> **Fundamental Theorem of Arithmetic:** Every integer $n \ge 2$ can be written as a product of prime numbers in **exactly one way**, apart from the order in which you list the factors.

Now you can finally see **why $1$ is NOT considered prime!** If $1$ were prime, then $6 = 2 \times 3 = 1 \times 2 \times 3 = 1 \times 1 \times 2 \times 3$ would have infinitely many different prime factorizations, wrecking the Fundamental Theorem! Excluding $1$ keeps the atomic DNA of every integer unique.

#### GCD, LCM, and the Euclidean Algorithm

- The **Greatest Common Divisor** $\gcd(a, b)$ is the largest positive integer that divides both $a$ and $b$.
- The **Least Common Multiple** $\operatorname{lcm}(a, b)$ is the smallest positive integer divisible by both $a$ and $b$.

If you have prime factorizations, finding both is instant: take the **minimum** exponent on each prime for $\gcd$, and the **maximum** exponent on each prime for $\operatorname{lcm}$. Even better, for any positive integers $a$ and $b$:

$$
\gcd(a, b) \cdot \operatorname{lcm}(a, b) = a \cdot b
$$

Why? Because for every prime $p$, adding the minimum and maximum of two exponents gives the sum of both exponents ($\min(e_1, e_2) + \max(e_1, e_2) = e_1 + e_2$)!

What if $a$ and $b$ are huge and hard to factor? Use the **Euclidean Algorithm**, one of the oldest and fastest algorithms ever discovered. It rests on one crisp fact: if $d$ divides both $a$ and $b$, then $d$ also divides the remainder when $a$ is divided by $b$ (since $a = qb + r \implies r = a - qb$). Therefore:

$$
\gcd(a, b) = \gcd(b,\; a \bmod b)
$$

You keep replacing $(a, b)$ with $(b, r)$ until the remainder hits $0$; the last nonzero remainder is the $\gcd$!

#### Worked Example: Finding $\gcd(252, 105)$ and $\operatorname{lcm}(252, 105)$

Run the Euclidean Algorithm on $252$ and $105$:
1. $252 = 2 \times 105 + 42$ (so $\gcd(252, 105) = \gcd(105, 42)$)
2. $105 = 2 \times 42 + 21$ (so $\gcd(105, 42) = \gcd(42, 21)$)
3. $42 = 2 \times 21 + 0$ (remainder is $0$ — stop!)

The last nonzero remainder is **$21$**, so $\gcd(252, 105) = 21$. Now get the $\operatorname{lcm}$ immediately without factoring:

$$
\operatorname{lcm}(252, 105) = \frac{252 \times 105}{21} = 252 \times 5 = 1{,}260
$$

### Watch Out: Common Traps

- **Thinking $1$ is prime:** Remember, a prime must have *exactly two* distinct positive divisors ($1$ and itself). The number $1$ only has one divisor, and making it prime would break unique factorization.
- **Carelessly dividing in modular arithmetic:** You can add, subtract, and multiply both sides of a congruence freely, but **division is tricky!** For example, $2 \times 3 \equiv 2 \times 6 \pmod{6}$ (both equal $0 \bmod 6$), yet dividing both sides by $2$ gives $3 \equiv 6 \pmod{6}$, which is FALSE! You can only cancel a common factor $c$ modulo $n$ when $\gcd(c, n) = 1$.
- **Swapping GCD and LCM:** Remember their sizes: $\gcd(a, b)$ is a *divisor*, so it is always $\le$ both $a$ and $b$. Meanwhile $\operatorname{lcm}(a, b)$ is a *multiple*, so it is always $\ge$ both $a$ and $b$.

### Try It Yourself

1. **(Warm-up)** Find the prime factorizations of $180$ and $84$, then use them to compute $\gcd(180, 84)$ and $\operatorname{lcm}(180, 84)$. Verify that $\gcd \times \operatorname{lcm} = 180 \times 84$.

<details>
<summary>Hint</summary>

Split $180 = 18 \times 10$ and $84 = 12 \times 7$ into prime trees, then compare exponents on $2, 3, 5, 7$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

Factor both numbers:
- $180 = 2^2 \cdot 3^2 \cdot 5^1 \cdot 7^0$
- $84 = 2^2 \cdot 3^1 \cdot 5^0 \cdot 7^1$

Take minimum exponents for $\gcd$ and maximum exponents for $\operatorname{lcm}$:
- $\gcd(180, 84) = 2^2 \cdot 3^1 = 4 \times 3 = 12$.
- $\operatorname{lcm}(180, 84) = 2^2 \cdot 3^2 \cdot 5^1 \cdot 7^1 = 4 \times 9 \times 5 \times 7 = 1{,}260$.

Check the product identity: $12 \times 1{,}260 = 15{,}120$, and $180 \times 84 = 15{,}120$. Matches!

</details>

2. **(Core)** Use the Euclidean Algorithm to find $\gcd(462, 182)$.

<details>
<summary>Hint</summary>

Start by dividing $462$ by $182$: since $2 \times 182 = 364$, the first remainder is $462 - 364 = 98$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

Step through the divisions:
1. $462 = 2 \times 182 + 98$
2. $182 = 1 \times 98 + 84$
3. $98 = 1 \times 84 + 14$
4. $84 = 6 \times 14 + 0$

The last nonzero remainder is $14$, so $\gcd(462, 182) = 14$. (Check: $462 = 14 \times 33$ and $182 = 14 \times 13$, and $33$ and $13$ share no common factor greater than $1$.)

</details>

3. **(Core)** What is the remainder when $3^{100}$ is divided by $8$?

<details>
<summary>Hint</summary>

Compute $3^2 \bmod 8$. Once you spot a remainder of $1$, rewrite $3^{100}$ as a power of $3^2$!

</details>

<details>
<summary>Step-by-Step Solution</summary>

Observe that $3^2 = 9 = 1 \times 8 + 1$, so:

$$
3^2 \equiv 1 \pmod{8}
$$

Now rewrite $3^{100} = (3^2)^{50}$:

$$
3^{100} = (3^2)^{50} \equiv 1^{50} = 1 \pmod{8}
$$

The remainder when $3^{100}$ is divided by $8$ is **$1$**.

</details>

4. **(Stretch)** Three harbor lighthouses flash every $18$ seconds, every $24$ seconds, and every $30$ seconds. If all three flash together at midnight, after how many seconds (and how many minutes) will all three next flash together?

<details>
<summary>Hint</summary>

You need the smallest positive number of seconds that is simultaneously a multiple of $18$, $24$, and $30$—that is $\operatorname{lcm}(18, 24, 30)$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

Prime-factor all three periods:
- $18 = 2^1 \cdot 3^2$
- $24 = 2^3 \cdot 3^1$
- $30 = 2^1 \cdot 3^1 \cdot 5^1$

Take the highest power of each prime appearing in any of the three numbers:

$$
\operatorname{lcm}(18, 24, 30) = 2^3 \cdot 3^2 \cdot 5^1 = 8 \times 9 \times 5 = 360\text{ seconds}
$$

Dividing by $60$ seconds per minute gives $360 \div 60 = 6$ minutes (12:06 AM).

</details>

### Bridge Forward

Modular arithmetic and huge prime numbers are the exact engine behind **RSA cryptography**, which you will build from scratch in **Volume 09 (Abstract Algebra and Topology, Chapter 9.4)**—right alongside **groups and rings** ($\mathbb{Z}/n\mathbb{Z}$), where clock math becomes your gateway into abstract symmetry! Meanwhile, **Volume 04 (Logic, Sets, and Discrete Mathematics)** puts modular reasoning and divisibility proofs to work in discrete structures and proof techniques.

---

## Chapter 1.6: Beyond Fractions — Irrationals and a Sneak Peek at Complex Numbers

### The Big Picture

Around 500 BCE, the followers of Pythagoras believed a deep philosophical faith: *every* length in the universe can be expressed as a ratio of two whole numbers. Then someone drew the simplest shape imaginable—a square with side length $1$—and asked for the length of its diagonal, $\sqrt{2}$. Legend says that when Hippasus proved $\sqrt{2}$ could **never** be written as a fraction, the discovery shook Greek mathematics to its core.

Even after we fill every gap on the number line with these new **irrational** numbers, one more puzzle awaits: what number squares to $-1$? Rather than slamming the door and declaring "impossible," mathematicians stepped *off* the number line into a second dimension—unlocking **complex numbers**.

### Step-by-Step Exploration

#### Rational vs. Irrational Numbers: Proving $\sqrt{2}$ Is Irrational

> **Symbol Decoder:** A **rational number** (set symbol $\mathbb{Q}$, for *quotient*) is any number that can be written as a fraction $\frac{p}{q}$ where $p$ and $q$ are integers and $q \neq 0$. A number on the number line that CANNOT be written as such a fraction is called **irrational**.

Let's prove beyond a shadow of a doubt that $\sqrt{2}$ is irrational—not by checking a million decimals, but by pure logic (**proof by contradiction**).

```text
    +-------+
    |     / |    Square of side 1:
  1 |   /   |    By Pythagoras (Vol 03), diagonal d satisfies
    | / d   |    d^2 = 1^2 + 1^2 = 2, so d = sqrt(2).
    +-------+
        1
```

**Proof that $\sqrt{2}$ is irrational:**
1. **Suppose the opposite:** Assume for the sake of contradiction that $\sqrt{2}$ *is* rational, so $\sqrt{2} = \frac{p}{q}$ for some integers $p, q$ ($q \neq 0$). Reduce the fraction completely to **lowest terms**, so $p$ and $q$ share no common factor greater than $1$ (in particular, $p$ and $q$ cannot *both* be even).
2. **Square both sides:**
   $$2 = \frac{p^2}{q^2} \implies p^2 = 2q^2$$
3. **Deduce $p$ is even:** Because $p^2 = 2q^2$, the number $p^2$ is even. Could $p$ itself be odd? Check: any odd integer has the form $2k + 1$, and its square is $(2k+1)^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, which is always **odd**! Therefore $p$ *must* be even.
4. **Substitute $p = 2m$:** Since $p$ is even, write $p = 2m$ for some integer $m$, and plug it back into $p^2 = 2q^2$:
   $$(2m)^2 = 2q^2 \implies 4m^2 = 2q^2 \implies q^2 = 2m^2$$
5. **Deduce $q$ is even:** Now $q^2 = 2m^2$ is even, so by the exact same logic, $q$ *must* be even too!
6. **Contradiction!** Steps 3 and 5 force *both* $p$ and $q$ to be even, so $2$ divides both—directly contradicting Step 1 (that $\frac{p}{q}$ was in lowest terms)!

Since our starting assumption led to an impossible contradiction, that assumption must be false. Therefore, **$\sqrt{2}$ is irrational**—its decimal $1.41421356\dots$ goes on forever without ever repeating!

#### Two Celebrity Irrationals: $\pi$ and $e$

Irrationals are not rare curiosities—the most famous constants in science are irrational:

- **$\pi \approx 3.14159265\dots$** is the ratio of any circle's circumference to its diameter (we explore it geometrically in Volume 03). Fractions like $\frac{22}{7} \approx 3.142857$ are handy *approximations*, never exact equals.
- **$e \approx 2.71828182\dots$** (Euler's number) arises naturally from **continuous compound growth**. Suppose you put \$1 in a magical bank paying $100\%$ annual interest. If interest compounds $n$ times a year (paying $\frac{1}{n}$ each time), after one year you have $\left(1 + \frac{1}{n}\right)^n$ dollars. Watch what happens as $n$ explodes:

| Compoundings per year ($n$) | Formula $\left(1 + \frac{1}{n}\right)^n$ | Value (rounded to 4 decimals) |
| :---: | :---: | :---: |
| $1$ (yearly) | $(1 + 1)^1$ | $2.0000$ |
| $2$ (every 6 months) | $(1.5)^2$ | $2.2500$ |
| $10$ | $(1.1)^{10}$ | $2.5937$ |
| $100$ | $(1.01)^{100}$ | $2.7048$ |
| $1{,}000$ | $(1.001)^{1000}$ | $2.7169$ |
| $\to \infty$ (continuous!) | $\lim_{n\to\infty}(1 + 1/n)^n$ | $e \approx 2.7183\dots$ |

Your money does not shoot to infinity—it levels off at the irrational constant $e$! Together, all rationals and all irrationals fill every single point on the continuous number line, forming the **real numbers**, written $\mathbb{R}$.

#### A Friendly Sneak Peek at Complex Numbers: $i$ as a $90^\circ$ Turn

Every real number squared is zero or positive: $3^2 = 9$ and $(-3)^2 = 9$. So what solves $x^2 = -1$?

Remember from Chapter 1.2 how multiplying by $-1$ acts geometrically on the number line: it rotates every number by **$180^\circ$** around $0$. Now ask a playful geometric question: *what operation, done twice in a row, produces a $180^\circ$ rotation?*

A **$90^\circ$ counterclockwise rotation**!

Define a brand-new number $i$ to represent that $90^\circ$ counterclockwise turn off the real number line into a vertical **imaginary axis**:

```text
                      Imaginary axis
                            ^
                         3i +       * (3 + 2i)
                         2i +     .
                          i +   .   <-- 90-degree turn from 1 lands on i
                            | .
      <------+------+------+------+------+------+------> Real axis
            -3     -2     -1|0    1      2      3
                         -i +
                        -2i +
```

Watch the 4-step rotation dance as you keep multiplying by $i$:
- Start at $1$ (pointing right, $0^\circ$).
- Multiply by $i$ once: $i^1 = i$ (pointing up, $90^\circ$).
- Multiply by $i$ twice: $i^2 = -1$ (pointing left, $180^\circ$!).
- Multiply by $i$ three times: $i^3 = -i$ (pointing down, $270^\circ$).
- Multiply by $i$ four times: $i^4 = 1$ (full $360^\circ$ turn — right back home!).

Combining a horizontal real part $a$ and a vertical imaginary part $bi$ creates a **complex number** $a + bi$, belonging to the set $\mathbb{C}$. You add complex numbers component-by-component, and multiply them with the distributive law using the single rule $i^2 = -1$.

#### Worked Example: Arithmetic with Complex Numbers

**Compute:** (a) $(3 + 2i) + (1 - 5i)$ and (b) $(2 + 3i)(4 - i)$.

- **(a)** Combine real parts with real parts and imaginary parts with imaginary parts:
  $$(3 + 2i) + (1 - 5i) = (3 + 1) + (2 - 5)i = 4 - 3i$$
- **(b)** Distribute every term, then replace $i^2$ with $-1$:

$$
\begin{aligned}
(2 + 3i)(4 - i) &= 2(4) + 2(-i) + 3i(4) + (3i)(-i) \\
&= 8 - 2i + 12i - 3i^2 \\
&= 8 + 10i - 3(-1) \\
&= 8 + 10i + 3 = 11 + 10i
\end{aligned}
$$

Despite the unfortunate historical nickname "imaginary," complex numbers are completely real in their usefulness—electrical engineers, quantum physicists, and audio/image compression algorithms rely on them every single second!

### Watch Out: Common Traps

- **Thinking $\pi = \frac{22}{7}$ or $\sqrt{2} = 1.414$:** Those are convenient *approximations*. Both $\pi$ and $\sqrt{2}$ are irrational, so no fraction or terminating decimal ever equals them exactly.
- **Applying $\sqrt{a}\sqrt{b} = \sqrt{ab}$ to two negative numbers:** That rule ONLY holds when at least one of $a, b$ is nonnegative! Watch the fake "proof" that $-1 = 1$: $\sqrt{-1}\sqrt{-1} \stackrel{?}{=} \sqrt{(-1)(-1)} = \sqrt{1} = 1$ — **WRONG!** Correctly, $\sqrt{-1}\sqrt{-1} = i \cdot i = i^2 = -1$.
- **Assuming "imaginary" means "fake" or "useless":** Descartes coined the word *imaginary* as an insult in 1637, and the label stuck. Geometrically, $i$ is just as concrete as $-1$: a $90^\circ$ rotation instead of a $180^\circ$ rotation!

### Try It Yourself

1. **(Warm-up)** Compute $(5 - 2i) - (3 + 4i)$ and $(1 + 2i)(3 - i)$.

<details>
<summary>Hint</summary>

Distribute the minus sign across $(3 + 4i)$ in the first problem. In the second, multiply out all four products and substitute $i^2 = -1$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

**Subtraction:**

$$
(5 - 2i) - (3 + 4i) = (5 - 3) + (-2 - 4)i = 2 - 6i
$$

**Multiplication:**

$$
(1 + 2i)(3 - i) = 1(3) + 1(-i) + 2i(3) + 2i(-i) = 3 - i + 6i - 2i^2 = 3 + 5i - 2(-1) = 5 + 5i
$$

</details>

2. **(Core)** Use the 4-step rotation cycle of $i$ (and modular arithmetic modulo $4$ from Chapter 1.5!) to evaluate $i^{27}$ and $i^{100}$.

<details>
<summary>Hint</summary>

Because $i^4 = 1$, divide each exponent by $4$ and look only at the remainder!

</details>

<details>
<summary>Step-by-Step Solution</summary>

- For $i^{27}$: divide $27$ by $4$: $27 = 4(6) + 3$, so:
  $$i^{27} = (i^4)^6 \cdot i^3 = 1^6 \cdot (-i) = -i$$
- For $i^{100}$: divide $100$ by $4$: $100 = 4(25) + 0$, so:
  $$i^{100} = (i^4)^{25} = 1^{25} = 1$$

</details>

3. **(Stretch)** Adapt our proof that $\sqrt{2}$ is irrational to prove that $\sqrt{3}$ is irrational.

<details>
<summary>Hint</summary>

Assume $\sqrt{3} = \frac{p}{q}$ in lowest terms, so $p^2 = 3q^2$. To show that $3$ divides $p^2$ implies $3$ divides $p$, check the squares of numbers *not* divisible by $3$: $(3k + 1)^2$ and $(3k + 2)^2$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

1. Suppose $\sqrt{3} = \frac{p}{q}$ where $p, q$ are integers ($q \neq 0$) in lowest terms (so $3$ does not divide both $p$ and $q$).
2. Square both sides: $p^2 = 3q^2$, so $3$ divides $p^2$.
3. Every integer leaves remainder $0$, $1$, or $2$ when divided by $3$:
   - If $p = 3k + 1$, then $p^2 = 9k^2 + 6k + 1 = 3(3k^2 + 2k) + 1$ (remainder $1$, not divisible by $3$).
   - If $p = 3k + 2$, then $p^2 = 9k^2 + 12k + 4 = 3(3k^2 + 4k + 1) + 1$ (remainder $1$, not divisible by $3$).
   Therefore, $p$ must have remainder $0$, meaning $p = 3m$ for some integer $m$.
4. Substitute $p = 3m$ into $p^2 = 3q^2$:
   $$(3m)^2 = 3q^2 \implies 9m^2 = 3q^2 \implies q^2 = 3m^2$$
5. By the exact same argument, $3$ divides $q^2$, so $3$ must divide $q$.
6. Now $3$ divides *both* $p$ and $q$, contradicting that $\frac{p}{q}$ was in lowest terms! Hence $\sqrt{3}$ is irrational.

</details>

### Bridge Forward

You now hold the full tower of numbers: $\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R} \subset \mathbb{C}$. In **Volume 02 (Algebra)**, complex numbers immediately show up whenever a quadratic equation has a negative discriminant. In **Volume 04 (Logic, Sets, and Discrete Mathematics, Chapter 4.4)**, Cantor's diagonalization proof reveals the mind-bending fact that there are strictly *more* irrational numbers than rational numbers—even though both sets are infinite! In **Volume 05 (Calculus, Chapter 5.7)**, the constant $e$ becomes the unique base whose curve equals its own slope and fuses with trigonometry into Euler's astonishing identity $e^{i\pi} + 1 = 0$ (which later powers Fourier and Complex Analysis in **Volume 08**); and in **Volume 10 (Foundations and Frontiers)**, you explore ZFC set theory and the Continuum Hypothesis.
