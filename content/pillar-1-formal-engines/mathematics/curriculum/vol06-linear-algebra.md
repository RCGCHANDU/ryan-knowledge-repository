# Volume 06: Linear Algebra — Space, Transformations & High Dimensions

> **Big Idea:** Linear algebra turns geometry into fast arithmetic and giant tables of numbers into living, moving spaces—powering everything from 3D video games and search engines to quantum physics and modern AI.
> **Prerequisites:** Volumes 01–03 (algebra, systems of equations, coordinate geometry, basic vectors and trigonometry). Volume 05 is helpful for connections, though not strictly required.
> **Estimated Pace:** 4–6 weeks at 30–45 minutes per day. Picture every matrix moving a grid—do not treat matrices as dead boxes of numbers!

---

## Chapter 6.1: Vectors, Linear Combinations, Span & Linear Independence

### The Big Picture

Suppose you are designing a video game character. To describe the character's position in 3D space, you need $3$ numbers: $(x, y, z)$. To describe a student's scores across $5$ subjects, you need $5$ numbers. To describe a $100 \times 100$ grayscale photo, you need $10{,}000$ brightness numbers!

Linear algebra handles 2D, 3D, and 10,000-D with the **exact same language** by bundling ordered lists of numbers into objects called **vectors**. Best of all, the visual pictures we draw in 2D and 3D stay surprisingly faithful even in 10,000 dimensions!

### Step-by-Step Exploration

#### 1. Vectors: Two Faces of the Same Idea

A **vector** wears two hats at once:
- **To a physicist / geometer:** An arrow with a length and a direction, anchored at the origin $(0, 0)$ (in $\mathbb{R}^2$) or $(0, 0, 0)$ (in $\mathbb{R}^3$).
- **To a computer scientist / algebraist:** An ordered column of real numbers, written in boldface like $\mathbf{v} = \begin{bmatrix} 3 \\ 2 \end{bmatrix} \in \mathbb{R}^2$.

**Symbol Decoder:**
| Symbol | Plain-English meaning |
| :--- | :--- |
| $\mathbb{R}^n$ | The set of all ordered lists of $n$ real numbers ($n$-dimensional space). |
| $\mathbf{v}, \mathbf{w}$ | Vectors (bold lowercase letters; written $\vec{v}$ by hand). |
| $c, k$ | **Scalars** — ordinary single real numbers that *scale* (stretch, shrink, or flip) vectors. |
| $\mathbf{0}$ | The **zero vector** $\begin{bmatrix} 0 \\ 0 \end{bmatrix}$ (origin, zero length). |

Two simple operations power all of linear algebra:
1. **Vector Addition** (add entry by entry; geometrically, walk tip-to-tail!):
   $$\begin{bmatrix} 3 \\ 1 \end{bmatrix} + \begin{bmatrix} 1 \\ 2 \end{bmatrix} = \begin{bmatrix} 4 \\ 3 \end{bmatrix}.$$
2. **Scalar Multiplication** (multiply every entry by $c$; geometrically, stretch by $|c|$, reversing direction if $c < 0$):
   $$2 \begin{bmatrix} 3 \\ 1 \end{bmatrix} = \begin{bmatrix} 6 \\ 2 \end{bmatrix}, \qquad -1 \begin{bmatrix} 3 \\ 1 \end{bmatrix} = \begin{bmatrix} -3 \\ -1 \end{bmatrix}.$$

#### 2. Linear Combinations and Span

Mix vector addition and scalar multiplication together and you get a **linear combination** of vectors $\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_k$:
$$c_1 \mathbf{v}_1 + c_2 \mathbf{v}_2 + \dots + c_k \mathbf{v}_k \qquad (c_1, \dots, c_k \in \mathbb{R}).$$
Think of $\mathbf{v}_1$ and $\mathbf{v}_2$ as two allowed compass directions you can step along (forward or backward by any real amount $c_1, c_2$). The set of **every destination you can reach** is called their **span**, written $\text{span}\{\mathbf{v}_1, \mathbf{v}_2\}$!

Look at the three possibilities for the span of two vectors in 2D ($\mathbb{R}^2$):
```text
Case 1: Independent vectors       Case 2: Collinear vectors      Case 3: Both zero
      ^ v2                              / v2 = 2*v1
     /                                 /
    /   ---> v1                       / v1                            . (0,0)
   *                                 *
Span = ENTIRE 2D plane R^2!       Span = just ONE 1D line!       Span = just the origin!
```
In 3D ($\mathbb{R}^3$):
- One nonzero vector spans a **line** through the origin.
- Two non-collinear vectors span a flat **plane** through the origin.
- Three vectors (where the third pokes *out* of the first two's plane) span **all of 3D space $\mathbb{R}^3$**!

**Worked Example 1:** *Can $\mathbf{b} = \begin{bmatrix} 5 \\ 7 \end{bmatrix}$ be reached using $\mathbf{v}_1 = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$ and $\mathbf{v}_2 = \begin{bmatrix} 3 \\ 1 \end{bmatrix}$?*
We need scalars $c_1, c_2$ such that $c_1 \begin{bmatrix} 1 \\ 2 \end{bmatrix} + c_2 \begin{bmatrix} 3 \\ 1 \end{bmatrix} = \begin{bmatrix} 5 \\ 7 \end{bmatrix}$, which gives the system:
$$c_1 + 3c_2 = 5, \qquad 2c_1 + c_2 = 7.$$
Double the first equation ($2c_1 + 6c_2 = 10$) and subtract the second: $5c_2 = 3 \implies c_2 = \frac{3}{5}$. Then $c_1 = 5 - \frac{9}{5} = \frac{16}{5}$. Check: $\frac{16}{5}(1, 2) + \frac{3}{5}(3, 1) = (\frac{25}{5}, \frac{35}{5}) = (5, 7)$! Yes, $\mathbf{b} \in \text{span}\{\mathbf{v}_1, \mathbf{v}_2\}$.

#### 3. Linear Independence: Detecting Redundant Directions

Suppose you are given $\mathbf{v}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$, $\mathbf{v}_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, and $\mathbf{v}_3 = \begin{bmatrix} 2 \\ 3 \end{bmatrix}$. Notice $\mathbf{v}_3 = 2\mathbf{v}_1 + 3\mathbf{v}_2$: $\mathbf{v}_3$ adds **zero new reach**—it is already trapped inside $\text{span}\{\mathbf{v}_1, \mathbf{v}_2\}$! We call $\{\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3\}$ **linearly dependent**.

A set of vectors $\{\mathbf{v}_1, \dots, \mathbf{v}_k\}$ is **linearly independent** if **no vector is redundant** (removing any one of them actually shrinks the span!). Algebraically, there is a single razor-sharp test for this:
> $\{\mathbf{v}_1, \dots, \mathbf{v}_k\}$ is **linearly independent** $\iff$ the vector equation
> $$c_1 \mathbf{v}_1 + c_2 \mathbf{v}_2 + \dots + c_k \mathbf{v}_k = \mathbf{0}$$
> has **ONLY the trivial solution** $c_1 = c_2 = \dots = c_k = 0$.

Why is that equivalent to "no redundant vectors"? Because if there *is* a nonzero solution—say $2\mathbf{v}_1 + 3\mathbf{v}_2 - 1\mathbf{v}_3 = \mathbf{0}$—you can solve for a vector with a nonzero coefficient: $\mathbf{v}_3 = 2\mathbf{v}_1 + 3\mathbf{v}_2$, proving it was redundant all along!

### Watch Out: Common Traps

1. **Thinking any set containing $\mathbf{0}$ can be linearly independent.** Never! Because $1 \cdot \mathbf{0} + 0 \cdot \mathbf{v}_1 + \dots = \mathbf{0}$ is a nontrivial solution ($c_0 = 1 \neq 0$). Any set containing the zero vector is automatically linearly **dependent**.
2. **Assuming 3 vectors in $\mathbb{R}^2$ could be independent.** In 2D space, at most **2** vectors can be linearly independent; a 3rd vector is always a linear combination of the others (in general, any set of more than $n$ vectors in $\mathbb{R}^n$ is automatically linearly dependent!).
3. **Thinking "linearly independent" means "pairwise non-parallel."** In $\mathbb{R}^3$, consider $\mathbf{v}_1 = (1, 0, 0)$, $\mathbf{v}_2 = (0, 1, 0)$, and $\mathbf{v}_3 = (1, 1, 0)$. No two of them are parallel, yet $\mathbf{v}_3 = \mathbf{v}_1 + \mathbf{v}_2$ lies flat in the same $xy$-plane—so together the three vectors are **linearly dependent**!

### Try It Yourself

1. **(Warm-up)** Let $\mathbf{u} = \begin{bmatrix} 2 \\ -1 \\ 4 \end{bmatrix}$ and $\mathbf{v} = \begin{bmatrix} -3 \\ 5 \\ 1 \end{bmatrix}$. Compute $3\mathbf{u} - 2\mathbf{v}$.
<details>
<summary>Hint</summary>

Multiply each entry of $\mathbf{u}$ by $3$, each entry of $\mathbf{v}$ by $2$, and subtract entry by entry.

</details>
<details>
<summary>Step-by-Step Solution</summary>

$$3\mathbf{u} - 2\mathbf{v} = \begin{bmatrix} 6 \\ -3 \\ 12 \end{bmatrix} - \begin{bmatrix} -6 \\ 10 \\ 2 \end{bmatrix} = \begin{bmatrix} 6 - (-6) \\ -3 - 10 \\ 12 - 2 \end{bmatrix} = \begin{bmatrix} 12 \\ -13 \\ 10 \end{bmatrix}.$$

</details>

2. **(Core)** Determine whether the vectors $\mathbf{v}_1 = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}$, $\mathbf{v}_2 = \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix}$, and $\mathbf{v}_3 = \begin{bmatrix} 2 \\ 1 \\ 3 \end{bmatrix}$ are linearly independent or linearly dependent.
<details>
<summary>Hint</summary>

Set $c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + c_3\mathbf{v}_3 = \mathbf{0}$ and write out the three component equations. Can you spot a simple combination of $\mathbf{v}_1$ and $\mathbf{v}_2$ that equals $\mathbf{v}_3$?

</details>
<details>
<summary>Step-by-Step Solution</summary>

Check the top entry first: $c_1 + 2c_3 = 0 \implies c_1 = -2c_3$.
Plug $c_1 = -2c_3$ into the second entry ($2c_1 + c_2 + c_3 = 0$): $-4c_3 + c_2 + c_3 = 0 \implies c_2 = 3c_3$.
Now test the third entry ($3c_1 + c_2 + 3c_3$):
$$3(-2c_3) + (3c_3) + 3c_3 = (-6 + 3 + 3)c_3 = 0!$$
It vanishes for **any** choice of $c_3$! Picking $c_3 = -1$ gives $c_1 = 2, c_2 = -3, c_3 = -1$, meaning $2\mathbf{v}_1 - 3\mathbf{v}_2 = \mathbf{v}_3$ (verify: $(2,4,6) - (0,3,3) = (2,1,3)$). Therefore, the three vectors are **linearly dependent**.

</details>

3. **(Stretch)** Explain geometrically what $\text{span}\!\left\{\begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix}, \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix}\right\}$ looks like in $\mathbb{R}^3$, and find a single equation $ax + by + cz = 0$ satisfied by every point $(x, y, z)$ in this span.
<details>
<summary>Hint</summary>

Two non-parallel vectors in $\mathbb{R}^3$ span a plane through the origin! Write $(x, y, z) = s(1, 1, 0) + t(0, 1, 1)$ and eliminate $s$ and $t$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

