# Volume 05: Calculus — The Mathematics of Change, Motion & Accumulation

> **Big Idea:** Calculus solves two ancient puzzles—how fast something is changing at a single frozen instant, and how much total area or distance accumulates from infinitely many tiny pieces—and reveals the astonishing secret that these two puzzles are exact opposites.
> **Prerequisites:** Volumes 01–04 (algebra, functions, slopes, exponentials/logarithms, trigonometry in radians, and basic proof ideas).
> **Estimated Pace:** 4–6 weeks at 30–45 minutes per day. Sketch graphs on paper as you read—calculus is deeply visual.

---

## Chapter 5.1: Zeno's Paradox, Limits, Continuity & the Intermediate Value Theorem

### The Big Picture

Around 450 BCE, the Greek philosopher Zeno posed a puzzle that annoyed mathematicians for two thousand years. Suppose you want to walk $1$ meter to a doorway. First you must walk half the distance ($\frac{1}{2}$ m). Then half of what remains ($\frac{1}{4}$ m). Then half of what remains ($\frac{1}{8}$ m), then $\frac{1}{16}$ m, and so on forever:
$$\frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \frac{1}{16} + \dots$$
How can you complete **infinitely many** steps in a finite amount of time?

Of course you *do* reach the doorway—and your partial distances are $0.5,\; 0.75,\; 0.875,\; 0.9375,\; \dots$, getting arbitrarily close to $1$ meter! Calculus begins when we stop panicking about infinity and build a sharp tool to describe what a quantity **approaches**: the **limit**.

### Step-by-Step Exploration

#### 1. Approaching Without Necessarily Arriving

Consider the function
$$f(x) = \frac{x^2 - 4}{x - 2}.$$
What happens if you plug in $x = 2$? You get $\frac{4 - 4}{2 - 2} = \frac{0}{0}$, which is completely undefined! There is a tiny missing pinhole in the graph at $x = 2$.

Yet look at what happens when $x$ gets *close* to $2$ (without actually equaling $2$):
- For every $x \neq 2$, we can factor the numerator and cancel $(x - 2)$ legally because $x - 2 \neq 0$:
  $$f(x) = \frac{(x - 2)(x + 2)}{x - 2} = x + 2 \qquad (x \neq 2).$$
- Plug in numbers creeping toward $2$ from both sides:

| $x$ | $1.9$ | $1.99$ | $1.999$ | $2$ | $2.001$ | $2.01$ | $2.1$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $f(x)$ | $3.9$ | $3.99$ | $3.999$ | undefined | $4.001$ | $4.01$ | $4.1$ |

Even though $f(2)$ does not exist, $f(x)$ gets as close to $4$ as we could ever wish by keeping $x$ close enough to $2$. We write:
$$\lim_{x \to 2} \frac{x^2 - 4}{x - 2} = 4.$$

**Symbol Decoder:**
| Symbol | Read aloud as | Plain-English meaning |
| :--- | :--- | :--- |
| $\lim_{x \to c} f(x) = L$ | "The limit of $f(x)$ as $x$ approaches $c$ is $L$" | As $x$ gets arbitrarily close to $c$ (from *both* sides, with $x \neq c$), $f(x)$ gets arbitrarily close to $L$. |
| $\lim_{x \to c^-} f(x)$ | "Left-hand limit as $x$ approaches $c$" | Approach $c$ using only values $x < c$. |
| $\lim_{x \to c^+} f(x)$ | "Right-hand limit as $x$ approaches $c$" | Approach $c$ using only values $x > c$. |

#### 2. One-Sided Limits and When Limits Fail

For a two-sided limit $\lim_{x \to c} f(x)$ to exist and equal $L$, **both** one-sided limits must exist and agree on the same number $L$:
$$\lim_{x \to c} f(x) = L \iff \lim_{x \to c^-} f(x) = L \text{ and } \lim_{x \to c^+} f(x) = L.$$

Look at $g(x) = \frac{|x|}{x}$ near $x = 0$:
```text
    y
    |       o-----------  y = +1  (for x > 0)
  1 +       |
    |       |
----+-------+----------- x
    |       |  0
 -1 +       |
    |-------o             y = -1  (for x < 0)
```
- Coming from the left ($x < 0$), $|x| = -x$, so $g(x) = -1$ and $\lim_{x \to 0^-} g(x) = -1$.
- Coming from the right ($x > 0$), $|x| = x$, so $g(x) = +1$ and $\lim_{x \to 0^+} g(x) = +1$.
Because $-1 \neq +1$, the two-sided limit $\lim_{x \to 0} \frac{|x|}{x}$ **does not exist**! Limits can also fail by blowing up toward $\pm\infty$ (like $1/x^2$ at $x = 0$) or oscillating wildly without settling down (like $\sin(1/x)$ near $0$).

#### 3. Continuity and the Intermediate Value Theorem

Intuitively, a function is **continuous** if you can trace its graph without lifting your pencil from the paper. Limits make that visual idea crystal clear. A function $f$ is **continuous at $x = c$** if all three checkboxes hold:
1. $f(c)$ is defined (no pinhole at $c$);
2. $\lim_{x \to c} f(x)$ exists (no cliff jump or blow-up at $c$);
3. $\lim_{x \to c} f(x) = f(c)$ (the dot actually fills the hole where the curve is aiming!).

Polynomials, $\sin x$, $\cos x$, and $e^x$ are continuous everywhere. Rational functions (ratios of polynomials) are continuous everywhere their denominator is nonzero.

Continuous functions obey one of the most useful commonsense theorems in mathematics—the **Intermediate Value Theorem (IVT)**:
> If $f$ is **continuous** on a closed interval $[a, b]$, and $k$ is any height strictly between $f(a)$ and $f(b)$, then there is **at least one** number $c$ in $(a, b)$ where $f(c) = k$.

Think of climbing a mountain from elevation $200\text{ m}$ to $1{,}000\text{ m}$ without teleporting: you *must* pass through elevation $500\text{ m}$ at least once!

**Worked Example (Proving a Root Exists):** *Prove that the equation $x^3 + x - 1 = 0$ has a real solution between $0$ and $1$.*
- Define $f(x) = x^3 + x - 1$. Because $f$ is a polynomial, it is continuous on $[0, 1]$.
- Check the endpoints: $f(0) = 0 + 0 - 1 = -1 < 0$, and $f(1) = 1 + 1 - 1 = +1 > 0$.
- Since $k = 0$ lies strictly between $f(0) = -1$ and $f(1) = +1$, the Intermediate Value Theorem guarantees at least one number $c \in (0, 1)$ such that $f(c) = 0$. (In fact, $c \approx 0.6823$.)

### Watch Out: Common Traps

1. **Thinking $0/0$ automatically equals $0$ or $1$ or "does not exist."** The form $0/0$ is an **indeterminate form**—it is a flashing neon sign telling you *"do more algebra!"* Compare $\lim_{x \to 0} \frac{5x}{x} = 5$, $\lim_{x \to 0} \frac{x^2}{x} = 0$, and $\lim_{x \to 0} \frac{x}{x^2}$ (does not exist). All three look like $0/0$ on a naive plug-in!
2. **Assuming $\lim_{x \to c} f(x)$ depends on the value $f(c)$.** Even if we artificially redefine $f(2) = 999$ for our pinhole function $\frac{x^2-4}{x-2}$, the limit as $x \to 2$ is STILL $4$—the limit only cares about what happens *near* $c$, never *at* $c$.
3. **Applying the IVT to a discontinuous function.** For $f(x) = \frac{1}{x}$ on $[-1, 1]$, we have $f(-1) = -1$ and $f(1) = +1$, yet $f(x)$ NEVER equals $0$! The IVT did not fail—its continuity hypothesis was violated at $x = 0$.

### Try It Yourself

1. **(Warm-up)** Evaluate $\lim_{x \to 3} \frac{x^2 - 9}{x - 3}$.
<details>
<summary>Hint</summary>

Factor the difference of squares in the numerator, cancel $(x - 3)$ for $x \neq 3$, and then substitute $x = 3$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

For $x \neq 3$:
$$\frac{x^2 - 9}{x - 3} = \frac{(x - 3)(x + 3)}{x - 3} = x + 3.$$
Taking the limit as $x \to 3$:
$$\lim_{x \to 3} \frac{x^2 - 9}{x - 3} = \lim_{x \to 3} (x + 3) = 3 + 3 = 6.$$

</details>

2. **(Core)** Evaluate $\lim_{h \to 0} \frac{(3 + h)^2 - 9}{h}$.
<details>
<summary>Hint</summary>

Expand $(3 + h)^2$ completely, subtract $9$, and factor out $h$ from the numerator.

</details>
<details>
<summary>Step-by-Step Solution</summary>

For $h \neq 0$:
$$\frac{(3 + h)^2 - 9}{h} = \frac{(9 + 6h + h^2) - 9}{h} = \frac{6h + h^2}{h} = 6 + h.$$
Therefore:
$$\lim_{h \to 0} \frac{(3 + h)^2 - 9}{h} = \lim_{h \to 0} (6 + h) = 6.$$
*(Sneak peek: you just computed your very first derivative—the slope of $y = x^2$ at $x = 3$!)*

</details>

3. **(Stretch)** Show that the equation $\cos x = x$ has at least one real solution in the interval $[0, \pi/2]$.
<details>
<summary>Hint</summary>

Rewrite the equation as $f(x) = \cos x - x = 0$ and apply the Intermediate Value Theorem on $[0, \pi/2]$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

Let $f(x) = \cos x - x$. Both $\cos x$ and $x$ are continuous everywhere, so their difference $f(x)$ is continuous on $[0, \pi/2]$.
Evaluate at the endpoints:
- $f(0) = \cos(0) - 0 = 1 - 0 = 1 > 0$.
- $f(\pi/2) = \cos(\pi/2) - \frac{\pi}{2} = 0 - \frac{\pi}{2} = -\frac{\pi}{2} < 0$.

Since $0$ lies strictly between $-\frac{\pi}{2}$ and $1$, the Intermediate Value Theorem guarantees at least one $c \in (0, \pi/2)$ with $f(c) = 0$, i.e., $\cos c = c$. (Numerically, $c \approx 0.7391$.)

</details>

### Bridge Forward

