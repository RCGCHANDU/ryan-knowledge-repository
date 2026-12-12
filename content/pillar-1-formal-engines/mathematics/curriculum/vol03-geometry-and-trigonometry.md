# Volume 03: Geometry and Trigonometry — Shape, Space, Symmetry, and Angles

> **Big Idea:** Geometry turns visual intuition about space into ironclad deductive proof, and trigonometry builds the bridge between circular motion, triangles, and waves—right up to the mind-bending discovery that flat space isn't the only space!
> **Prerequisites:** Volumes 01 and 02 (arithmetic, square roots, solving equations, completing the square, and coordinate graphs).
> **Estimated Pace:** 7 chapters, roughly 2 to 3 weeks (sketch every diagram by hand on scrap paper—geometry lives in your eyes and hands as much as in formulas).

---

## Chapter 3.1: Euclid's Game — Axioms, Lines, Angles, and Triangles

### The Big Picture

Draw ten different triangles on a piece of paper and measure their three corners with a protractor. Every single time, the angles add up to roughly $180^\circ$. Yet measuring ten—or even ten million—triangles can never prove that the 10,000,001st triangle won't surprise you with $180.01^\circ$.

Around 300 BCE, the Greek mathematician **Euclid of Alexandria** invented a game that changed human thought forever: start with just a handful of crystal-clear, uncontroversial starting rules (**axioms** or **postulates**), and deduce *every* geometric truth by pure logic alone. In his book *Elements*, geometry ceased to be guesswork and became airtight certainty.

### Step-by-Step Exploration

#### Euclid's Axiomatic Game