Since $(1, 1, 0)$ and $(0, 1, 1)$ are not scalar multiples of each other, they span a **plane through the origin** in $\mathbb{R}^3$.
Every vector in the span has coordinates:
$$x = s, \qquad y = s + t, \qquad z = t.$$
Substituting $s = x$ and $t = z$ into the middle equation gives $y = x + z$, or:
$$x - y + z = 0.$$
Every point in the span satisfies $x - y + z = 0$ (and vice versa: if $x - y + z = 0$, pick $s = x, t = z$ to get $(x, x+z, z) = (x, y, z)$!).

</details>

### Bridge Forward

Now that vectors give us points and directions in space, Chapter 6.2 reveals the most liberating secret in linear algebra: **matrices are not spreadsheets—they are geometric transformations that warp, rotate, shear, and stretch space itself!**

---

## Chapter 6.2: Matrices as Linear Transformations, Matrix Multiplication & Determinants

### The Big Picture

In school, matrix multiplication is often taught as an arbitrary row-by-column memorization torture test. Forget that! Once you see what a matrix **actually is**, every rule of matrix algebra—including multiplication and determinants—becomes completely obvious!

A **linear transformation** $T : \mathbb{R}^n \to \mathbb{R}^m$ is a function that moves every point in space while obeying two strict geometry rules:
1. $T(\mathbf{u} + \mathbf{v}) = T(\mathbf{u}) + T(\mathbf{v})$ (preserves addition);
2. $T(c\mathbf{v}) = c\, T(\mathbf{v})$ (preserves scaling).

Visually, a transformation is linear if and only if **the origin stays pinned at $(0, 0)$** and **all straight gridlines remain straight, parallel, and evenly spaced** (no curving or bending!).

### Step-by-Step Exploration

#### 1. The Golden Secret of Matrices

In 2D, every vector $\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$ is just a recipe built from the two standard unit arrows $\mathbf{e}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ (one step right) and $\mathbf{e}_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$ (one step up):
$$\mathbf{x} = x_1 \mathbf{e}_1 + x_2 \mathbf{e}_2.$$
Now apply ANY linear transformation $T$ to $\mathbf{x}$:
$$T(\mathbf{x}) = T(x_1 \mathbf{e}_1 + x_2 \mathbf{e}_2) = x_1 T(\mathbf{e}_1) + x_2 T(\mathbf{e}_2)!$$

Stop and appreciate that line! To know where $T$ sends **every single point in the entire infinite plane**, you ONLY need to record two landing spots: where $\mathbf{e}_1$ lands, and where $\mathbf{e}_2$ lands! Package those two landing vectors side-by-side as the **columns** of a $2 \times 2$ **matrix** $A$:
$$A = \begin{bmatrix} \mid & \mid \\ T(\mathbf{e}_1) & T(\mathbf{e}_2) \\ \mid & \mid \end{bmatrix} = \begin{bmatrix} a & b \\ c & d \end{bmatrix} \implies A\mathbf{x} = \begin{bmatrix} a & b \\ c & d \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = x_1 \begin{bmatrix} a \\ c \end{bmatrix} + x_2 \begin{bmatrix} b \\ d \end{bmatrix} = \begin{bmatrix} ax_1 + bx_2 \\ cx_1 + dx_2 \end{bmatrix}.$$

Watch four classic transformations warp the unit square spanned by $\mathbf{e}_1$ and $\mathbf{e}_2$:

```text
  Original Unit Square    |   Horizontal Shear S        |   90° CCW Rotation R
                          |   S = [1 1; 0 1] on square  |   R = [0 -1; 1 0] on square
  e2=(0,1)   (1,1)        |       e2'=(1,1)  (2,1)      |   (-1,1)    e1'=(0,1)
     +-------+            |          /-------/          |      +-------+
     |       |            |         /       /           |      |       |
     +-------+            |        +-------+            |      +-------+
   (0,0)   e1=(1,0)       |      (0,0)   e1'=(1,0)      |   e2'=(-1,0) (0,0)
```

- **Stretch:** $\begin{bmatrix} 3 & 0 \\ 0 & 2 \end{bmatrix}$ stretches $x$ by $3$ and $y$ by $2$.
- **Horizontal Shear $S$:** $\mathbf{e}_1$ stays at $\begin{bmatrix}1\\0\end{bmatrix}$, $\mathbf{e}_2$ leans right to $\begin{bmatrix}1\\1\end{bmatrix} \implies S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$.
- **$90^\circ$ Counterclockwise Rotation $R$:** $\mathbf{e}_1 \mapsto \begin{bmatrix}0\\1\end{bmatrix}$, $\mathbf{e}_2 \mapsto \begin{bmatrix}-1\\0\end{bmatrix} \implies R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$. (In general, counterclockwise rotation by angle $\theta$ is $R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$!)
- **Reflection across $x$-axis:** $\mathbf{e}_1 \mapsto \begin{bmatrix}1\\0\end{bmatrix}$, $\mathbf{e}_2 \mapsto \begin{bmatrix}0\\-1\end{bmatrix} \implies \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$.

#### 2. Matrix Multiplication = Composition of Transformations (and Why $AB \neq BA$!)

What should the matrix product $AB$ mean? Simply: **apply transformation $B$ first, THEN apply transformation $A$ to the result!** That is, $(AB)\mathbf{x} = A(B\mathbf{x})$—just like function composition $f(g(x))$, read **right to left**!

Where do the columns of $AB$ come from? Track $\mathbf{e}_1$ and $\mathbf{e}_2$:
- Column 1 of $AB$ is $A(B\mathbf{e}_1) = A(\text{column 1 of } B)$.
- Column 2 of $AB$ is $A(B\mathbf{e}_2) = A(\text{column 2 of } B)$.

*(Dimension check: If $B$ is $p \times n$ mapping $\mathbb{R}^n \to \mathbb{R}^p$, and $A$ is $m \times p$ mapping $\mathbb{R}^p \to \mathbb{R}^m$, their composition $AB$ is $m \times n$ mapping $\mathbb{R}^n \to \mathbb{R}^m$. The inner dimensions $p$ must match!)*

**Worked Example 1 (Why $AB \neq BA$!):** Let $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ ($90^\circ$ CCW rotation) and $S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ (horizontal shear).
- **Shear first, then rotate ($RS$):**
  $$RS = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} 0(1)+(-1)(0) & 0(1)+(-1)(1) \\ 1(1)+0(0) & 1(1)+0(1) \end{bmatrix} = \begin{bmatrix} 0 & -1 \\ 1 & 1 \end{bmatrix}.$$
- **Rotate first, then shear ($SR$):**
  $$SR = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} = \begin{bmatrix} 1(0)+1(1) & 1(-1)+1(0) \\ 0(0)+1(1) & 0(-1)+1(0) \end{bmatrix} = \begin{bmatrix} 1 & -1 \\ 1 & 0 \end{bmatrix}.$$
Look at column 1 (where $\mathbf{e}_1$ lands): $RS$ sends $\mathbf{e}_1$ to $(0, 1)$, while $SR$ sends $\mathbf{e}_1$ to $(1, 1)$! Order matters in space—putting on socks then shoes is very different from shoes then socks!

#### 3. The Determinant: Signed Area/Volume Stretch Factor

When a $2 \times 2$ matrix $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$ warps the plane, the original $1 \times 1$ unit square (area $= 1$) morphs into a **parallelogram** spanned by the two columns $\begin{bmatrix} a \\ c \end{bmatrix}$ and $\begin{bmatrix} b \\ d \end{bmatrix}$.

The **determinant** $\det(A)$ is simply the **signed area scaling factor** of that transformation (and in 3D, the **signed volume** scaling factor of the unit cube!):
$$\det\begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad - bc.$$

Check what the **value and sign** of $\det(A)$ tell you immediately:
- **$\det(A) = 6$** (e.g., $\begin{bmatrix}3 & 1\\ 0 & 2\end{bmatrix}$): Every shape in the plane gets its area multiplied by **$6$**!
- **$\det(A) = 1$** (e.g., rotation $R$ or shear $S$): Area is completely preserved!
- **$\det(A) < 0$** (e.g., reflection $\begin{bmatrix}1 & 0\\ 0 & -1\end{bmatrix}$, $\det = -1$): Space was **flipped over** like turning a transparency sheet face-down (reversing clockwise/counterclockwise orientation), while scaling area by $|\det(A)|$!
- **$\det(A) = 0$** (e.g., $\begin{bmatrix}2 & 4\\ 1 & 2\end{bmatrix}$, $\det = 2(2) - 4(1) = 0$): The two columns lie on the same line (linearly dependent!), so the **entire 2D plane got squished flat onto a 1D line (or a single point)**—destroying all area!

And this geometric view makes the famous product rule $\det(AB) = \det(A)\det(B)$ effortless: stretching areas by $\det(B)$ and then stretching them by $\det(A)$ scales total area by $\det(A)\det(B)$!

*(For a $3 \times 3$ matrix, you compute $\det$ by cofactor expansion along the top row—alternating $+, -, +$ times each $2 \times 2$ sub-determinant:*
$$\det\begin{bmatrix} a & b & c \\ d & e & f \\ g & h & i \end{bmatrix} = a(ei - fh) - b(di - fg) + c(dh - eg).\text{)}$$

### Watch Out: Common Traps

1. **Multiplying matrices entry-by-entry.** $\begin{bmatrix}a & b\\ c & d\end{bmatrix}\begin{bmatrix}e & f\\ g & h\end{bmatrix}$ is **NOT** $\begin{bmatrix}ae & bf\\ cg & dh\end{bmatrix}$! Matrix multiplication represents *composition* of transformations, not elementwise multiplication.
2. **Assuming $AB = BA$ in algebra.** Never rewrite $AB - BA$ as $0$, and never expand $(A + B)^2$ as $A^2 + 2AB + B^2$—the true expansion is $(A + B)^2 = A^2 + AB + BA + B^2$!
3. **Reading $AB\mathbf{x}$ left-to-right.** In $AB\mathbf{x} = A(B\mathbf{x})$, the matrix closest to $\mathbf{x}$ ($B$) acts **first**, and $A$ acts **second**!

### Try It Yourself

1. **(Warm-up)** Write down the $2 \times 2$ matrix $A$ that reflects every point in $\mathbb{R}^2$ across the diagonal line $y = x$ (swapping coordinates $(x, y) \mapsto (y, x)$). Compute $\det(A)$ and interpret its sign!
<details>
<summary>Hint</summary>

Track where $\mathbf{e}_1 = \begin{bmatrix}1\\0\end{bmatrix}$ and $\mathbf{e}_2 = \begin{bmatrix}0\\1\end{bmatrix}$ land under $(x, y) \mapsto (y, x)$, and make those landing spots the columns!

</details>
<details>
<summary>Step-by-Step Solution</summary>

- $\mathbf{e}_1 = (1, 0) \mapsto (0, 1)$, so column 1 is $\begin{bmatrix}0\\1\end{bmatrix}$.
- $\mathbf{e}_2 = (0, 1) \mapsto (1, 0)$, so column 2 is $\begin{bmatrix}1\\0\end{bmatrix}$.
Thus $A = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$.
Its determinant is $\det(A) = (0)(0) - (1)(1) = -1$: area is unchanged ($|-1| = 1$), and the minus sign confirms that reflection flips the orientation of the plane!

</details>

2. **(Core)** Let $A = \begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix}$ and $B = \begin{bmatrix} 1 & -1 \\ 2 & 4 \end{bmatrix}$. Compute $AB$, $BA$, $\det(A)$, $\det(B)$, and verify $\det(AB) = \det(A)\det(B)$.
<details>
<summary>Hint</summary>

Multiply row of first matrix by column of second matrix for each entry, and use $ad - bc$ for $2 \times 2$ determinants.

</details>
<details>
<summary>Step-by-Step Solution</summary>