Every major idea in calculus—derivatives (Chapter 5.2), integrals (Chapter 5.5), and infinite series (Chapter 5.7)—is defined as a limit! And in **Volume 08 (Real Analysis)**, you will see how mathematicians turned "arbitrarily close" into an airtight $\epsilon$-$\delta$ game.

---

## Chapter 5.2: The Derivative — Instantaneous Speed and Zooming In

### The Big Picture

Suppose a car drives $60$ miles in $1$ hour. Its **average speed** is $\frac{60\text{ miles}}{1\text{ hour}} = 60\text{ mph}$. Now freeze time at $12{:}20\text{ PM}$ sharp and take a photograph of the car. In that single frozen instant, $0$ seconds pass and the car moves $0$ miles—so $\frac{\text{distance}}{\text{time}} = \frac{0}{0}$! Yet the car's speedometer clearly points to $54\text{ mph}$. How can a motionless snapshot have a speed?

The secret is to look at a **tiny time window** of length $h$ seconds (like $0.1$ s, $0.001$ s, $0.000001$ s), compute the average speed over that tiny window, and take the **limit as $h \to 0$**!

### Step-by-Step Exploration

#### 1. Local Linearity: Zooming In Until Curves Look Straight

Graphically, the average rate of change of $f(x)$ between $x$ and $x + h$ is the slope of the **secant line** connecting $(x, f(x))$ and $(x + h, f(x + h))$:
$$\text{Average slope} = \frac{f(x + h) - f(x)}{h}.$$

```text
  y
  |                    * (x+h, f(x+h))
  |                  . /
  |                .  /  <-- curve y = f(x)
  |              .   /
  |  secant --> .   /
  |  line     .    /
  |         *-----/  (x, f(x))
  +---------+-----+---------> x
            x    x+h
```

Now imagine putting the point $(x, f(x))$ under a microscope and zooming in $10\times$, $100\times$, $10{,}000\times$. Any smooth curve—a parabola, a circle, a sine wave—flattens out and looks **indistinguishable from a straight line**! (That is why Earth feels flat beneath your feet even though it is a sphere!)

As $h \to 0$, the second point $(x + h, f(x+h))$ slides right down onto $(x, f(x))$, and the secant line pivots into the **tangent line**—the exact straight line that best kisses the curve at $x$. Its slope is called the **derivative** of $f$ at $x$:

$$f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}.$$

**Symbol Decoder:**
| Symbol | Read aloud as | Plain-English meaning |
| :--- | :--- | :--- |
| $f'(x)$ | "$f$ prime of $x$" | The derivative function (Lagrange's notation): gives the slope of $y = f(x)$ at any input $x$. |
| $\frac{dy}{dx}$ or $\frac{df}{dx}$ | "$dy$ by $dx$" | Leibniz's notation: reminds us the derivative is the limit of the ratio $\frac{\Delta y}{\Delta x}$ of tiny nudges! |
| $\frac{d}{dx}[\,\cdot\,]$ | "the derivative with respect to $x$ of ..." | An operator telling you to differentiate whatever sits inside. |

#### 2. Computing Derivatives Straight from the Limit Definition

Before learning shortcuts, let us earn our stripes by computing three classic derivatives directly from the definition.

**Worked Example 1: $f(x) = x^2$ (Algebraic AND Visual!)**
First, algebraically:
$$f'(x) = \lim_{h \to 0} \frac{(x + h)^2 - x^2}{h} = \lim_{h \to 0} \frac{x^2 + 2xh + h^2 - x^2}{h} = \lim_{h \to 0} \frac{2xh + h^2}{h} = \lim_{h \to 0} (2x + h) = 2x.$$

Now **see** why $\frac{d}{dx}(x^2) = 2x$! Picture $x^2$ as the area of a square of side length $x$. Nudge the side length from $x$ to $x + h$:
```text
    |<--- x --->|<-h->|
  - +-----------+-----+
  h |   x * h   | h^2 |  <-- tiny corner h^2 shrinks much faster than h!
  - +-----------+-----+
    |           |     |
  x |    x^2    | x*h |
    |           |     |
  - +-----------+-----+
```
The added area is two long strips of area $x \cdot h$ each, plus one microscopic corner square of area $h^2$:
$$\Delta(\text{Area}) = 2xh + h^2 \implies \frac{\Delta(\text{Area})}{h} = 2x + h \to 2x \quad \text{as } h \to 0!$$
The derivative of a square's area with respect to its side length is literally the two growing edges of total length $2x$!

**Worked Example 2: $f(x) = x^3$**
Expand $(x + h)^3 = x^3 + 3x^2 h + 3xh^2 + h^3$:
$$f'(x) = \lim_{h \to 0} \frac{(x^3 + 3x^2 h + 3xh^2 + h^3) - x^3}{h} = \lim_{h \to 0} (3x^2 + 3xh + h^2) = 3x^2.$$
Geometrically, nudge a cube of side $x$: three outer faces of area $x^2$ each grow outward by $h$, adding $3x^2 h$ (plus tinier $h^2$ edges and an $h^3$ corner that vanish as $h \to 0$)!

**Worked Example 3: $f(x) = \sqrt{x}$ (for $x > 0$)**
Plug into the limit definition, then multiply numerator and denominator by the **conjugate** $(\sqrt{x+h} + \sqrt{x})$ to clear the square roots from the top:
$$
\begin{aligned}
f'(x) &= \lim_{h \to 0} \frac{\sqrt{x + h} - \sqrt{x}}{h} \cdot \frac{\sqrt{x + h} + \sqrt{x}}{\sqrt{x + h} + \sqrt{x}} \\
&= \lim_{h \to 0} \frac{(x + h) - x}{h(\sqrt{x + h} + \sqrt{x})} \\
&= \lim_{h \to 0} \frac{1}{\sqrt{x + h} + \sqrt{x}} = \frac{1}{2\sqrt{x}}.
\end{aligned}
$$
Check at $x = 4$: the slope of $y = \sqrt{x}$ at $(4, 2)$ is $\frac{1}{2\sqrt{4}} = \frac{1}{4}$.

#### 3. Differentiability vs. Continuity

If a function has a derivative at $x = c$ (we say it is **differentiable** at $c$), then it **must** be continuous at $c$—you cannot have a well-defined tangent slope across a break or jump!

However, the **converse is false**: a continuous curve can fail to be differentiable if it has a **sharp corner**, a **cusp**, or a **vertical tangent**! Look at $f(x) = |x|$ at $x = 0$:
- From the left ($h < 0$): $\frac{|0+h| - 0}{h} = \frac{-h}{h} = -1$.
- From the right ($h > 0$): $\frac{|0+h| - 0}{h} = \frac{h}{h} = +1$.
No matter how hard you zoom in on the V-shape of $|x|$ at the origin, the sharp corner never flattens into a single straight line! So $|x|$ is continuous at $0$, yet **not differentiable** at $0$.

### Watch Out: Common Traps

1. **Treating $h$ as $0$ too early.** You must simplify and cancel the $h$ in the denominator *before* setting $h = 0$; otherwise you just stare at $0/0$.
2. **Thinking the derivative is a single number rather than a new function.** $f'(x)$ is a full function of $x$! For $f(x) = x^2$, the derivative *function* is $f'(x) = 2x$. Plugging in $x = 3$ gives the specific tangent slope $f'(3) = 6$.
3. **Confusing the tangent line equation with the derivative.** At $x = 3$ on $y = x^2$, the point is $(3, 9)$ and the slope is $m = f'(3) = 6$. So the **tangent line** is $y - 9 = 6(x - 3)$, i.e., $y = 6x - 9$ (a straight line, NOT $y = 2x$!).

### Try It Yourself

1. **(Warm-up)** Use the limit definition to compute $f'(x)$ for the linear function $f(x) = 5x - 7$. Does the answer match what you already know about straight lines?
<details>
<summary>Hint</summary>

Substitute $f(x+h) = 5(x+h) - 7$ into $\frac{f(x+h) - f(x)}{h}$ and simplify.

</details>
<details>
<summary>Step-by-Step Solution</summary>

$$f'(x) = \lim_{h \to 0} \frac{[5(x+h) - 7] - [5x - 7]}{h} = \lim_{h \to 0} \frac{5x + 5h - 7 - 5x + 7}{h} = \lim_{h \to 0} \frac{5h}{h} = 5.$$
Yes! A straight line $y = 5x - 7$ has constant slope $5$ everywhere.

</details>

2. **(Core)** Use the limit definition to find the derivative of $f(x) = \frac{1}{x}$ (for $x \neq 0$), then find the equation of the tangent line to $y = \frac{1}{x}$ at $x = 2$.
<details>
<summary>Hint</summary>

Combine the two fractions in the numerator $\frac{1}{x+h} - \frac{1}{x}$ over a common denominator $x(x+h)$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

For $h \neq 0$:
$$\frac{f(x+h) - f(x)}{h} = \frac{\frac{1}{x+h} - \frac{1}{x}}{h} = \frac{\frac{x - (x+h)}{x(x+h)}}{h} = \frac{-h}{h \cdot x(x+h)} = -\frac{1}{x(x+h)}.$$
Taking the limit as $h \to 0$:
$$f'(x) = -\frac{1}{x^2}.$$
At $x = 2$: the point is $(2, \frac{1}{2})$ and the slope is $f'(2) = -\frac{1}{4}$. Using point-slope form:
$$y - \frac{1}{2} = -\frac{1}{4}(x - 2) \implies y = -\frac{1}{4}x + 1.$$

</details>

3. **(Stretch)** A ball is tossed straight up; its height in meters after $t$ seconds is $s(t) = 20t - 5t^2$. Use the limit definition to find its velocity function $v(t) = s'(t)$. At what exact time does the ball reach its highest point, and what is that maximum height?
<details>
<summary>Hint</summary>

Compute $s'(t)$ from the limit definition. At the exact top of its arc, the ball stops rising and is about to fall—so its instantaneous velocity $v(t)$ equals $0$!

</details>
<details>
<summary>Step-by-Step Solution</summary>

