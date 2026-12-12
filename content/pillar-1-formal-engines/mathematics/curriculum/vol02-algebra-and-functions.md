# Volume 02: Algebra — The Language of Unknowns, Relationships, and Functions

> **Big Idea:** Algebra is not "math with random letters"—it is the art of turning hidden patterns and changing relationships into crisp sentences that you can balance, reshape, graph, and solve.
> **Prerequisites:** Volume 01 (especially negative numbers, fractions, exponents, roots, and logarithms).
> **Estimated Pace:** 6 chapters, roughly 2 weeks (take extra time sketching area models in Chapter 2.3 and graphs in Chapter 2.5).

---

## Chapter 2.1: Variables, Balance Scales, and Solving Linear Equations

### The Big Picture

Imagine placing three identical sealed bags of gold coins plus $5$ loose coins on the left pan of a balance scale, and $20$ loose coins on the right pan. The scale balances dead level. How many coins are hidden inside each bag—without ever ripping a bag open?

That simple puzzle is the heart of elementary algebra. Rather than guessing and testing numbers all afternoon, you give the unknown quantity a nickname like $x$, translate the balance into an **equation**, and peel off layers symmetrically until $x$ stands completely alone.

### Step-by-Step Exploration

#### Variables: Two Jobs for One Letter

A **variable** (like $x$, $t$, or $h$) is a symbol standing in for a number. In algebra, variables play two closely related roles:

1. **A specific hidden unknown:** In $3x + 5 = 20$, there is one secret number $x$ making the balance true.
2. **A flexible container describing a relationship:** Suppose a bike shop charges a \$15 flat fee plus \$4 per hour. The total cost $C$ depends on the number of hours $h$ by the rule:
   $$C = 15 + 4h$$
   Here $h$ isn't a single secret number—it can be $1, 2, 3.5,$ or anything! Plug in $h = 3$ and immediately you get $C = 15 + 4(3) = 27$ dollars.

> **Symbol Decoder:** An **expression** (like $3x + 5$) is a phrase—it has no equals sign and cannot be "solved," only simplified or evaluated. An **equation** (like $3x + 5 = 20$) is a complete sentence claiming two expressions have the exact same value. Notice also that in algebra, writing a number right beside a letter ($4h$) means multiplication ($4 \times h$), so we don't confuse the multiplication cross $\times$ with the letter $x$!

#### The Golden Rule of Balance

Think of every equation as a perfectly balanced scale:

```text
         [x] [x] [x]  +  (5)                (20)
        =====================            ===========
                  \                      /
                   \____________________/
                             /\
                            /  \   <-- balanced!
```

To preserve balance, **whatever operation you perform on one side of an equation, you must perform on the entire other side**:
- Take $5$ coins off *both* pans: $3x + 5 - 5 = 20 - 5 \implies 3x = 15$.
- Split *both* pans into $3$ equal shares: $\frac{3x}{3} = \frac{15}{3} \implies x = 5$.

Check your answer by plugging $x = 5$ back into the original equation: $3(5) + 5 = 15 + 5 = 20$. It balances!

Notice why teachers' shortcuts like "move $+5$ to the other side and flip its sign to $-5$" work: nothing magically jumped across the equals sign! You simply subtracted $5$ from both sides, canceling $+5$ on the left and leaving $-5$ on the right.

#### Peeling the Onion in Reverse Order

To build $3x + 5$ from $x$, you **first** multiplied by $3$ and **second** added $5$. To *undo* those steps and uncover $x$, you undo them in **reverse order**—just like taking off your shoes before your socks: first subtract $5$, then divide by $3$.

#### Worked Example: Multi-Step Linear Equation

**Solve:** $4(x - 2) + 3 = 2x + 7$.

1. **Distribute** to remove parentheses:
   $$4x - 8 + 3 = 2x + 7$$
2. **Combine like terms** on the left ($-8 + 3 = -5$):
   $$4x - 5 = 2x + 7$$
3. **Collect variables on one side** by subtracting $2x$ from both sides:
   $$2x - 5 = 7$$
4. **Isolate the variable term** by adding $5$ to both sides:
   $$2x = 12$$
5. **Divide** both sides by $2$:
   $$x = 6$$

**Verification:** Plug $x = 6$ into both original sides:
- Left side: $4(6 - 2) + 3 = 4(4) + 3 = 16 + 3 = 19$.
- Right side: $2(6) + 7 = 12 + 7 = 19$. Both equal $19$!

#### The Three Possible Outcomes of a Linear Equation

Every linear equation (where the highest power of $x$ is $x^1$) ends in one of three ways:

| Outcome | Example | What happens when you simplify? | Meaning |
| :--- | :--- | :--- | :--- |
| **Unique solution** | $2x + 1 = 9$ | $x = 4$ | Exactly one value makes the scale balance. |
| **No solution (contradiction)** | $2(x + 3) = 2x + 5$ | $2x + 6 = 2x + 5 \implies 6 = 5$ | False forever—no number can ever work! |
| **Infinitely many solutions (identity)** | $2(x + 3) = 2x + 6$ | $2x + 6 = 2x + 6 \implies 6 = 6$ | True for *every* real number $x$! |

### Watch Out: Common Traps

- **Forgetting to distribute a negative sign:** In $3 - 2(x - 4)$, you are multiplying $-2$ by *both* $x$ and $-4$. That gives $3 - 2x + 8 = 11 - 2x$, NOT $3 - 2x - 8$!
- **Dividing only part of a side:** If you have $2x + 6 = 10$ and divide both sides by $2$, you must divide *every* term: $x + 3 = 5$, NOT $x + 6 = 5$.
- **Dividing both sides by a variable that might be zero:** Look at $x^2 = 5x$. If you blindly divide both sides by $x$, you get $x = 5$—and accidentally destroy the valid solution $x = 0$! Never divide by an expression containing a variable unless you know it cannot be zero (or check the zero case separately).

### Try It Yourself

1. **(Warm-up)** Solve both equations and check your answers: (a) $5x - 7 = 28$ and (b) $\frac{x}{3} + 4 = 11$.

<details>
<summary>Hint</summary>

Undo addition/subtraction first, then undo multiplication/division.

</details>

<details>
<summary>Step-by-Step Solution</summary>

- **(a)** Add $7$ to both sides: $5x = 35$. Divide by $5$: $x = 7$. Check: $5(7) - 7 = 35 - 7 = 28$.
- **(b)** Subtract $4$ from both sides: $\frac{x}{3} = 7$. Multiply both sides by $3$: $x = 21$. Check: $\frac{21}{3} + 4 = 7 + 4 = 11$.

</details>

2. **(Core)** Solve $3 - 2(x - 4) = 5x - 10$.

<details>
<summary>Hint</summary>

Carefully distribute $-2$ across $(x - 4)$ first—remember $(-2)(-4) = +8$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

1. Distribute $-2$: $3 - 2x + 8 = 5x - 10$.
2. Combine like terms on the left: $11 - 2x = 5x - 10$.
3. Add $2x$ to both sides: $11 = 7x - 10$.
4. Add $10$ to both sides: $21 = 7x$.
5. Divide by $7$: $x = 3$.

**Check:** Left side $= 3 - 2(3 - 4) = 3 - 2(-1) = 3 + 2 = 5$. Right side $= 5(3) - 10 = 15 - 10 = 5$. Matches!

</details>

3. **(Stretch)** Solve $\dfrac{x + 1}{2} - \dfrac{x - 2}{3} = 4$ by clearing all fractions in one first step.

<details>
<summary>Hint</summary>

Multiply *every* term on both sides by $\operatorname{lcm}(2, 3) = 6$, and keep parentheses around $(x - 2)$ so the subtraction sign distributes cleanly!

</details>

<details>
<summary>Step-by-Step Solution</summary>

Multiply both sides by $6$:

$$
6 \cdot \frac{x + 1}{2} - 6 \cdot \frac{x - 2}{3} = 6 \cdot 4
$$

Simplify the fractions:

$$
3(x + 1) - 2(x - 2) = 24
$$