- $AB = \begin{bmatrix} 2(1)+1(2) & 2(-1)+1(4) \\ 0(1)+3(2) & 0(-1)+3(4) \end{bmatrix} = \begin{bmatrix} 4 & 2 \\ 6 & 12 \end{bmatrix}$.
- $BA = \begin{bmatrix} 1(2)+(-1)(0) & 1(1)+(-1)(3) \\ 2(2)+4(0) & 2(1)+4(3) \end{bmatrix} = \begin{bmatrix} 2 & -2 \\ 4 & 14 \end{bmatrix}$ (again $AB \neq BA$!).
- Determinants: $\det(A) = 2(3) - 1(0) = 6$; $\det(B) = 1(4) - (-1)(2) = 6$; $\det(AB) = 4(12) - 2(6) = 48 - 12 = 36 = 6 \times 6 = \det(A)\det(B)$!

</details>

3. **(Stretch)** Using $R_\theta = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$, multiply $R_\alpha R_\beta$ and compare the result to $R_{\alpha + \beta}$. What famous trigonometry formulas from Volume 03 just dropped out automatically?!
<details>
<summary>Hint</summary>

Rotating by $\beta$ and then by $\alpha$ must equal a single rotation by $\alpha + \beta$! Compute the first column of $R_\alpha R_\beta$ and equate it to the first column of $R_{\alpha + \beta}$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

$$R_\alpha R_\beta = \begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix}\begin{bmatrix} \cos\beta & -\sin\beta \\ \sin\beta & \cos\beta \end{bmatrix} = \begin{bmatrix} \cos\alpha\cos\beta - \sin\alpha\sin\beta & -(\sin\alpha\cos\beta + \cos\alpha\sin\beta) \\ \sin\alpha\cos\beta + \cos\alpha\sin\beta & \cos\alpha\cos\beta - \sin\alpha\sin\beta \end{bmatrix}.$$
Because rotating by $\beta$ then $\alpha$ equals rotating by $\alpha + \beta$, this must equal $R_{\alpha+\beta} = \begin{bmatrix} \cos(\alpha+\beta) & -\sin(\alpha+\beta) \\ \sin(\alpha+\beta) & \cos(\alpha+\beta) \end{bmatrix}$.
Matching entries instantly proves the **angle-addition formulas** from Volume 03:
$$\cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta, \qquad \sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta!$$

</details>

### Bridge Forward

Now that we can transform inputs $\mathbf{x}$ forward into outputs $A\mathbf{x} = \mathbf{b}$, Chapter 6.3 tackles the reverse detective problem: given the output $\mathbf{b}$, how do we hunt down the exact input $\mathbf{x}$ that produced it?

---

## Chapter 6.3: Solving Linear Systems $A\mathbf{x} = \mathbf{b}$ — Gaussian Elimination & Matrix Inverses

### The Big Picture

In real engineering—electrical circuits, traffic networks, bridge forces, chemical balancing—you frequently face dozens (or millions!) of coupled linear equations in dozens of unknowns. Every linear system packs into a single compact matrix equation:
$$A\mathbf{x} = \mathbf{b}.$$
Think of $A\mathbf{x} = \mathbf{b}$ in two complementary ways:
- **Transformation view:** $A$ warped space and landed some mystery point $\mathbf{x}$ on the target $\mathbf{b}$—find $\mathbf{x}$!
- **Column view:** Find the exact recipe weights $x_1, x_2, \dots, x_n$ so that $x_1(\text{col } 1) + x_2(\text{col } 2) + \dots + x_n(\text{col } n) = \mathbf{b}$!

### Step-by-Step Exploration

#### 1. Gaussian Elimination on Augmented Matrices

To solve $A\mathbf{x} = \mathbf{b}$ systematically without drowning in variable names, write an **augmented matrix** $[A \mid \mathbf{b}]$ and simplify it into a staircase (**row echelon form**) using only three legal **elementary row operations** (none of which change the solution set!):
1. **Swap** two rows ($R_i \leftrightarrow R_j$).
2. **Scale** a row by any **nonzero** constant ($R_i \leftarrow c R_i$, $c \neq 0$).
3. **Add a multiple** of one row to another row ($R_i \leftarrow R_i + c R_j$).

**Worked Example 1 (Solving a $3 \times 3$ System):**
$$\begin{cases} x + y + z = 6 \\ 2x + 3y + z = 11 \\ x - y + 2z = 5 \end{cases} \quad \iff \quad \left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 2 & 3 & 1 & 11 \\ 1 & -1 & 2 & 5 \end{array}\right].$$
- **Eliminate below the first pivot ($1$ in Row 1, Col 1):**
  - $R_2 \leftarrow R_2 - 2R_1$: $[0,\; 1,\; -1 \mid -1]$.
  - $R_3 \leftarrow R_3 - R_1$: $[0,\; -2,\; 1 \mid -1]$.
  $$\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & -2 & 1 & -1 \end{array}\right]$$
- **Eliminate below the second pivot ($1$ in Row 2, Col 2):**
  - $R_3 \leftarrow R_3 + 2R_2$: $[0,\; 0,\; -1 \mid -3]$, then $R_3 \leftarrow -R_3$: $[0,\; 0,\; 1 \mid 3]$.
  $$\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & 0 & 1 & 3 \end{array}\right]$$
- **Back-substitute from bottom to top:**
  - Row 3: $z = 3$.
  - Row 2: $y - 3 = -1 \implies y = 2$.
  - Row 1: $x + 2 + 3 = 6 \implies x = 1$.
Unique solution: $\mathbf{x} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}$! (Quick check in original equations: $1+2+3=6$, $2+6+3=11$, $1-2+6=5$. All match!)

If we also clear the entries *above* every pivot (making every pivot $1$ with $0$s everywhere else in its column), we reach **Reduced Row Echelon Form (RREF)**, where the solution reads straight off the rightmost column.

#### 2. The Three Possible Outcomes of Any Linear System

After row reduction, every linear system $A\mathbf{x} = \mathbf{b}$ falls into exactly one of three cases (never "exactly 2 solutions"!):
1. **Unique solution:** Every variable column has a pivot and no row is contradictory (like Example 1).
2. **Infinitely many solutions:** No contradictory row, and at least one variable column has **no pivot** (a **free variable**, like $x + y = 3 \implies y = t, x = 3 - t$, forming an infinite line or plane of solutions).
3. **No solution (inconsistent):** A row reduces to $[0\;\; 0\;\; \dots\;\; 0 \mid c]$ with $c \neq 0$, asserting the impossible equation $0 = c$! (Geometrically, $\mathbf{b}$ lies outside the span of $A$'s columns.)

#### 3. The Matrix Inverse $A^{-1}$: Undoing a Transformation

For a square $n \times n$ matrix $A$, its **inverse** $A^{-1}$ is the unique transformation that completely **undoes** $A$:
$$A^{-1} A = A A^{-1} = I,$$
where $I$ is the **identity matrix** ($1$s down the main diagonal, $0$s elsewhere—the "do nothing" matrix!). If $A^{-1}$ exists, solving $A\mathbf{x} = \mathbf{b}$ is a one-line multiplication on the **left**:
$$A^{-1} A \mathbf{x} = A^{-1} \mathbf{b} \implies \mathbf{x} = A^{-1} \mathbf{b}.$$

**When does $A^{-1}$ exist?** Think geometrically! If $\det(A) \neq 0$, the transformation $A$ preserves dimension without crushing space flat, so every output $\mathbf{b}$ came from one unique input $\mathbf{x}$, and $A^{-1}$ exists! If **$\det(A) = 0$** (a **singular** matrix), $A$ squished the plane onto a line or point, collapsing infinitely many inputs onto the same spot—no function can magically un-squish them!

For any $2 \times 2$ matrix with $ad - bc \neq 0$, swap the main diagonal, negate the off-diagonal, and divide by the determinant:
$$A = \begin{bmatrix} a & b \\ c & d \end{bmatrix} \implies A^{-1} = \frac{1}{ad - bc} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}.$$
**Verify it directly!**
$$\begin{bmatrix} a & b \\ c & d \end{bmatrix}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix} = \begin{bmatrix} ad - bc & -ab + ba \\ cd - dc & -bc + ad \end{bmatrix} = (ad - bc)\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = \det(A)\, I.$$
For larger $n \times n$ matrices, use **Gauss-Jordan elimination**: row-reduce $[A \mid I]$ all the way to $[I \mid A^{-1}]$! And remember the **socks-and-shoes rule** for products of invertible matrices:
$$(AB)^{-1} = B^{-1} A^{-1}$$
(to undo "put on $B$, then $A$," you must first undo $A$, then undo $B$!).

### Watch Out: Common Traps

1. **Multiplying on the wrong side when solving $A\mathbf{x} = \mathbf{b}$.** Because matrix multiplication is non-commutative, you must left-multiply: $\mathbf{x} = A^{-1}\mathbf{b}$ (writing $\mathbf{b}A^{-1}$ doesn't even have matching dimensions!).
2. **Thinking $(AB)^{-1} = A^{-1} B^{-1}$.** Check: $(AB)(A^{-1}B^{-1})$ cannot cancel $B$ and $A^{-1}$ in the middle! The order **reverses**: $(AB)^{-1} = B^{-1}A^{-1}$.
3. **Writing $\frac{1}{A}$ instead of $A^{-1}$.** Matrices do not have division—only multiplication by an inverse $A^{-1}$ (when $\det(A) \neq 0$).

### Try It Yourself

1. **(Warm-up)** Find the inverse $A^{-1}$ of $A = \begin{bmatrix} 3 & 1 \\ 2 & 4 \end{bmatrix}$, verify $A A^{-1} = I$, and use $A^{-1}$ to solve $A\mathbf{x} = \begin{bmatrix} 5 \\ 10 \end{bmatrix}$.
<details>
<summary>Hint</summary>

First compute $\det(A) = (3)(4) - (1)(2)$. Then apply the $2 \times 2$ inverse formula and multiply $A^{-1}\mathbf{b}$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

$\det(A) = 12 - 2 = 10 \neq 0$, so:
$$A^{-1} = \frac{1}{10}\begin{bmatrix} 4 & -1 \\ -2 & 3 \end{bmatrix}.$$
Check: $AA^{-1} = \frac{1}{10}\begin{bmatrix} 12-2 & -3+3 \\ 8-8 & -2+12 \end{bmatrix} = \frac{1}{10}\begin{bmatrix} 10 & 0 \\ 0 & 10 \end{bmatrix} = I$.
Now solve $A\mathbf{x} = \begin{bmatrix} 5 \\ 10 \end{bmatrix}$:
$$\mathbf{x} = A^{-1}\mathbf{b} = \frac{1}{10}\begin{bmatrix} 4 & -1 \\ -2 & 3 \end{bmatrix}\begin{bmatrix} 5 \\ 10 \end{bmatrix} = \frac{1}{10}\begin{bmatrix} 20 - 10 \\ -10 + 30 \end{bmatrix} = \frac{1}{10}\begin{bmatrix} 10 \\ 20 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \end{bmatrix}.$$
Check in original system: $3(1)+1(2)=5$ and $2(1)+4(2)=10$. Exact!

</details>

2. **(Core)** Use Gaussian elimination to find **all** solutions to:
$$\begin{cases} x + 2y - z = 3 \\ 2x + 4y - 2z = 6 \\ -x - 2y + z = -3 \end{cases}$$
<details>
<summary>Hint</summary>

Set up the augmented matrix and eliminate column 1 below the first pivot. Notice what happens to Rows 2 and 3!

</details>
<details>
<summary>Step-by-Step Solution</summary>

Perform $R_2 \leftarrow R_2 - 2R_1$ and $R_3 \leftarrow R_3 + R_1$:
$$\left[\begin{array}{ccc|c} 1 & 2 & -1 & 3 \\ 2 & 4 & -2 & 6 \\ -1 & -2 & 1 & -3 \end{array}\right] \;\to\; \left[\begin{array}{ccc|c} 1 & 2 & -1 & 3 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{array}\right].$$
Only $x$ has a pivot; both $y = s$ and $z = t$ are **free variables**! From Row 1, $x = 3 - 2s + t$. Thus there are **infinitely many solutions** forming a 2D plane:
$$\begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 3 \\ 0 \\ 0 \end{bmatrix} + s\begin{bmatrix} -2 \\ 1 \\ 0 \end{bmatrix} + t\begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix} \qquad (s, t \in \mathbb{R}).$$