$$
\begin{aligned}
v(t) = s'(t) &= \lim_{h \to 0} \frac{[20(t+h) - 5(t+h)^2] - [20t - 5t^2]}{h} \\
&= \lim_{h \to 0} \frac{20t + 20h - 5t^2 - 10th - 5h^2 - 20t + 5t^2}{h} \\
&= \lim_{h \to 0} (20 - 10t - 5h) = 20 - 10t\text{ m/s}.
\end{aligned}
$$
Set $v(t) = 0$: $20 - 10t = 0 \implies t = 2\text{ seconds}$.
Plug $t = 2$ back into the height formula: $s(2) = 20(2) - 5(2)^2 = 40 - 20 = 20\text{ meters}$.

</details>

### Bridge Forward

Notice how tedious expanding $(x + h)^n$ would become for $x^{100}$ or $\sin(x^2)$! In Chapter 5.3 we turn our limit definition into a compact set of fast, intuitive differentiation rules that handle almost any function in seconds.

---

## Chapter 5.3: The Derivative Toolkit — Rules and Visual Proofs

### The Big Picture

Computing derivatives from the limit definition every single time would be like multiplying $47 \times 83$ by adding $47$ eighty-three times. Instead, mathematicians proved a small handful of master rules—each with a crisp visual reason *why* it works—so you can differentiate practically any formula on sight.

### Step-by-Step Exploration

#### 1. Linearity and the Power Rule

From basic limit properties, derivatives are **linear**:
- **Constant Rule:** $\frac{d}{dx}(c) = 0$ (a flat horizontal line has slope $0$).
- **Constant Multiple:** $\frac{d}{dx}[c \cdot f(x)] = c \cdot f'(x)$ (stretching a curve vertically by $c$ multiplies every slope by $c$).
- **Sum/Difference Rule:** $\frac{d}{dx}[f(x) \pm g(x)] = f'(x) \pm g'(x)$ (rates of change add up!).

**The Power Rule:** For any real exponent $n$ (on domains where both sides are defined),
$$\frac{d}{dx}(x^n) = n x^{n-1}.$$
Why does it work for every positive integer $n$? Pull out the **Binomial Theorem** from Volume 04!
$$(x + h)^n = x^n + \binom{n}{1} x^{n-1} h + \binom{n}{2} x^{n-2} h^2 + \dots + h^n.$$
Subtract $x^n$ and divide by $h$:
$$\frac{(x + h)^n - x^n}{h} = n x^{n-1} + \binom{n}{2} x^{n-2} h + \dots + h^{n-1}.$$
Every term after the first still carries at least one factor of $h$, so as $h \to 0$ they all vanish—leaving **$n x^{n-1}$**! (Check our earlier limit-definition answers: $\frac{d}{dx}(x^{1/2}) = \frac{1}{2}x^{-1/2} = \frac{1}{2\sqrt{x}}$ and $\frac{d}{dx}(x^{-1}) = -1\cdot x^{-2} = -\frac{1}{x^2}$—it works for fractional and negative powers too!)

#### 2. The Product Rule (Growing Rectangle Proof) and Quotient Rule

Wait: is $(f \cdot g)'$ equal to $f' \cdot g'$? **Test it!** Let $f(x) = x$ and $g(x) = x$. Then $(fg)' = (x^2)' = 2x$, whereas $f' \cdot g' = 1 \cdot 1 = 1 \neq 2x$!

To find the *true* rule, draw a rectangle with width $f(x)$ and height $g(x)$, so its area is $f(x)g(x)$. When $x$ nudges by $dx$, $f$ grows by $df$ and $g$ grows by $dg$:
```text
      |<----- f(x) ----->|<-df->|
    - +------------------+------+
   dg |    f(x) * dg     |df*dg |  <-- tiny corner vanishes!
    - +------------------+------+
      |                  |      |
 g(x) |    f(x) * g(x)   |g * df|
      |                  |      |
    - +------------------+------+
```
The total change in area is the top strip $f \cdot dg$ plus the right strip $g \cdot df$ plus the doubly-tiny corner $df \cdot dg$ (which vanishes faster than $dx$ when we divide by $dx$!). That immediately gives the **Product Rule**:
$$\frac{d}{dx}[f(x) g(x)] = f'(x) g(x) + f(x) g'(x).$$

From the Product Rule, we get the **Quotient Rule** for free! Let $q(x) = \frac{f(x)}{g(x)}$ (where $g(x) \neq 0$ and $f, g$ are differentiable). Multiply across so $f = q \cdot g$, and apply the Product Rule:
$$f' = q' g + q g' \implies q' g = f' - \frac{f}{g} g' = \frac{f' g - f g'}{g} \implies q' = \frac{f' g - f g'}{g^2}.$$
$$\frac{d}{dx}\left[\frac{f(x)}{g(x)}\right] = \frac{f'(x)g(x) - f(x)g'(x)}{[g(x)]^2}.$$

#### 3. The Chain Rule (Connected Gears Intuition)

How do you differentiate a **function inside a function**, like $y = (3x^2 + 1)^5$ or $y = \sin(x^2)$?
Picture three meshing gears $x$, $u$, and $y$:
- If gear $u$ spins $2$ times as fast as gear $x$ ($\frac{du}{dx} = 2$),
- and gear $y$ spins $3$ times as fast as gear $u$ ($\frac{dy}{du} = 3$),
- then gear $y$ spins $3 \times 2 = 6$ times as fast as gear $x$!

Rates of change **multiply** across compositions—that is the **Chain Rule**:
$$\frac{d}{dx}\big[f(g(x))\big] = f'(g(x)) \cdot g'(x), \qquad \text{or in Leibniz notation:} \qquad \frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx}.$$
Think: *"Derivative of the outside (leaving the inside untouched) $\times$ derivative of the inside!"*

**Worked Example 1 (Chain Rule):** Differentiate $y = (3x^2 + 1)^5$.
- Outside function: $u^5$ (derivative $5u^4$). Inside function: $u = 3x^2 + 1$ (derivative $6x$).
- Multiply: $\frac{dy}{dx} = 5(3x^2 + 1)^4 \cdot (6x) = 30x(3x^2 + 1)^4$.

#### 4. Trigonometric, Exponential, and Logarithmic Derivatives

**Sine and Cosine (Why Radians Are Mandatory!):**
Put a point $P = (\cos\theta, \sin\theta)$ on the unit circle (radius $1$). Nudge the angle forward by a tiny **radian** amount $d\theta$:
- By definition of radians (Volume 03), the tiny arc length moved along the circle equals $r \cdot d\theta = 1 \cdot d\theta = d\theta$!
- Because the circle's tangent is perpendicular to the radius vector $(\cos\theta, \sin\theta)$, the tiny step vector of length $d\theta$ points in the perpendicular direction $(-\sin\theta, \cos\theta)$:
  - Horizontal shift: $d(\cos\theta) \approx -\sin\theta\, d\theta$.
  - Vertical shift: $d(\sin\theta) \approx +\cos\theta\, d\theta$.

Dividing by $d\theta$ gives two jewel-like formulas (valid **only in radians**!):
$$\frac{d}{dx}(\sin x) = \cos x, \qquad \frac{d}{dx}(\cos x) = -\sin x.$$
*(In degrees, the arc length is $\frac{\pi}{180}d\theta$, cluttering every trig derivative with an ugly $\frac{\pi}{180}$ factor!)*
Using the Quotient Rule on $\tan x = \frac{\sin x}{\cos x}$ immediately yields:
$$\frac{d}{dx}(\tan x) = \frac{(\cos x)(\cos x) - (\sin x)(-\sin x)}{\cos^2 x} = \frac{\cos^2 x + \sin^2 x}{\cos^2 x} = \frac{1}{\cos^2 x} = \sec^2 x.$$

**Exponentials ($e^x$) and Natural Logarithms ($\ln x$):**
Look at the limit definition for any exponential $a^x$ ($a > 0$):
$$\frac{d}{dx}(a^x) = \lim_{h \to 0} \frac{a^{x+h} - a^x}{h} = a^x \cdot \left(\lim_{h \to 0} \frac{a^h - 1}{h}\right).$$
Notice that the factor in parentheses is simply the **slope of $a^x$ at $x = 0$**! Every exponential function's derivative is **proportional to itself**! For $2^x$, the slope at $0$ is $\approx 0.693$; for $3^x$, it is $\approx 1.099$. Somewhere between $2$ and $3$, there is ONE special base whose slope at $x = 0$ is **exact $1$**. That magic base is **$e \approx 2.71828\dots$**! Therefore:
$$\frac{d}{dx}(e^x) = e^x.$$
$e^x$ is its own derivative—its height equals its slope at every single point!

And what about its inverse, $\ln x$ (for $x > 0$)? Start from the identity $e^{\ln x} = x$, differentiate both sides with respect to $x$ using the Chain Rule on the left:
$$e^{\ln x} \cdot \frac{d}{dx}(\ln x) = 1 \implies x \cdot \frac{d}{dx}(\ln x) = 1 \implies \frac{d}{dx}(\ln x) = \frac{1}{x}.$$
A two-line miracle! (And for general base $a > 0$, writing $a^x = e^{x\ln a}$ and applying the Chain Rule gives $\frac{d}{dx}(a^x) = (\ln a)\, a^x$.)

### Watch Out: Common Traps

1. **Forgetting the minus sign in $(\cos x)' = -\sin x$** and the minus sign in the Quotient Rule numerator ($f'g - fg'$, NOT $f'g + fg'$). Remember: at $x = 0^+$, $\cos x$ starts at $1$ and goes *downhill*, so its slope must be negative!
2. **Forgetting the Chain Rule "tail" $g'(x)$.** The derivative of $\sin(x^2)$ is $2x\cos(x^2)$, NOT $\cos(x^2)$. The derivative of $e^{3x}$ is $3e^{3x}$, NOT $e^{3x}$.
3. **Mixing up Power Rule ($x^n$) and Exponential Rule ($a^x$).** $\frac{d}{dx}(x^e) = e x^{e-1}$ (variable base, constant exponent), whereas $\frac{d}{dx}(e^x) = e^x$ (constant base, variable exponent)!

### Try It Yourself

1. **(Warm-up)** Differentiate $f(x) = 4x^3 - 5x + 7 + \frac{2}{x^2}$.
<details>
<summary>Hint</summary>

Rewrite $\frac{2}{x^2}$ as $2x^{-2}$ and apply the Power Rule and Linearity term by term.

</details>
<details>
<summary>Step-by-Step Solution</summary>