Distribute carefully (watch the $-2(-2) = +4$!):

$$
3x + 3 - 2x + 4 = 24 \implies x + 7 = 24 \implies x = 17
$$

**Check:** $\frac{17 + 1}{2} - \frac{17 - 2}{3} = \frac{18}{2} - \frac{15}{3} = 9 - 5 = 4$. Exact!

</details>

### Bridge Forward

Solving one linear equation in one unknown is the opening step toward **systems of hundreds of linear equations** in **Volume 06 (Linear Algebra)**, where matrices solve entire electrical networks and 3D computer graphics frames at once. And the careful logic of "if this equation holds, then that equation holds" returns formally in **Volume 04 (Logic, Sets, and Discrete Mathematics)**.

---

## Chapter 2.2: Inequalities, Intervals, and Absolute Value

### The Big Picture

Not every real-world question asks for an *exact* match. You might have a budget of **at most \$50**, need to be **at least 120 cm tall** to ride a roller coaster, or machine an airplane bolt whose width must stay **within $0.05\text{ mm}$ of $10\text{ mm}$**.

Instead of singling out one pinpoint value on the number line, **inequalities** and **absolute values** carve out whole *regions* of valid numbers. Once you visualize them on the number line, every rule makes crystal-clear geometric sense.

### Step-by-Step Exploration

#### Order Symbols and Interval Notation

> **Symbol Decoder:**
> - $a < b$: "$a$ is strictly less than $b$" ($a$ lies to the left of $b$ on the number line).
> - $a \le b$: "$a$ is less than or equal to $b$."
> - $a > b$ and $a \ge b$: strictly greater than / greater than or equal to.
> - **Interval notation:** Parentheses `(` or `)` mean the endpoint is **excluded** (open circle `o`); square brackets `[` or `]` mean the endpoint is **included** (solid dot `*`). Infinity ($\infty$ or $-\infty$) always gets a parenthesis because you can never stand *on* infinity.

```text
  x <= -5   <=========*------------------->   Interval: (-infinity, -5]
                     -5

  -2 < x <= 4   <-----o============*------>   Interval: (-2, 4]
                     -2            4
```

#### Why Multiplying by a Negative Flips the Inequality

You can add or subtract the same number on both sides of an inequality freely—that just slides both points left or right without changing who is further left. Multiplying or dividing by a **positive** number just stretches or shrinks distances while keeping left-to-right order intact.

Now watch what happens when you multiply $2 < 5$ by **$-1$**:
- Before: $2$ sits to the *left* of $5$ ($2 < 5$).
- Multiplying by $-1$ mirrors the entire number line across $0$!
- After: $-2$ now sits to the *right* of $-5$ ($-2 > -5$)!

```text
  Before:  <----+----+----+----+----+----+----+----+----+----+---->
               -5        -2         0         2         5
                                              ^---------^  (2 < 5)

  Flip (* -1):  ^---------^  (-5 < -2, i.e., -2 > -5!)
```

That is the entire reason for the golden rule of inequalities: **whenever you multiply or divide both sides of an inequality by a negative number, reverse the inequality direction!**

#### Worked Example: Linear and Compound Inequalities

1. **Solve $12 - 3x \ge 27$:**
   - Subtract $12$: $-3x \ge 15$.
   - Divide both sides by $-3$ and **flip** $\ge$ to $\le$:
     $$x \le -5 \qquad \text{Interval: } (-\infty, -5]$$
   - Quick sanity check: try $x = -6$ (inside the interval): $12 - 3(-6) = 12 + 18 = 30 \ge 27$ (true!). Try $x = 0$ (outside): $12 \ge 27$ (false!).

2. **Solve the compound ("and") inequality $-3 < 2x + 1 \le 9$:**
   Treat all three pieces identically—subtract $1$ everywhere, then divide by $+2$:
   $$-4 < 2x \le 8 \implies -2 < x \le 4 \qquad \text{Interval: } (-2, 4]$$

#### Absolute Value as Distance on the Number Line

Forget the clunky definition "drop the minus sign" for a moment and adopt the much stronger geometric meaning:

> **$|x|$ is the distance from $x$ to $0$ on the number line.**
> **$|x - c|$ is the distance between $x$ and $c$ on the number line.**

Because distance is never negative, $|x| \ge 0$ always. Formally, as a piecewise rule:

$$
|x| = \begin{cases} x & \text{if } x \ge 0 \\ -x & \text{if } x < 0 \end{cases}
$$

(Check $x = -5$: since $-5 < 0$, $|-5| = -(-5) = +5$!)

Reading $|x - c|$ as "distance from $c$" makes every absolute value equation and inequality instant to picture:

- **Exact distance ($|x - 4| = 7$):** Which numbers lie *exactly* $7$ units away from $4$? Walk $7$ right ($4 + 7 = 11$) or $7$ left ($4 - 7 = -3$). Solutions: $x = -3$ or $x = 11$.
- **Within a radius ($|x - 5| \le 2$):** Numbers *at most* $2$ units away from $5$ sit **between** $5 - 2$ and $5 + 2$:
  $$-2 \le x - 5 \le 2 \implies 3 \le x \le 7 \qquad \text{Interval: } [3, 7]$$
- **Beyond a radius ($|x + 1| > 4$):** Rewrite $x + 1$ as $x - (-1)$! Which numbers lie *more than* $4$ units away from $-1$? Either far to the left ($x + 1 < -4 \implies x < -5$) **or** far to the right ($x + 1 > 4 \implies x > 3$):
  $$x < -5 \quad \text{or} \quad x > 3 \qquad \text{Interval: } (-\infty, -5) \cup (3, \infty)$$

> **Symbol Decoder:** The symbol $\cup$ means **union** ("or"): join two separate intervals into one combined solution set.

### Watch Out: Common Traps

- **Forgetting to flip the sign when dividing by a negative:** Always pause for one second when dividing an inequality—if the divisor is negative, flip the arrow!
- **Trying to solve $|x - 2| = -3$:** Distance can *never* be negative! Don't split it into cases; immediately declare **no solution**. Likewise, $|x - 2| \ge -3$ is true for **all** real numbers!
- **Turning "greater than" $|x| > 4$ into a single chain $-4 > x > 4$:** No number is simultaneously less than $-4$ *and* greater than $4$! "Less than" (`<`) sandwiches $x$ inside **one** interval (`and`); "greater than" (`>`) pushes $x$ outside into **two** rays (`or`).

### Try It Yourself

1. **(Warm-up)** Solve $7 - 4x < 23$ and express your answer in interval notation.

<details>
<summary>Hint</summary>

Subtract $7$ from both sides first, then watch carefully when you divide by $-4$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

Subtract $7$: $-4x < 16$. Divide both sides by $-4$ and flip the inequality sign:

$$
x > -4 \qquad \text{Interval: } (-4, \infty)
$$

Check with $x = 0$ (inside): $7 - 0 = 7 < 23$ (true). Check with $x = -5$ (outside): $7 - 4(-5) = 27 < 23$ (false).

</details>

2. **(Core)** Solve (a) $|2x - 3| = 9$ and (b) $|x - 10| \le 0.5$ (representing metal rods cut to a target length of $10\text{ cm}$ with a $0.5\text{ cm}$ tolerance).

<details>
<summary>Hint</summary>

In (a), the expression inside the bars can equal either $+9$ or $-9$. In (b), $|x - 10| \le 0.5$ translates directly to $-0.5 \le x - 10 \le 0.5$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

- **(a)** Split into two equations:
  - $2x - 3 = 9 \implies 2x = 12 \implies x = 6$
  - $2x - 3 = -9 \implies 2x = -6 \implies x = -3$
  Check: $|2(6) - 3| = |9| = 9$ and $|2(-3) - 3| = |-9| = 9$. Solutions: $x = -3, 6$.
- **(b)** Rewrite as a compound inequality:
  $$-0.5 \le x - 10 \le 0.5 \implies 9.5 \le x \le 10.5$$
  Valid rod lengths form the closed interval $[9.5, 10.5]\text{ cm}$.

</details>