</details>

3. **(Stretch)** For which value(s) of $k$ does the system $\begin{cases} x + 2y = 3 \\ 2x + ky = 6 \end{cases}$ have (a) a unique solution, (b) infinitely many solutions, and (c) no solution? What if the right-hand side of the second equation is changed from $6$ to $7$?
<details>
<summary>Hint</summary>

Row-reduce the augmented matrix by subtracting $2R_1$ from $R_2$, and examine the resulting second row $[0\;\; k - 4 \mid \text{RHS}]$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

Subtract $2R_1$ from $R_2$:
$$\left[\begin{array}{cc|c} 1 & 2 & 3 \\ 2 & k & 6 \end{array}\right] \;\to\; \left[\begin{array}{cc|c} 1 & 2 & 3 \\ 0 & k - 4 & 0 \end{array}\right].$$
- **(a) Unique solution:** Whenever $k \neq 4$ (gives $y = 0, x = 3$).
- **(b) Infinitely many solutions:** When $k = 4$ (second row becomes $[0\;\; 0 \mid 0]$, leaving free variable $y$).
- **(c) No solution:** Never for RHS $= 6$!
- **If the second RHS is changed to $7$:** The reduced second row becomes $[0\;\; k - 4 \mid 1]$. Then $k \neq 4$ still gives a unique solution, while $k = 4$ produces $[0\;\; 0 \mid 1]$ ($0 = 1$), giving **no solution** (two parallel lines!).

</details>

### Bridge Forward

Notice how Gaussian elimination naturally separated **pivot columns** (surviving directions) from **free variables** (directions crushed to zero). In Chapter 6.4, we elevate that exact pattern into one of the cleanest structural laws in mathematics: the **Rank-Nullity Theorem**!

---

## Chapter 6.4: Abstract Vector Spaces, Subspaces, Basis, Dimension & Rank-Nullity

### The Big Picture

Here is the moment mathematicians fell completely in love with linear algebra: **arrows are not the only things that behave like vectors!** Think about all quadratic polynomials $p(x) = a + bx + cx^2$. You can add two polynomials, scale a polynomial by any real number, and there is a zero polynomial $0 + 0x + 0x^2$. Everything we proved about span, independence, and linear transformations works **unchanged** for polynomials, sound waves, continuous functions, and matrices—even though none of them look like arrows!

### Step-by-Step Exploration

#### 1. Abstract Vector Spaces and Subspaces

A **vector space** $V$ (over $\mathbb{R}$) is *any* nonempty set equipped with an addition ($\mathbf{u} + \mathbf{v}$) and scalar multiplication ($c\mathbf{v}$) satisfying the eight ordinary arithmetic laws you expect (associativity, commutativity, a zero vector $\mathbf{0}$, additive inverses $-\mathbf{v}$, distributivity, and $1\mathbf{v} = \mathbf{v}$).

Examples of vector spaces:
- $\mathbb{R}^n$ (columns of $n$ real numbers);
- $\mathcal{P}_2 = \{a + bx + cx^2 \mid a, b, c \in \mathbb{R}\}$ (polynomials of degree $\le 2$—secretly twins with $\mathbb{R}^3$ via $a + bx + cx^2 \leftrightarrow (a, b, c)$!);
- $M_{2 \times 2}$ (all $2 \times 2$ real matrices);
- $C([0, 1])$ (all continuous functions on $[0, 1]$—an **infinite-dimensional** vector space, where differentiation $\frac{d}{dx}$ and integration are linear transformations!).

A **subspace** $W \subseteq V$ is a smaller vector space living safely inside $V$. You only have to check **three rules** to verify $W$ is a subspace:
1. **Contains zero:** $\mathbf{0} \in W$.
2. **Closed under addition:** If $\mathbf{u}, \mathbf{v} \in W$, then $\mathbf{u} + \mathbf{v} \in W$.
3. **Closed under scaling:** If $\mathbf{u} \in W$ and $c \in \mathbb{R}$, then $c\mathbf{u} \in W$.

*(In $\mathbb{R}^3$, the subspaces are ONLY: $\{\mathbf{0}\}$, lines through the origin, planes through the origin, and all of $\mathbb{R}^3$! A line that misses the origin—like $y = x + 1$—fails Rule 1 and is NOT a subspace.)*

#### 2. Basis and Dimension

A **basis** of a vector space $V$ is a set of vectors $\{\mathbf{b}_1, \dots, \mathbf{b}_d\}$ that is **both**:
1. **Linearly independent** (no wasted redundant vectors), AND
2. **Spans $V$** (reaches every single vector in $V$).

Equivalently, a basis gives every vector $\mathbf{v} \in V$ a **unique coordinate recipe** $\mathbf{v} = c_1 \mathbf{b}_1 + \dots + c_d \mathbf{b}_d$! Remarkably, although a space has infinitely many different bases (you can tilt your coordinate grid any way you like!), **every basis of $V$ has the exact same number of vectors**. That invariant count is the **dimension** of $V$, written $\dim(V)$!
- $\dim(\mathbb{R}^n) = n$ (standard basis $\{\mathbf{e}_1, \dots, \mathbf{e}_n\}$).
- $\dim(\mathcal{P}_2) = 3$ (standard basis $\{1, x, x^2\}$).
- $\dim(\{\mathbf{0}\}) = 0$ (empty basis $\emptyset$).

#### 3. Column Space, Null Space, and the Rank-Nullity Theorem

Every $m \times n$ matrix $A$ (mapping inputs in $\mathbb{R}^n$ to outputs in $\mathbb{R}^m$) naturally defines two crucial subspaces:
- **Column Space $\text{Col}(A) \subseteq \mathbb{R}^m$:** The span of $A$'s columns—meaning **all possible outputs** $A\mathbf{x}$. Its dimension is the **rank** of $A$:
  $$\text{rank}(A) = \dim(\text{Col}(A)) = \text{number of pivot columns of } A.$$
- **Null Space (Kernel) $\text{Null}(A) \subseteq \mathbb{R}^n$:** The set of all input vectors **crushed to zero**: $\{\mathbf{x} \in \mathbb{R}^n \mid A\mathbf{x} = \mathbf{0}\}$. Its dimension is the **nullity** of $A$:
  $$\text{nullity}(A) = \dim(\text{Null}(A)) = \text{number of free (non-pivot) columns of } A.$$

Look at the column count of $A$: every one of the $n$ columns is either a **pivot column** or a **free column**—never both, never neither! That gives the celebrated **Rank-Nullity Theorem** in one breath:

$$\text{rank}(A) + \text{nullity}(A) = n \qquad (\text{number of columns of } A).$$

In plain English:
> **Input dimensions = Surviving output dimensions + Squished-to-zero dimensions!**

**Worked Example:** Let $A = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \end{bmatrix}$ (maps $\mathbb{R}^3 \to \mathbb{R}^2$, so $n = 3$).
Row-reduce ($R_2 \leftarrow R_2 - 2R_1$): $\begin{bmatrix} 1 & 2 & 3 \\ 0 & 0 & 0 \end{bmatrix}$.
- **Pivot columns:** Only Column 1! So $\text{Col}(A) = \text{span}\!\left\{\begin{bmatrix} 1 \\ 2 \end{bmatrix}\right\}$ (a 1D line in $\mathbb{R}^2$), giving **$\text{rank}(A) = 1$**.
- **Null space ($A\mathbf{x} = \mathbf{0}$):** $x_1 + 2x_2 + 3x_3 = 0 \implies x_1 = -2s - 3t$ with free variables $x_2 = s, x_3 = t$:
  $$\mathbf{x} = s\begin{bmatrix} -2 \\ 1 \\ 0 \end{bmatrix} + t\begin{bmatrix} -3 \\ 0 \\ 1 \end{bmatrix}.$$
  Those two vectors are linearly independent and span $\text{Null}(A)$ (a 2D plane in $\mathbb{R}^3$), giving **$\text{nullity}(A) = 2$**.
- **Rank-Nullity Check:** $1 + 2 = 3 = n$! A 3D input space went in; a full 2D plane collapsed to $\mathbf{0}$, leaving a 1D line of surviving outputs!

### Watch Out: Common Traps

1. **Taking the basis of $\text{Col}(A)$ from the row-reduced matrix instead of the original $A$!** Row operations preserve linear relationships among columns (so they tell you *which* column numbers are pivots), **but** row operations change the column space itself! Always pick the **original** columns of $A$ in the pivot positions to form a basis for $\text{Col}(A)$.
2. **Thinking $\dim(\mathcal{P}_2) = 2$ because of the subscript $2$.** A degree-$\le 2$ polynomial $a + bx + cx^2$ has **three** coefficients ($1, x, x^2$), so $\dim(\mathcal{P}_2) = 3$ (and $\dim(\mathcal{P}_n) = n + 1$)!
3. **Mixing up $m$ (rows) and $n$ (columns) in Rank-Nullity.** Rank + Nullity always equals **$n$** (the number of **columns** = input space dimension), NOT the number of rows!

### Try It Yourself

1. **(Warm-up)** Decide whether each subset of $\mathbb{R}^2$ is a subspace: (a) $W_1 = \{(x, y) \mid y = 3x\}$, (b) $W_2 = \{(x, y) \mid y = 3x + 2\}$, (c) $W_3 = \{(x, y) \mid x \ge 0 \text{ and } y \ge 0\}$ (the first quadrant).
<details>
<summary>Hint</summary>

Test all three subspace rules: contains $(0, 0)$, closed under addition, closed under scaling by **any** real number (including negative numbers!).

</details>
<details>
<summary>Step-by-Step Solution</summary>

- **(a) $W_1$: YES.** $(0,0) \in W_1$; if $y_1 = 3x_1$ and $y_2 = 3x_2$, then $y_1+y_2 = 3(x_1+x_2)$; and $cy_1 = 3(cx_1)$.
- **(b) $W_2$: NO.** Does not contain $(0, 0)$ since $0 \neq 3(0) + 2$.
- **(c) $W_3$: NO.** Contains $(0, 0)$ and is closed under addition, **but** fails scalar multiplication for negative scalars: $(1, 1) \in W_3$, yet $-1 \cdot (1, 1) = (-1, -1) \notin W_3$!

</details>

2. **(Core)** Find a basis for $\text{Col}(A)$ and a basis for $\text{Null}(A)$ for $A = \begin{bmatrix} 1 & 3 & 1 & 2 \\ 0 & 0 & 1 & -1 \end{bmatrix}$, and verify the Rank-Nullity Theorem.
<details>
<summary>Hint</summary>

Subtract Row 2 from Row 1 to reach RREF. Identify the pivot columns (for $\text{Col}(A)$, grab those columns from the original $A$!) and solve $A\mathbf{x} = \mathbf{0}$ using the free variables.

</details>
<details>
<summary>Step-by-Step Solution</summary>

Row-reduce ($R_1 \leftarrow R_1 - R_2$):
$$\begin{bmatrix} 1 & 3 & 0 & 3 \\ 0 & 0 & 1 & -1 \end{bmatrix}.$$
- **Pivot columns:** Columns 1 and 3. Take original Columns 1 and 3 of $A$:
  $$\text{Basis of } \text{Col}(A) = \left\{\begin{bmatrix} 1 \\ 0 \end{bmatrix}, \begin{bmatrix} 1 \\ 1 \end{bmatrix}\right\} \implies \text{rank}(A) = 2.$$