Write $f(x) = 4x^3 - 5x + 7 + 2x^{-2}$. Differentiate each term:
$$f'(x) = 12x^2 - 5 + 0 + 2(-2)x^{-3} = 12x^2 - 5 - \frac{4}{x^3}.$$

</details>

2. **(Core)** Differentiate (a) $g(x) = x^2 \sin x$ and (b) $h(x) = \frac{e^x}{x + 1}$.
<details>
<summary>Hint</summary>

Use the Product Rule for (a) and the Quotient Rule for (b).

</details>
<details>
<summary>Step-by-Step Solution</summary>

- **(a)** Product Rule with $u = x^2$ ($u' = 2x$) and $v = \sin x$ ($v' = \cos x$):
  $$g'(x) = (2x)\sin x + x^2(\cos x) = 2x\sin x + x^2\cos x.$$
- **(b)** Quotient Rule with top $u = e^x$ ($u' = e^x$) and bottom $v = x + 1$ ($v' = 1$):
  $$h'(x) = \frac{e^x(x + 1) - e^x(1)}{(x + 1)^2} = \frac{x e^x}{(x + 1)^2}.$$

</details>

3. **(Stretch)** Differentiate $y = \ln\big(\cos(3x)\big)$ (on an interval where $\cos(3x) > 0$). Notice this is a **triple** composition!
<details>
<summary>Hint</summary>

Peel the onion from outside to inside: $\ln(\,\cdot\,) \to \cos(\,\cdot\,) \to 3x$. Multiply all three derivatives together!

</details>
<details>
<summary>Step-by-Step Solution</summary>

Apply the Chain Rule layer by layer:
1. Derivative of $\ln(u)$ is $\frac{1}{u}$, giving $\frac{1}{\cos(3x)}$.
2. Derivative of $\cos(w)$ is $-\sin(w)$, giving $-\sin(3x)$.
3. Derivative of $3x$ is $3$.

Multiply all three factors:
$$\frac{dy}{dx} = \frac{1}{\cos(3x)} \cdot \big(-\sin(3x)\big) \cdot 3 = -3\frac{\sin(3x)}{\cos(3x)} = -3\tan(3x).$$

</details>

### Bridge Forward

With the complete derivative toolkit in hand, we are ready to solve real-world design puzzles, map curves, track moving systems, and hunt down equations' roots in Chapter 5.4—and later extend derivatives to 3D mountainsides in **Volume 08**!

---

## Chapter 5.4: Calculus in Action — Optimization, Curve Sketching, Related Rates & Newton's Method

### The Big Picture

Why did Isaac Newton and Gottfried Leibniz invent calculus? Not just to compute slopes for fun, but to solve real questions: *What shape of tin can holds the most soup using the least metal? How fast is a shadow lengthening? Where does a complex equation equal zero?* Derivatives turn all four of these into clean, systematic procedures.

### Step-by-Step Exploration

#### 1. Optimization (Finding Peaks and Valleys)

Picture hiking along a smooth rollercoaster track $y = f(x)$. At the very top of a hill (a **local maximum**) or the very bottom of a valley (a **local minimum**), the ground is momentarily **horizontal**—meaning **$f'(c) = 0$**! (We call points where $f'(c) = 0$ or $f'(c)$ does not exist **critical points**.)

To tell a hilltop from a valley, check the **second derivative** $f''(x) = \frac{d}{dx}[f'(x)]$ (the rate of change of the slope, measuring **concavity**):
- **$f''(c) > 0$:** Slope is increasing (curve bends upward like a cup $\cup$ — **concave up**) $\implies$ local **minimum**!
- **$f''(c) < 0$:** Slope is decreasing (curve bends downward like an arch $\cap$ — **concave down**) $\implies$ local **maximum**!

**Worked Example 1 (Fencing a River Garden):**
*You have $100\text{ m}$ of fencing to enclose a rectangular garden along a straight river (no fence is needed along the river side). What dimensions maximize the garden's area?*
```text
   ~~~~~~~~~~~~~ RIVER ~~~~~~~~~~~~~
        |                     |
      y |        Area         | y
        |                     |
        +---------------------+
                   x
```
1. **Constraint:** $x + 2y = 100 \implies x = 100 - 2y$ (with $0 \le y \le 50$).
2. **Objective function to maximize:**
   $$A(y) = x \cdot y = (100 - 2y)y = 100y - 2y^2.$$
3. **Differentiate and set to $0$:**
   $$A'(y) = 100 - 4y = 0 \implies y = 25\text{ m}.$$
4. **Verify it is a maximum:** $A''(y) = -4 < 0$ (concave down everywhere!), and endpoints $y = 0, 50$ give area $0$.
5. **Answer:** $y = 25\text{ m}$ and $x = 100 - 2(25) = 50\text{ m}$, giving maximum area $A = 50 \times 25 = 1{,}250\text{ m}^2$.

#### 2. Curve Sketching Using $f'$ and $f''$

First and second derivatives act like X-ray vision for any graph:
- $f'(x) > 0$: graph rises (increasing); $f'(x) < 0$: graph falls (decreasing).
- $f''(x) > 0$: concave up ($\cup$); $f''(x) < 0$: concave down ($\cap$). A point where concavity switches is an **inflection point**.

**Worked Example 2 (Sketching $f(x) = x^3 - 3x$):**
- $f'(x) = 3x^2 - 3 = 3(x - 1)(x + 1) = 0$ at $x = -1$ and $x = 1$.
  - For $x < -1$: $f' > 0$ (rising).
  - For $-1 < x < 1$: $f' < 0$ (falling).
  - For $x > 1$: $f' > 0$ (rising).
- $f''(x) = 6x = 0$ at $x = 0$ (inflection point at $(0, 0)$!).
  - At $x = -1$: $f''(-1) = -6 < 0 \implies$ **local maximum** at $(-1, 2)$.
  - At $x = 1$: $f''(1) = +6 > 0 \implies$ **local minimum** at $(1, -2)$.
- Putting all clues together reveals an exact S-shaped cubic climbing to $(-1, 2)$, sweeping through $(0, 0)$ to a valley at $(1, -2)$, and rising forever!

#### 3. Related Rates

When two changing quantities are tied together by a geometric formula (like Pythagoras' theorem or circle area), differentiating both sides **with respect to time $t$** via the Chain Rule links their speeds!

**Worked Example 3 (The Sliding Ladder):**
*A $10\text{ ft}$ ladder leans against a vertical wall. The bottom of the ladder is pulled away from the wall at $2\text{ ft/s}$. How fast is the top of the ladder sliding down the wall at the exact moment the bottom is $6\text{ ft}$ from the wall?*
1. **Link variables:** Let $x(t)$ be the distance of the base from the wall and $y(t)$ the height of the top. At every instant:
   $$x^2 + y^2 = 10^2 = 100.$$
2. **Differentiate both sides with respect to time $t$** (using the Chain Rule on BOTH $x^2$ and $y^2$!):
   $$2x \frac{dx}{dt} + 2y \frac{dy}{dt} = 0 \implies x \frac{dx}{dt} + y \frac{dy}{dt} = 0.$$
3. **Plug in the snapshot values** (ONLY *after* differentiating!): When $x = 6$, $6^2 + y^2 = 100 \implies y = 8\text{ ft}$, and $\frac{dx}{dt} = +2\text{ ft/s}$.
   $$6(2) + 8\frac{dy}{dt} = 0 \implies 8\frac{dy}{dt} = -12 \implies \frac{dy}{dt} = -\frac{3}{2} = -1.5\text{ ft/s}.$$
The minus sign tells us the top is sliding **downward** at $1.5\text{ ft/s}$!

#### 4. Newton's Method (Chasing Roots with Tangent Lines)

Most equations—like $x^3 + x - 1 = 0$ or $\cos x = x$—have no tidy algebraic formula like the quadratic formula. Newton's brilliant idea: start with a rough guess $x_0$, draw the **tangent line** to $y = f(x)$ at $(x_0, f(x_0))$, and follow that straight line straight down to where it crosses the $x$-axis! Call that crossing $x_1$, and repeat!

```text
  y
  |               * (x0, f(x0))
  |             / |
  |            /  |  tangent line: y - f(x0) = f'(x0)(x - x0)
  |           /   |
--+---*------*----+-----> x
    root    x1    x0
```

Setting $y = 0$ in the tangent line equation $0 - f(x_n) = f'(x_n)(x_{n+1} - x_n)$ and solving for $x_{n+1}$ gives **Newton's Method**:
$$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)} \qquad \big(f'(x_n) \neq 0\big).$$

**Worked Example 4 (Computing $\sqrt{2}$ by Hand!):**
To approximate $\sqrt{2}$, solve $f(x) = x^2 - 2 = 0$, where $f'(x) = 2x$:
$$x_{n+1} = x_n - \frac{x_n^2 - 2}{2x_n} = \frac{1}{2}\left(x_n + \frac{2}{x_n}\right).$$
Start from the rough guess $x_0 = 1$:
- $x_1 = \frac{1}{2}(1 + 2) = 1.5$
- $x_2 = \frac{1}{2}(1.5 + \frac{2}{1.5}) = \frac{17}{12} \approx 1.416667$
- $x_3 = \frac{1}{2}\left(\frac{17}{12} + \frac{24}{17}\right) = \frac{577}{408} \approx 1.4142157$

Compare to the true $\sqrt{2} = 1.41421356\dots$ — in just **three** iterations, Newton's method already nailed five decimal places! Every step roughly *doubles* the number of accurate digits.

### Watch Out: Common Traps

1. **Assuming $f'(c) = 0$ guarantees a max or min.** For $f(x) = x^3$, $f'(0) = 0$, yet $x = 0$ is neither a peak nor a valley—it is a flat saddle (inflection point) where the curve pauses and keeps climbing! Always verify with the First or Second Derivative Test, and remember to check interval **endpoints** for global maxima/minima!
2. **Plugging in the snapshot numbers BEFORE differentiating in Related Rates.** In the ladder problem, if you plug $x = 6$ into $x^2 + y^2 = 100$ first, you freeze the ladder into a static constant and get $0 = 0$! Differentiate the *general relationship* first, then substitute the snapshot.
3. **Starting Newton's Method near a flat spot ($f'(x_n) \approx 0$).** A nearly horizontal tangent shoots off miles away from the root, so pick an initial guess reasonably close to the crossing.