3. **(Stretch)** Solve $|3x + 6| > 12$, write the answer in interval notation, and interpret the solution geometrically as a distance from a specific center point on the number line.

<details>
<summary>Hint</summary>

Set up two separate rays ($3x + 6 > 12$ or $3x + 6 < -12$). For the geometric interpretation, factor $3$ out of $|3x + 6| = 3|x + 2|$ and divide both sides by $3$!

</details>

<details>
<summary>Step-by-Step Solution</summary>

Split the "greater than" absolute value into two rays:
- $3x + 6 > 12 \implies 3x > 6 \implies x > 2$
- $3x + 6 < -12 \implies 3x < -18 \implies x < -6$

Interval notation: $(-\infty, -6) \cup (2, \infty)$.

**Geometric meaning:** Factoring $3$ out gives $3|x + 2| > 12$, which simplifies to $|x - (-2)| > 4$. That literally describes all numbers whose distance from the center point $-2$ is strictly greater than $4$ (so further left than $-2 - 4 = -6$, or further right than $-2 + 4 = 2$)!

</details>

### Bridge Forward

The "distance within a tolerance" inequality $|x - a| < \delta$ is not a minor algebra footnote—in **Volume 05 (Calculus)** and **Volume 08 (Analysis)**, it becomes the exact engine defining **limits** and **continuity** ($\varepsilon$-$\delta$ definitions)! Meanwhile, in **Volume 07 (Statistics)**, tolerances like $[\mu - 2\sigma, \mu + 2\sigma]$ become **confidence intervals**.

---

## Chapter 2.3: Polynomials and Factoring Through Area Models

### The Big Picture

Suppose you own a square garden of unknown side length $x$, and you expand one side by $3\text{ m}$ and the other side by $5\text{ m}$. What is the new area $(x + 3)(x + 5)$? If you draw the garden, the answer jumps off the page as four neat rectangular patches.

Most people suffer through polynomial multiplication and factoring by memorizing acronyms like "FOIL" without ever seeing the picture behind them. In reality, **expanding polynomials is finding the area of a rectangle from its sides, and factoring is rebuilding the rectangle from its total area!**

### Step-by-Step Exploration

#### Anatomy of a Polynomial

A **polynomial** in $x$ is a finite sum of terms of the form $c \cdot x^k$, where each exponent $k$ is a whole number ($0, 1, 2, 3, \dots$) and each $c$ is a constant **coefficient**:

$$
4x^3 - 7x^2 + 2x - 9
$$

- **Degree:** the highest exponent of $x$ (here, degree $3$—a cubic; degree $2$ is **quadratic**; degree $1$ is **linear**).
- **Like terms:** terms with the exact same variable power (like $5x^2$ and $-2x^2$, which combine to $3x^2$). You cannot merge $x^2$ and $x$—one measures *area* (squares) and the other measures *length* (strips)!

#### Multiplying Polynomials with Area Models

Let's multiply $(x + 3)(x + 5)$ by literally drawing a rectangle of height $(x + 3)$ and width $(x + 5)$:

```text
               x             +5
        +--------------+------------+
      x |     x^2      |     5x     |
        +--------------+------------+
     +3 |      3x      |     15     |
        +--------------+------------+

  Total area = x^2 + 5x + 3x + 15 = x^2 + 8x + 15
```

Every single piece on the left multiplies every single piece on the top! Even better, unlike the acronym "FOIL" (which breaks as soon as you have three terms!), the area-grid box works for **any** number of terms—and even with negative numbers, as a signed bookkeeping grid:

**Worked Example:** Expand $(2x - 1)(x + 4)$.

```text
               x             +4
        +--------------+------------+
     2x |     2x^2     |     8x     |
        +--------------+------------+
     -1 |     -1x      |     -4     |
        +--------------+------------+
```

Add all four boxes: $2x^2 + 8x - x - 4 = 2x^2 + 7x - 4$.

#### Two Superstar Patterns Seen Visually

1. **Perfect Square:** $(a + b)^2 = a^2 + 2ab + b^2$. Look at the picture—squaring $(a + b)$ produces the two squares $a^2$ and $b^2$ **PLUS two rectangular strips of area $ab$**!

```text
               a          b
        +------------+--------+
      a |    a^2     |   ab   |
        +------------+--------+
      b |     ab     |  b^2   |
        +------------+--------+   ==>  (a + b)^2 = a^2 + 2ab + b^2
```

   Replacing $b$ with $-b$ immediately gives $(a - b)^2 = a^2 - 2ab + b^2$.

2. **Difference of Squares:** $a^2 - b^2 = (a - b)(a + b)$. Start with an $a \times a$ square and cut a $b \times b$ square out of its top-right corner. Slice vertically along the left edge of the cutout into rectangle **A** (width $a - b$, height $a$) and rectangle **B** (width $b$, height $a - b$). Rotate **A** by $90^\circ$ so both pieces share height $(a - b)$, and glue **B** directly onto its right edge—making one solid rectangle of width $(a + b)$ and height $(a - b)$!

```text
       a - b      b
   +----------+------+                  a             b
   |          | cut  | b         +--------------+----------+
   |          +------+           |              |          |
   |    A     |      |     ==>   |      A       |    B     | a - b
   |          |  B   | a - b     | (rotated 90) |          |
   |          |      |           +--------------+----------+
   +----------+------+            <-------- a + b -------->
            a
```

   The area hasn't changed a drop, so $a^2 - b^2 = (a - b)(a + b)$!

#### Factoring: Rebuilding the Rectangle

Factoring runs multiplication in reverse: given a sum like $x^2 - 7x + 12$, find the side lengths of the rectangle whose area it represents. Always follow this four-step checklist:

1. **Pull out the Greatest Common Factor (GCF) first!** Never skip this. Example: $6x^3 - 18x^2 = 6x^2(x - 3)$.
2. **Check for a Difference of Squares:** $9x^2 - 25 = (3x)^2 - 5^2 = (3x - 5)(3x + 5)$.
3. **Factor $x^2 + bx + c$:** We want $(x + p)(x + q) = x^2 + (p + q)x + pq$, so find two numbers $p, q$ that **add to $b$** and **multiply to $c$**.
   - Example: $x^2 - 7x + 12$. We need $p + q = -7$ and $pq = +12$. Since the product is positive and the sum is negative, both are negative: $-3$ and $-4$. Thus $x^2 - 7x + 12 = (x - 3)(x - 4)$.
4. **Factor $ax^2 + bx + c$ ($a \neq 1$) via the $ac$-method (splitting the middle term):**
   - **Worked Example:** Factor $2x^2 + 7x + 3$.
   - Multiply $a \cdot c = 2 \times 3 = 6$. Find two numbers multiplying to $6$ and adding to $b = 7$: namely **$6$** and **$1$**.
   - Split $7x$ into $6x + 1x$ and factor by grouping:
     $$2x^2 + 6x + x + 3 = 2x(x + 3) + 1(x + 3) = (2x + 1)(x + 3)$$
   - Quick check by expanding: $2x(x) + 2x(3) + 1(x) + 1(3) = 2x^2 + 7x + 3$. Exact!

### Watch Out: Common Traps

- **The "Freshman's Dream": writing $(x + y)^2 = x^2 + y^2$.** Look back at our area diagram: you just threw away both $xy$ strips! Test with $x = 3, y = 4$: $(3 + 4)^2 = 49$, while $3^2 + 4^2 = 25$. Never drop the middle term $2xy$!
- **Forgetting to pull out the GCF first:** Trying to factor $3x^2 - 48$ directly hides the clean difference of squares. Factor out $3$ first: $3(x^2 - 16) = 3(x - 4)(x + 4)$.
- **Trying to factor a *sum* of squares like $x^2 + 9$ over real numbers:** $x^2 - 9 = (x - 3)(x + 3)$ factors cleanly, while $x^2 + 9$ cannot be factored using real numbers (since $x^2 + 9 \ge 9 > 0$ is never zero for real $x$!). Over complex numbers (from Vol 01!), it *does* factor as $(x - 3i)(x + 3i)$.