- **Free variables:** $x_2 = s$ and $x_4 = t$. From RREF: $x_1 = -3s - 3t$ and $x_3 = t$:
  $$\mathbf{x} = s\begin{bmatrix} -3 \\ 1 \\ 0 \\ 0 \end{bmatrix} + t\begin{bmatrix} -3 \\ 0 \\ 1 \\ 1 \end{bmatrix} \implies \text{Basis of } \text{Null}(A) = \left\{\begin{bmatrix} -3 \\ 1 \\ 0 \\ 0 \end{bmatrix}, \begin{bmatrix} -3 \\ 0 \\ 1 \\ 1 \end{bmatrix}\right\}, \quad \text{nullity}(A) = 2.$$
- **Rank-Nullity check:** $\text{rank}(A) + \text{nullity}(A) = 2 + 2 = 4 = n$ (number of columns). Exact!

</details>

3. **(Stretch)** Suppose a $3 \times 5$ matrix $A$ transforms $\mathbb{R}^5$ into $\mathbb{R}^3$. Explain why $A\mathbf{x} = \mathbf{0}$ **must** have infinitely many solutions, and find the smallest possible dimension of $\text{Null}(A)$.
<details>
<summary>Hint</summary>

What is the maximum possible value of $\text{rank}(A)$ for a $3 \times 5$ matrix (since $\text{Col}(A) \subseteq \mathbb{R}^3$)? Plug that into Rank-Nullity!

</details>
<details>
<summary>Step-by-Step Solution</summary>

Since every column of $A$ lives in $\mathbb{R}^3$, the column space $\text{Col}(A)$ is a subspace of $\mathbb{R}^3$, so $\text{rank}(A) \le 3$.
By the Rank-Nullity Theorem with $n = 5$ columns:
$$\text{nullity}(A) = 5 - \text{rank}(A) \ge 5 - 3 = 2.$$
Thus $\text{Null}(A)$ has dimension **at least $2$** (at least two free variables!), guaranteeing infinitely many nonzero solutions to $A\mathbf{x} = \mathbf{0}$. (In general, any homogeneous linear system with more unknowns than equations automatically has infinitely many solutions!)

</details>

### Bridge Forward

Notice that abstract vector spaces let us treat polynomials and functions as vectors—which is the exact doorway to **Fourier Series** in **Volume 08** (where $\sin(nx)$ and $\cos(nx)$ form an infinite-dimensional orthogonal basis!) and **Abstract Algebra** in **Volume 09**. First, let us bring lengths, angles, and right angles into our vector spaces in Chapter 6.5!

---

## Chapter 6.5: Dot Product, Cross Product, Orthogonality & Gram-Schmidt

### The Big Picture

So far in Volume 06, we have talked about grids, spans, and dimensions—without once mentioning **lengths** or **angles**! How do we measure how long a vector is, whether two vectors meet at $90^\circ$ in 100 dimensions, or how to build a clean perpendicular coordinate frame from tilted vectors? Two operations give linear algebra its ruler and protractor: the **dot product** and the **cross product**.

### Step-by-Step Exploration

#### 1. The Dot Product: Lengths, Angles, and Shadows

For any two vectors $\mathbf{u} = (u_1, \dots, u_n)$ and $\mathbf{v} = (v_1, \dots, v_n)$ in $\mathbb{R}^n$, the **dot product** outputs a single **scalar**:
$$\mathbf{u} \cdot \mathbf{v} = u_1 v_1 + u_2 v_2 + \dots + u_n v_n = \mathbf{u}^T \mathbf{v}$$
(where $\mathbf{u}^T$, the **transpose**, flips a column vector into a row vector).

Why is this simple sum-of-products geometrically magical?
1. **Length (Norm):** $\mathbf{v} \cdot \mathbf{v} = v_1^2 + \dots + v_n^2 = \|\mathbf{v}\|^2$ (Pythagorean theorem in $n$ dimensions!), so $\|\mathbf{v}\| = \sqrt{\mathbf{v} \cdot \mathbf{v}}$.
2. **Angles:** By the Law of Cosines (Volume 03) applied to the triangle formed by $\mathbf{u}$, $\mathbf{v}$, and $\mathbf{u} - \mathbf{v}$,
   $$\|\mathbf{u} - \mathbf{v}\|^2 = \|\mathbf{u}\|^2 + \|\mathbf{v}\|^2 - 2\|\mathbf{u}\|\|\mathbf{v}\|\cos\theta \implies \mathbf{u} \cdot \mathbf{v} = \|\mathbf{u}\|\|\mathbf{v}\|\cos\theta!$$
3. **Orthogonality ($90^\circ$ perpendicularity):** Since $\cos(90^\circ) = 0$, two nonzero vectors are perpendicular (**orthogonal**) if and only if **$\mathbf{u} \cdot \mathbf{v} = 0$**! (Sign check: $\mathbf{u}\cdot\mathbf{v} > 0$ means acute angle; $< 0$ means obtuse angle.)
4. **Orthogonal Projection (Casting a Shadow):** Suppose you drop a perpendicular shadow from $\mathbf{u}$ onto the line along nonzero vector $\mathbf{v}$:
```text
          u
        / |
       /  |  e = u - proj_v(u)  (perpendicular to v!)
      /   |
     *----+---------> v
      proj_v(u)
```
We want the scalar multiple $c\mathbf{v}$ such that the leftover error $\mathbf{u} - c\mathbf{v}$ is perpendicular to $\mathbf{v}$:
$$(\mathbf{u} - c\mathbf{v}) \cdot \mathbf{v} = 0 \implies \mathbf{u}\cdot\mathbf{v} - c(\mathbf{v}\cdot\mathbf{v}) = 0 \implies c = \frac{\mathbf{u} \cdot \mathbf{v}}{\mathbf{v} \cdot \mathbf{v}}.$$
$$\text{proj}_{\mathbf{v}}(\mathbf{u}) = \frac{\mathbf{u} \cdot \mathbf{v}}{\mathbf{v} \cdot \mathbf{v}}\, \mathbf{v}.$$

#### 2. The Cross Product: Oriented Area in 3D

Special to **3D space ($\mathbb{R}^3$)**, the **cross product** $\mathbf{u} \times \mathbf{v}$ takes two 3D vectors and outputs a **third 3D vector** perpendicular to *both* $\mathbf{u}$ and $\mathbf{v}$!
- **Direction:** Follows the **right-hand rule** (curl fingers from $\mathbf{u}$ toward $\mathbf{v}$; your thumb points along $\mathbf{u} \times \mathbf{v}$). Because reversing fingers flips your thumb, the cross product is **anti-commutative**: $\mathbf{u} \times \mathbf{v} = -(\mathbf{v} \times \mathbf{u})$!
- **Length:** $\|\mathbf{u} \times \mathbf{v}\| = \|\mathbf{u}\|\|\mathbf{v}\|\sin\theta$ — the exact **area of the parallelogram** spanned by $\mathbf{u}$ and $\mathbf{v}$!
- **Formula (via $3 \times 3$ determinant mnemonic with standard basis $\mathbf{i}, \mathbf{j}, \mathbf{k}$):**
  $$\mathbf{u} \times \mathbf{v} = \det\begin{bmatrix} \mathbf{i} & \mathbf{j} & \mathbf{k} \\ u_1 & u_2 & u_3 \\ v_1 & v_2 & v_3 \end{bmatrix} = \begin{bmatrix} u_2 v_3 - u_3 v_2 \\ u_3 v_1 - u_1 v_3 \\ u_1 v_2 - u_2 v_1 \end{bmatrix}.$$

**Worked Example 1:** Let $\mathbf{a} = (1, 2, 0)$ and $\mathbf{b} = (0, 1, 3)$.
$$\mathbf{a} \times \mathbf{b} = \begin{bmatrix} (2)(3) - (0)(1) \\ (0)(0) - (1)(3) \\ (1)(1) - (2)(0) \end{bmatrix} = \begin{bmatrix} 6 \\ -3 \\ 1 \end{bmatrix}.$$
Verify perpendicularity with dot products: $\mathbf{a}\cdot(\mathbf{a}\times\mathbf{b}) = 6 - 6 + 0 = 0$, and $\mathbf{b}\cdot(\mathbf{a}\times\mathbf{b}) = 0 - 3 + 3 = 0$! And the parallelogram spanned by $\mathbf{a}$ and $\mathbf{b}$ has area $\sqrt{6^2 + (-3)^2 + 1^2} = \sqrt{46}$.

#### 3. Orthonormal Bases and the Gram-Schmidt Process

An **orthonormal basis** $\{\mathbf{q}_1, \dots, \mathbf{q}_k\}$ is a set of basis vectors that are all mutually perpendicular ($\mathbf{q}_i \cdot \mathbf{q}_j = 0$ for $i \neq j$) and unit length ($\|\mathbf{q}_i\| = 1$). Why do mathematicians adore orthonormal bases?
1. Finding coordinates of any vector $\mathbf{v} = c_1\mathbf{q}_1 + \dots + c_k\mathbf{q}_k$ takes zero Gaussian elimination—just take a dot product: **$c_i = \mathbf{v} \cdot \mathbf{q}_i$**!
2. A square matrix $Q$ whose columns are orthonormal satisfies **$Q^T Q = I$**, meaning **$Q^{-1} = Q^T$**! Such **orthogonal matrices** (rotations and reflections) preserve every length and every angle!

What if someone hands you a crooked, non-perpendicular basis $\{\mathbf{v}_1, \mathbf{v}_2, \dots\}$? The **Gram-Schmidt process** straightens it out one vector at a time simply by **subtracting each new vector's shadows** onto the already-straightened vectors!
1. Set $\mathbf{u}_1 = \mathbf{v}_1$.
2. Set $\mathbf{u}_2 = \mathbf{v}_2 - \text{proj}_{\mathbf{u}_1}(\mathbf{v}_2)$ (now $\mathbf{u}_2 \perp \mathbf{u}_1$!).
3. Set $\mathbf{u}_3 = \mathbf{v}_3 - \text{proj}_{\mathbf{u}_1}(\mathbf{v}_3) - \text{proj}_{\mathbf{u}_2}(\mathbf{v}_3)$ (now $\mathbf{u}_3$ is perpendicular to *both*!).
4. Finally, normalize every $\mathbf{u}_i$ to unit length: $\mathbf{q}_i = \frac{\mathbf{u}_i}{\|\mathbf{u}_i\|}$.

**Worked Example 2 (Gram-Schmidt in Action):** Orthonormalize $\mathbf{v}_1 = (1, 1, 0)$ and $\mathbf{v}_2 = (2, 0, 1)$.
1. Keep $\mathbf{u}_1 = (1, 1, 0)$. Note $\mathbf{u}_1 \cdot \mathbf{u}_1 = 1^2 + 1^2 + 0^2 = 2$.
2. Compute shadow of $\mathbf{v}_2$ onto $\mathbf{u}_1$: $\mathbf{v}_2 \cdot \mathbf{u}_1 = 2(1) + 0(1) + 1(0) = 2$, so
   $$\mathbf{u}_2 = \mathbf{v}_2 - \frac{2}{2}\mathbf{u}_1 = (2, 0, 1) - (1, 1, 0) = (1, -1, 1).$$
   Check orthogonality: $\mathbf{u}_1 \cdot \mathbf{u}_2 = (1)(1) + (1)(-1) + (0)(1) = 0$!
3. Normalize: $\|\mathbf{u}_1\| = \sqrt{2}$ and $\|\mathbf{u}_2\| = \sqrt{1^2 + (-1)^2 + 1^2} = \sqrt{3}$, giving:
   $$\mathbf{q}_1 = \frac{1}{\sqrt{2}}\begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix}, \qquad \mathbf{q}_2 = \frac{1}{\sqrt{3}}\begin{bmatrix} 1 \\ -1 \\ 1 \end{bmatrix}.$$