### Try It Yourself

1. **(Warm-up)** Find all critical points of $f(x) = x^2 - 6x + 11$ and classify each as a local maximum, local minimum, or neither.
<details>
<summary>Hint</summary>

Compute $f'(x)$, set it equal to $0$, and check the sign of $f''(x)$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

- $f'(x) = 2x - 6 = 0 \implies x = 3$.
- $f''(x) = 2 > 0$ (concave up everywhere).
- Therefore $(3, f(3)) = (3, 2)$ is a local (and global) **minimum**.

</details>

2. **(Core — Optimization)** Among all rectangles with a fixed perimeter of $40\text{ cm}$, prove using calculus that the **square** has the largest possible area.
<details>
<summary>Hint</summary>

Write $2x + 2y = 40$, solve for $y$, express $A(x) = xy$, and maximize $A(x)$ on $[0, 20]$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

From $2x + 2y = 40$, we get $y = 20 - x$ (with $0 \le x \le 20$).
The area is:
$$A(x) = x(20 - x) = 20x - x^2.$$
Differentiate: $A'(x) = 20 - 2x = 0 \implies x = 10\text{ cm}$.
Since $A''(x) = -2 < 0$ (and $A(0) = A(20) = 0$), $x = 10\text{ cm}$ gives the global maximum, with $y = 20 - 10 = 10\text{ cm}$ (a $10 \times 10$ square of area $100\text{ cm}^2$).

</details>

3. **(Core — Related Rates)** A stone dropped into a pond creates a circular ripple whose radius grows at a steady $3\text{ cm/s}$. How fast is the **area** of the circle increasing at the moment the radius is $10\text{ cm}$?
<details>
<summary>Hint</summary>

Differentiate $A = \pi r^2$ with respect to time $t$ using the Chain Rule, then plug in $r = 10$ and $\frac{dr}{dt} = 3$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

Start from $A = \pi r^2$. Differentiating both sides with respect to $t$:
$$\frac{dA}{dt} = 2\pi r \frac{dr}{dt}.$$
Plug in $r = 10\text{ cm}$ and $\frac{dr}{dt} = 3\text{ cm/s}$:
$$\frac{dA}{dt} = 2\pi (10)(3) = 60\pi \approx 188.5\text{ cm}^2/\text{s}.$$
*(Notice the nice geometry: the rate of area growth equals circumference $2\pi r$ times outward radial speed!)*

</details>