### Try It Yourself

1. **(Warm-up)** Expand $(x + 4)(x - 7)$ and $(3x + 2)^2$.

<details>
<summary>Hint</summary>

Draw a $2 \times 2$ area box for each, or apply $(a + b)^2 = a^2 + 2ab + b^2$ with $a = 3x, b = 2$ on the second.

</details>

<details>
<summary>Step-by-Step Solution</summary>

- $(x + 4)(x - 7) = x^2 - 7x + 4x - 28 = x^2 - 3x - 28$.
- $(3x + 2)^2 = (3x)^2 + 2(3x)(2) + 2^2 = 9x^2 + 12x + 4$.

</details>

2. **(Core)** Factor each polynomial completely over the integers: (a) $x^2 + 5x - 24$ and (b) $3x^2 - 48$.

<details>
<summary>Hint</summary>

In (a), look for two numbers multiplying to $-24$ (one positive, one negative) that add to $+5$. In (b), factor out the GCF $3$ first!

</details>

<details>
<summary>Step-by-Step Solution</summary>

- **(a)** The numbers $+8$ and $-3$ multiply to $-24$ and add to $+5$, so:
  $$x^2 + 5x - 24 = (x + 8)(x - 3)$$
- **(b)** Factor out $3$, then apply difference of squares:
  $$3x^2 - 48 = 3(x^2 - 16) = 3(x - 4)(x + 4)$$

</details>

3. **(Core)** Factor $3x^2 + 11x + 6$ using the $ac$-method.

<details>
<summary>Hint</summary>

Compute $a \cdot c = 3 \times 6 = 18$, find two factors of $18$ that sum to $11$, split $11x$ into those two terms, and group!

</details>

<details>
<summary>Step-by-Step Solution</summary>

We have $ac = 18$. Factors of $18$ adding to $11$ are $9$ and $2$. Split the middle term:

$$
3x^2 + 9x + 2x + 6 = 3x(x + 3) + 2(x + 3) = (3x + 2)(x + 3)
$$

Check: $(3x + 2)(x + 3) = 3x^2 + 9x + 2x + 6 = 3x^2 + 11x + 6$.

</details>

4. **(Stretch)** Use the difference of squares identity $a^2 - b^2 = (a - b)(a + b)$ to compute both $997^2 - 3^2$ and $48 \times 52$ purely in your head!

<details>
<summary>Hint</summary>

For $48 \times 52$, rewrite $48 = 50 - 2$ and $52 = 50 + 2$!

</details>

<details>
<summary>Step-by-Step Solution</summary>

- $997^2 - 3^2 = (997 - 3)(997 + 3) = 994 \times 1{,}000 = 994{,}000$.
- $48 \times 52 = (50 - 2)(50 + 2) = 50^2 - 2^2 = 2{,}500 - 4 = 2{,}496$.

</details>

### Bridge Forward

Polynomials are the universal clay of mathematics: in **Volume 05 (Calculus)**, **Taylor series** approximate tricky curves like $\sin(x)$ and $e^x$ to arbitrary accuracy using polynomials! And in **Volume 09 (Abstract Algebra)**, factoring polynomials plays the exact same role as factoring integers into primes—leading to **Galois theory** and the breathtaking proof that no general radical formula exists for degree-5 equations.

---

## Chapter 2.4: Quadratic Equations — From Completing the Square to the Formula

### The Big Picture

You kick a soccer ball upward from the grass. Gravity pulls it along a graceful arch whose height (in meters) after $t$ seconds is $h(t) = -5t^2 + 20t$. When does the ball hit the ground? Because $t$ appears squared ($t^2$), peeling the onion like a linear equation no longer works right away.

Equations of degree $2$—**quadratic equations** of the form $ax^2 + bx + c = 0$ ($a \neq 0$)—appear everywhere in physics, area optimization, and geometry. In this chapter, you will not just memorize the famous Quadratic Formula: you will **build it with your own hands from a literal square puzzle!**

### Step-by-Step Exploration

#### Method 1: Factoring and the Zero Product Property

Why does factoring crack a quadratic wide open? Because of one rock-solid law of real (and complex) numbers:

> **Zero Product Property:** If $A \cdot B = 0$, then $A = 0$ or $B = 0$ (or both).

Apply this to our soccer ball hitting the ground ($h(t) = 0$):

$$
-5t^2 + 20t = 0 \implies -5t(t - 4) = 0
$$

Since the product is $0$, either $-5t = 0$ ($t = 0$, kickoff!) or $t - 4 = 0$ ($t = 4$ seconds, when it lands!). By symmetry, it reaches its highest point halfway between at $t = 2\text{ s}$, with height $h(2) = -5(2)^2 + 20(2) = -20 + 40 = 20\text{ m}$.

Notice why this property ONLY works for **zero** on the right-hand side! If $AB = 6$, there are infinitely many pairs multiplying to $6$ ($2 \times 3$, $1 \times 6$, $\frac{1}{2} \times 12$, $\dots$). Always move everything to one side so the other side is $0$ before factoring.

#### Method 2: Visual Completing the Square

What if a quadratic does not factor neatly with integers—like $x^2 + 6x = 7$ (or $x^2 - 8x + 10 = 0$)? Watch a geometric trick first used by ancient Babylonian and Islamic mathematicians like al-Khwarizmi (whose book *al-Jabr* gave "algebra" its name!).

Interpret $x^2 + 6x$ as an $x \times x$ square plus a $6 \times x$ rectangle. **Slice the $6 \times x$ rectangle in half** into two identical $3 \times x$ strips, and glue one on the right and one on the bottom:

```text
          x        3                       x        3
     +---------+------+               +---------+------+
   x |   x^2   |  3x  |             x |   x^2   |  3x  |
     +---------+------+    + 9 ==>    +---------+------+
   3 |   3x    | ???  |             3 |   3x    |  9   |  <-- Complete square (x + 3)^2!
     +---------+------+               +---------+------+
     Area = x^2 + 6x = 7             Area = (x + 3)^2 = 7 + 9 = 16
```

Look at that missing corner notch! Its width is $3$ and its height is $3$, so its area is $3^2 = 9$. Dropping that missing $9$-tile into **both** sides literally **completes the square**:

$$
x^2 + 6x + 9 = 7 + 9 \implies (x + 3)^2 = 16
$$

Now $x$ only appears *once*! Take the square root of both sides (remembering both positive and negative roots!):

$$
x + 3 = \pm 4 \implies x = -3 + 4 = 1 \quad \text{or} \quad x = -3 - 4 = -7
$$

Check both in $x^2 + 6x = 7$: $1^2 + 6(1) = 7$ and $(-7)^2 + 6(-7) = 49 - 42 = 7$. Both work!

#### Deriving the Quadratic Formula from Scratch

Here is the payoff: run that **exact** completing-the-square machine once on the *general* quadratic $ax^2 + bx + c = 0$ ($a \neq 0$), and you unlock a formula that solves every quadratic equation on Earth!

1. **Divide every term by $a$** (valid since $a \neq 0$) so the leading term is a clean $1 \cdot x^2$:
   $$x^2 + \frac{b}{a}x + \frac{c}{a} = 0$$
2. **Move the constant term** to the right side:
   $$x^2 + \frac{b}{a}x = -\frac{c}{a}$$
3. **Complete the square:** Half of the middle coefficient $\frac{b}{a}$ is $\frac{b}{2a}$. The missing corner tile has area $\left(\frac{b}{2a}\right)^2 = \frac{b^2}{4a^2}$. Add it to both sides:
   $$x^2 + \frac{b}{a}x + \left(\frac{b}{2a}\right)^2 = \frac{b^2}{4a^2} - \frac{c}{a}$$
4. **Collapse the left square and get a common denominator ($4a^2$) on the right:**
   $$\left(x + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}$$
5. **Take the $\pm$ square root of both sides:** Technically $\sqrt{4a^2} = 2|a|$, and since the $\pm$ sign already includes both signs, $\pm\frac{1}{2|a|}$ gives the exact same two values as $\pm\frac{1}{2a}$:
   $$x + \frac{b}{2a} = \frac{\pm \sqrt{b^2 - 4ac}}{2a}$$