### Watch Out: Common Traps

1. **Forgetting the denominator $\mathbf{v} \cdot \mathbf{v}$ in projection.** $\text{proj}_{\mathbf{v}}(\mathbf{u}) = \frac{\mathbf{u}\cdot\mathbf{v}}{\mathbf{v}\cdot\mathbf{v}}\mathbf{v}$; you can only drop the denominator when $\mathbf{v}$ is already a **unit vector** ($\|\mathbf{v}\| = 1$)!
2. **Projecting onto the *old* $\mathbf{v}_1, \mathbf{v}_2$ instead of the *new orthogonal* $\mathbf{u}_1, \mathbf{u}_2$ in Gram-Schmidt.** Starting at step 3, you MUST subtract projections onto the already-orthogonalized $\mathbf{u}_1, \mathbf{u}_2$—not the crooked originals!
3. **Forgetting the middle minus sign in the cross product.** In $\mathbf{u} \times \mathbf{v}$, the $\mathbf{j}$-component is $-(u_1 v_3 - u_3 v_1) = u_3 v_1 - u_1 v_3$. Always do a two-second dot product sanity check ($\mathbf{u}\cdot(\mathbf{u}\times\mathbf{v}) = 0$) to catch sign slips instantly!

### Try It Yourself

1. **(Warm-up)** Find the angle $\theta$ between $\mathbf{u} = (1, 0, 1)$ and $\mathbf{v} = (0, 1, 1)$.
<details>
<summary>Hint</summary>

Use $\cos\theta = \frac{\mathbf{u} \cdot \mathbf{v}}{\|\mathbf{u}\|\|\mathbf{v}\|}$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

- $\mathbf{u} \cdot \mathbf{v} = (1)(0) + (0)(1) + (1)(1) = 1$.
- $\|\mathbf{u}\| = \sqrt{1^2 + 0^2 + 1^2} = \sqrt{2}$ and $\|\mathbf{v}\| = \sqrt{0^2 + 1^2 + 1^2} = \sqrt{2}$.
- $\cos\theta = \frac{1}{\sqrt{2}\cdot\sqrt{2}} = \frac{1}{2} \implies \theta = 60^\circ = \frac{\pi}{3}\text{ radians}$.

</details>

2. **(Core)** Compute the orthogonal projection of $\mathbf{a} = \begin{bmatrix} 3 \\ 1 \end{bmatrix}$ onto $\mathbf{b} = \begin{bmatrix} 2 \\ 2 \end{bmatrix}$, and verify that the residual error $\mathbf{a} - \text{proj}_{\mathbf{b}}(\mathbf{a})$ is perpendicular to $\mathbf{b}$.
<details>
<summary>Hint</summary>

Compute $\frac{\mathbf{a}\cdot\mathbf{b}}{\mathbf{b}\cdot\mathbf{b}}\mathbf{b}$, subtract it from $\mathbf{a}$, and take the dot product of the remainder with $\mathbf{b}$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

- $\mathbf{a} \cdot \mathbf{b} = 3(2) + 1(2) = 8$, and $\mathbf{b} \cdot \mathbf{b} = 2^2 + 2^2 = 8$.
- $\text{proj}_{\mathbf{b}}(\mathbf{a}) = \frac{8}{8}\begin{bmatrix} 2 \\ 2 \end{bmatrix} = \begin{bmatrix} 2 \\ 2 \end{bmatrix}$.
- Residual error: $\mathbf{e} = \begin{bmatrix} 3 \\ 1 \end{bmatrix} - \begin{bmatrix} 2 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$.
- Orthogonality check: $\mathbf{e} \cdot \mathbf{b} = (1)(2) + (-1)(2) = 0$. Perpendicular!

</details>

3. **(Stretch)** Apply Gram-Schmidt to turn the basis $\mathbf{v}_1 = \begin{bmatrix} 3 \\ 4 \end{bmatrix}, \mathbf{v}_2 = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$ of $\mathbb{R}^2$ into an orthonormal basis $\{\mathbf{q}_1, \mathbf{q}_2\}$.
<details>
<summary>Hint</summary>

Here $\mathbf{u}_1 = (3, 4)$ has length $5$ (a 3-4-5 right triangle!). Subtract its shadow from $\mathbf{v}_2$ to get $\mathbf{u}_2$, then scale both to length $1$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

1. $\mathbf{u}_1 = \begin{bmatrix} 3 \\ 4 \end{bmatrix}$, with $\mathbf{u}_1 \cdot \mathbf{u}_1 = 9 + 16 = 25$ and $\|\mathbf{u}_1\| = 5$. So $\mathbf{q}_1 = \begin{bmatrix} 3/5 \\ 4/5 \end{bmatrix}$.
2. Compute $\mathbf{v}_2 \cdot \mathbf{u}_1 = 1(3) + 2(4) = 11$. Subtract the shadow:
   $$\mathbf{u}_2 = \begin{bmatrix} 1 \\ 2 \end{bmatrix} - \frac{11}{25}\begin{bmatrix} 3 \\ 4 \end{bmatrix} = \begin{bmatrix} 25/25 - 33/25 \\ 50/25 - 44/25 \end{bmatrix} = \begin{bmatrix} -8/25 \\ 6/25 \end{bmatrix} = \frac{2}{25}\begin{bmatrix} -4 \\ 3 \end{bmatrix}.$$
   Check: $\mathbf{u}_1 \cdot \mathbf{u}_2 = \frac{2}{25}(3(-4) + 4(3)) = 0$!
3. Normalize $\mathbf{u}_2$: since $(-4, 3)$ has length $5$, $\mathbf{q}_2 = \begin{bmatrix} -4/5 \\ 3/5 \end{bmatrix}$!

</details>

### Bridge Forward

Orthogonal projection is the exact geometric secret behind **Least Squares data fitting** in Chapter 6.7 and **Fourier decomposition** in **Volume 08**! Next, in Chapter 6.6, we uncover the most famous concept in all of linear algebra: **eigenvalues and eigenvectors**.

---

## Chapter 6.6: Eigenvalues, Eigenvectors, Diagonalization & Closed-Form Fibonacci

### The Big Picture

When a square matrix $A$ transforms 2D space, almost every arrow gets knocked off its original line and spun into a brand-new direction. Yet for most transformations, there exist a few **secret, privileged directions**—arrows that stay **strictly on their own line**! The matrix simply stretches, shrinks, or flips them straight along that axis without rotating them at all.

In German, *eigen* means "own" or "characteristic." Those special nonzero arrows are **eigenvectors**, and the stretch factors are their **eigenvalues**. Finding them unlocks the hidden skeleton of any transformation—and lets us compute the $1{,}000\text{th}$ Fibonacci number in one closed formula!

### Step-by-Step Exploration

#### 1. The Eigenvalue Equation $A\mathbf{v} = \lambda \mathbf{v}$

A **nonzero** vector $\mathbf{v}$ is an **eigenvector** of a square $n \times n$ matrix $A$ with **eigenvalue** $\lambda$ (the Greek letter *lambda*) if:
$$A\mathbf{v} = \lambda \mathbf{v}.$$

```text
   Ordinary vector u:             Eigenvector v (with λ = 2):
       /                              /
      *---> u                        *---> v
     /                              /
    v  A*u (knocked off line!)     *-------> A*v = 2*v (stays on exact same line!)
```

How do we hunt down $\lambda$ and $\mathbf{v}$? Move everything to the left side using the identity matrix $I$ (so $\lambda\mathbf{v} = (\lambda I)\mathbf{v}$):
$$(A - \lambda I)\mathbf{v} = \mathbf{0}.$$
We need a **nonzero** vector $\mathbf{v}$ crushed to $\mathbf{0}$ by $(A - \lambda I)$! From Chapter 6.2 and 6.3, a square matrix crushes nonzero vectors to zero if and only if **its determinant equals zero**:
$$\det(A - \lambda I) = 0.$$
This polynomial equation in $\lambda$ is called the **characteristic equation**!

**Worked Example 1 (Finding Eigenvalues and Eigenvectors):**
Let $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$.
1. **Find eigenvalues via $\det(A - \lambda I) = 0$:**
   $$\det\begin{bmatrix} 4 - \lambda & 1 \\ 2 & 3 - \lambda \end{bmatrix} = (4 - \lambda)(3 - \lambda) - (1)(2) = \lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2) = 0.$$
   So the eigenvalues are **$\lambda_1 = 5$** and **$\lambda_2 = 2$**!
   *(Speed sanity check for any $2 \times 2$ matrix: the sum of eigenvalues equals the **trace** $a + d = 4 + 3 = 7 = 5 + 2$, and their product equals the **determinant** $12 - 2 = 10 = 5 \times 2$!)*

2. **Find eigenvectors for each $\lambda$ by solving $(A - \lambda I)\mathbf{v} = \mathbf{0}$:**
   - For **$\lambda_1 = 5$**: $A - 5I = \begin{bmatrix} -1 & 1 \\ 2 & -2 \end{bmatrix}$. Both rows say $-x + y = 0 \implies y = x$. Pick $\mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$. (Check: $A\mathbf{v}_1 = \begin{bmatrix} 5 \\ 5 \end{bmatrix} = 5\mathbf{v}_1$!)
   - For **$\lambda_2 = 2$**: $A - 2I = \begin{bmatrix} 2 & 1 \\ 2 & 1 \end{bmatrix}$. Both rows say $2x + y = 0 \implies y = -2x$. Pick $\mathbf{v}_2 = \begin{bmatrix} 1 \\ -2 \end{bmatrix}$. (Check: $A\mathbf{v}_2 = \begin{bmatrix} 2 \\ -4 \end{bmatrix} = 2\mathbf{v}_2$!)

*(Honest geometry check: Does every real matrix have real eigenvectors? **No!** Look at the $90^\circ$ rotation $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$. Every nonzero arrow in the plane gets rotated $90^\circ$ off its line! Sure enough, $\det(R - \lambda I) = \lambda^2 + 1 = 0$ has **complex eigenvalues** $\lambda = \pm i$, and no real eigenvectors!)*

#### 2. Diagonalization and Fast Matrix Powers

Suppose an $n \times n$ matrix $A$ has $n$ linearly independent eigenvectors $\mathbf{v}_1, \dots, \mathbf{v}_n$ with eigenvalues $\lambda_1, \dots, \lambda_n$. Stack the eigenvectors as columns of a matrix $P$, and put the eigenvalues on a diagonal matrix $D$:
$$P = \begin{bmatrix} \mid & & \mid \\ \mathbf{v}_1 & \cdots & \mathbf{v}_n \\ \mid & & \mid \end{bmatrix}, \qquad D = \begin{bmatrix} \lambda_1 & & 0 \\ & \ddots & \\ 0 & & \lambda_n \end{bmatrix}.$$
Because $A\mathbf{v}_i = \lambda_i \mathbf{v}_i$ for each column, we get $AP = PD$, which rearranges to **diagonalization**:
$$A = P D P^{-1}.$$
Look at what happens when you raise $A$ to the $k$-th power—all the inner $P^{-1}P$ pairs cancel to $I$!
$$A^k = (PDP^{-1})(PDP^{-1})\cdots(PDP^{-1}) = P D^k P^{-1}, \qquad \text{where } D^k = \begin{bmatrix} \lambda_1^k & & 0 \\ & \ddots & \\ 0 & & \lambda_n^k \end{bmatrix}!$$
Computing $A^{100}$ directly would take painful matrix multiplications; in the eigenbasis, you just raise single numbers $\lambda_i^{100}$!

#### 3. Grand Finale: Fibonacci Numbers in Closed Form!