4. **(Stretch — Newton's Method)** Perform two iterations of Newton's Method starting from $x_0 = 1$ to approximate the positive root of $f(x) = x^3 - 2 = 0$ (that is, $\sqrt[3]{2}$).
<details>
<summary>Hint</summary>

Here $f(x) = x^3 - 2$ and $f'(x) = 3x^2$, so $x_{n+1} = x_n - \frac{x_n^3 - 2}{3x_n^2}$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

Start with $x_0 = 1$:
- **Step 1:** $f(1) = 1 - 2 = -1$, $f'(1) = 3(1)^2 = 3$.
  $$x_1 = 1 - \frac{-1}{3} = \frac{4}{3} \approx 1.3333.$$
- **Step 2:** $f\!\left(\frac{4}{3}\right) = \frac{64}{27} - 2 = \frac{10}{27}$, and $f'\!\left(\frac{4}{3}\right) = 3 \cdot \frac{16}{9} = \frac{16}{3}$.
  $$x_2 = \frac{4}{3} - \frac{10/27}{16/3} = \frac{4}{3} - \frac{10}{144} = \frac{4}{3} - \frac{5}{72} = \frac{96 - 5}{72} = \frac{91}{72} \approx 1.2639.$$
Compare to the exact value $\sqrt[3]{2} \approx 1.2599$ — already within $0.004$ after two steps!

</details>

### Bridge Forward

Optimization in one variable generalizes to **Gradient Descent** in millions of variables—the exact engine that trains modern AI neural networks, which you will meet through **Volume 06 (Linear Algebra)** and **Volume 08 (Multivariable Calculus)**!

---

## Chapter 5.5: Integration & The Fundamental Theorem of Calculus

### The Big Picture

Now set derivatives aside for a moment and look at a totally different ancient problem: **finding the exact area under a curved graph**, like the region beneath $y = x^2$ from $x = 0$ to $x = 1$. No ruler or triangle formula handles a curved roof!

Why do physicists care about area under a curve? Suppose a car travels at a changing velocity $v(t)$. If velocity were constant ($60\text{ mph}$ for $2$ hours), distance would be a rectangle: $\text{height} \times \text{width} = 60 \times 2 = 120$ miles. When velocity changes smoothly, **total distance traveled is the area under the velocity-time graph!**

Wait a second. Velocity is the *derivative* of position—and position is the *area* under velocity?! Hold onto your seat: you are about to witness the crown jewel of calculus.

### Step-by-Step Exploration

#### 1. Riemann Sums: Slicing Area into Thin Rectangles

To measure the area under a continuous curve $y = f(x)$ from $x = a$ to $x = b$, slice the interval $[a, b]$ into $n$ skinny subintervals of equal width $\Delta x = \frac{b - a}{n}$. Over each slice, build a thin rectangle whose height is $f(x_i^*)$ for a sample point $x_i^*$ in that slice:

```text
  y
  |                     ___  y = f(x)
  |                ___ |   |
  |           ___ |   ||   |
  |      ___ |   ||   ||   |
  | ___ |   ||   ||   ||   |
  +|___||___||___||___||___|---> x
   a                        b
       width of each slice = Δx = (b - a)/n
```

Summing the areas of all $n$ rectangles gives a **Riemann sum**:
$$\sum_{i=1}^{n} f(x_i^*) \, \Delta x.$$
As we slice finer and finer ($n \to \infty$, so $\Delta x \to 0$), the jagged stair-step errors melt away and the sum converges to the **definite integral**:
$$\int_{a}^{b} f(x)\, dx = \lim_{n \to \infty} \sum_{i=1}^{n} f(x_i^*) \, \Delta x.$$

**Symbol Decoder:**
| Symbol | Meaning |
| :--- | :--- |
| $\int_a^b$ | An elongated **"S"** (for **Sum**, invented by Leibniz!) from lower limit $a$ to upper limit $b$. |
| $f(x)$ | The **integrand** (height of each thin rectangle). |
| $dx$ | Represents the infinitely thin rectangle width $\Delta x$ in the limit (and names the integration variable). |

*(Important convention: when $f(x)$ dips **below** the $x$-axis, its rectangle heights $f(x)$ are negative, so the definite integral computes **net signed area** = area above $x$-axis minus area below $x$-axis!)*

**Worked Example 1 (Exact Riemann Sum for $\int_0^1 x^2\, dx$):**
Slice $[0, 1]$ into $n$ equal pieces of width $\Delta x = \frac{1}{n}$, using right endpoints $x_i = \frac{i}{n}$ for $i = 1, 2, \dots, n$:
$$\text{Sum}_n = \sum_{i=1}^{n} \left(\frac{i}{n}\right)^2 \cdot \frac{1}{n} = \frac{1}{n^3} \sum_{i=1}^{n} i^2.$$
Using the known sum-of-squares formula $\sum_{i=1}^{n} i^2 = \frac{n(n+1)(2n+1)}{6}$ (which can be proved by induction just like Chapter 4.2!):
$$\text{Sum}_n = \frac{n(n+1)(2n+1)}{6n^3} = \frac{2n^3 + 3n^2 + n}{6n^3} = \frac{1}{3} + \frac{1}{2n} + \frac{1}{6n^2}.$$
Let $n \to \infty$: both $\frac{1}{2n}$ and $\frac{1}{6n^2}$ vanish to $0$, leaving:
$$\int_{0}^{1} x^2\, dx = \frac{1}{3}!$$

#### 2. The Fundamental Theorem of Calculus (The Grand Bridge!)

Computing Riemann sums by hand is brutal—what if we wanted $\int_0^{\pi} \sin x\, dx$? Here is the thunderbolt discovery that unites all of calculus.

Fix a starting line $a$ and define the **area-so-far function** $A(x)$ as the area under a continuous curve $y = f(t)$ from $a$ up to a movable right wall $x$:
$$A(x) = \int_{a}^{x} f(t)\, dt.$$
Now ask: **how fast is the accumulated area $A(x)$ growing as we slide the right wall $x$ forward by a tiny nudge $h$?**

```text
  y
  |               ____
  |          ____/    |<-|  <-- thin sliver added when x moves to x+h!
  |     ____/    |    |  |      width = h, height ≈ f(x)
  | ___/  A(x)   |    |  |      so ΔA ≈ f(x) * h !
  +|-------------+----+--+---> t
   a             x   x+h
```

Look at that added sliver: its area $A(x + h) - A(x)$ is virtually a tiny rectangle of width $h$ and height $f(x)$! Divide by $h$ and let $h \to 0$:
$$A'(x) = \lim_{h \to 0} \frac{A(x + h) - A(x)}{h} = f(x)!$$

That is **Part 1 of the Fundamental Theorem of Calculus (FTC)**:
> **FTC Part 1:** If $f$ is continuous on $[a, b]$ and $A(x) = \int_a^x f(t)\, dt$, then $A'(x) = f(x)$.
> *In plain English: the rate at which area accumulates equals the current height of the curve! Differentiation undoes integration!*

Now watch **Part 2** drop out in three lines! Suppose $F(x)$ is **any antiderivative** of $f(x)$—meaning $F'(x) = f(x)$.
1. Since $A'(x) = f(x)$ and $F'(x) = f(x)$, the difference $A(x) - F(x)$ has derivative $0$ everywhere, so it must be a constant $C$: $A(x) = F(x) + C$.
2. Plug in $x = a$: the area from $a$ to $a$ is $A(a) = 0$, so $0 = F(a) + C \implies C = -F(a)$.
3. Plug in $x = b$:

> **FTC Part 2 (Evaluation Theorem):** If $f$ is continuous on $[a, b]$ and $F'(x) = f(x)$, then
> $$\int_{a}^{b} f(x)\, dx = F(b) - F(a) = \Big[F(x)\Big]_{a}^{b}.$$

**Test it on $\int_0^1 x^2\, dx$!** What function has derivative $x^2$? $F(x) = \frac{x^3}{3}$!
$$\int_{0}^{1} x^2\, dx = \left[\frac{x^3}{3}\right]_{0}^{1} = \frac{1^3}{3} - \frac{0^3}{3} = \frac{1}{3}.$$
Two seconds instead of a page of algebra!

**Worked Example 2 (Area under one arch of $\sin x$):**
What is the exact area under one hump of $y = \sin x$ from $x = 0$ to $x = \pi$?
Since $\frac{d}{dx}(-\cos x) = \sin x$, an antiderivative is $F(x) = -\cos x$:
$$\int_{0}^{\pi} \sin x\, dx = \big[-\cos x\big]_{0}^{\pi} = (-\cos \pi) - (-\cos 0) = -(-1) - (-1) = 1 + 1 = 2.$$
An exact integer—$2$!

#### 3. Indefinite Integrals and the "+ C"

When we write $\int f(x)\, dx$ *without* limits $a$ and $b$, we mean the family of **all antiderivatives** of $f(x)$ (called the **indefinite integral**). Because the derivative of any constant is $0$, if $F'(x) = f(x)$, then $(F(x) + C)' = f(x)$ too:
$$\int x^n\, dx = \frac{x^{n+1}}{n + 1} + C \quad (n \neq -1), \qquad \int \frac{1}{x}\, dx = \ln|x| + C \quad (x \neq 0).$$
*(Why the absolute value $|x|$ in $\ln|x|$? Because for $x < 0$, $\frac{d}{dx}\ln(-x) = \frac{1}{-x}\cdot(-1) = \frac{1}{x}$ as well!)*

### Watch Out: Common Traps

1. **Confusing net signed area with total unsigned area.** Check $\int_{0}^{2\pi} \sin x\, dx = [-\cos x]_0^{2\pi} = (-1) - (-1) = 0$! The positive hump ($+2$) and negative valley ($-2$) cancel out to $0$. If a problem asks for **total geometric area**, integrate $|f(x)|$ by splitting where $f(x)$ crosses zero.
2. **Using FTC Part 2 across a vertical asymptote!** If you blindly compute $\int_{-1}^{1} \frac{1}{x^2}\, dx = \left[-\frac{1}{x}\right]_{-1}^{1} = -1 - 1 = -2$, notice the absurdity: $\frac{1}{x^2}$ is strictly **positive**, so its area cannot be $-2$! FTC Part 2 requires $f$ to be continuous on $[a, b]$, and $\frac{1}{x^2}$ blows up at $x = 0$ (the true integral is $+\infty$).
3. **Forgetting $+ C$ on indefinite integrals.** Adding $+C$ may feel picky now, but in physics and differential equations (Volume 08), $C$ encodes the starting position or temperature of a system!

### Try It Yourself

1. **(Warm-up)** Compute the indefinite integral $\int (6x^2 - 4x + e^x)\, dx$.
<details>
<summary>Hint</summary>

Integrate term by term using the reverse Power Rule and the fact that $e^x$ is its own antiderivative. Don't forget $+C$!

</details>
<details>
<summary>Step-by-Step Solution</summary>

$$\int (6x^2 - 4x + e^x)\, dx = 6\cdot\frac{x^3}{3} - 4\cdot\frac{x^2}{2} + e^x + C = 2x^3 - 2x^2 + e^x + C.$$
Quick check by differentiating: $(2x^3 - 2x^2 + e^x + C)' = 6x^2 - 4x + e^x$. Matches!

</details>

2. **(Core)** Evaluate the definite integral $\int_{1}^{4} \left(3\sqrt{x} + \frac{2}{x}\right) dx$.
<details>
<summary>Hint</summary>

Rewrite $\sqrt{x} = x^{1/2}$ before finding its antiderivative, and recall $\int \frac{1}{x}\, dx = \ln|x|$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

An antiderivative of $3x^{1/2}$ is $3 \cdot \frac{x^{3/2}}{3/2} = 2x^{3/2}$. An antiderivative of $\frac{2}{x}$ is $2\ln|x|$. By FTC Part 2:
$$
\begin{aligned}
\int_{1}^{4} \left(3x^{1/2} + \frac{2}{x}\right) dx &= \Big[2x^{3/2} + 2\ln x\Big]_{1}^{4} \\
&= \big(2(4^{3/2}) + 2\ln 4\big) - \big(2(1^{3/2}) + 2\ln 1\big) \\
&= (2 \cdot 8 + 2\ln 4) - (2 + 0) = 14 + 2\ln 4 = 14 + 4\ln 2.
\end{aligned}
$$

</details>

3. **(Stretch)** Without trying to find an antiderivative of $e^{-t^2}$ (in fact, no elementary antiderivative exists!), use FTC Part 1 and the Chain Rule to find:
$$\frac{d}{dx} \int_{0}^{x^2} e^{-t^2}\, dt.$$
<details>
<summary>Hint</summary>

Let $A(u) = \int_0^u e^{-t^2}\, dt$. By FTC Part 1, $A'(u) = e^{-u^2}$. Now apply the Chain Rule to $A(x^2)$!

</details>
<details>
<summary>Step-by-Step Solution</summary>

Let $A(u) = \int_0^u e^{-t^2}\, dt$. Since $e^{-t^2}$ is continuous everywhere, FTC Part 1 says $A'(u) = e^{-u^2}$.
We want $\frac{d}{dx}[A(x^2)]$. By the Chain Rule:
$$\frac{d}{dx}\big[A(x^2)\big] = A'(x^2) \cdot \frac{d}{dx}(x^2) = e^{-(x^2)^2} \cdot (2x) = 2x e^{-x^4}.$$

</details>

### Bridge Forward

Notice the surprise in Exercise 3: $e^{-t^2}$ is the famous **bell curve** of **Volume 07 (Probability)**, and you will learn how to integrate it over $(-\infty, \infty)$ using 2D polar coordinates in **Volume 08 (Multivariable Calculus)**! First, let us build practical integration methods in Chapter 5.6.

---

## Chapter 5.6: Integration Techniques and Improper Integrals

### The Big Picture

Differentiation is a mechanical craft—follow the rules and you always finish. Integration is more like detective work: we are running differentiation *backwards*, so every differentiation rule inspires a corresponding reverse technique. And what if an area stretches all the way to infinity? Limits step back in to tame infinite regions too!

### Step-by-Step Exploration

#### 1. $u$-Substitution (The Chain Rule in Reverse)

Recall the Chain Rule: $\frac{d}{dx}[F(g(x))] = F'(g(x))\, g'(x)$. Reading that backwards:
$$\int f(g(x))\, g'(x)\, dx = \int f(u)\, du \qquad \text{where } u = g(x) \text{ and } du = g'(x)\, dx.$$
Look for an "inside" expression $u = g(x)$ whose derivative $g'(x)$ (up to a constant factor) also appears multiplying the integrand!

**Worked Example 1 (Indefinite):** Compute $\int 2x \cos(x^2)\, dx$.
- Spot the inside piece $u = x^2$. Its differential is $du = 2x\, dx$—sitting right there!
- Substitute: $\int \cos(u)\, du = \sin(u) + C = \sin(x^2) + C$.

**Worked Example 2 (Definite — Changing the Limits!):** Compute $\int_{0}^{1} x(x^2 + 1)^3\, dx$.
- Let $u = x^2 + 1$. Then $du = 2x\, dx \implies x\, dx = \frac{1}{2}\, du$.
- **Update the limits** from $x$-values to $u$-values so you never even have to substitute back!
  - When $x = 0$: $u = 0^2 + 1 = 1$.
  - When $x = 1$: $u = 1^2 + 1 = 2$.
- Evaluate in $u$:
  $$\int_{0}^{1} x(x^2 + 1)^3\, dx = \frac{1}{2} \int_{1}^{2} u^3\, du = \frac{1}{2} \left[\frac{u^4}{4}\right]_{1}^{2} = \frac{1}{8}(2^4 - 1^4) = \frac{15}{8}.$$

#### 2. Integration by Parts (The Product Rule in Reverse)

Start with the Product Rule $(uv)' = u'v + uv'$, integrate both sides, and rearrange:
$$\int u\, dv = u v - \int v\, du.$$
The strategy: pick $u$ to be the factor that becomes **simpler** when differentiated, and $dv$ to be the factor you can easily integrate!

**Worked Example 3:** Compute $\int x e^x\, dx$.
- Choose $u = x$ (so $du = dx$ — simpler!) and $dv = e^x\, dx$ (so $v = e^x$).
- Apply $\int u\, dv = uv - \int v\, du$:
  $$\int x e^x\, dx = x e^x - \int e^x\, dx = x e^x - e^x + C = (x - 1)e^x + C.$$
Check by differentiating: $(x - 1)e^x + 1 \cdot e^x = x e^x$. Exact!

**Worked Example 4 (A Clever Surprise — $\int \ln x\, dx$):**
There is no obvious product—so invent one by writing $\ln x \cdot 1$!
- Choose $u = \ln x$ (so $du = \frac{1}{x}\, dx$) and $dv = 1\, dx$ (so $v = x$).
- Apply the formula:
  $$\int \ln x\, dx = x\ln x - \int x \cdot \frac{1}{x}\, dx = x\ln x - \int 1\, dx = x\ln x - x + C.$$

#### 3. Partial Fractions Intuition

You know how to combine two simple fractions: $\frac{1}{x-1} - \frac{1}{x+1} = \frac{2}{x^2 - 1}$. **Partial fractions** runs that algebra in reverse to break an intimidating rational function into tiny pieces whose antiderivatives are easy logarithms!

**Worked Example 5:** Compute $\int \frac{1}{x^2 - 1}\, dx$.
1. Factor the denominator: $x^2 - 1 = (x - 1)(x + 1)$.
2. Split into unknown constants $A$ and $B$:
   $$\frac{1}{(x - 1)(x + 1)} = \frac{A}{x - 1} + \frac{B}{x + 1}.$$
3. Multiply both sides by $(x - 1)(x + 1)$: $1 = A(x + 1) + B(x - 1)$.
   - Plug $x = 1$: $1 = 2A \implies A = \frac{1}{2}$.
   - Plug $x = -1$: $1 = -2B \implies B = -\frac{1}{2}$.
4. Integrate each easy piece:
   $$\int \frac{1}{x^2 - 1}\, dx = \frac{1}{2}\int \frac{dx}{x - 1} - \frac{1}{2}\int \frac{dx}{x + 1} = \frac{1}{2}\ln|x - 1| - \frac{1}{2}\ln|x + 1| + C = \frac{1}{2}\ln\left|\frac{x - 1}{x + 1}\right| + C.$$

#### 4. Improper Integrals: Can an Infinite Shape Have Finite Area?

Look at the curve $y = \frac{1}{x^2}$ stretching out forever from $x = 1$ to $+\infty$. Its tail never touches the $x$-axis—so it is infinitely long! Does it trap infinite area or finite area?

We define an **improper integral** with an infinite bound by integrating up to a finite wall $b$, then taking the limit as $b \to \infty$:
$$\int_{1}^{\infty} \frac{1}{x^2}\, dx = \lim_{b \to \infty} \int_{1}^{b} x^{-2}\, dx = \lim_{b \to \infty} \left[-\frac{1}{x}\right]_{1}^{b} = \lim_{b \to \infty} \left(-\frac{1}{b} + 1\right) = 1!$$
An **infinitely long** region with exact area **$1$**! We say this integral **converges** to $1$.

Now compare that with $y = \frac{1}{x}$, which looks almost identical:
$$\int_{1}^{\infty} \frac{1}{x}\, dx = \lim_{b \to \infty} \int_{1}^{b} \frac{1}{x}\, dx = \lim_{b \to \infty} \big[\ln x\big]_{1}^{b} = \lim_{b \to \infty} (\ln b - 0) = +\infty.$$
Because $\ln b$ creeps upward forever without bound, $\int_1^\infty \frac{1}{x}\, dx$ **diverges**! Even though $\frac{1}{x} \to 0$, it simply does not shrink *fast enough* to trap finite area.

Improper integrals also handle vertical asymptotes at an endpoint! For instance, $\frac{1}{\sqrt{x}}$ shoots to $+\infty$ at $x = 0$, yet:
$$\int_{0}^{1} \frac{1}{\sqrt{x}}\, dx = \lim_{a \to 0^+} \int_{a}^{1} x^{-1/2}\, dx = \lim_{a \to 0^+} \big[2\sqrt{x}\big]_{a}^{1} = \lim_{a \to 0^+} (2 - 2\sqrt{a}) = 2.$$

### Watch Out: Common Traps

1. **Forgetting to change the limits (or forgetting to switch back to $x$) in definite $u$-substitution.** Writing $\int_0^1 u^3\, du$ when $u = x^2 + 1$ mixes $x$-bounds with a $u$-variable—either convert the bounds to $u$-values ($1$ to $2$) OR finish the indefinite integral in $x$ first, then plug in $0$ and $1$.
2. **Choosing $u$ and $dv$ backwards in Integration by Parts.** For $\int x e^x\, dx$, picking $u = e^x$ and $dv = x\, dx$ leads to $\frac{1}{2}x^2 e^x - \int \frac{1}{2}x^2 e^x\, dx$—making the integral *worse*! If the new integral gets uglier, swap your choice of $u$ and $dv$.
3. **Assuming $\lim_{x \to \infty} f(x) = 0$ implies $\int_1^\infty f(x)\, dx$ converges.** As $\int_1^\infty \frac{1}{x}\, dx = \infty$ just proved, shrinking to zero is necessary, *not* sufficient!

### Try It Yourself

1. **(Warm-up — $u$-Substitution)** Compute $\int_{0}^{\pi/2} \sin(2x)\, dx$.
<details>
<summary>Hint</summary>

Let $u = 2x$, so $du = 2\, dx$ (meaning $dx = \frac{1}{2}\, du$), and update the bounds $x = 0 \to u = 0$ and $x = \pi/2 \to u = \pi$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

With $u = 2x$ and $dx = \frac{1}{2}\, du$:
$$\int_{0}^{\pi/2} \sin(2x)\, dx = \frac{1}{2}\int_{0}^{\pi} \sin u\, du = \frac{1}{2}\big[-\cos u\big]_{0}^{\pi} = \frac{1}{2}\big[(-\cos \pi) - (-\cos 0)\big] = \frac{1}{2}(1 + 1) = 1.$$

</details>

2. **(Core — Integration by Parts)** Compute $\int x \cos x\, dx$.
<details>
<summary>Hint</summary>

Let $u = x$ ($du = dx$) and $dv = \cos x\, dx$ ($v = \sin x$).

</details>
<details>
<summary>Step-by-Step Solution</summary>

Using $\int u\, dv = uv - \int v\, du$:
$$\int x \cos x\, dx = x \sin x - \int \sin x\, dx = x \sin x - (-\cos x) + C = x \sin x + \cos x + C.$$
Check by differentiating: $(x\sin x + \cos x)' = \sin x + x\cos x - \sin x = x\cos x$. Exact!

</details>

3. **(Core — Improper Integral)** Determine whether $\int_{1}^{\infty} \frac{1}{x^3}\, dx$ converges or diverges. If it converges, find its exact value.
<details>
<summary>Hint</summary>

Replace $\infty$ with $b$, integrate $x^{-3}$, and take $\lim_{b \to \infty}$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

$$\int_{1}^{\infty} x^{-3}\, dx = \lim_{b \to \infty} \left[-\frac{1}{2x^2}\right]_{1}^{b} = \lim_{b \to \infty} \left(-\frac{1}{2b^2} + \frac{1}{2}\right) = \frac{1}{2}.$$
It converges to $\frac{1}{2}$.

</details>

4. **(Stretch — Partial Fractions)** Compute $\int \frac{5}{x^2 + x - 6}\, dx$.
<details>
<summary>Hint</summary>

Factor $x^2 + x - 6 = (x + 3)(x - 2)$, write $\frac{5}{(x+3)(x-2)} = \frac{A}{x+3} + \frac{B}{x-2}$, and solve for $A$ and $B$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

Set $\frac{5}{(x+3)(x-2)} = \frac{A}{x+3} + \frac{B}{x-2}$. Multiply by $(x+3)(x-2)$:
$$5 = A(x - 2) + B(x + 3).$$
- Plug $x = 2$: $5 = 5B \implies B = 1$.
- Plug $x = -3$: $5 = -5A \implies A = -1$.

Now integrate:
$$\int \left(\frac{1}{x - 2} - \frac{1}{x + 3}\right) dx = \ln|x - 2| - \ln|x + 3| + C = \ln\left|\frac{x - 2}{x + 3}\right| + C.$$

</details>

### Bridge Forward

Improper integrals like $\int_1^\infty e^{-x}\, dx$ and $\int_{-\infty}^\infty f(x)\, dx$ are the backbone of **continuous probability distributions** in **Volume 07**, and the contrast between $\int_1^\infty \frac{1}{x}\, dx = \infty$ and $\int_1^\infty \frac{1}{x^2}\, dx = 1$ returns immediately in Chapter 5.7 for **infinite series**!

---

## Chapter 5.7: Infinite Series, Taylor Polynomials & Euler's Identity

### The Big Picture

How does a pocket calculator compute $\sin(0.5)$ or $e^{0.3}$? A microchip does not have a giant unit circle tucked inside—it can only add, subtract, multiply, and divide! That means it can only evaluate **polynomials**.

In this grand finale of Volume 05, we discover that smooth functions like $e^x$, $\sin x$, and $\cos x$ can be rebuilt **perfectly** as *infinite polynomials* called **Taylor series**—and when we plug the imaginary unit $i$ into them, the most famous equation in all of mathematics falls straight into our hands:
$$e^{i\pi} + 1 = 0.$$

### Step-by-Step Exploration

#### 1. Infinite Series and Convergence Intuition

An **infinite series** $\sum_{n=1}^{\infty} a_n = a_1 + a_2 + a_3 + \dots$ is defined as the **limit of its partial sums** $S_N = a_1 + a_2 + \dots + a_N$:
$$\sum_{n=1}^{\infty} a_n = \lim_{N \to \infty} S_N.$$
If that limit exists as a finite number $S$, the series **converges** to $S$; otherwise it **diverges**.

- **Geometric Series (from Volume 02, now rigorized with limits):** For $|r| < 1$, the partial sum is $S_N = \sum_{n=0}^{N} r^n = \frac{1 - r^{N+1}}{1 - r}$. As $N \to \infty$, $r^{N+1} \to 0$, so:
  $$\sum_{n=0}^{\infty} r^n = 1 + r + r^2 + r^3 + \dots = \frac{1}{1 - r} \qquad (|r| < 1).$$
  (Plugging $r = \frac{1}{2}$ solves Zeno's puzzle from Chapter 5.1: $\frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \dots = \frac{1/2}{1 - 1/2} = 1$!)

- **The Harmonic Series Shock:** What about $1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \frac{1}{5} + \dots$? The terms shrink toward $0$, yet in the 14th century Nicole Oresme proved it **diverges to $+\infty$** by grouping terms in blocks of powers of $2$:
  $$1 + \frac{1}{2} + \left(\frac{1}{3} + \frac{1}{4}\right) + \left(\frac{1}{5} + \frac{1}{6} + \frac{1}{7} + \frac{1}{8}\right) + \dots > 1 + \frac{1}{2} + \left(\frac{1}{4} + \frac{1}{4}\right) + \left(\frac{1}{8} + \frac{1}{8} + \frac{1}{8} + \frac{1}{8}\right) + \dots = 1 + \frac{1}{2} + \frac{1}{2} + \frac{1}{2} + \dots = \infty!$$
- **The $p$-Series Rule:** Just like improper integrals $\int_1^\infty \frac{1}{x^p}\, dx$ in Chapter 5.6 (matching rectangles to the curve!), the **$p$-series** $\sum_{n=1}^{\infty} \frac{1}{n^p}$ **converges if and only if $p > 1$**! (In fact, Euler famously proved $\sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6}$!) And any series whose terms shrink geometrically or by a factorial (like $\frac{x^n}{n!}$, where the **Ratio Test** sees $\frac{|a_{n+1}|}{|a_n|} = \frac{|x|}{n+1} \to 0$) converges extraordinarily fast!

#### 2. Taylor and Maclaurin Series: Building Functions Out of Polynomials

Suppose we want to approximate a smooth function $f(x)$ near $x = a$ using a polynomial:
$$P(x) = c_0 + c_1(x - a) + c_2(x - a)^2 + c_3(x - a)^3 + \dots$$
How should we pick the coefficients $c_0, c_1, c_2, c_3, \dots$? Demand that $P(x)$ match **not just the value** of $f$ at $x = a$, but also its **slope ($f'$)**, its **curvature ($f''$)**, its **3rd derivative ($f'''$)**, and *every* higher derivative at $x = a$!

Watch what happens when you differentiate $P(x)$ repeatedly and plug in $x = a$ (killing every $(x - a)$ term):
- $P(a) = c_0 \implies c_0 = f(a)$
- $P'(a) = c_1 \implies c_1 = f'(a)$
- $P''(a) = 2 \cdot 1 \cdot c_2 = 2!\, c_2 \implies c_2 = \frac{f''(a)}{2!}$
- $P'''(a) = 3 \cdot 2 \cdot 1 \cdot c_3 = 3!\, c_3 \implies c_3 = \frac{f'''(a)}{3!}$
- In general, differentiating $(x - a)^n$ $n$ times brings down $n!$, forcing $c_n = \frac{f^{(n)}(a)}{n!}$!