6. **Subtract $\frac{b}{2a}$ from both sides:**

$$
x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}
$$

You just derived the **Quadratic Formula** from first principles! It will never feel like a mysterious spell again.

#### The Discriminant: Peeking Inside the Square Root

> **Symbol Decoder:** The expression inside the square root, $\Delta = b^2 - 4ac$ (Greek capital letter *Delta*), is called the **discriminant** because it distinguishes three geometric worlds for the parabola $y = ax^2 + bx + c$:

- **$\Delta > 0$:** $\sqrt{\Delta}$ is positive $\implies$ **2 distinct real solutions** (the parabola crosses the $x$-axis twice).
- **$\Delta = 0$:** $\sqrt{0} = 0$ $\implies$ **1 repeated real solution** $x = -\frac{b}{2a}$ (the parabola's vertex just kisses the $x$-axis).
- **$\Delta < 0$:** square root of a negative $\implies$ **0 real solutions** (the parabola floats entirely above or below the $x$-axis)—yet using $i = \sqrt{-1}$ from Volume 01, it has **2 complex conjugate solutions**!

#### Worked Example: Formula in Action (Real and Complex Cases)

1. **Solve $2x^2 - 5x - 3 = 0$:** Here $a = 2, b = -5, c = -3$.
   - Discriminant: $\Delta = (-5)^2 - 4(2)(-3) = 25 + 24 = 49$ (a perfect square!).
   - Formula (careful: $-b = -(-5) = +5$):
     $$x = \frac{5 \pm \sqrt{49}}{2(2)} = \frac{5 \pm 7}{4}$$
   - Two solutions: $x = \frac{12}{4} = 3$ and $x = \frac{-2}{4} = -\frac{1}{2}$.
2. **Sneak peek at $\Delta < 0$: Solve $x^2 + 2x + 5 = 0$:** Here $a = 1, b = 2, c = 5$.
   - Discriminant: $\Delta = 2^2 - 4(1)(5) = 4 - 20 = -16$.
   - No real solutions exist, but over the complex numbers ($\sqrt{-16} = 4i$):
     $$x = \frac{-2 \pm 4i}{2} = -1 \pm 2i$$

### Watch Out: Common Traps

- **Forgetting the $\pm$ when taking a square root:** From $(x + 3)^2 = 16$, writing only $x + 3 = 4$ loses half the solutions! Both $4$ and $-4$ square to $16$.
- **Dividing only part of the numerator by $2a$:** In $\frac{-2 \pm 4\sqrt{3}}{2}$, you must divide **both** $-2$ and $4\sqrt{3}$ by $2$ to get $-1 \pm 2\sqrt{3}$, NOT $-1 \pm 4\sqrt{3}$!
- **Sign errors with negative $b$ or negative $c$:** When $b = -5$, remember $b^2 = (-5)^2 = +25$ (never $-25$), and $-b = +5$. Wrap negative substitutions in parentheses every time!
- **Using the Zero Product Property when the right side isn't zero:** $(x - 1)(x - 2) = 6$ does NOT mean $x - 1 = 6$ or $x - 2 = 6$! Expand and move $6$ over first: $x^2 - 3x - 4 = 0 \implies (x - 4)(x + 1) = 0$.

### Try It Yourself

1. **(Warm-up)** Solve $x^2 - 9x + 14 = 0$ by factoring.

<details>
<summary>Hint</summary>

Find two negative numbers whose product is $+14$ and whose sum is $-9$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

Since $(-2)(-7) = 14$ and $(-2) + (-7) = -9$:

$$
(x - 2)(x - 7) = 0 \implies x = 2 \quad \text{or} \quad x = 7
$$

Check: $2^2 - 9(2) + 14 = 4 - 18 + 14 = 0$ and $7^2 - 9(7) + 14 = 49 - 63 + 14 = 0$.

</details>

2. **(Core)** Solve $x^2 - 8x + 10 = 0$ by **completing the square** (leave your answer in exact radical form).

<details>
<summary>Hint</summary>

Move $10$ to the right side ($x^2 - 8x = -10$). Half of $-8$ is $-4$, so add $(-4)^2 = 16$ to both sides!

</details>

<details>
<summary>Step-by-Step Solution</summary>

1. Move $10$: $x^2 - 8x = -10$.
2. Add $(-4)^2 = 16$ to both sides:
   $$x^2 - 8x + 16 = -10 + 16 \implies (x - 4)^2 = 6$$
3. Take the $\pm$ square root:
   $$x - 4 = \pm\sqrt{6} \implies x = 4 \pm \sqrt{6}$$

</details>

3. **(Core)** Use the Quadratic Formula to solve $3x^2 + 2x - 4 = 0$ (simplifying the radical completely). Then use the discriminant to determine how many real solutions $x^2 + 4x + 5 = 0$ has.

<details>
<summary>Hint</summary>

Watch the signs on $c = -4$, and simplify $\sqrt{52} = \sqrt{4 \times 13} = 2\sqrt{13}$ before dividing numerator and denominator by $2$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

**First equation ($a = 3, b = 2, c = -4$):**

$$
\Delta = 2^2 - 4(3)(-4) = 4 + 48 = 52
$$

$$
x = \frac{-2 \pm \sqrt{52}}{2(3)} = \frac{-2 \pm 2\sqrt{13}}{6} = \frac{-1 \pm \sqrt{13}}{3}
$$

**Second equation ($a = 1, b = 4, c = 5$):**
$\Delta = 4^2 - 4(1)(5) = 16 - 20 = -4 < 0$, so $x^2 + 4x + 5 = 0$ has **zero real solutions** (over the complex numbers, $x = \frac{-4 \pm 2i}{2} = -2 \pm i$).

</details>

4. **(Stretch)** A rectangular garden is $4\text{ m}$ longer than it is wide, and its total area is $60\text{ m}^2$. Write a quadratic equation for the width $w$, solve it, and explain why one algebraic root must be discarded.

<details>
<summary>Hint</summary>

If width is $w$, length is $w + 4$, so area is $w(w + 4) = 60$. Expand, move $60$ to the left, and factor!

</details>

<details>
<summary>Step-by-Step Solution</summary>

Set up the area equation:

$$
w(w + 4) = 60 \implies w^2 + 4w - 60 = 0
$$

Find two numbers multiplying to $-60$ and adding to $+4$: $+10$ and $-6$. Factor:

$$
(w + 10)(w - 6) = 0 \implies w = -10 \quad \text{or} \quad w = 6
$$

Because physical width cannot be negative, we discard $w = -10$. The garden is **$6\text{ m}$ wide by $10\text{ m}$ long** (check: $6 \times 10 = 60\text{ m}^2$).

</details>

### Bridge Forward

In **Volume 03 (Geometry)**, parabolas return as **conic sections** that focus incoming light onto a single point (why satellite dishes and car headlights are parabolic!). In **Volume 05 (Calculus)**, derivatives let you find the exact peak of *any* curve, not just quadratics. And in **Volume 09 (Abstract Algebra)**, you will uncover one of math's wildest twists: while formulas exist for degree $2$, $3$, and $4$ polynomials, **Évariste Galois** proved it is mathematically *impossible* to write a general radical formula for degree $5$!

---

## Chapter 2.5: Functions, Graphs, and Systems of Equations

### The Big Picture

Picture a well-behaved vending machine: type in button `B4`, and it reliably drops one specific snack—never two conflicting snacks at random. That deterministic input-to-output rule is a **function**, arguably the single most important concept in all of modern mathematics.

Once you feed every input $x$ into a function and plot each pair $(x, f(x))$ on a coordinate grid, equations come alive as **curves**—lines, parabolas, swooping exponentials, and gentle logarithms. And when you draw *two* curves on the same grid, asking "where do they intersect?" gives you **systems of equations**.

### Step-by-Step Exploration

#### Functions as Machines: Domain, Range, Composition, and Inverses

```text
                +------------------+
   input x ---> |  f(x) = 2x + 3   | ---> output f(x)
                +------------------+
     x = 5 ---> |   2(5) + 3 = 13  | ---> f(5) = 13
```

> **Symbol Decoder:** We write $f(x)$ (read "$f$ of $x$") for the output of function $f$ when given input $x$. The **domain** is the set of all legal inputs (avoid dividing by zero or taking even roots of negatives in $\mathbb{R}$). The **range** is the set of all outputs the function actually produces.

Check two domains right away:
- $g(x) = \sqrt{x - 2}$ requires $x - 2 \ge 0$, so its domain is $[2, \infty)$ and its range is $[0, \infty)$.
- $h(x) = \frac{1}{x - 5}$ forbids $x - 5 = 0$, so its domain is all real numbers except $5$.

On a graph, a curve represents a function $y = f(x)$ if and only if it passes the **Vertical Line Test**: no vertical line crosses the graph more than once (meaning each input $x$ has at most one output $y$).

**Composition (Chaining Machines):** Feeding the output of machine $g$ straight into machine $f$ creates the **composite function** $(f \circ g)(x) = f(g(x))$ (work from the **inside out**!). Order genuinely matters: let $f(x) = x^2$ and $g(x) = x + 3$.
- $f(g(x)) = (x + 3)^2 = x^2 + 6x + 9$. At $x = 2$: $f(g(2)) = f(5) = 25$.
- $g(f(x)) = x^2 + 3$. At $x = 2$: $g(f(2)) = g(4) = 7$. Totally different!

**Inverse Functions (Running the Machine Backward):** An **inverse function** $f^{-1}$ undoes $f$: if $f(a) = b$, then $f^{-1}(b) = a$, so $f(f^{-1}(x)) = x$ and $f^{-1}(f(x)) = x$.
- For $f(x) = 3x - 5$: set $y = 3x - 5$ and solve for $x$: $x = \frac{y + 5}{3}$, so $f^{-1}(x) = \frac{x + 5}{3}$.
- Visually, swapping $x$ and $y$ reflects the graph of $f$ across the diagonal mirror line $y = x$!
- **Crucial condition:** A function only has an inverse if it is **one-to-one** (different inputs never collide on the same output—passing the **Horizontal Line Test**). That's why $f(x) = x^2$ cannot be inverted on all of $\mathbb{R}$ (since $(-3)^2 = 3^2 = 9$): we restrict its domain to $x \ge 0$, where its inverse is $f^{-1}(x) = \sqrt{x}$!

#### The Four Essential Function Families

Every curve in this book builds from four foundational shapes:

```text
  1. Linear: y = mx + b         2. Quadratic: y = a(x-h)^2 + k
         |    /                        |  \         /
         |   / slope m = rise/run      |   \       /
       b +  /                          |    \     /
         | /                           |     \_*_/  <-- vertex (h, k)
  -------+--------              -------+---------------
         |                             |

  3. Exponential: y = 2^x       4. Logarithmic: y = log_2(x)
         |        /                    |          _.-'
         |       /                     |       .-'
       1 +----.-'                      |     .'
   ======+==='========= y = 0   -------+---*-----------  (mirror across y = x!)
         |  (horiz. asymptote)         |  |1  (vert. asymptote x = 0)
```

1. **Linear ($f(x) = mx + b$):** Constant **slope** (rate of change) $m = \frac{y_2 - y_1}{x_2 - x_1} = \frac{\text{rise}}{\text{run}}$ and $y$-intercept $(0, b)$.
2. **Quadratic ($f(x) = a(x - h)^2 + k$):** A symmetric U-shaped **parabola** with **vertex** (turning point) at $(h, k)$ and axis of symmetry $x = h$. Opens upward if $a > 0$, downward if $a < 0$.
3. **Exponential ($f(x) = a \cdot b^x$, $b > 0, b \neq 1$):** Every $+1$ step in $x$ *multiplies* $y$ by $b$ (growth if $b > 1$, decay if $0 < b < 1$). Approaches the horizontal asymptote $y = 0$ without ever touching it!
4. **Logarithmic ($f(x) = \log_b(x)$, $b > 0, b \neq 1$):** The exact **inverse** of $b^x$, reflected across $y = x$! Passes through $(1, 0)$, has domain $x > 0$ (vertical asymptote $x = 0$), and grows remarkably slowly.

#### Systems of Linear Equations: Where Lines Meet

A **system of two linear equations** asks for a point $(x, y)$ sitting on *both* lines simultaneously. Geometrically, two lines in a plane either:
- **Intersect at 1 point** (different slopes $\implies$ unique solution),
- **Are parallel** (same slope, different intercepts $\implies$ no solution), or
- **Are the exact same line** (same slope and intercept $\implies$ infinitely many solutions).

Two algebraic methods crack any $2 \times 2$ linear system cleanly:

**Worked Example A — Substitution:** Solve $\begin{cases} y = 2x - 1 \\ 3x + y = 14 \end{cases}$.
1. The first equation already isolates $y$. Substitute $(2x - 1)$ for $y$ in the second equation:
   $$3x + (2x - 1) = 14 \implies 5x - 1 = 14 \implies 5x = 15 \implies x = 3$$
2. Plug $x = 3$ back into $y = 2x - 1$: $y = 2(3) - 1 = 5$.
3. **Solution:** $(3, 5)$. Check in second equation: $3(3) + 5 = 9 + 5 = 14$.

**Worked Example B — Elimination:** Solve $\begin{cases} 2x + 3y = 12 \\ 4x - 3y = 6 \end{cases}$.
1. Notice $+3y$ and $-3y$ are exact opposites! Add the two equations straight down to eliminate $y$:
   $$(2x + 4x) + (3y - 3y) = 12 + 6 \implies 6x = 18 \implies x = 3$$
2. Plug $x = 3$ into $2x + 3y = 12$: $2(3) + 3y = 12 \implies 3y = 6 \implies y = 2$.
3. **Solution:** $(3, 2)$. Check in second equation: $4(3) - 3(2) = 12 - 6 = 6$.

(When coefficients don't match immediately, multiply one or both equations by well-chosen constants first so one variable cancels!)

### Watch Out: Common Traps

- **Confusing $f^{-1}(x)$ with $\frac{1}{f(x)}$:** This is one of math's most notorious notation traps! The $-1$ superscript on a *function name* $f^{-1}(x)$ means the **inverse function** (undoing $f$), NEVER the reciprocal $\frac{1}{f(x)}$. For $f(x) = 3x - 5$, $f^{-1}(x) = \frac{x+5}{3}$, NOT $\frac{1}{3x - 5}$.
- **Reading $f(x)$ as "$f$ times $x$":** $f$ is the name of the rule, and the parentheses hold the input—never "divide both sides by $x$" to get $f$!
- **Flipping slope upside down:** Slope is always $\frac{\Delta y}{\Delta x} = \frac{\text{rise}}{\text{run}}$, NOT $\frac{\Delta x}{\Delta y}$.
- **Stopping halfway on a system:** Finding $x = 3$ is only half the answer! A solution to a 2-variable system is an ordered pair $(x, y)$—always substitute back to find $y$ and check in *both* original equations.

### Try It Yourself

1. **(Warm-up)** Let $f(x) = 4x - 1$ and $g(x) = x^2 + 2$. Compute $f(3)$, $g(-2)$, $(f \circ g)(2)$, and $(g \circ f)(2)$.

<details>
<summary>Hint</summary>

For composition, evaluate the inner function first: $(f \circ g)(2) = f(g(2))$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

- $f(3) = 4(3) - 1 = 11$.
- $g(-2) = (-2)^2 + 2 = 4 + 2 = 6$.
- $(f \circ g)(2) = f(g(2))$. First $g(2) = 2^2 + 2 = 6$; then $f(6) = 4(6) - 1 = 23$.
- $(g \circ f)(2) = g(f(2))$. First $f(2) = 4(2) - 1 = 7$; then $g(7) = 7^2 + 2 = 51$.

</details>

2. **(Core)** Find the inverse function $f^{-1}(x)$ of $f(x) = \dfrac{2x + 1}{5}$, and find the domain of $h(x) = \sqrt{5 - x}$.

<details>
<summary>Hint</summary>

Write $y = \frac{2x+1}{5}$ and solve for $x$ in terms of $y$. For the domain of $h$, the expression under the square root must be nonnegative ($5 - x \ge 0$).

</details>

<details>
<summary>Step-by-Step Solution</summary>

**Inverse of $f$:**
Set $y = \frac{2x + 1}{5}$. Multiply by $5$: $5y = 2x + 1$. Subtract $1$ and divide by $2$:

$$
x = \frac{5y - 1}{2} \implies f^{-1}(x) = \frac{5x - 1}{2}
$$

Quick check: $f(f^{-1}(x)) = \frac{2\left(\frac{5x-1}{2}\right) + 1}{5} = \frac{5x - 1 + 1}{5} = x$.

**Domain of $h(x) = \sqrt{5 - x}$:**
Require $5 - x \ge 0 \implies 5 \ge x$, i.e., $x \le 5$. In interval notation: $(-\infty, 5]$.

</details>

3. **(Core)** Solve the system using elimination:
   $$\begin{cases} 3x + 2y = 16 \\ 5x - 4y = 12 \end{cases}$$

<details>
<summary>Hint</summary>

Multiply the entire first equation by $2$ so that $+2y$ turns into $+4y$, ready to cancel $-4y$ when you add the equations!

</details>

<details>
<summary>Step-by-Step Solution</summary>

Multiply the first equation by $2$: $6x + 4y = 32$. Now add it to the second equation:

$$
(6x + 5x) + (4y - 4y) = 32 + 12 \implies 11x = 44 \implies x = 4
$$

Substitute $x = 4$ into $3x + 2y = 16$:

$$
3(4) + 2y = 16 \implies 12 + 2y = 16 \implies 2y = 4 \implies y = 2
$$

Solution: $(4, 2)$. Check in the second equation: $5(4) - 4(2) = 20 - 8 = 12$.

</details>

4. **(Stretch)** A parabola has vertex $(2, -3)$ and passes through the point $(4, 5)$. Find its equation in vertex form $f(x) = a(x - h)^2 + k$, then expand it into standard form $ax^2 + bx + c$.

<details>
<summary>Hint</summary>

Plug $h = 2, k = -3$ into vertex form first, then substitute $x = 4, f(4) = 5$ to solve for the stretch factor $a$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

Start with $f(x) = a(x - 2)^2 - 3$. Plug in $(4, 5)$:

$$
5 = a(4 - 2)^2 - 3 \implies 8 = a(2)^2 = 4a \implies a = 2
$$

- **Vertex form:** $f(x) = 2(x - 2)^2 - 3$.
- **Standard form:** Expand $(x - 2)^2 = x^2 - 4x + 4$:
  $$f(x) = 2(x^2 - 4x + 4) - 3 = 2x^2 - 8x + 8 - 3 = 2x^2 - 8x + 5$$

Check: $f(2) = 2(4) - 16 + 5 = -3$ and $f(4) = 2(16) - 32 + 5 = 5$. Matches!

</details>

### Bridge Forward

Constant slope $m$ on straight lines becomes **instantaneous slope** of curved functions in **Volume 05 (Calculus)**—the derivative! Meanwhile, systems of linear equations generalize to matrix equations $A\mathbf{x} = \mathbf{b}$ in **Volume 06 (Linear Algebra)**, and fitting a best line to noisy data points becomes **linear regression** in **Volume 07 (Probability and Statistics)**.

---

## Chapter 2.6: Sequences, Series, and Zeno's Paradox

### The Big Picture

Around 450 BCE, the Greek philosopher **Zeno of Elea** posed a famous paradox to argue that motion is impossible. Suppose you stand $2\text{ m}$ from a doorway. To reach it, you must first walk half the distance ($1\text{ m}$), then half of the remaining distance ($\frac{1}{2}\text{ m}$), then half of what's left ($\frac{1}{4}\text{ m}$), then $\frac{1}{8}\text{ m}$, forever!

Zeno asked: how can you complete **infinitely many** positive steps and ever arrive? The surprising answer—which waits at the gateway to calculus—is that **infinitely many numbers CAN add up to a finite total**, as long as they shrink fast enough!

### Step-by-Step Exploration

#### Sequences, Series, and Sigma Notation

- A **sequence** is an ordered list of numbers: $a_1, a_2, a_3, \dots, a_n, \dots$.
- A **series** is what you get when you **add** the terms of a sequence: $S_n = a_1 + a_2 + \dots + a_n$.

> **Symbol Decoder:** Mathematicians use the Greek capital letter **Sigma** ($\sum$) as compact shorthand for adding up terms: $\sum_{k=1}^{n} a_k = a_1 + a_2 + a_3 + \dots + a_n$. Read this aloud as: "the sum of $a_k$ as $k$ runs from $1$ up to $n$." The letter $k$ is just a counter variable!

#### Arithmetic Sequences and Gauss's Pairing Trick

An **arithmetic sequence** grows by adding a fixed **common difference** $d$ each step, like $5, 9, 13, 17, \dots$ ($a_1 = 5, d = 4$). To reach the $n$-th term from $a_1$, you take $(n - 1)$ steps of size $d$:

$$
a_n = a_1 + (n - 1)d
$$

Legend says that when young Carl Friedrich Gauss was in elementary school, his teacher told the class to add $1 + 2 + 3 + \dots + 100$ to keep them busy. Gauss solved it in seconds by writing the sum forward and backward and pairing them vertically:

```text
   S =   1  +   2  +   3  + ... +  99  + 100
   S = 100  +  99  +  98  + ... +   2  +   1
  -------------------------------------------
  2S = 101  + 101  + 101  + ... + 101  + 101   (100 pairs, each summing to 101!)
```

So $2S = 100 \times 101 = 10{,}100$, giving $S = 5{,}050$! That exact same pairing proves the **arithmetic series formula** for *any* arithmetic sequence:

$$
S_n = \frac{n(a_1 + a_n)}{2}
$$

**Worked Example:** Find the 20th term and the sum of the first 20 terms of $5, 9, 13, 17, \dots$.
- $a_1 = 5, d = 4 \implies a_{20} = 5 + (20 - 1)(4) = 5 + 76 = 81$.
- $S_{20} = \frac{20(5 + 81)}{2} = 10 \times 86 = 860$.

#### Geometric Sequences and Finite Geometric Series

A **geometric sequence** grows by *multiplying* by a fixed **common ratio** $r$ each step, like $3, 6, 12, 24, \dots$ ($a_1 = 3, r = 2$). After $(n - 1)$ multiplications:

$$
a_n = a_1 r^{n-1}
$$

How do we add $S_n = a_1 + a_1 r + a_1 r^2 + \dots + a_1 r^{n-1}$ without brute force? Multiply the entire sum by $r$ so every term shifts one notch right, then subtract—causing every middle term to vanish in a giant **telescoping** cascade!

$$
\begin{aligned}
S_n &= a_1 + a_1 r + a_1 r^2 + \dots + a_1 r^{n-1} \\
r S_n &= \phantom{a_1 +\;} a_1 r + a_1 r^2 + \dots + a_1 r^{n-1} + a_1 r^n
\end{aligned}
$$

Subtracting the second equation from the first wipes out every middle term, leaving:

$$
(1 - r) S_n = a_1 - a_1 r^n = a_1(1 - r^n)
$$

Dividing by $(1 - r)$ (assuming $r \neq 1$; when $r = 1$ the sum is simply $n a_1$) gives the **finite geometric series formula**:

$$
S_n = a_1 \frac{1 - r^n}{1 - r} \qquad (r \neq 1)
$$

**Worked Example:** Compute the 8-term sum $3 + 6 + 12 + \dots + 384$ ($a_1 = 3, r = 2, n = 8$):

$$
S_8 = 3 \cdot \frac{1 - 2^8}{1 - 2} = 3 \cdot \frac{1 - 256}{-1} = 3 \times 255 = 765
$$

#### Infinite Geometric Series and Solving Zeno's Paradox

Now look closely at $S_n = a_1 \frac{1 - r^n}{1 - r}$ when the ratio satisfies **$|r| < 1$** (like $r = \frac{1}{2}$ or $r = -\frac{1}{3}$). What happens to $r^n$ as $n$ grows huge ($n = 10, 100, 1{,}000, \dots$)? Multiplying a fraction smaller than $1$ by itself over and over shrinks $r^n$ toward **$0$**!

In the limit as $n \to \infty$, the $r^n$ piece vanishes, leaving the clean **infinite geometric series formula**:

$$
S_\infty = \sum_{k=1}^{\infty} a_1 r^{k-1} = \frac{a_1}{1 - r} \qquad (\text{ONLY when } |r| < 1)
$$

Watch this resolve **Zeno's 2-meter walk** instantly! Your steps are $1 + \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \dots$, which has $a_1 = 1$ and $r = \frac{1}{2}$ (since $\left|\frac{1}{2}\right| < 1$, it converges!):

$$
S_\infty = \frac{1}{1 - \frac{1}{2}} = \frac{1}{\frac{1}{2}} = 2\text{ meters!}
$$

You can literally *see* $\frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \frac{1}{16} + \dots = 1$ by slicing a single $1 \times 1$ square in half over and over:

```text
  +---------------+---------------+
  |               |               |
  |               |      1/4      |
  |               |               |
  |      1/2      +-------+-------+
  |               |  1/8  | 1/16  |
  |               |       +---+---+
  |               |       |.. |.. |
  +---------------+-------+-------+
   Every piece sits inside the 1x1 square, filling it completely!
```

And remember repeating decimals from Volume 01? Now you see what $0.\overline{3} = 0.3333\dots$ really is—an infinite geometric series with $a_1 = \frac{3}{10}$ and $r = \frac{1}{10}$:

$$
\frac{3}{10} + \frac{3}{100} + \frac{3}{1{,}000} + \dots = \frac{\frac{3}{10}}{1 - \frac{1}{10}} = \frac{\frac{3}{10}}{\frac{9}{10}} = \frac{1}{3}
$$

### Watch Out: Common Traps

- **Using $S_\infty = \frac{a_1}{1 - r}$ when $|r| \ge 1$:** Never skip checking $|r| < 1$! If you blindly plug $a_1 = 1, r = 2$ into $\frac{a_1}{1 - r}$ for $1 + 2 + 4 + 8 + \dots$, it spits out $\frac{1}{1 - 2} = -1$—claiming that adding huge positive numbers gives $-1$! The series **diverges** to $+\infty$, so the formula does not apply.
- **Off-by-one errors in counting terms:** From $a_1$ to $a_n$ there are $(n - 1)$ jumps, NOT $n$ jumps (so $a_n = a_1 + (n-1)d$ and $a_1 r^{n-1}$). Likewise, a sum $\sum_{k=0}^{n} r^k$ starting at $k = 0$ has **$n + 1$ terms**, not $n$!
- **Forgetting to double-count bounces in distance puzzles:** A dropped ball falls once at the start, then travels *both up and back down* on every rebound!

### Try It Yourself

1. **(Warm-up)** Evaluate $\sum_{k=1}^{5} (2k + 1)$ directly by listing all 5 terms and adding them, then confirm your answer with the arithmetic series formula $S_n = \frac{n(a_1 + a_n)}{2}$.

<details>
<summary>Hint</summary>

Plug $k = 1, 2, 3, 4, 5$ into $2k + 1$ to get the five terms.

</details>

<details>
<summary>Step-by-Step Solution</summary>

Listing the terms for $k = 1, 2, 3, 4, 5$:

$$
3 + 5 + 7 + 9 + 11 = 35
$$

Using the formula with $n = 5, a_1 = 3, a_5 = 11$:

$$
S_5 = \frac{5(3 + 11)}{2} = \frac{5 \times 14}{2} = 35
$$

</details>

2. **(Core)** Find the sum of all multiples of $3$ from $3$ up to $99$ (inclusive): $3 + 6 + 9 + \dots + 99$.

<details>
<summary>Hint</summary>

First count how many terms are in the list: $3 = 3(1)$, $6 = 3(2)$, $\dots$, $99 = 3(33)$. Then apply Gauss's formula!

</details>

<details>
<summary>Step-by-Step Solution</summary>

This is an arithmetic series with $a_1 = 3$, $d = 3$, $a_n = 99$, and $n = \frac{99}{3} = 33$ terms:

$$
S_{33} = \frac{33(3 + 99)}{2} = \frac{33 \times 102}{2} = 33 \times 51 = 1{,}683
$$

</details>

3. **(Core)** A super-bouncy ball is dropped from a balcony $12\text{ m}$ high. Each time it hits the pavement, it rebounds to $\frac{2}{3}$ of its previous height. What is the **total vertical distance** the ball travels (both falling down and bouncing up) before theoretically coming to rest?

<details>
<summary>Hint</summary>

Track downward drops and upward rebounds separately! Downward drops are $12 + 8 + \frac{16}{3} + \dots$, while upward rebounds start at $8 + \frac{16}{3} + \dots$. Both are infinite geometric series with $r = \frac{2}{3}$!

</details>

<details>
<summary>Step-by-Step Solution</summary>

- **First fall:** $12\text{ m}$.
- **First rebound peak:** $12 \times \frac{2}{3} = 8\text{ m}$.
- **Second rebound peak:** $8 \times \frac{2}{3} = \frac{16}{3}\text{ m}$, and so on.

Separate the motion into all downward trips and all upward trips:
- **Total downward distance:** $12 + 8 + \frac{16}{3} + \dots = \dfrac{12}{1 - \frac{2}{3}} = \dfrac{12}{\frac{1}{3}} = 36\text{ m}$.
- **Total upward distance:** $8 + \frac{16}{3} + \frac{32}{9} + \dots = \dfrac{8}{1 - \frac{2}{3}} = \dfrac{8}{\frac{1}{3}} = 24\text{ m}$.

Total vertical distance traveled $= 36 + 24 = \mathbf{60\text{ meters}}$.

</details>

4. **(Stretch)** Explain carefully *why* plugging $a_1 = 1, r = 2$ into $S_\infty = \frac{a_1}{1 - r}$ for $1 + 2 + 4 + 8 + \dots$ produces the nonsensical value $-1$. Point to the exact step in our derivation where the condition $|r| < 1$ is required.

<details>
<summary>Hint</summary>

Look back at the exact finite sum $S_n = a_1 \frac{1 - r^n}{1 - r}$ before letting $n \to \infty$. What happens to $r^n = 2^n$ as $n$ grows?

</details>

<details>
<summary>Step-by-Step Solution</summary>

The finite sum of the first $n$ terms is completely valid for $r = 2$:

$$
S_n = 1 \cdot \frac{1 - 2^n}{1 - 2} = \frac{1 - 2^n}{-1} = 2^n - 1
$$

To get the infinite formula $S_\infty = \frac{a_1}{1 - r}$, we dropped the term $r^n$ by assuming $r^n \to 0$ as $n \to \infty$. That step is **only true when $|r| < 1$**! When $r = 2$, $2^n$ does not shrink to $0$—it explodes to $+\infty$, so $S_n = 2^n - 1 \to +\infty$ diverges. Dropping an exploding $2^n$ illegally leaves $\frac{1 - 0}{1 - 2} = -1$, which is why violating a theorem's hypotheses produces nonsense!

</details>

### Bridge Forward

You just crossed the threshold of **limits**! In **Volume 04 (Logic, Sets, and Discrete Mathematics)**, you will prove summation formulas like Gauss's rigorously using **mathematical induction** and study **recurrence relations** like the Fibonacci sequence. In **Volume 05 (Calculus)** and **Volume 08 (Analysis)**, infinite sums blossom into **integrals**, **convergence tests**, and **power series**—and in **Volume 07 (Probability)**, the geometric series predicts how many coin flips it takes on average to see your first Heads!