Recall the Fibonacci sequence ($F_0 = 0, F_1 = 1$, and $F_{n+1} = F_n + F_{n-1}$: $0, 1, 1, 2, 3, 5, 8, 13, 21, \dots$). Pack each consecutive pair into a 2D vector and watch a single $2 \times 2$ matrix step forward:
$$\begin{bmatrix} F_{n+1} \\ F_n \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} F_n \\ F_{n-1} \end{bmatrix} \implies \begin{bmatrix} F_{n+1} \\ F_n \end{bmatrix} = M^n \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \qquad M = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}.$$
Find the eigenvalues of $M$:
$$\det\begin{bmatrix} 1 - \lambda & 1 \\ 1 & -\lambda \end{bmatrix} = -\lambda(1 - \lambda) - 1 = \lambda^2 - \lambda - 1 = 0.$$
By the quadratic formula (Volume 02), the two eigenvalues are the **Golden Ratio $\phi$** and its twin $\psi$:
$$\phi = \frac{1 + \sqrt{5}}{2} \approx 1.61803, \qquad \psi = \frac{1 - \sqrt{5}}{2} \approx -0.61803.$$
Notice $\phi - \psi = \sqrt{5}$. For either eigenvalue $\lambda$, the second row of $(M - \lambda I)\mathbf{v} = \mathbf{0}$ says $x - \lambda y = 0 \implies x = \lambda y$, giving clean eigenvectors:
$$\mathbf{v}_1 = \begin{bmatrix} \phi \\ 1 \end{bmatrix}, \qquad \mathbf{v}_2 = \begin{bmatrix} \psi \\ 1 \end{bmatrix}.$$
Now express our starting vector $\begin{bmatrix} 1 \\ 0 \end{bmatrix}$ in this eigenbasis: $\begin{bmatrix} 1 \\ 0 \end{bmatrix} = c_1 \begin{bmatrix} \phi \\ 1 \end{bmatrix} + c_2 \begin{bmatrix} \psi \\ 1 \end{bmatrix}$.
- Bottom row: $c_1 + c_2 = 0 \implies c_2 = -c_1$.
- Top row: $c_1(\phi - \psi) = 1 \implies c_1\sqrt{5} = 1 \implies c_1 = \frac{1}{\sqrt{5}},\; c_2 = -\frac{1}{\sqrt{5}}$.

Apply $M^n$—because $\mathbf{v}_1$ and $\mathbf{v}_2$ are eigenvectors, $M^n$ simply multiplies them by $\phi^n$ and $\psi^n$!
$$\begin{bmatrix} F_{n+1} \\ F_n \end{bmatrix} = M^n\left(\frac{1}{\sqrt{5}}\mathbf{v}_1 - \frac{1}{\sqrt{5}}\mathbf{v}_2\right) = \frac{\phi^n}{\sqrt{5}}\begin{bmatrix} \phi \\ 1 \end{bmatrix} - \frac{\psi^n}{\sqrt{5}}\begin{bmatrix} \psi \\ 1 \end{bmatrix}.$$
Read off the bottom entry—**Binet's Closed-Form Fibonacci Formula**:
$$F_n = \frac{\phi^n - \psi^n}{\sqrt{5}} = \frac{1}{\sqrt{5}}\left[\left(\frac{1 + \sqrt{5}}{2}\right)^n - \left(\frac{1 - \sqrt{5}}{2}\right)^n\right]!$$
Every $\sqrt{5}$ magically cancels to yield an exact integer for every $n \ge 0$ (check $n = 1$: $\frac{\sqrt{5}}{\sqrt{5}} = 1$; check $n = 2$: $\frac{\phi^2 - \psi^2}{\sqrt{5}} = \frac{(\phi+\psi)(\phi-\psi)}{\sqrt{5}} = 1$; and since $|\psi| < 1$, $\psi^n \to 0$, proving why consecutive Fibonacci ratios $F_{n+1}/F_n$ approach the Golden Ratio $\phi$!).

### Watch Out: Common Traps

1. **Allowing $\mathbf{v} = \mathbf{0}$ as an eigenvector.** Because $A\mathbf{0} = \lambda\mathbf{0}$ holds for *every* number $\lambda$, the zero vector is **explicitly banned** from being an eigenvector! (On the other hand, **$\lambda = 0$ IS allowed** as an eigenvalue—it simply means $A\mathbf{v} = \mathbf{0}$ for some nonzero $\mathbf{v}$, i.e., $\det(A) = 0$!)
2. **Assuming every square matrix is diagonalizable.** A horizontal shear $S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ has characteristic equation $(1 - \lambda)^2 = 0$, giving only $\lambda = 1$ with a single 1D line of eigenvectors (multiples of $\mathbf{e}_1$). With only 1 independent eigenvector in $\mathbb{R}^2$, $S$ cannot form an invertible $P$ and is **not diagonalizable**.
3. **Mixing up column order in $P$ and $D$.** If $\mathbf{v}_1$ is Column 1 of $P$, its matching eigenvalue $\lambda_1$ MUST sit in Row 1, Column 1 of $D$!

### Try It Yourself

1. **(Warm-up)** Without solving the characteristic equation, verify that $\mathbf{v} = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$ is an eigenvector of $A = \begin{bmatrix} 5 & -4 \\ 2 & -1 \end{bmatrix}$ and read off its eigenvalue $\lambda$.
<details>
<summary>Hint</summary>

Multiply $A\mathbf{v}$ directly and check if the result is a scalar multiple of $\mathbf{v}$!

</details>
<details>
<summary>Step-by-Step Solution</summary>

$$A\mathbf{v} = \begin{bmatrix} 5 & -4 \\ 2 & -1 \end{bmatrix}\begin{bmatrix} 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 10 - 4 \\ 4 - 1 \end{bmatrix} = \begin{bmatrix} 6 \\ 3 \end{bmatrix} = 3\begin{bmatrix} 2 \\ 1 \end{bmatrix} = 3\mathbf{v}.$$
Yes! $\mathbf{v}$ is an eigenvector with eigenvalue $\lambda = 3$.

</details>

2. **(Core)** Find all eigenvalues and eigenvectors of $B = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, and write its diagonalization $B = P D P^{-1}$.
<details>
<summary>Hint</summary>

Solve $\det(B - \lambda I) = (2 - \lambda)^2 - 1 = 0$. Notice $B$ is **symmetric** ($B^T = B$)—watch what happens to the dot product of its eigenvectors!

</details>
<details>
<summary>Step-by-Step Solution</summary>

- **Eigenvalues:** $(2 - \lambda)^2 - 1 = 0 \implies 2 - \lambda = \pm 1 \implies \lambda_1 = 3,\; \lambda_2 = 1$.
- **For $\lambda_1 = 3$:** $B - 3I = \begin{bmatrix} -1 & 1 \\ 1 & -1 \end{bmatrix} \implies x = y \implies \mathbf{v}_1 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$.
- **For $\lambda_2 = 1$:** $B - I = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix} \implies x = -y \implies \mathbf{v}_2 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$.
  *(Bonus gem: $\mathbf{v}_1 \cdot \mathbf{v}_2 = 0$! The **Spectral Theorem** guarantees that every real symmetric matrix has real eigenvalues and orthogonal eigenvectors!)*
- **Diagonalization:** $P = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, $D = \begin{bmatrix} 3 & 0 \\ 0 & 1 \end{bmatrix}$, and $P^{-1} = -\frac{1}{2}\begin{bmatrix} -1 & -1 \\ -1 & 1 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$. Check: $PDP^{-1} = \frac{1}{2}\begin{bmatrix} 3 & 1 \\ 3 & -1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} 4 & 2 \\ 2 & 4 \end{bmatrix} = B$. Exact!

</details>

3. **(Stretch)** Use your diagonalization from Exercise 2 to compute an exact formula for $B^k$ for any positive integer $k$, and check $k = 2$ by multiplying $B \cdot B$ directly!
<details>
<summary>Hint</summary>

Multiply out $P D^k P^{-1}$ where $D^k = \begin{bmatrix} 3^k & 0 \\ 0 & 1^k \end{bmatrix}$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

$$B^k = P D^k P^{-1} = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} 3^k & 0 \\ 0 & 1 \end{bmatrix}\frac{1}{2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} 3^k & 1 \\ 3^k & -1 \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix} = \frac{1}{2}\begin{bmatrix} 3^k + 1 & 3^k - 1 \\ 3^k - 1 & 3^k + 1 \end{bmatrix}.$$
Check $k = 2$: formula gives $\frac{1}{2}\begin{bmatrix} 10 & 8 \\ 8 & 10 \end{bmatrix} = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$. Direct check: $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$. Matches!

</details>

### Bridge Forward

Eigenvalues govern vibrating guitar strings, quantum energy levels, and stability of differential equations in **Volume 08**, as well as Google's PageRank algorithm right ahead in Chapter 6.7!

---

## Chapter 6.7: Least Squares, SVD & How Linear Algebra Powers the Modern World

### The Big Picture

In real life, data is noisy, matrices are rarely square, and systems $A\mathbf{x} = \mathbf{b}$ almost never have an exact solution! Suppose you measure a plant's height at days $0, 1, 2$ and get points $(0, 1)$, $(1, 2)$, and $(2, 2)$. No straight line passes through all three dots—yet every scientist wants the **best-fit straight line**.

In this closing chapter of Volume 06, we discover how **orthogonal projections** solve messy real-world data (**Least Squares**), how **Singular Value Decomposition (SVD)** breaks *every* matrix—even rectangular ones!—into pure rotations and stretches, and how linear algebra quietly runs 3D games, search engines, and artificial intelligence.

### Step-by-Step Exploration

#### 1. Least Squares: Finding the Closest Possible Answer

When $A\mathbf{x} = \mathbf{b}$ has no exact solution, that means $\mathbf{b}$ hovers *outside* the column space $\text{Col}(A)$ (the space of all reachable outputs $A\mathbf{x}$). What is the **closest** reachable point $A\hat{\mathbf{x}} \in \text{Col}(A)$ to $\mathbf{b}$?

Geometry gives the answer immediately (just like Chapter 6.5!): drop a **perpendicular shadow** from $\mathbf{b}$ straight down onto $\text{Col}(A)$! That minimizes the squared Euclidean distance $\|\mathbf{b} - A\mathbf{x}\|^2$ (the sum of squared vertical errors—hence the name **Least Squares**!).

```text
                b (noisy data, outside Col(A))
               /|
              / |  error e = b - A*x_hat  (PERPENDICULAR to Col(A)!)
             /  |
      ------+---+-----------  Col(A)  (all reachable predictions A*x)
            0  A*x_hat
```

Since the error vector $\mathbf{b} - A\hat{\mathbf{x}}$ must be orthogonal to **every** column of $A$, its dot product with every column of $A$ must be $0$. Putting the columns of $A$ as rows of $A^T$ writes all those dot products in one single equation—the **Normal Equations**:
$$A^T(\mathbf{b} - A\hat{\mathbf{x}}) = \mathbf{0} \quad \iff \quad A^T A \hat{\mathbf{x}} = A^T \mathbf{b}.$$
Whenever $A$ has linearly independent columns, the square symmetric matrix $A^T A$ is invertible, giving the exact unique best-fit answer $\hat{\mathbf{x}} = (A^T A)^{-1} A^T \mathbf{b}$!

**Worked Example (Fitting the Best Line to Messy Data):**
*Find the least-squares line $y = c + m x$ for the three points $(0, 1)$, $(1, 2)$, and $(2, 2)$.*
1. Write the "wish list" equations $c + m x_i = y_i$ in matrix form $A\mathbf{x} = \mathbf{b}$:
   $$\begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} c \\ m \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix}.$$