This builds the **Taylor series** of $f$ centered at $x = a$ (and when $a = 0$, it is called a **Maclaurin series**):
$$f(x) = \sum_{n=0}^{\infty} \frac{f^{(n)}(a)}{n!} (x - a)^n = f(a) + f'(a)(x - a) + \frac{f''(a)}{2!}(x - a)^2 + \frac{f'''(a)}{3!}(x - a)^3 + \dots$$

Let us build the **Big Three Maclaurin Series** (centered at $a = 0$, all three converge for **every** real number $x$!):

1. **$e^x$:** Every derivative of $e^x$ is $e^x$, so $f^{(n)}(0) = e^0 = 1$ for all $n \ge 0$:
   $$e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \frac{x^4}{4!} + \frac{x^5}{5!} + \dots$$
   *(Try differentiating this term by term: $0 + 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots$ — you get the EXACT same series back!)*

2. **$\cos x$:** Derivatives cycle $\cos x \to -\sin x \to -\cos x \to \sin x \to \cos x$. Plugging $x = 0$ gives $1, 0, -1, 0, 1, 0, \dots$ (only **even** powers, alternating signs!):
   $$\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \frac{x^6}{6!} + \dots$$

3. **$\sin x$:** Derivatives cycle $\sin x \to \cos x \to -\sin x \to -\cos x \to \sin x$. Plugging $x = 0$ gives $0, 1, 0, -1, 0, 1, \dots$ (only **odd** powers, alternating signs!):
   $$\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \dots$$