Every axiomatic system has four building blocks:
1. **Undefined terms:** Basic notions like *point*, *line*, and *plane*—too fundamental to define without going in circles.
2. **Definitions:** Exact names built from those terms (e.g., two lines in a plane are **parallel** if they never intersect).
3. **Postulates (Axioms):** Starting rules we agree to accept without proof. Euclid needed only **five**:
   - *Postulate 1:* Through any two distinct points, you can draw a straight line segment.
   - *Postulate 2:* Any line segment can be extended indefinitely in both directions.
   - *Postulate 3:* Given a center and a radius, you can draw a circle.
   - *Postulate 4:* All right angles ($90^\circ$) are equal to each other.
   - *Postulate 5 (Parallel Postulate — Playfair's form):* Given a line $\ell$ and a point $P$ not on $\ell$, there is **exactly one** line through $P$ parallel to $\ell$. *(Remember this fifth rule—it triggers a revolution in Chapter 3.7!)*
4. **Theorems:** New facts logically *proved* from definitions, postulates, and earlier theorems.

#### Lines, Vertical Angles, and Parallel Lines

When two straight lines cross, they form four angles. Opposite pairs (like $\angle 1$ and $\angle 3$) are **vertical angles**, and they are *always* equal! Proof in two lines: $\angle 1 + \angle 2 = 180^\circ$ (a straight line) and $\angle 2 + \angle 3 = 180^\circ$, so subtracting $\angle 2$ gives $\angle 1 = \angle 3$.

Now slice two parallel lines $\ell_1 \parallel \ell_2$ with a diagonal crossing line called a **transversal**:

```text
                /
           a  /  b
  -----------/------------  l_1
        d  /  c
          /                   l_1 || l_2
     e  /  f
  -----/------------------  l_2
   h /  g
    /
```

> **Symbol Decoder:** $\ell_1 \parallel \ell_2$ means "$\ell_1$ is parallel to $\ell_2$." $\angle ABC$ denotes the angle with vertex at $B$. $\triangle ABC \cong \triangle DEF$ means the two triangles are **congruent** (exact copies); $\triangle ABC \sim \triangle DEF$ means they are **similar** (scaled copies).

Because $\ell_1 \parallel \ell_2$, sliding the top intersection straight down the transversal lands it cleanly on top of the bottom intersection:
- **Corresponding angles are equal:** $a = e$, $b = f$, $c = g$, $d = h$.
- **Alternate interior angles are equal:** $d = f$ and $c = e$ (since $d = b = f$ via vertical + corresponding angles!).

#### Proof: Why Every Flat Triangle's Angles Sum to $180^\circ$

Take *any* triangle $\triangle ABC$ with interior angles $\alpha, \beta, \gamma$. Using Euclid's **Parallel Postulate**, draw the unique line through top vertex $C$ parallel to the base $AB$:

```text
                   C
  -----------------*-----------------  line through C parallel to AB
             a'  / g \  b'
                /     \
               /       \
              / a     b \
  -----------*-----------*-----------
             A           B
```

Look at the two sides $AC$ and $BC$ acting as transversals between those two parallel lines:
- By alternate interior angles, $\alpha' = \alpha$ and $\beta' = \beta$.
- Together, $\alpha'$, $\gamma$, and $\beta'$ sit side by side along the straight line through $C$, so they form a straight angle of $180^\circ$:

$$
\alpha + \beta + \gamma = \alpha' + \gamma + \beta' = 180^\circ
$$

Done! You just proved it for *every* triangle in the flat plane simultaneously—without touching a single protractor!

#### Congruence vs. Similarity

Two triangles are **congruent** ($\cong$) if one can be moved, rotated, or flipped to land identically on top of the other (same shape *and* same size). You don't need to check all 6 parts (3 sides + 3 angles); four shortcuts guarantee congruence:
- **SSS** (3 matching sides), **SAS** (2 sides and the *included* angle between them), **ASA** (2 angles and the included side), and **AAS** (2 angles and a non-included side). For right triangles, **HL** (hypotenuse and one leg) also works by Pythagoras!

Two dangerous non-shortcuts:
- **AAA** never guarantees congruence—zooming a photo in or out keeps all three angles identical while changing every side length! Instead, **AA** guarantees **similarity** ($\sim$): matching angles and **proportional** corresponding sides ($\frac{a'}{a} = \frac{b'}{b} = \frac{c'}{c} = k$).
- **SSA** (two sides and a *non-included* angle) fails because the free side can swing like a hinge to hit the opposite ray in **two different places**, building two completely different triangles with the exact same SSA measurements!

#### Worked Example: Measuring a Tree Without Climbing It

At noon, a $1.6\text{ m}$ tall student casts a $2.0\text{ m}$ shadow on flat ground, while a nearby pine tree casts a $15\text{ m}$ shadow. How tall is the tree?

Because the Sun is far away, its rays hit the student and the tree at the exact same angle. Both stand at $90^\circ$ to the flat ground, so the two right triangles are **similar by AA**! Corresponding heights and shadows share the exact same ratio:

$$
\frac{h}{15} = \frac{1.6}{2.0} = 0.8 \implies h = 15 \times 0.8 = 12\text{ meters}
$$

### Watch Out: Common Traps

- **Trusting your eyes instead of given marks:** Never assume an angle is $90^\circ$ or two sides are equal just because a sketch *looks* that way—rely only on stated facts and deduced steps.
- **Confusing congruence ($\cong$) with similarity ($\sim$):** Congruent triangles have equal corresponding sides; similar triangles have *proportional* corresponding sides (ratio $k$ need not be $1$).
- **Using SSA as a congruence test:** Unless the angle is $90^\circ$ (the HL case), knowing two sides and a non-included angle does *not* lock down a unique triangle.

### Try It Yourself

1. **(Warm-up)** Two parallel lines are cut by a transversal, creating one acute angle of $52^\circ$. What are the measures of the other $7$ angles formed at the two intersections?

<details>
<summary>Hint</summary>

Angles next to each other along a straight line add to $180^\circ$ (supplementary), and vertical and corresponding angles are equal.

</details>

<details>
<summary>Step-by-Step Solution</summary>

The angle supplementary to $52^\circ$ is $180^\circ - 52^\circ = 128^\circ$. By vertical and corresponding angles, the $8$ total angles consist of **four angles of $52^\circ$** and **four angles of $128^\circ$** (so the other $7$ angles are three $52^\circ$ angles and four $128^\circ$ angles).

</details>

2. **(Core)** Prove the **Exterior Angle Theorem**: extending one side of a triangle creates an exterior angle $\theta_{\text{ext}}$ equal to the sum of the two non-adjacent ("remote") interior angles ($\theta_{\text{ext}} = \alpha + \beta$). Then find $x$ if the two remote interior angles measure $3x^\circ$ and $(2x + 10)^\circ$ and the exterior angle measures $115^\circ$.

<details>
<summary>Hint</summary>

Let $\gamma$ be the interior angle right next to $\theta_{\text{ext}}$. Both $\theta_{\text{ext}} + \gamma$ and $\alpha + \beta + \gamma$ equal $180^\circ$!

</details>

<details>
<summary>Step-by-Step Solution</summary>

**Proof:** Since $\theta_{\text{ext}}$ and $\gamma$ form a straight line, $\theta_{\text{ext}} + \gamma = 180^\circ$. In the triangle, $\alpha + \beta + \gamma = 180^\circ$. Setting them equal gives:

$$
\theta_{\text{ext}} + \gamma = \alpha + \beta + \gamma \implies \theta_{\text{ext}} = \alpha + \beta
$$

**Calculation:**

$$
3x + (2x + 10) = 115 \implies 5x + 10 = 115 \implies 5x = 105 \implies x = 21
$$

(Check: remote angles are $63^\circ$ and $52^\circ$, and $63^\circ + 52^\circ = 115^\circ$.)

</details>

3. **(Stretch)** In $\triangle ABC$, point $D$ lies on side $AB$ and point $E$ lies on side $AC$ such that segment $DE$ is parallel to base $BC$. If $AD = 6$, $DB = 4$, and $DE = 9$, find the exact length of $BC$.

<details>
<summary>Hint</summary>

Show $\triangle ADE \sim \triangle ABC$ using corresponding angles from parallel lines $DE \parallel BC$. Watch out: the full side $AB$ is $AD + DB$, NOT $DB$!

</details>

<details>
<summary>Step-by-Step Solution</summary>

Because $DE \parallel BC$, corresponding angles match: $\angle ADE = \angle ABC$ and $\angle AED = \angle ACB$. Thus $\triangle ADE \sim \triangle ABC$ by AA similarity.

The full side length $AB = AD + DB = 6 + 4 = 10$. Set up the ratio of corresponding sides:

$$
\frac{BC}{DE} = \frac{AB}{AD} \implies \frac{BC}{9} = \frac{10}{6} = \frac{5}{3} \implies BC = 9 \times \frac{5}{3} = 15
$$

</details>

### Bridge Forward

Euclid's blueprint—axioms $\to$ definitions $\to$ logical proofs—is the skeleton of ALL modern mathematics, which you will formalize with truth tables and quantifiers in **Volume 04 (Logic, Sets, and Discrete Mathematics)**. In **Volume 10 (Foundations and Frontiers)**, you will see how David Hilbert tightened Euclid's subtle hidden assumptions—and how Kurt Gödel stunned the world by proving no rich axiomatic system can ever prove all true statements!

---

## Chapter 3.2: The Pythagorean Theorem and the Secrets of Circles

### The Big Picture

Ancient Egyptian surveyors ("rope-stretchers") needed dead-accurate $90^\circ$ corners to re-measure farm plots after the Nile flooded. Their secret tool was a knotted loop of rope with sides $3$, $4$, and $5$—because $3^2 + 4^2 = 9 + 16 = 25 = 5^2$, pulling the loop taut automatically snapped a perfect right angle into place!

Right triangles and circles are the twin cornerstones of classical geometry. In this chapter, you will see **two completely visual proofs** of the Pythagorean Theorem, then unlock the hidden geometry of circles—including why any angle inscribed inside a semicircle is *always* a right angle.

### Step-by-Step Exploration

#### The Pythagorean Theorem — Two Visual Proofs

In any right triangle with legs $a$ and $b$ and hypotenuse $c$ (the longest side, opposite the $90^\circ$ angle):

$$
a^2 + b^2 = c^2
$$

Even better, the **converse** is true too: if a triangle's side lengths satisfy $a^2 + b^2 = c^2$, then the angle opposite side $c$ MUST be $90^\circ$!

**Visual Proof 1: The Tile Rearrangement.** Build two identical big squares of side length $(a + b)$, and place four identical copies of our right triangle inside each one in two different arrangements:

```text
     Arrangement 1 (Tilted c^2)            Arrangement 2 (a^2 and b^2)
       a             b                       a             b
   +------+----------------+             +------+----------------+
   |     / `-.             |             |      |            .-' |
   |    /     `-.    c     | a           |  a^2 |        .-'     | a
   |   /         `-.       |             |      |    .-'         |
   |  /             `-.    |             |      |.-'             |
 b | /       c^2       `-. +             +------+----------------+
   |/                     /|             |     /|                |
   +-.                   / |             |    / |                |
   |  `-.               /  |             |   /  |      b^2       | b
 a |     `-.           /   | b           |  /   |                |
   |   c    `-.       /    |             | /    |                |
   |           `-.   /     |             |/     |                |
   +----------------+------+             +------+----------------+
            b           a                    a             b
```

Look closely at Arrangement 1: the four white right triangles leave a tilted four-sided hole in the middle with all four sides equal to $c$. Why are its corners $90^\circ$? Because the two acute angles of a right triangle sum to $90^\circ$, leaving $180^\circ - 90^\circ = 90^\circ$ at every corner—so the hole is genuinely a $c \times c$ square of area $c^2$!

In Arrangement 2, the exact same four triangles pair into two $a \times b$ rectangles, leaving two untouched squares of areas $a^2$ and $b^2$. Since both outer frames have area $(a + b)^2$ and hold the exact same four triangles, the leftover empty areas MUST be equal:

$$
c^2 = a^2 + b^2
$$

*(Algebraic cross-check: $(a + b)^2 = c^2 + 4\left(\frac{1}{2}ab\right) \implies a^2 + 2ab + b^2 = c^2 + 2ab \implies a^2 + b^2 = c^2$!)*

**Visual Proof 2: Similar Triangles.** Take right $\triangle ABC$ (right angle at $C$) and drop a perpendicular altitude from $C$ straight down to hypotenuse $AB$ at point $H$, splitting $c$ into segments $p$ (next to $a$) and $q$ (next to $b$), so $p + q = c$:

```text
                 C
                /|\
              a/ | \b
              /  |  \
             /___|___\
            A  p H  q  B
            <----c---->
```

Notice that this single cut produces **three similar right triangles** ($\triangle AHC \sim \triangle CHB \sim \triangle ACB$), because each small right triangle shares an acute angle with the big triangle!
- Comparing $\triangle AHC \sim \triangle ACB$: $\dfrac{a}{c} = \dfrac{p}{a} \implies a^2 = cp$.
- Comparing $\triangle CHB \sim \triangle ACB$: $\dfrac{b}{c} = \dfrac{q}{b} \implies b^2 = cq$.

Add those two equations together:

$$
a^2 + b^2 = cp + cq = c(p + q) = c \cdot c = c^2
$$

Two totally different proofs—one by cutting area, one by scaling ratios—both locking onto the exact same truth!

#### Circles: $\pi$, Circumference, Arcs, and Sectors

Because **all circles are similar** (any circle is just a zoomed copy of any other), the ratio of a circle's rim (**circumference** $C$) to its width (**diameter** $d = 2r$) is the exact same universal constant for every circle in the universe:

$$
\pi = \frac{C}{d} \implies C = \pi d = 2\pi r
$$

A slice of a circle with central angle $\theta^\circ$ out of $360^\circ$ simply takes the fraction $\frac{\theta^\circ}{360^\circ}$ of the whole circle's rim and area (we prove $A = \pi r^2$ in Chapter 3.3!):

$$
\text{Arc length} = \frac{\theta^\circ}{360^\circ} \cdot 2\pi r \qquad \text{and} \qquad \text{Sector area} = \frac{\theta^\circ}{360^\circ} \cdot \pi r^2
$$

**Worked Example:** A pizza of radius $12\text{ cm}$ is cut into a slice with central angle $60^\circ$. Since $\frac{60^\circ}{360^\circ} = \frac{1}{6}$:
- Crust (arc length): $\frac{1}{6} \cdot 2\pi(12) = 4\pi \approx 12.57\text{ cm}$.
- Slice area: $\frac{1}{6} \cdot \pi(12^2) = \frac{144\pi}{6} = 24\pi \approx 75.40\text{ cm}^2$.

#### The Inscribed Angle Theorem (and Thales's Theorem)

Pick two points $A$ and $B$ on a circle with center $O$, and focus on one arc $AB$ whose central angle is $\angle AOB$. Now pick any point $P$ on the **opposite** arc (outside arc $AB$) and connect $PA$ and $PB$: the angle $\angle APB$ is an **inscribed angle** subtending arc $AB$. Remarkably, no matter *where* you slide $P$ along that opposite arc, $\angle APB$ never changes—it is ALWAYS **exactly half** of the central angle!

```text
                 P
                / \
               / t \          Case 1: Center O lies on diameter PB.
              /     \         OA = OP = radius r  ==>  triangle OAP is isosceles!
             /       \        So angle OAP = angle OPA = t.
            / t       \       By the Exterior Angle Theorem:
           A-----------O      central angle AOB = t + t = 2t!
                     2t \
                         \
                          B
```

**Why it holds for *every* position of $P$:**
- *Case 1 (shown above):* Center $O$ sits right on one ray $PB$. Since radii $OA = OP = r$, $\triangle OAP$ is isosceles, so $\angle OAP = \angle OPA = \theta$. By the Exterior Angle Theorem (Chapter 3.1), central angle $\angle AOB = \theta + \theta = 2\theta$, so $\angle APB = \frac{1}{2}\angle AOB$.
- *Cases 2 & 3 (center inside or outside the angle):* Draw the diameter from $P$ straight through $O$! That splits the inscribed angle into either the **sum** ($\theta_1 + \theta_2$) or **difference** ($\theta_1 - \theta_2$) of two Case 1 angles, so $\angle APB = \frac{1}{2}\angle AOB$ holds in every single case!

**Instant Bonus — Thales's Theorem:** What if $AB$ is a **diameter**? Then central angle $\angle AOB = 180^\circ$, so *every* point $P$ on the semicircle forms an exact $\frac{180^\circ}{2} = 90^\circ$ right angle $\angle APB$!

### Watch Out: Common Traps

- **Plugging a leg into $c$:** In $a^2 + b^2 = c^2$, the side $c$ MUST be the **hypotenuse** (opposite the $90^\circ$ angle, always the longest side). If a right triangle has leg $5$ and hypotenuse $13$, write $5^2 + b^2 = 13^2$, NOT $5^2 + 13^2 = b^2$!
- **Forgetting to halve the central angle:** The inscribed angle is **half** the central angle ($\angle APB = \frac{1}{2}\angle AOB$), not equal to it!
- **Mixing up radius and diameter:** Always check whether a problem hands you diameter $d$ or radius $r = \frac{d}{2}$ before computing $C = 2\pi r$ or $A = \pi r^2$.

### Try It Yourself

1. **(Warm-up)** A $13\text{ m}$ ladder leans against a vertical brick wall with its foot sitting $5\text{ m}$ from the base of the wall. How high up the wall does the ladder reach?

<details>
<summary>Hint</summary>

The ladder is the **hypotenuse** ($c = 13$), not a leg! Set up $5^2 + h^2 = 13^2$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

$$
5^2 + h^2 = 13^2 \implies 25 + h^2 = 169 \implies h^2 = 144 \implies h = 12\text{ meters}
$$

(Notice $5\text{-}12\text{-}13$ is another famous integer **Pythagorean triple**, right alongside $3\text{-}4\text{-}5$!)

</details>

2. **(Core)** Points $A, B, P$ lie on a circle with center $O$, with $P$ on the major arc opposite minor arc $AB$. If central angle $\angle AOB = 130^\circ$, find $\angle APB$. What if $AB$ is a diameter instead?

<details>
<summary>Hint</summary>

Apply the Inscribed Angle Theorem: $\angle APB = \frac{1}{2}\angle AOB$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

- When $\angle AOB = 130^\circ$: $\angle APB = \frac{1}{2}(130^\circ) = 65^\circ$.
- When $AB$ is a diameter, $\angle AOB = 180^\circ$, so $\angle APB = \frac{1}{2}(180^\circ) = 90^\circ$ (Thales's Theorem).

</details>

3. **(Core)** A circular garden of radius $10\text{ m}$ contains a wedge-shaped tulip bed with central angle $72^\circ$. Find the exact arc length along its curved border and the exact area of the tulip bed (in terms of $\pi$).

<details>
<summary>Hint</summary>

What fraction of a full $360^\circ$ circle is $72^\circ$? Divide $72$ by $360$ first!

</details>

<details>
<summary>Step-by-Step Solution</summary>

The wedge is $\frac{72^\circ}{360^\circ} = \frac{1}{5}$ of the full circle:
- **Arc length:** $\frac{1}{5} \cdot 2\pi(10) = 4\pi\text{ m}$.
- **Area:** $\frac{1}{5} \cdot \pi(10^2) = \frac{100\pi}{5} = 20\pi\text{ m}^2$.

</details>

4. **(Stretch)** A rectangular shipping box has length $6$, width $3$, and height $2$. Use the Pythagorean Theorem *twice* to find the exact length of the 3D **space diagonal** connecting a bottom corner to the opposite top corner!

<details>
<summary>Hint</summary>

First find the squared diagonal $d_{\text{floor}}^2$ across the flat $6 \times 3$ floor. That floor diagonal and the vertical height $2$ form a vertical right triangle whose hypotenuse is the 3D space diagonal!

</details>

<details>
<summary>Step-by-Step Solution</summary>

1. Across the rectangular floor ($6 \times 3$):
   $$d_{\text{floor}}^2 = 6^2 + 3^2 = 36 + 9 = 45$$
2. Rising vertically by height $2$ forms a second right triangle with legs $d_{\text{floor}}$ and $2$:
   $$D^2 = d_{\text{floor}}^2 + 2^2 = 45 + 4 = 49 \implies D = \sqrt{49} = 7$$

In general, the 3D Pythagorean Theorem is $D = \sqrt{a^2 + b^2 + c^2}$—and $6\text{-}3\text{-}2\text{-}7$ is a neat integer 3D quadruple!

</details>

### Bridge Forward

The Pythagorean Theorem generalizes to any number of dimensions as **Euclidean distance and inner products** in **Volume 06 (Linear Algebra)**. Meanwhile, Archimedes used regular polygons inscribed inside and outside a circle to trap $\pi$ tighter and tighter—a direct forerunner of **limits and integration** in **Volume 05 (Calculus)**!

---

## Chapter 3.3: Area, Volume, Cavalieri's Principle, and the Mystery of 1/3

### The Big Picture

Take a hollow cone and a hollow cylinder with the exact same circular base and the exact same height. Fill the cone with water and pour it into the cylinder. One cone fills a third; two cones fill two-thirds; the **third** cone fills the cylinder right to the brim—not a drop over or under!

Why $\frac{1}{3}$? Why not $\frac{1}{2}$ (like a triangle inside a rectangle)? Most textbooks toss $V = \frac{1}{3}\pi r^2 h$ and $V = \frac{4}{3}\pi r^3$ onto a formula sheet and walk away. Here, you will *see* why both formulas are completely inevitable using a single jaw-dropping slicing idea called **Cavalieri's Principle**.

### Step-by-Step Exploration

#### Building Every 2D Area from a Rectangle

Start from one accepted fact: a rectangle of base $b$ and height $h$ has area $A = bh$. Every other 2D formula falls out by cutting and rearranging!
- **Parallelogram:** Slice a right triangle off one slanted end and slide it to the other end to form a rectangle: $A = bh$.
- **Triangle:** Glue two identical copies together (one flipped $180^\circ$) to make a parallelogram of area $bh$, so one triangle has $A = \frac{1}{2}bh$.
- **Trapezoid** (parallel bases $b_1, b_2$ and height $h$): Glue two identical copies (one upside-down) into a parallelogram of base $(b_1 + b_2)$ and height $h$, giving $A = \frac{1}{2}(b_1 + b_2)h$.
- **Circle:** Slice a circle of radius $r$ into dozens of super-thin pizza wedges and interlock half pointing up and half pointing down:

```text
    /\  /\  /\  /\  /\  /\   <-- top edge: half the circumference = pi * r
   /  \/  \/  \/  \/  \/  \  height = radius r
   \  /\  /\  /\  /\  /\  /
    \/  \/  \/  \/  \/  \/   <-- bottom edge: other half = pi * r
```

As the slices get thinner and thinner, the scalloped edges flatten into a rectangle of height $r$ and width $\pi r$, giving area:

$$
A_{\text{circle}} = \pi r \cdot r = \pi r^2
$$

#### Cavalieri's Principle: Slicing Volumes Without Calculus

Imagine a neat vertical stack of 20 coins sitting on your desk. Now nudge the stack sideways into a wavy S-curve:

```text
      [======]              [======]
      [======]                [======]
      [======]                  [======]
      [======]                [======]
      [======]              [======]
   Straight stack        Slanted stack  --> EXACT same volume!
```

Did the total amount of metal change? Of course not! Every single horizontal coin still has the exact same thickness and area. **Bonaventura Cavalieri** generalized this into a superpower:

> **Cavalieri's Principle:** If two 3D solids sit between two parallel horizontal planes and have the **exact same cross-sectional area at every height $y$**, then they have the **exact same volume**!

#### Why Every Pyramid and Cone Has Volume $\frac{1}{3}Bh$

Watch how a single cube cracks the $\frac{1}{3}$ mystery wide open!

1. **Step 1 — Split a cube into 3 identical pyramids:** Take a cube of side $s$ (volume $s^3$) and pick one corner vertex $V$ (say the top-front-left corner). Three square faces of the cube do **not** touch $V$: the **bottom** face, the **back** face, and the **right** face. Connect $V$ to the four corners of each of those three faces!
   - That partitions the entire cube into **3 pyramids** meeting at apex $V$, with zero gaps and zero overlaps.
   - By the cube's 3-way symmetry around the diagonal from $V$, all 3 pyramids are **exact congruent copies** of one another!
   - Each pyramid has base area $B = s^2$ and perpendicular height $h = s$. Since 3 identical pyramids make up the cube $s^3$:
     $$V_{\text{cube-pyramid}} = \frac{1}{3} s^3 = \frac{1}{3} B h$$
2. **Step 2 — Stretch to ANY pyramid or cone via Cavalieri:** Now take *any* pyramid or circular cone with base area $B$ and height $h$. Slice it horizontally at distance $y$ below the apex! By similar triangles, every linear measurement of that slice scales by $\frac{y}{h}$, so its **area** scales by $\left(\frac{y}{h}\right)^2$:
   $$A(y) = B \left(\frac{y}{h}\right)^2$$
   Now build a reference square pyramid (scaled from our $\frac{1}{3}$-cube pyramid) with the exact same base area $B$ and height $h$. Its slice at depth $y$ ALSO has area $B\left(\frac{y}{h}\right)^2$! By Cavalieri's Principle, **every pyramid and every cone** shares the exact same volume:

$$
V_{\text{pyramid or cone}} = \frac{1}{3} B h \qquad \left(\text{circular cone: } V = \frac{1}{3}\pi r^2 h\right)
$$

*(Why $\frac{1}{2}$ in 2D vs. $\frac{1}{3}$ in 3D? You can glue 2 triangles into a 2D square, and 3 pyramids into a 3D cube! In 4D, a hyper-pyramid has factor $\frac{1}{4}$!)*

#### Bonus Gem: Archimedes' Sphere Volume ($V = \frac{4}{3}\pi r^3$)

Place a **hemisphere** of radius $r$ beside a **cylinder** (radius $r$, height $r$) that has an upside-down **cone** (radius $r$, height $r$) hollowed out of it. Now slice *both* horizontally at height $y$ above the base ($0 \le y \le r$):

```text
      Hemisphere (radius r)            Cylinder minus Cone (radius r, height r)
           .---.                         +-------+-------+
         .'     '.   slice at height y   |\             /|  inner radius = y
        /=========\  <-- disk radius     | \===\   /===/ |  outer radius = r
       |     r     |     sqrt(r^2-y^2)   |  \   \ /   /  |
       +-----------+                     +---\---V---/---+
```

- **Hemisphere slice:** By the Pythagorean Theorem, the slice disk has radius $\sqrt{r^2 - y^2}$, so its area is $\pi(\sqrt{r^2 - y^2})^2 = \pi(r^2 - y^2)$.
- **Hollowed-cylinder slice:** It is a flat ring of outer radius $r$ minus an inner circular hole of radius $y$ (since the cone widens $1$-for-$1$ with height $y$), so its area is $\pi r^2 - \pi y^2 = \pi(r^2 - y^2)$!

The cross-sections match at **every single height $y$**! By Cavalieri's Principle:

$$
V_{\text{hemisphere}} = V_{\text{cylinder}} - V_{\text{cone}} = \pi r^3 - \frac{1}{3}\pi r^3 = \frac{2}{3}\pi r^3
$$

Doubling the hemisphere gives the full sphere:

$$
V_{\text{sphere}} = \frac{4}{3}\pi r^3
$$

Archimedes was so proud of this discovery that he asked for a sphere inside a cylinder to be carved on his tombstone!

#### Worked Example: Composite Solid (Ice-Cream Cone)

An ice-cream cone consists of a circular cone of radius $3\text{ cm}$ and height $10\text{ cm}$, topped with a hemisphere of radius $3\text{ cm}$. Find its exact total volume.
- Cone: $V_{\text{cone}} = \frac{1}{3}\pi (3^2)(10) = 30\pi\text{ cm}^3$.
- Hemisphere: $V_{\text{hemi}} = \frac{2}{3}\pi (3^3) = 18\pi\text{ cm}^3$.
- Total: $30\pi + 18\pi = 48\pi \approx 150.80\text{ cm}^3$.

### Watch Out: Common Traps

- **Using slant height instead of perpendicular height:** In $A = \frac{1}{2}bh$ and $V = \frac{1}{3}Bh$, the height $h$ is ALWAYS the **perpendicular** distance straight down to the base plane—NEVER the slanted outer edge!
- **Confusing linear, area, and volume scale factors:** If you scale every edge of a 3D box by $k$, its lengths multiply by $k$, its surface area multiplies by **$k^2$**, and its volume multiplies by **$k^3$**!
- **Forgetting the $\frac{1}{3}$ on cones and pyramids (or $\frac{4}{3}$ on spheres):** A cylinder is $\pi r^2 h$; tapering straight to a point cuts it to $\frac{1}{3}\pi r^2 h$.

### Try It Yourself

1. **(Warm-up)** Find the exact volume (in terms of $\pi$) of a cylinder and a cone that both have base radius $6\text{ cm}$ and perpendicular height $10\text{ cm}$.

<details>
<summary>Hint</summary>

Use $V_{\text{cyl}} = \pi r^2 h$ and $V_{\text{cone}} = \frac{1}{3}\pi r^2 h$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

- **Cylinder:** $V = \pi(6^2)(10) = 360\pi\text{ cm}^3$.
- **Cone:** $V = \frac{1}{3}(360\pi) = 120\pi\text{ cm}^3$.

</details>

2. **(Core)** A square pyramid has a base of side length $10\text{ cm}$ and a **slant height** (measured along a triangular side face from the apex to the midpoint of a base edge) of $13\text{ cm}$. Find its exact volume.

<details>
<summary>Hint</summary>

Don't plug $13$ into $h$! Draw the interior right triangle connecting the apex, the center of the square base, and the midpoint of a base edge (distance $5\text{ cm}$ from the center), then use Pythagoras to find perpendicular height $h$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

1. From the center of the $10\text{ cm}$ base to a side midpoint is $5\text{ cm}$.
2. With slant height $13\text{ cm}$ as hypotenuse:
   $$5^2 + h^2 = 13^2 \implies h^2 = 169 - 25 = 144 \implies h = 12\text{ cm}$$
3. Base area $B = 10^2 = 100\text{ cm}^2$, so:
   $$V = \frac{1}{3} B h = \frac{1}{3}(100)(12) = 400\text{ cm}^3$$

</details>

3. **(Core)** A sculptor builds a bronze statue, then makes a giant copy where every single length, width, and height is doubled (scale factor $k = 2$). By what factor does the amount of paint needed (surface area) increase? By what factor does the weight of bronze needed (volume) increase?

<details>
<summary>Hint</summary>

Think of a $1 \times 1 \times 1$ cube scaled up to a $2 \times 2 \times 2$ cube: count how many $1 \times 1$ squares cover each face, and how many $1 \times 1 \times 1$ mini-cubes fit inside!

</details>

<details>
<summary>Step-by-Step Solution</summary>

- **Paint (surface area):** Scales by $k^2 = 2^2 = \mathbf{4}$ times as much paint.
- **Weight (volume):** Scales by $k^3 = 2^3 = \mathbf{8}$ times as heavy!

(This **square-cube law** explains why giant animals need proportionally much thicker leg bones than tiny insects: bone strength grows with cross-sectional area $k^2$, while body weight explodes like $k^3$!)

</details>

4. **(Stretch)** An oblique (slanted) circular cylinder has base radius $4\text{ cm}$. Its slanted side edge measures $10\text{ cm}$, and its top circle sits shifted $6\text{ cm}$ horizontally to the right of its bottom circle. Use Pythagoras and Cavalieri's Principle to find its exact volume.

<details>
<summary>Hint</summary>

The slanted side ($10\text{ cm}$), horizontal shift ($6\text{ cm}$), and perpendicular height $h$ form a right triangle! Once you have $h$, Cavalieri's Principle says the slanted cylinder has the exact same volume as an upright cylinder of radius $4$ and height $h$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

1. Find perpendicular height $h$:
   $$6^2 + h^2 = 10^2 \implies h^2 = 100 - 36 = 64 \implies h = 8\text{ cm}$$
2. By Cavalieri's Principle, every horizontal cross-section is still a disk of area $\pi(4^2) = 16\pi\text{ cm}^2$, matching a straight cylinder of height $8\text{ cm}$:
   $$V = \pi r^2 h = \pi(4^2)(8) = 128\pi\text{ cm}^3$$

</details>

### Bridge Forward

Cavalieri's Principle—summing infinitely many infinitely thin slices—is the exact intuitive birthplace of **integral calculus** in **Volume 05 (Calculus)**! In fact, integrating $\int_0^h B(y/h)^2\,dy = \frac{1}{3}Bh$ will compute the pyramid formula in two lines of algebra, and **Volume 08 (Multivariable Calculus)** extends slicing to triple integrals in curved 3D space.

---

## Chapter 3.4: Coordinate Geometry, Conic Sections, and Geometric Vectors

### The Big Picture

For nearly two thousand years, geometry (shapes) and algebra (equations) lived in separate worlds. In 1637, René Descartes laid a coordinate grid across the plane—giving every geometric point a numerical address $(x, y)$—and fused the two worlds into **analytic geometry**.

Suddenly, a circle became an equation, slicing a double cone generated the orbits of planets and comets (**conic sections**), and arrows carrying both size and direction (**vectors**) turned physics into clean arithmetic in 2D and 3D!

### Step-by-Step Exploration

#### Distance, Midpoints, and Perpendicular Slopes

Place two points $P(x_1, y_1)$ and $Q(x_2, y_2)$ on the Cartesian plane. Walking horizontally by $\Delta x = x_2 - x_1$ and vertically by $\Delta y = y_2 - y_1$ builds a right triangle whose hypotenuse is the straight-line **Distance Formula** (literally the Pythagorean Theorem in coordinates!):

$$
d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}, \qquad \text{Midpoint } M = \left(\frac{x_1 + x_2}{2},\; \frac{y_1 + y_2}{2}\right)
$$

And how do slopes tell when two non-vertical, non-horizontal lines are parallel or perpendicular?
- **Parallel:** Same tilt, so $m_1 = m_2$.
- **Perpendicular:** Rotating a slope step $(\Delta x, \Delta y)$ by $90^\circ$ counterclockwise turns it into $(-\Delta y, \Delta x)$, whose slope is $\frac{\Delta x}{-\Delta y} = -\frac{1}{m_1}$! Thus perpendicular slopes are **negative reciprocals**:
  $$m_1 \cdot m_2 = -1$$

#### Conic Sections: Four Curves Sliced from One Double Cone

Imagine stacking two ice-cream cones tip-to-tip extending forever, and slicing through them with a flat plane at steeper and steeper angles. Four iconic curves appear—the **conic sections**:

```text
   \   /       1. Horizontal cut   --> Circle
    \ /        2. Tilted cut       --> Ellipse (planetary orbits!)
     X         3. Parallel to edge --> Parabola (satellite dishes!)
    / \        4. Steep vertical   --> Hyperbola (two branches, comet flybys!)
   /   \
```

| Conic Section | Standard Equation (centered/vertex at $(h, k)$) | Geometric Definition & Key Features |
| :--- | :--- | :--- |
| **Circle** | $(x - h)^2 + (y - k)^2 = r^2$ | All points at constant distance $r$ from center $(h, k)$. |
| **Ellipse** | $\dfrac{(x - h)^2}{a^2} + \dfrac{(y - k)^2}{b^2} = 1$ | Constant **sum** of distances to two foci. Semi-axes $a, b$; if $a > b$, foci lie distance $c = \sqrt{a^2 - b^2}$ from center. |
| **Parabola** | $(x - h)^2 = 4p(y - k)$ *(vertical)* | Points equidistant from one focus $(h, k + p)$ and a straight directrix line $y = k - p$. |
| **Hyperbola** | $\dfrac{(x - h)^2}{a^2} - \dfrac{(y - k)^2}{b^2} = 1$ *(horiz.)* | Constant **difference** of distances to two foci. Approaches two straight asymptotes $y - k = \pm\frac{b}{a}(x - h)$. |

**Worked Example:** Identify the circle $x^2 - 6x + y^2 + 4y = 12$ by completing the square (Volume 02 in action!).
1. Group $x$ and $y$ terms and add the missing corner tiles $\left(\frac{-6}{2}\right)^2 = 9$ and $\left(\frac{4}{2}\right)^2 = 4$ to *both* sides:
   $$(x^2 - 6x + 9) + (y^2 + 4y + 4) = 12 + 9 + 4$$
2. Factor both squares:
   $$(x - 3)^2 + (y + 2)^2 = 25 = 5^2$$
This is a circle centered at **$(3, -2)$** with radius **$r = 5$**!

#### 2D and 3D Vectors Geometrically

Suppose an airplane flies $300\text{ km/h}$ east while a crosswind blows $100\text{ km/h}$ north. A plain number ("speed $300$") cannot describe this—you need an arrow carrying **both magnitude (length) and direction**, called a **vector**.

> **Symbol Decoder:** We write vectors in bold ($\mathbf{u}, \mathbf{v}$) and list their step components in angle brackets: $\mathbf{u} = \langle u_x, u_y \rangle$ in 2D, or $\mathbf{u} = \langle u_x, u_y, u_z \rangle$ in 3D. Crucially, a vector is a **displacement** ("go $u_x$ right, $u_y$ up")—you can slide the arrow anywhere in space and it stays the *exact same vector*! Double bars $\|\mathbf{u}\|$ denote its length (**magnitude**).

```text
                  ^  u + v = <4, 4>
                 /|
                / |   Tip-to-tail (parallelogram law):
          v    /  |   Start at tail of u, walk along u = <3, 1>,
       <1,3>  /   |   then walk along v = <1, 3> to land at <4, 4>!
             /   ^
            /  .'  u = <3, 1>
           *.'
```

Core geometric operations on vectors:
- **Magnitude** (Pythagoras in 2D or 3D!): $\|\mathbf{u}\| = \sqrt{u_x^2 + u_y^2}$ in 2D, and $\|\mathbf{u}\| = \sqrt{u_x^2 + u_y^2 + u_z^2}$ in 3D.
- **Vector addition (tip-to-tail):** Add component by component: $\langle 3, 1 \rangle + \langle 1, 3 \rangle = \langle 4, 4 \rangle$.
- **Scalar multiplication (stretching/flipping):** Multiply every component by a number $k$: $2\langle 3, -1 \rangle = \langle 6, -2 \rangle$ (twice as long, same direction), while $-1\langle 3, -1 \rangle = \langle -3, 1 \rangle$ reverses direction $180^\circ$.
- **Dot product (testing angles!):** Multiply matching components and add them into a single number:
  $$\mathbf{u} \cdot \mathbf{v} = u_x v_x + u_y v_y \quad (\text{in 3D: } u_x v_x + u_y v_y + u_z v_z)$$
  Geometrically, $\mathbf{u} \cdot \mathbf{v} = \|\mathbf{u}\|\|\mathbf{v}\|\cos\theta$ (where $\theta$ is the angle between them). Therefore, two nonzero vectors are **perpendicular** ($\theta = 90^\circ$, $\cos 90^\circ = 0$) if and only if **$\mathbf{u} \cdot \mathbf{v} = 0$**! Check $\langle 2, 3 \rangle \cdot \langle -3, 2 \rangle = -6 + 6 = 0$—matching our negative-reciprocal slope rule!

### Watch Out: Common Traps

- **Flipping signs on the center $(h, k)$:** In $(x - 3)^2 + (y + 2)^2 = 25$, the center is $(+3, -2)$, NOT $(-3, +2)$! Ask: "what values of $x$ and $y$ make the parentheses equal to zero?"
- **Forgetting to take the square root of $r^2$:** In $(x - 3)^2 + (y + 2)^2 = 25$, the radius is $\sqrt{25} = 5$, NOT $25$!
- **Confusing a point with a vector:** The point $(3, 1)$ is one fixed address; the vector $\langle 3, 1 \rangle$ is the *move* "3 right, 1 up" from *any* starting point. To get the vector from $A(x_1, y_1)$ to $B(x_2, y_2)$, subtract **tip minus tail**: $\langle x_2 - x_1,\; y_2 - y_1 \rangle$.

### Try It Yourself

1. **(Warm-up)** Find the distance between $A(-2, 1)$ and $B(4, 9)$, and find their midpoint.

<details>
<summary>Hint</summary>

Compute $\Delta x = 4 - (-2) = 6$ and $\Delta y = 9 - 1 = 8$, then apply Pythagoras!

</details>

<details>
<summary>Step-by-Step Solution</summary>

- **Distance:** $d = \sqrt{(4 - (-2))^2 + (9 - 1)^2} = \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = \sqrt{100} = 10$.
- **Midpoint:** $M = \left(\frac{-2 + 4}{2},\; \frac{1 + 9}{2}\right) = (1, 5)$.

</details>

2. **(Core)** Identify the conic section, its center, and its key dimensions: (a) $\dfrac{(x - 1)^2}{25} + \dfrac{(y + 2)^2}{9} = 1$, and (b) $x^2 + 8x + y^2 - 2y = 8$.

<details>
<summary>Hint</summary>

In (a), compare with the ellipse equation to read off $(h, k)$, $a = \sqrt{25}$, $b = \sqrt{9}$, and focus distance $c = \sqrt{a^2 - b^2}$. In (b), complete the square for both $x$ and $y$!

</details>

<details>
<summary>Step-by-Step Solution</summary>

- **(a)** **Ellipse** centered at $(1, -2)$, with horizontal semi-major axis $a = 5$ and vertical semi-minor axis $b = 3$. Its two foci lie at distance $c = \sqrt{25 - 9} = 4$ left and right of the center: at $(-3, -2)$ and $(5, -2)$.
- **(b)** Add $\left(\frac{8}{2}\right)^2 = 16$ and $\left(\frac{-2}{2}\right)^2 = 1$ to both sides:
  $$(x^2 + 8x + 16) + (y^2 - 2y + 1) = 8 + 16 + 1 \implies (x + 4)^2 + (y - 1)^2 = 25$$
  This is a **circle** centered at $(-4, 1)$ with radius $r = \sqrt{25} = 5$.

</details>

3. **(Core)** Given 3D vectors $\mathbf{u} = \langle 2, -1, 2 \rangle$ and $\mathbf{v} = \langle 1, 4, 1 \rangle$, compute $\mathbf{u} + 2\mathbf{v}$, $\|\mathbf{u}\|$, and $\mathbf{u} \cdot \mathbf{v}$. Are $\mathbf{u}$ and $\mathbf{v}$ perpendicular?

<details>
<summary>Hint</summary>

Add and scale component-by-component. For perpendicularity, check whether the dot product equals $0$!

</details>

<details>
<summary>Step-by-Step Solution</summary>

- $\mathbf{u} + 2\mathbf{v} = \langle 2, -1, 2 \rangle + \langle 2, 8, 2 \rangle = \langle 4, 7, 4 \rangle$.
- $\|\mathbf{u}\| = \sqrt{2^2 + (-1)^2 + 2^2} = \sqrt{4 + 1 + 4} = \sqrt{9} = 3$.
- $\mathbf{u} \cdot \mathbf{v} = 2(1) + (-1)(4) + 2(1) = 2 - 4 + 2 = 0$.

Because $\mathbf{u} \cdot \mathbf{v} = 0$ and neither vector is zero, **yes, $\mathbf{u}$ and $\mathbf{v}$ are perpendicular**!

</details>

4. **(Stretch)** Find the equation of the line passing through $(4, 1)$ that is perpendicular to the line $2x + 3y = 6$.

<details>
<summary>Hint</summary>

First rewrite $2x + 3y = 6$ in slope-intercept form $y = mx + b$ to read its slope $m_1$, then take the negative reciprocal $m_2 = -\frac{1}{m_1}$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

1. Solve $2x + 3y = 6$ for $y$: $3y = -2x + 6 \implies y = -\frac{2}{3}x + 2$, so $m_1 = -\frac{2}{3}$.
2. Perpendicular slope: $m_2 = \frac{3}{2}$ (check: $-\frac{2}{3} \cdot \frac{3}{2} = -1$).
3. Use point $(4, 1)$: $y - 1 = \frac{3}{2}(x - 4) \implies y = \frac{3}{2}x - 6 + 1 = \frac{3}{2}x - 5$.

Check $(4, 1)$: $\frac{3}{2}(4) - 5 = 6 - 5 = 1$. Matches!

</details>

### Bridge Forward

Geometric vectors in 2D and 3D launch the entire subject of **Volume 06 (Linear Algebra)**, where matrices stretch, rotate, and shear vectors in any dimension (powering 3D games and AI neural networks!). And in **Volume 08 (Multivariable Calculus)**, 3D surfaces and vector fields describe gravity, wind flow, and electromagnetism.

---

## Chapter 3.5: Trigonometry — From Right Triangles to the Unit Circle and Radians

### The Big Picture

How do you measure the height of Mount Everest without dropping a tape measure from the summit, or track the height of a passenger cabin on a turning Ferris wheel? Both puzzles connect an **angle** to a **ratio of lengths**.

That bridge is **trigonometry** (literally "triangle measurement"). We start inside a familiar right triangle, then immediately set trigonometry free onto the **unit circle** so it handles *any* angle—even $150^\circ$, $-45^\circ$, or ten full spins—and discover why mathematicians prefer **radians** over degrees!

### Step-by-Step Exploration

#### Right-Triangle Trigonometry via Similarity

Pick any acute angle $\theta$ (Greek letter *theta*) inside a right triangle. Remember Chapter 3.1: every right triangle sharing angle $\theta$ is **similar** (AA), so the ratios of its sides depend **only on $\theta$**, never on how big the triangle is!

```text
                  /|
                 / |
      hypotenuse/  | opposite (across from theta)
               /   |
              / t  |
             /_____|
            adjacent (next to theta)
```

We name the three fundamental side ratios:

$$
\sin\theta = \frac{\text{opposite}}{\text{hypotenuse}}, \qquad \cos\theta = \frac{\text{adjacent}}{\text{hypotenuse}}, \qquad \tan\theta = \frac{\text{opposite}}{\text{adjacent}} = \frac{\sin\theta}{\cos\theta}
$$

*(Many people remember them with the mnemonic **SOH-CAH-TOA**.)*

Where do the famous exact values for $30^\circ$, $45^\circ$, and $60^\circ$ come from? Don't memorize a mystery chart—slice two simple shapes!
- **Slice a $1 \times 1$ square diagonally:** creates a $45^\circ\text{-}45^\circ\text{-}90^\circ$ triangle with legs $1, 1$ and hypotenuse $\sqrt{2}$. Immediately $\sin 45^\circ = \cos 45^\circ = \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}$ and $\tan 45^\circ = 1$!
- **Slice a $2 \times 2 \times 2$ equilateral triangle down the middle:** creates a $30^\circ\text{-}60^\circ\text{-}90^\circ$ triangle with short leg $1$, hypotenuse $2$, and tall leg $\sqrt{2^2 - 1^2} = \sqrt{3}$! Immediately $\sin 30^\circ = \frac{1}{2}$, $\cos 30^\circ = \frac{\sqrt{3}}{2}$, $\sin 60^\circ = \frac{\sqrt{3}}{2}$, $\cos 60^\circ = \frac{1}{2}$!

#### Setting Angles Free: The Unit Circle

A right triangle can only hold acute angles between $0^\circ$ and $90^\circ$. What could $\sin(150^\circ)$ or $\cos(180^\circ)$ mean?

Draw a circle of **radius $1$** centered at the origin ($x^2 + y^2 = 1$)—the **unit circle**. Start at $(1, 0)$ and rotate counterclockwise by *any* angle $\theta$ to land at a point $(x, y)$ on the rim!

```text
                        (0, 1)  90 deg (pi/2)
                          |
               QII     .-----.    QI
           (-, +)    .'   |  /`.  (+, +)  P = (cos t, sin t)
                    /     | /   \
  (-1, 0)  --------+------+--t---+-------- (1, 0)  0 deg (0 rad)
  180 deg (pi)      \     |     /
               QIII  '.   |   .'  QIV
           (-, -)      '-----'    (+, -)
                          |
                       (0, -1)  270 deg (3pi/2)
```

In Quadrant I, dropping a vertical line from $P(x, y)$ makes a right triangle with **hypotenuse $= 1$**, adjacent $= x$, and opposite $= y$—so $\cos\theta = \frac{x}{1} = x$ and $\sin\theta = \frac{y}{1} = y$! We simply **keep that exact definition for EVERY angle $\theta$**:

$$
x = \cos\theta, \qquad y = \sin\theta, \qquad \tan\theta = \frac{y}{x} = \frac{\sin\theta}{\cos\theta} \quad (\cos\theta \neq 0)
$$

Check what this unlocks immediately:
- At $90^\circ$: point is $(0, 1)$, so $\cos 90^\circ = 0$, $\sin 90^\circ = 1$, and $\tan 90^\circ$ is undefined (dividing by $0$).
- At $180^\circ$: point is $(-1, 0)$, so $\cos 180^\circ = -1$, $\sin 180^\circ = 0$.
- At $150^\circ$: sits in Quadrant II, $30^\circ$ above the negative $x$-axis, so $x$ is negative and $y$ is positive: $\cos 150^\circ = -\frac{\sqrt{3}}{2}$ and $\sin 150^\circ = +\frac{1}{2}$!

#### Why Radians Beat Degrees

Why does a circle have $360^\circ$? Pure human history—ancient Babylonians liked base-60 and noticed a year takes roughly $360$ days. There is nothing mathematically special about $360$.

Mathematics has a **natural** unit of angle built straight out of the circle itself: the **radian**. Walk along a circle of radius $r$ until the curved arc you walked equals **one exact radius** ($s = r$). The angle you swept out is **$1\text{ radian}$** ($\approx 57.3^\circ$)!

In general, an angle in radians is simply the ratio of arc length to radius:

$$
\theta = \frac{s}{r} \qquad \Longleftrightarrow \qquad s = r\theta
$$

Because a full circle's circumference is $s = 2\pi r$, a full $360^\circ$ turn is **$2\pi$ radians**, and half a turn is **$180^\circ = \pi\text{ radians}$**!

| Degrees | $0^\circ$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ | $180^\circ$ | $270^\circ$ | $360^\circ$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Radians** | $0$ | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ | $\pi$ | $\frac{3\pi}{2}$ | $2\pi$ |
| **$\sin\theta$** | $0$ | $\frac{1}{2}$ | $\frac{\sqrt{2}}{2}$ | $\frac{\sqrt{3}}{2}$ | $1$ | $0$ | $-1$ | $0$ |
| **$\cos\theta$** | $1$ | $\frac{\sqrt{3}}{2}$ | $\frac{\sqrt{2}}{2}$ | $\frac{1}{2}$ | $0$ | $-1$ | $0$ | $1$ |

Why do scientists and mathematicians overwhelmingly prefer radians? Two huge payoffs:
1. **Clean geometry formulas:** Arc length is just $s = r\theta$, and sector area is just $A = \frac{\theta}{2\pi}(\pi r^2) = \frac{1}{2}r^2\theta$—all those clunky $\frac{\pi}{180}$ factors vanish!
2. **Clean calculus:** In Volume 05, you will see that the slope (derivative) of $\sin(x)$ is $\cos(x)$ **only when $x$ is measured in radians** (in degrees, an annoying $\frac{\pi}{180}$ factor leaks out every time!).

#### Worked Example: Cliff Height and Unit-Circle Angles

1. Standing $40\text{ m}$ away from the base of a vertical cliff, you look up at $60^\circ$ to its top. Find the cliff height $h$.
   - Relative to $60^\circ$, $h$ is opposite and $40\text{ m}$ is adjacent, so use tangent:
     $$\tan(60^\circ) = \frac{h}{40} \implies \sqrt{3} = \frac{h}{40} \implies h = 40\sqrt{3} \approx 69.28\text{ m}$$
2. Convert $225^\circ$ to radians and find exact $\cos(225^\circ)$ and $\sin(225^\circ)$.
   - Multiply by $\frac{\pi}{180^\circ}$: $225^\circ \cdot \frac{\pi}{180^\circ} = \frac{5\pi}{4}\text{ rad}$.
   - $225^\circ = 180^\circ + 45^\circ$ lands in **Quadrant III** (both $x$ and $y$ negative, reference angle $45^\circ$):
     $$\cos\!\left(\frac{5\pi}{4}\right) = -\frac{\sqrt{2}}{2}, \qquad \sin\!\left(\frac{5\pi}{4}\right) = -\frac{\sqrt{2}}{2}$$

### Watch Out: Common Traps

- **Wrong calculator mode (DEG vs. RAD):** Entering $\sin(30)$ in Radian mode computes $\sin(30\text{ rad}) \approx -0.988$, NOT $\sin(30^\circ) = 0.5$! Always check which unit you are using.
- **Treating $\sin(\theta)$ as multiplication:** $\sin$ is a function (like $f(\theta)$), NEVER a number multiplying $\theta$—so $\frac{\sin(2\theta)}{2} \neq \sin(\theta)$!
- **Mixing up signs in Quadrants II, III, IV:** Never guess signs—picture the point $(x, y) = (\cos\theta, \sin\theta)$ on the unit circle! Left of the $y$-axis means $\cos\theta < 0$; below the $x$-axis means $\sin\theta < 0$.

### Try It Yourself

1. **(Warm-up)** Convert $135^\circ$ and $300^\circ$ into exact radians (as multiples of $\pi$), and convert $\frac{2\pi}{3}\text{ rad}$ into degrees.

<details>
<summary>Hint</summary>

Multiply degrees by $\frac{\pi}{180^\circ}$ to get radians, and replace $\pi$ with $180^\circ$ to go from radians back to degrees!

</details>

<details>
<summary>Step-by-Step Solution</summary>

- $135^\circ \times \frac{\pi}{180^\circ} = \frac{3\pi}{4}\text{ rad}$.
- $300^\circ \times \frac{\pi}{180^\circ} = \frac{5\pi}{3}\text{ rad}$.
- $\frac{2\pi}{3} \times \frac{180^\circ}{\pi} = 2 \times 60^\circ = 120^\circ$.

</details>

2. **(Core)** Use the unit circle to find exact values of $\sin\!\left(\frac{5\pi}{6}\right)$, $\cos\!\left(\frac{4\pi}{3}\right)$, and $\tan\!\left(\frac{3\pi}{4}\right)$.

<details>
<summary>Hint</summary>

Locate each angle's quadrant and acute reference angle from the $x$-axis: $\frac{5\pi}{6} = 150^\circ$ (QII, ref $30^\circ$), $\frac{4\pi}{3} = 240^\circ$ (QIII, ref $60^\circ$), and $\frac{3\pi}{4} = 135^\circ$ (QII, ref $45^\circ$).

</details>

<details>
<summary>Step-by-Step Solution</summary>

- $\sin\!\left(\frac{5\pi}{6}\right)$: Quadrant II ($y > 0$), reference angle $30^\circ \implies +\frac{1}{2}$.
- $\cos\!\left(\frac{4\pi}{3}\right)$: Quadrant III ($x < 0$), reference angle $60^\circ \implies -\frac{1}{2}$.
- $\tan\!\left(\frac{3\pi}{4}\right)$: Quadrant II, $\sin\frac{3\pi}{4} = \frac{\sqrt{2}}{2}$ and $\cos\frac{3\pi}{4} = -\frac{\sqrt{2}}{2} \implies \tan\frac{3\pi}{4} = \frac{\sqrt{2}/2}{-\sqrt{2}/2} = -1$.

</details>

3. **(Core)** A Ferris wheel has radius $15\text{ m}$. As the wheel turns through an angle of $\frac{2\pi}{5}\text{ rad}$, how far does a passenger cabin travel along the circular rim, and what is the area of the circular sector swept out by its spoke?

<details>
<summary>Hint</summary>

Because the angle is already in radians, plug directly into $s = r\theta$ and $A = \frac{1}{2}r^2\theta$!

</details>

<details>
<summary>Step-by-Step Solution</summary>

- **Arc length:** $s = r\theta = 15 \cdot \frac{2\pi}{5} = 6\pi \approx 18.85\text{ m}$.
- **Sector area:** $A = \frac{1}{2}r^2\theta = \frac{1}{2}(15^2)\left(\frac{2\pi}{5}\right) = \frac{1}{2}(225)\left(\frac{2\pi}{5}\right) = 45\pi \approx 141.37\text{ m}^2$.

</details>

4. **(Stretch)** Ryan flies a kite on a taut $50\text{ m}$ string angled at $30^\circ$ above horizontal. If his hand holds the reel $1.5\text{ m}$ above the flat ground, how high is the kite above the ground?

<details>
<summary>Hint</summary>

Find the vertical height of the kite *above Ryan's hand* using $\sin(30^\circ) = \frac{\text{opp}}{50}$, then remember to add the $1.5\text{ m}$ height of his hand!

</details>

<details>
<summary>Step-by-Step Solution</summary>

Let $y$ be the vertical distance from Ryan's hand to the kite:

$$
\sin(30^\circ) = \frac{y}{50} \implies \frac{1}{2} = \frac{y}{50} \implies y = 25\text{ m}
$$

Adding the $1.5\text{ m}$ height of his hand above the ground gives **$26.5\text{ meters}$**.

</details>

### Bridge Forward

In **Volume 05 (Calculus)**, the radian ratio $\frac{s}{r}$ gives the crucial limit $\lim_{\theta \to 0}\frac{\sin\theta}{\theta} = 1$, unlocking derivatives of all oscillating motions. And in **Volume 08 (Multivariable Calculus)**, describing points by radius and angle $(r, \theta)$ becomes **polar and spherical coordinates**, making circular and orbital physics vastly simpler!

---

## Chapter 3.6: Trig Waves, Key Identities, and Solving Any Triangle

### The Big Picture

Attach a glowing LED to the rim of a spinning bicycle wheel and roll it steadily across a dark room. The vertical height of the LED—$\sin\theta$—traces out a silky, endlessly repeating **wave**! Sound waves, radio broadcasts, alternating electricity, and ocean tides are all built out of sine and cosine waves.

In this chapter, we unwrap the unit circle into **wave graphs**, unlock the **fundamental trig identities** (including the angle addition formulas), and build the **Law of Sines** and **Law of Cosines** so you can solve *any* triangle—even when there isn't a $90^\circ$ corner in sight!

### Step-by-Step Exploration

#### Sine, Cosine, and Tangent as Waves

As angle $x$ increases around the unit circle over and over, $\sin(x)$ and $\cos(x)$ repeat cleanly every full turn of $2\pi$ radians:

```text
  y = sin(x)
   1 |     .---.                   .---.
     |   .'     '.               .'     '.
     |  /         \             /         \
   0 +-+-----------+-----------+-----------+---> x
     | 0          pi\         /2pi        3pi
     |               '.     .'
  -1 |                 '---'
     | <---- one period = 2*pi ---->
```

For a general wave $y = A\sin\!\big(B(x - C)\big) + D$ (or with $\cos$):
- **Amplitude $|A|$:** how tall the peaks rise above the midline (for plain $\sin x$, amplitude $= 1$).
- **Period $\frac{2\pi}{|B|}$:** the horizontal length of one complete cycle (higher $|B|$ packs more wiggles in, shortening the period!).
- **Phase shift $C$:** slides the wave horizontally ($\cos x = \sin(x + \frac{\pi}{2})$ is just sine shifted left by $\frac{\pi}{2}$!).
- **Vertical shift $D$:** raises or lowers the centerline $y = D$.

Meanwhile, $\tan(x) = \frac{\sin x}{\cos x}$ repeats every **$\pi$ radians** (period $\pi$) and shoots to $+\infty$ and $-\infty$ at vertical asymptotes wherever $\cos x = 0$ ($x = \pm\frac{\pi}{2}, \pm\frac{3\pi}{2}, \dots$).

#### Key Trigonometric Identities

An **identity** is an equation true for *every* angle where both sides are defined:

1. **The Pythagorean Identity:** Because $(\cos\theta, \sin\theta)$ sits right on the unit circle $x^2 + y^2 = 1$:
   $$\sin^2\theta + \cos^2\theta = 1$$
   *(Notation note: $\sin^2\theta$ means $(\sin\theta)^2$.)* Dividing every term by $\cos^2\theta$ (when $\cos\theta \neq 0$) immediately produces a second identity: $\tan^2\theta + 1 = \sec^2\theta$, where **secant** is $\sec\theta = \frac{1}{\cos\theta}$.
2. **Symmetry (Even/Odd):** Flipping an angle below the $x$-axis keeps its $x$-coordinate intact and flips its $y$-coordinate:
   $$\cos(-\theta) = \cos\theta \quad (\text{even}), \qquad \sin(-\theta) = -\sin\theta \quad (\text{odd})$$
3. **Angle Addition Formulas:** What happens when you rotate by $\alpha$, then rotate *further* by $\beta$? Imagine a unit vector rotated by $\alpha + \beta$, built as the sum of two perpendicular right-triangle legs of lengths $\cos\beta$ (pointing along angle $\alpha$) and $\sin\beta$ (pointing $90^\circ$ counterclockwise from $\alpha$, so its horizontal component points **left** by $\sin\beta\sin\alpha$ and its vertical component points **up** by $\sin\beta\cos\alpha$):
   - Total $x$-coordinate: $\cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta$
   - Total $y$-coordinate: $\sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta$

   Setting $\beta = \alpha$ gives the **double-angle formulas** for free:
   $$\sin(2\theta) = 2\sin\theta\cos\theta, \qquad \cos(2\theta) = \cos^2\theta - \sin^2\theta$$

**Worked Example:** Find the exact value of $\cos(75^\circ)$ without a calculator! Split $75^\circ = 45^\circ + 30^\circ$:

$$
\cos(45^\circ + 30^\circ) = \cos 45^\circ \cos 30^\circ - \sin 45^\circ \sin 30^\circ = \frac{\sqrt{2}}{2}\cdot\frac{\sqrt{3}}{2} - \frac{\sqrt{2}}{2}\cdot\frac{1}{2} = \frac{\sqrt{6} - \sqrt{2}}{4}
$$

#### Solving ANY Triangle: Law of Sines and Law of Cosines

Label any triangle's angles $A, B, C$ and the side lengths **opposite** them $a, b, c$:

**1. The Law of Sines:** Drop a perpendicular altitude $h$ from vertex $C$ to the line containing base $AB$. In the two right triangles formed (using $\sin(180^\circ - A) = \sin A$ if angle $A$ happens to be obtuse!), we get $h = b\sin A$ and $h = a\sin B$. Setting them equal gives $b\sin A = a\sin B$; dividing by $ab$ and repeating from another vertex proves:

$$
\frac{\sin A}{a} = \frac{\sin B}{b} = \frac{\sin C}{c}
$$

**2. The Law of Cosines (Generalized Pythagoras!):** Place vertex $C$ at the origin $(0, 0)$, side $a$ along the positive $x$-axis to $B(a, 0)$, and side $b$ at angle $C$ to $A(b\cos C, b\sin C)$. By the Distance Formula, the squared length $c^2$ between $A$ and $B$ is:

$$
\begin{aligned}
c^2 &= (b\cos C - a)^2 + (b\sin C - 0)^2 \\
    &= b^2\cos^2 C - 2ab\cos C + a^2 + b^2\sin^2 C \\
    &= a^2 + b^2(\cos^2 C + \sin^2 C) - 2ab\cos C
\end{aligned}
$$

Since $\cos^2 C + \sin^2 C = 1$, we arrive at:

$$
c^2 = a^2 + b^2 - 2ab\cos C
$$

Look how satisfying that is: when $C = 90^\circ$, $\cos 90^\circ = 0$ and the correction term vanishes—giving right back the Pythagorean Theorem $c^2 = a^2 + b^2$!

**Worked Example:** In $\triangle ABC$, $a = 5$, $b = 8$, and included angle $C = 60^\circ$. Find side $c$:

$$
c^2 = 5^2 + 8^2 - 2(5)(8)\cos(60^\circ) = 25 + 64 - 80\left(\frac{1}{2}\right) = 89 - 40 = 49 \implies c = 7
$$

### Watch Out: Common Traps

- **Distributing $\sin$ or $\cos$ across addition:** $\sin(\alpha + \beta)$ is NEVER $\sin\alpha + \sin\beta$! Counterexample: $\sin(30^\circ + 60^\circ) = \sin 90^\circ = 1$, whereas $\sin 30^\circ + \sin 60^\circ = 0.5 + 0.866 = 1.366$ (sine can't even exceed $1$!).
- **Flipping the sign inside $\cos(\alpha + \beta)$:** Remember cosine addition has a **minus** sign ($\cos\alpha\cos\beta - \sin\alpha\sin\beta$), while sine addition has a **plus** sign!
- **Forgetting the ambiguous SSA case in the Law of Sines:** Because $\sin(180^\circ - \theta) = \sin\theta$, solving $\sin B = 0.5$ yields *two* possible triangle angles ($30^\circ$ and $150^\circ$). Always check whether the obtuse possibility still leaves room under $180^\circ$!
- **Dropping the minus sign on $\cos C$ for obtuse angles:** In the Law of Cosines, if $C > 90^\circ$, then $\cos C$ is **negative**, so $-2ab\cos C$ becomes **positive**—making $c^2 > a^2 + b^2$, just as geometry demands!

### Try It Yourself

1. **(Warm-up)** Find the amplitude and period of $y = 3\sin(2x)$. Then find the exact value of $\cos\theta$ given that $\sin\theta = \frac{3}{5}$ and $\theta$ lies in Quadrant II.

<details>
<summary>Hint</summary>

Compare with $A\sin(Bx)$ where period $= \frac{2\pi}{|B|}$. For $\cos\theta$, use $\sin^2\theta + \cos^2\theta = 1$ and pick the negative root for Quadrant II!

</details>

<details>
<summary>Step-by-Step Solution</summary>

- **Wave properties:** Amplitude $= |3| = 3$; period $= \frac{2\pi}{2} = \pi$.
- **Cosine in QII:** $\cos^2\theta = 1 - \left(\frac{3}{5}\right)^2 = 1 - \frac{9}{25} = \frac{16}{25} \implies \cos\theta = \pm\frac{4}{5}$. Since $x$-coordinates are negative in Quadrant II, $\cos\theta = -\frac{4}{5}$.

</details>

2. **(Core)** Use the sine angle addition formula to compute the exact value of $\sin(75^\circ)$.

<details>
<summary>Hint</summary>

Write $75^\circ = 45^\circ + 30^\circ$ and expand $\sin(45^\circ + 30^\circ) = \sin 45^\circ\cos 30^\circ + \cos 45^\circ\sin 30^\circ$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

$$
\sin(75^\circ) = \sin(45^\circ + 30^\circ) = \frac{\sqrt{2}}{2}\cdot\frac{\sqrt{3}}{2} + \frac{\sqrt{2}}{2}\cdot\frac{1}{2} = \frac{\sqrt{6} + \sqrt{2}}{4}
$$

</details>

3. **(Core)** In $\triangle ABC$, angle $A = 30^\circ$, angle $B = 45^\circ$, and side $a = 6$. Use the Law of Sines to find the exact length of side $b$.

<details>
<summary>Hint</summary>

Set up $\frac{\sin 30^\circ}{6} = \frac{\sin 45^\circ}{b}$ and substitute the exact values $\sin 30^\circ = \frac{1}{2}$ and $\sin 45^\circ = \frac{\sqrt{2}}{2}$.

</details>

<details>
<summary>Step-by-Step Solution</summary>

$$
\frac{\sin 30^\circ}{6} = \frac{\sin 45^\circ}{b} \implies \frac{\frac{1}{2}}{6} = \frac{\frac{\sqrt{2}}{2}}{b} \implies \frac{1}{12} = \frac{\sqrt{2}}{2b}
$$

Cross-multiply: $2b = 12\sqrt{2} \implies b = 6\sqrt{2}$.

</details>

4. **(Stretch)** Two hikers leave base camp along straight trails separated by an angle of $120^\circ$. Hiker A walks $3\text{ km}$ and Hiker B walks $5\text{ km}$. Use the Law of Cosines to find the exact straight-line distance between them!

<details>
<summary>Hint</summary>

Careful with the sign of $\cos(120^\circ)$: $120^\circ$ is in Quadrant II with reference angle $60^\circ$, so $\cos(120^\circ) = -\frac{1}{2}$!

</details>

<details>
<summary>Step-by-Step Solution</summary>

Apply $c^2 = a^2 + b^2 - 2ab\cos C$ with $a = 3, b = 5, C = 120^\circ$:

$$
c^2 = 3^2 + 5^2 - 2(3)(5)\cos(120^\circ) = 9 + 25 - 30\left(-\frac{1}{2}\right) = 34 + 15 = 49
$$

Taking the positive root gives $c = \sqrt{49} = \mathbf{7\text{ km}}$!

</details>

### Bridge Forward

The angle addition formulas are secretly **matrix multiplication** of 2D rotation matrices in **Volume 06 (Linear Algebra)**! And combining sine and cosine waves of different frequencies becomes **Fourier Analysis** in **Volume 08 (Multivariable Calculus and Analysis)**—the mathematical engine behind MP3 audio, Wi-Fi signals, and MRI medical scanners.

---

## Chapter 3.7: Bending Space — A Journey into Non-Euclidean Geometry

### The Big Picture

Let's finish Volume 03 by blowing the roof off everything we proved in Chapter 3.1!

Imagine standing at Earth's **North Pole**. Walk straight south all the way down to the Equator. Turn $90^\circ$ left and walk a quarter of the way around the Equator. Turn $90^\circ$ left again and walk straight north right back to the North Pole. Look down at the giant triangle you just walked: every single one of its three corners is a crisp **$90^\circ$ right angle**—so its angles add up to **$270^\circ$**, NOT $180^\circ$!

Did our Chapter 3.1 proof have a mistake? No! Our proof was 100% airtight—*provided space is flat*. Change Euclid's Fifth Postulate, and whole new curved universes open up!

### Step-by-Step Exploration

#### The 2,000-Year Mystery of the Fifth Postulate

Ever since Euclid wrote *Elements*, mathematicians felt uneasy about his **Fifth Postulate** (through a point $P$ not on line $\ell$, there is *exactly one* line parallel to $\ell$). Unlike the first four postulates, it sounded complicated—almost like a theorem waiting to be proved.

For two thousand years, brilliant thinkers tried to prove Postulate 5 by assuming the opposite and hunting for a contradiction. In the 1800s, Nikolai Lobachevsky, János Bolyai, Carl Friedrich Gauss, and Bernhard Riemann made a shocking realization: **no contradiction ever comes!** Postulate 5 is completely independent of the first four—replacing it simply describes **curved space** instead of flat space!

#### Three Geometries Side by Side

What does a "straight line" even mean on a curved surface? It means a **geodesic**—the shortest path along the surface between two nearby points (the path an ant walks when it never steers left or right!).

```text
    EUCLIDEAN (Flat)           SPHERICAL (Sphere)          HYPERBOLIC (Saddle)
  +------------------+              .-"""-.                    \       /
  |        /\        |           .-'   |   '-.              .---\     /---.
  |       /  \       |          /   \  |  /   \            /     \   /     \
  |      /____\      |         |-----+---+-----|          |   )\  \_/  /(   |
  |  sum = 180 deg   |          \    |   |    /            \  '---___---'  /
  +------------------+           '-. |   | .-'              '----/   \----'
                                    '-...-'
                                 sum > 180 deg               sum < 180 deg
```

| Property | Euclidean (Flat) | Spherical / Elliptic (Sphere) | Hyperbolic (Saddle) |
| :--- | :--- | :--- | :--- |
| **Curvature** | Zero ($0$) | Positive ($> 0$) | Negative ($< 0$) |
| **"Straight lines" (geodesics)** | Ordinary straight lines | **Great circles** (equators & meridians) | Saddle geodesics (Poincaré disk arcs) |
| **Parallels to $\ell$ through $P \notin \ell$** | Exactly **$1$** | **$0$** (every two great circles cross!) | **Infinitely many** |
| **Triangle angle sum** | Always $= 180^\circ$ | Always **$> 180^\circ$** (up to $540^\circ$) | Always **$< 180^\circ$** (down toward $0^\circ$) |
| **Circumference of circle (radius $r$)** | $= 2\pi r$ | **$< 2\pi r$** | **$> 2\pi r$** (grows exponentially!) |

#### Spherical Geometry and Girard's Theorem

On a sphere, the straightest possible paths are **great circles**—circles sliced through the exact center of the sphere (like Earth's Equator and every line of longitude). Because every two great circles intersect at two opposite points, **parallel lines do not exist at all on a sphere!**

Even more astonishing: on a sphere of radius $R$, the amount by which a triangle's angle sum exceeds $180^\circ$ ($\pi$ radians) tells you its **exact area**!

> **Girard's Theorem:** For any spherical triangle on a sphere of radius $R$ with interior angles $\alpha, \beta, \gamma$ measured in **radians**, the area is proportional to the spherical excess $(\alpha + \beta + \gamma - \pi)$:

$$
\text{Area} = R^2(\alpha + \beta + \gamma - \pi)
$$

Let's test Girard's Theorem on our North Pole triangle ($\alpha = \beta = \gamma = 90^\circ = \frac{\pi}{2}$)!
- **Formula prediction:** $\text{Area} = R^2\!\left(\frac{\pi}{2} + \frac{\pi}{2} + \frac{\pi}{2} - \pi\right) = \frac{\pi}{2}R^2$.
- **Direct geometry check:** Our triangle covers $\frac{1}{4}$ of the Northern Hemisphere, which is $\frac{1}{8}$ of the entire sphere's surface area $4\pi R^2$: $\frac{4\pi R^2}{8} = \frac{\pi}{2}R^2$! Exact match!

Notice what this also explains: a tiny triangle drawn on a football field has minuscule area compared to Earth's huge radius $R \approx 6{,}371\text{ km}$, so its angle excess $\frac{\text{Area}}{R^2}$ is virtually zero—which is why Earth *looks* Euclidean locally!

#### Hyperbolic Geometry and Why Curved Space Matters in Physics

Flip curvature to negative and you enter **hyperbolic geometry**—a saddle-like world where every neighborhood has *more* room than flat space (think of ruffled lettuce leaves or crochet coral reefs!). Through a point off a line, **infinitely many** non-intersecting parallel lines pass, and triangles pinch inward so their angles sum to *less* than $180^\circ$. Artist M. C. Escher famously illustrated hyperbolic space inside a circle (the **Poincaré disk**) in his *Circle Limit* woodcuts, where identically sized fish appear to shrink toward the rim.

Non-Euclidean geometry is not just a math daydream:
- **Aviation:** Flights from New York to Tokyo curve far north over Alaska—that looks bent on a flat classroom map, yet on the spherical Earth it is a straight **great-circle geodesic**, saving thousands of kilometers!
- **Einstein's General Relativity:** In 1915, Albert Einstein used Bernhard Riemann's higher-dimensional curved geometry to reveal that **gravity is not an invisible rubber band—mass and energy literally curve 4D spacetime**, and planets and light rays simply follow geodesics through that curved geometry!

### Watch Out: Common Traps

- **Thinking lines of latitude are geodesics on a sphere:** Only the **Equator** is a great circle among latitudes! Circles like the Arctic Circle are *small circles* (their centers don't match Earth's center), so following them constantly curves toward the pole instead of going straight.
- **Thinking non-Euclidean geometry proves Euclid "wrong":** Euclid's theorems remain 100% true in flat Euclidean space! Non-Euclidean geometries are *additional* valid mathematical worlds built on different parallel postulates.
- **Assuming every spherical triangle has angle sum $270^\circ$:** Only our special octant triangle has sum $270^\circ$! On a sphere, the angle sum depends on the triangle's *size*: tiny triangles sum to barely above $180^\circ$, while huge triangles can approach $540^\circ$.

### Try It Yourself

1. **(Warm-up)** Explain in two or three sentences why the Equator is a geodesic ("straight line") on Earth, while the Arctic Circle ($66.5^\circ\text{ N}$) is not.

<details>
<summary>Hint</summary>

Check whether the plane slicing Earth along the Arctic Circle passes through Earth's center. If you fly between two cities on the Arctic Circle, is there a shorter path?

</details>

<details>
<summary>Step-by-Step Solution</summary>

A geodesic on a sphere must be a **great circle**—the intersection of the sphere with a plane passing directly through the sphere's center. The Equator is a great circle, so walking along it requires zero turning left or right. The Arctic Circle is a smaller circle centered near the North Pole (not Earth's center), so staying on it forces you to steer continuously northward; the actual shortest flight path between two points on it cuts closer to the North Pole!

</details>

2. **(Core)** On a sphere of radius $R = 10\text{ m}$, a spherical triangle has angles $100^\circ$, $100^\circ$, and $100^\circ$. Convert the angle sum to radians, use Girard's Theorem to find the triangle's exact area, and compute what fraction of the sphere's total surface area ($4\pi R^2$) it covers.

<details>
<summary>Hint</summary>

Total angle sum is $300^\circ = \frac{5\pi}{3}\text{ rad}$. Subtract $\pi$ to get the spherical excess, then multiply by $R^2 = 100$!

</details>

<details>
<summary>Step-by-Step Solution</summary>

1. Sum of angles: $100^\circ + 100^\circ + 100^\circ = 300^\circ = 300 \cdot \frac{\pi}{180} = \frac{5\pi}{3}\text{ rad}$.
2. Spherical excess: $\frac{5\pi}{3} - \pi = \frac{2\pi}{3}\text{ rad}$.
3. Area by Girard's Theorem:
   $$\text{Area} = R^2\left(\frac{2\pi}{3}\right) = 10^2 \cdot \frac{2\pi}{3} = \frac{200\pi}{3}\text{ m}^2$$
4. Total sphere surface area $= 4\pi(10^2) = 400\pi\text{ m}^2$. Fraction covered:
   $$\frac{200\pi / 3}{400\pi} = \frac{1}{6}\text{ of the entire sphere!}$$

</details>

3. **(Stretch)** Start at the North Pole, walk south to the Equator, turn $90^\circ$ left and walk **$\frac{1}{6}$** of the way around the Equator, then turn $90^\circ$ left and walk north back to the North Pole. Find all three angles of this spherical triangle, its area using Girard's Theorem, and confirm that the fraction of the sphere's surface matches plain common-sense symmetry!

<details>
<summary>Hint</summary>

Walking $\frac{1}{6}$ of the full $360^\circ$ Equator creates an angle of $\frac{360^\circ}{6} = 60^\circ$ up at the North Pole!

</details>

<details>
<summary>Step-by-Step Solution</summary>

- **Angles:** Both corners on the Equator are $90^\circ$ ($\frac{\pi}{2}$), and the corner at the North Pole sweeps $\frac{1}{6}$ of a full turn: $\frac{360^\circ}{6} = 60^\circ$ ($\frac{\pi}{3}$).
- **Angle sum:** $90^\circ + 90^\circ + 60^\circ = 240^\circ = \frac{4\pi}{3}\text{ rad}$.
- **Area by Girard's Theorem:**
  $$\text{Area} = R^2\left(\frac{4\pi}{3} - \pi\right) = \frac{\pi}{3}R^2$$
- **Fraction of the sphere:** $\dfrac{\frac{\pi}{3}R^2}{4\pi R^2} = \dfrac{1}{12}$.
- **Symmetry check:** This triangle is $\frac{1}{6}$ of the Northern Hemisphere, and the Northern Hemisphere is $\frac{1}{2}$ of the whole sphere—and $\frac{1}{6} \times \frac{1}{2} = \frac{1}{12}$! Matches 100%!

</details>

### Bridge Forward

You have just completed the classical foundations of mathematics! From here, the universe opens wide: **Volume 04 (Logic, Sets, and Discrete Mathematics)** turns axiomatic reasoning and independence into formal proof theory; **Volume 08 (Multivariable Calculus and Analysis)** extends calculus to curved 3D vector fields, differential equations, Fourier waves, and real/complex analysis; **Volume 09 (Abstract Algebra and Topology, Chapter 9.6)** introduces **topology, manifolds, and differential geometry**—asking both what survives when you stretch space like rubber and how **Gaussian curvature** measures bending at every point on a smooth surface; and **Volume 10 (Foundations and Frontiers)** brings the entire story together at the cutting edge of modern math and physics!