2. Compute $A^T A$ and $A^T \mathbf{b}$:
   $$A^T A = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \end{bmatrix}\begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix} = \begin{bmatrix} 3 & 3 \\ 3 & 5 \end{bmatrix}, \qquad A^T \mathbf{b} = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \end{bmatrix}\begin{bmatrix} 1 \\ 2 \\ 2 \end{bmatrix} = \begin{bmatrix} 5 \\ 6 \end{bmatrix}.$$
3. Solve $\begin{bmatrix} 3 & 3 \\ 3 & 5 \end{bmatrix}\begin{bmatrix} c \\ m \end{bmatrix} = \begin{bmatrix} 5 \\ 6 \end{bmatrix}$ using the $2 \times 2$ inverse ($\det = 15 - 9 = 6$):
   $$\begin{bmatrix} c \\ m \end{bmatrix} = \frac{1}{6}\begin{bmatrix} 5 & -3 \\ -3 & 3 \end{bmatrix}\begin{bmatrix} 5 \\ 6 \end{bmatrix} = \frac{1}{6}\begin{bmatrix} 25 - 18 \\ -15 + 18 \end{bmatrix} = \frac{1}{6}\begin{bmatrix} 7 \\ 3 \end{bmatrix} = \begin{bmatrix} 7/6 \\ 1/2 \end{bmatrix}.$$
So the best-fit line is **$y = \frac{7}{6} + \frac{1}{2}x$**!
*(Check orthogonality of residuals: predicted heights are $(\frac{7}{6}, \frac{10}{6}, \frac{13}{6})$, so error is $\mathbf{e} = (1 - \frac{7}{6}, 2 - \frac{10}{6}, 2 - \frac{13}{6}) = (-\frac{1}{6}, +\frac{2}{6}, -\frac{1}{6})$. Notice $\mathbf{e} \cdot (1, 1, 1) = 0$ and $\mathbf{e} \cdot (0, 1, 2) = \frac{2}{6} - \frac{2}{6} = 0$—perfectly perpendicular to both columns of $A$!)*

#### 2. Singular Value Decomposition (SVD): The Universal Factorization

Eigenvalues only work for **square** matrices, and even some square matrices (like shears!) cannot be diagonalized. Enter the **Singular Value Decomposition (SVD)**—arguably the single most powerful factorization in applied mathematics!

**Theorem (SVD):** **Every** real $m \times n$ matrix $A$ (square, tall, wide, singular—no exceptions!) can be factored as:
$$A = U \Sigma V^T,$$
where:
- **$V^T$** ($n \times n$ orthogonal matrix): **Rotates (or reflects)** the input space so a special perpendicular grid aligns with the coordinate axes.
- **$\Sigma$** ($m \times n$ diagonal matrix with non-negative entries $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$, the **singular values**): **Stretches or squishes** along each perpendicular axis (and pads/drops dimensions if $m \neq n$).
- **$U$** ($m \times m$ orthogonal matrix): **Rotates (or reflects)** the output space into its final orientation!

```text
  Input Circle       V^T (rotate)       Σ (stretch axes)      U (rotate)
      ___                 ___               ________              ___
    /  |  \             /  |  \          .-'   |    '-.         /   . \
   | --+-- |    ===>   | --+-- |  ===>  |------+-------| ===>  |   /   |
    \__|__/             \__|__/          '-.___|____.-'         \_.___/
  perpendicular axes   aligned to x,y    ellipse with radii σ1,σ2   tilted ellipse!
```

That geometric insight is astonishing: **every linear transformation in the universe—no matter how complicated—is just Rotate $\to$ Stretch $\to$ Rotate!**

Even better: **image compression**! Store a photograph as a $1000 \times 1000$ matrix of pixel brightnesses and take its SVD:
$$A = \sigma_1 \mathbf{u}_1 \mathbf{v}_1^T + \sigma_2 \mathbf{u}_2 \mathbf{v}_2^T + \dots + \sigma_r \mathbf{u}_r \mathbf{v}_r^T.$$
Usually the first $30$ singular values $\sigma_1, \dots, \sigma_{30}$ capture almost the entire visual scene, while the remaining $970$ tiny singular values are mostly microscopic noise! Throwing away the tiny pieces compresses the image dramatically while keeping it sharp!

#### 3. Linear Algebra Running the Modern World

Every single day, billions of linear algebra operations happen behind your screens:
1. **3D Video Games & Computer Graphics:** Every corner (vertex) of a 3D character is a vector in $\mathbb{R}^3$. Rotating the camera, moving characters, and projecting a 3D world onto your flat 2D screen are performed by multiplying millions of vertices per second by $4 \times 4$ transformation matrices! Meanwhile, **cross products** compute the outward normal vector $\mathbf{n}$ of every triangle, and **dot products** $\mathbf{n} \cdot \mathbf{l}$ against the light direction $\mathbf{l}$ decide how brightly each pixel is lit!
2. **Google PageRank:** Model the entire World Wide Web as a massive graph (Volume 04!) turned into a giant transition matrix $G$ where entry $G_{ij}$ is the probability a random web surfer clicks from page $j$ to page $i$. After millions of clicks, the surfer's steady-state probability distribution $\mathbf{p}$ satisfies **$G\mathbf{p} = 1 \cdot \mathbf{p}$**—meaning the global ranking of the entire internet is literally the **eigenvector of $G$ for eigenvalue $\lambda = 1$**!
3. **Modern AI & Deep Learning:** Neural networks represent images, audio, and words as high-dimensional vectors (called **embeddings**, often in $\mathbb{R}^{1000}$ or higher!). Every layer of a neural network is simply an affine matrix transformation $W\mathbf{x} + \mathbf{b}$ followed by a gentle nonlinear bend (like $\max(0, z)$). Training the AI adjusts the entries of those giant weight matrices $W$ using calculus (Volume 05 & 08) and GPU matrix multiplication!

### Watch Out: Common Traps

1. **Assuming $A^T A$ is always invertible.** $A^T A$ is invertible if and only if the columns of $A$ are **linearly independent**! If you try to fit a line $y = c + mx$ to two points that share the exact same $x$-value—say $(1, 2)$ and $(1, 4)$—the columns of $A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ are identical (dependent), so infinitely many lines achieve the same minimum error!
2. **Confusing singular values ($\sigma_i$) with eigenvalues ($\lambda_i$).** Eigenvalues can be negative or complex and only exist for square matrices. Singular values are **always real and $\ge 0$** (in fact, $\sigma_i = \sqrt{\lambda_i(A^T A)}$!), and exist for *every* rectangular matrix!
3. **Extrapolating a least-squares line wildly past your data.** Least squares finds the best linear fit *inside* your observed range, not a guarantee that the real world stays linear forever!

### Try It Yourself

1. **(Warm-up)** Suppose we measure a constant unknown weight $c$ three times and get noisy readings $4$, $5$, and $9$ (so $A = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$ and $\mathbf{b} = \begin{bmatrix} 4 \\ 5 \\ 9 \end{bmatrix}$). Solve the Normal Equations $A^T A \hat{c} = A^T \mathbf{b}$. What familiar statistic do you get?!
<details>
<summary>Hint</summary>

Compute the $1 \times 1$ products $A^T A$ and $A^T \mathbf{b}$, then solve for $\hat{c}$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

- $A^T A = \begin{bmatrix} 1 & 1 & 1 \end{bmatrix}\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = [3]$.
- $A^T \mathbf{b} = \begin{bmatrix} 1 & 1 & 1 \end{bmatrix}\begin{bmatrix} 4 \\ 5 \\ 9 \end{bmatrix} = [18]$.
- Normal Equation: $3\hat{c} = 18 \implies \hat{c} = \frac{4 + 5 + 9}{3} = 6$!
The least-squares best constant approximation to a list of numbers is literally their **arithmetic mean (average)**!

</details>

2. **(Core)** Find the least-squares best-fit line $y = c + mx$ through the four points $(-1, 0)$, $(0, 1)$, $(1, 3)$, and $(2, 4)$.
<details>
<summary>Hint</summary>

Build the $4 \times 2$ matrix $A$ with column 1 all $1$s and column 2 equal to $(-1, 0, 1, 2)^T$, compute $A^T A$ and $A^T \mathbf{b}$, and solve the $2 \times 2$ system!

</details>
<details>
<summary>Step-by-Step Solution</summary>

$$A = \begin{bmatrix} 1 & -1 \\ 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}, \qquad \mathbf{b} = \begin{bmatrix} 0 \\ 1 \\ 3 \\ 4 \end{bmatrix}.$$
Compute $A^T A$ and $A^T \mathbf{b}$:
$$A^T A = \begin{bmatrix} 4 & 2 \\ 2 & 6 \end{bmatrix}, \qquad A^T \mathbf{b} = \begin{bmatrix} 0 + 1 + 3 + 4 \\ 0 + 0 + 3 + 8 \end{bmatrix} = \begin{bmatrix} 8 \\ 11 \end{bmatrix}.$$
Find $(A^T A)^{-1}$: $\det(A^T A) = 24 - 4 = 20$:
$$\begin{bmatrix} c \\ m \end{bmatrix} = \frac{1}{20}\begin{bmatrix} 6 & -2 \\ -2 & 4 \end{bmatrix}\begin{bmatrix} 8 \\ 11 \end{bmatrix} = \frac{1}{20}\begin{bmatrix} 48 - 22 \\ -16 + 44 \end{bmatrix} = \frac{1}{20}\begin{bmatrix} 26 \\ 28 \end{bmatrix} = \begin{bmatrix} 1.3 \\ 1.4 \end{bmatrix}.$$
So the best-fit line is **$y = 1.3 + 1.4x$** (or $y = \frac{13}{10} + \frac{7}{5}x$)!

</details>

3. **(Stretch)** Consider a tiny 2-page web where Page 1 links to Page 2 (100% of its clicks go to Page 2), while Page 2 links half to Page 1 and half to itself:
$$G = \begin{bmatrix} 0 & 0.5 \\ 1 & 0.5 \end{bmatrix}.$$
Find the steady-state PageRank eigenvector $\mathbf{p} = \begin{bmatrix} p_1 \\ p_2 \end{bmatrix}$ satisfying $G\mathbf{p} = \mathbf{p}$ with $p_1 + p_2 = 1$. Which page ranks higher, and why?
<details>
<summary>Hint</summary>

Solve $(G - I)\mathbf{p} = \mathbf{0}$, then scale the eigenvector so its entries add up to $1$.

</details>
<details>
<summary>Step-by-Step Solution</summary>

Form $G - I$:
$$G - I = \begin{bmatrix} -1 & 0.5 \\ 1 & -0.5 \end{bmatrix}.$$
Both rows give $-p_1 + 0.5 p_2 = 0 \implies p_2 = 2p_1$.
Impose the probability constraint $p_1 + p_2 = 1$:
$$p_1 + 2p_1 = 1 \implies 3p_1 = 1 \implies p_1 = \frac{1}{3}, \qquad p_2 = \frac{2}{3}.$$
Check: $G\begin{bmatrix} 1/3 \\ 2/3 \end{bmatrix} = \begin{bmatrix} 0 + 1/3 \\ 1/3 + 1/3 \end{bmatrix} = \begin{bmatrix} 1/3 \\ 2/3 \end{bmatrix}$. Page 2 ranks twice as high ($66.7\%$ vs. $33.3\%$) because Page 1 funnels all its traffic into Page 2, while Page 2 keeps half of its traffic for itself!

</details>

### Bridge Forward

You now command the entire core toolkit of linear algebra! Least squares connects directly to **Linear Regression and Markov Chains** (like our PageRank exercise!) in **Volume 07 (Probability & Statistics)**; matrices and derivatives fuse into **Jacobians and Differential Equation Systems** in **Volume 08**; and abstract vector spaces generalize to **Groups, Rings, Fields, and Category Theory** in **Volumes 09 and 10**!