*(Test how fast this works: $\sin(0.5) \approx 0.5 - \frac{0.5^3}{6} = 0.5 - 0.020833 = 0.479167$, compared to the exact $0.479426$—accurate to 3 decimal places using just TWO terms!)*

#### 3. Deriving Euler's Formula and Euler's Identity

Now look closely at the Big Three series above. Notice that $e^x$ contains *all* powers $1, x, x^2, x^3, \dots$ with plus signs, while $\cos x$ has the *even* powers with alternating signs and $\sin x$ has the *odd* powers with alternating signs. What happens if we plug **$x = i\theta$** (where $i^2 = -1$ from Volume 01) into the series for $e^x$?

*(Honest mathematical note: substituting a complex number into a real power series is completely valid here because $\sum \frac{z^n}{n!}$ converges absolutely for every complex number $z$, allowing us to rearrange terms freely—a rigor check you will prove formally in Volume 08 Complex Analysis!)*

Track the powers of $i$: $i^0 = 1,\; i^1 = i,\; i^2 = -1,\; i^3 = -i,\; i^4 = 1,\; i^5 = i, \dots$
$$
\begin{aligned}
e^{i\theta} &= 1 + (i\theta) + \frac{(i\theta)^2}{2!} + \frac{(i\theta)^3}{3!} + \frac{(i\theta)^4}{4!} + \frac{(i\theta)^5}{5!} + \dots \\
&= 1 + i\theta - \frac{\theta^2}{2!} - i\frac{\theta^3}{3!} + \frac{\theta^4}{4!} + i\frac{\theta^5}{5!} - \dots
\end{aligned}
$$
Group all real terms together and factor $i$ out of all imaginary terms—recognizing the exact Maclaurin series for $\cos\theta$ and $\sin\theta$:
$$e^{i\theta} = \left(1 - \frac{\theta^2}{2!} + \frac{\theta^4}{4!} - \dots\right) + i\left(\theta - \frac{\theta^3}{3!} + \frac{\theta^5}{5!} - \dots\right) = \cos\theta + i\sin\theta.$$
We have arrived at **Euler's Formula**:
$$e^{i\theta} = \cos\theta + i\sin\theta.$$
Geometrically, $e^{i\theta}$ is the point at angle $\theta$ radians around the unit circle in the complex plane! Now walk halfway around the circle by setting **$\theta = \pi$**:
$$e^{i\pi} = \cos(\pi) + i\sin(\pi) = -1 + i(0) = -1.$$
Add $1$ to both sides:
$$e^{i\pi} + 1 = 0.$$
Look at what sits inside that single calm equation: the five foundational constants of mathematics—$0$ (additive identity), $1$ (multiplicative identity), $\pi$ (geometry/circles), $e$ (calculus/growth), and $i$ (complex rotation)—united with addition, multiplication, exponentiation, and equality!

### Watch Out: Common Traps

1. **Thinking $a_n \to 0$ proves a series converges.** This is the #1 series trap! The terms of the harmonic series $\frac{1}{n}$ go to $0$, yet $\sum \frac{1}{n} = \infty$. If $\lim_{n \to \infty} a_n \neq 0$ (or does not exist), the series *definitely* diverges (Divergence Test); if $a_n \to 0$, the test is inconclusive and you must check *how fast* $a_n$ shrinks!
2. **Assuming every Taylor series converges for all $x$.** While $e^x, \sin x, \cos x$ converge for all $x \in \mathbb{R}$, the geometric series $\frac{1}{1 - x} = 1 + x + x^2 + \dots$ converges ONLY for $|x| < 1$ (it hits a brick wall at the asymptote $x = 1$, giving radius of convergence $R = 1$).
3. **Forgetting radians in Taylor series for $\sin x$ and $\cos x$.** Because those series were built from $(\sin x)' = \cos x$, they ONLY hold when $x$ is measured in **radians**!

### Try It Yourself

1. **(Warm-up)** Compute the exact sum of the infinite geometric series $3 + 1 + \frac{1}{3} + \frac{1}{9} + \frac{1}{27} + \dots$.
<details>
<summary>Hint</summary>

Factor out the first term $a = 3$, identify the common ratio $r = \frac{1}{3}$, and apply $\sum_{n=0}^{\infty} a r^n = \frac{a}{1 - r}$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

Here $a = 3$ and $r = \frac{1}{3}$. Since $|r| = \frac{1}{3} < 1$, the series converges to:
$$\frac{a}{1 - r} = \frac{3}{1 - \frac{1}{3}} = \frac{3}{2/3} = \frac{9}{2} = 4.5.$$

</details>

2. **(Core)** Use the first four terms of the Maclaurin series for $e^x$ to approximate $e = e^1$, and compare to the true value $e \approx 2.71828$.
<details>
<summary>Hint</summary>

Plug $x = 1$ into $1 + x + \frac{x^2}{2!} + \frac{x^3}{3!}$ (remember $2! = 2$ and $3! = 6$).

</details>
<details>
<summary>Step-by-Step Solution</summary>

$$e^1 \approx 1 + 1 + \frac{1}{2} + \frac{1}{6} = 2 + \frac{3}{6} + \frac{1}{6} = \frac{16}{6} = \frac{8}{3} \approx 2.6667.$$
Adding just two more terms ($\frac{1}{24} + \frac{1}{120} = \frac{6}{120} = 0.05$) jumps straight to $2.7167$, already within $0.002$ of $e$!

</details>

3. **(Core)** Use Euler's Formula $e^{i\theta} = \cos\theta + i\sin\theta$ to compute $e^{i\pi/2}$ and $e^{2\pi i}$. Explain both answers geometrically on the unit circle!
<details>
<summary>Hint</summary>

Plug $\theta = \pi/2$ ($90^\circ$) and $\theta = 2\pi$ ($360^\circ$) into $\cos\theta + i\sin\theta$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

- $e^{i\pi/2} = \cos(\pi/2) + i\sin(\pi/2) = 0 + i(1) = i$. Geometrically, rotating $90^\circ$ counterclockwise from $1$ lands right on $i$!
- $e^{2\pi i} = \cos(2\pi) + i\sin(2\pi) = 1 + i(0) = 1$. Geometrically, walking a full $360^\circ$ around the unit circle brings you right back to $1$!

</details>

4. **(Stretch)** Start from the geometric series $\frac{1}{1 + t} = 1 - t + t^2 - t^3 + \dots$ (valid for $|t| < 1$) and integrate both sides from $t = 0$ to $t = x$ to discover the Maclaurin series for $\ln(1 + x)$!
<details>
<summary>Hint</summary>

Recall $\int_0^x \frac{1}{1+t}\, dt = \ln(1 + x)$ for $|x| < 1$. Integrate $1 - t + t^2 - t^3 + \dots$ term by term!

</details>
<details>
<summary>Step-by-Step Solution</summary>

For $|x| < 1$, integrating both sides from $t = 0$ to $t = x$:
$$\int_{0}^{x} \frac{1}{1 + t}\, dt = \int_{0}^{x} (1 - t + t^2 - t^3 + \dots)\, dt$$
$$\ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \dots = \sum_{n=1}^{\infty} \frac{(-1)^{n-1} x^n}{n}.$$
*(Bonus: Remarkably, this series even works right at the edge $x = 1$, proving the alternating harmonic series $1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots = \ln 2$!)*

</details>

### Bridge Forward

You have conquered single-variable calculus! Next, in **Volume 06 (Linear Algebra)**, we leave one-dimensional number lines behind and learn how to bend, rotate, and analyze multi-dimensional spaces—setting the stage for **Volume 08 (Multivariable Calculus, Differential Equations, Fourier Series, and Real/Complex Analysis)**, where Taylor series and Euler's formula blossom into Fourier waves and complex geometry!
