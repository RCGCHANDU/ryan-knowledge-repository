# Volume 09: Abstract Algebra, Number Theory & Topology

> **Big Idea:** Step back from individual numbers and rigid rulers to uncover the deep hidden skeletons of mathematics: the algebra of symmetry, the number-theoretic locks protecting the internet, and the geometry of stretchable rubber-sheet space.
> **Prerequisites:** Volumes 01–06 (especially modular arithmetic from Vol 01, polynomials from Vol 02, proofs & functions from Vol 04, and matrices from Vol 06; Vol 08 helps for curved geometry in Chapter 9.6).
> **Estimated Pace:** 5–7 weeks at one chapter per week — or jump straight to RSA cryptography (Chapter 9.4) or rubber-sheet topology (Chapter 9.5) whenever curiosity pulls you there.

---

## Chapter 9.1: Why Abstraction Is a Superpower & The World of Groups

### The Big Picture

Suppose you watch three completely different scenes:

1. A digital clock that only shows four hours: `0, 1, 2, 3`, wrapping back to `0` after `3`.
2. A cardboard square pinned at its center that you can rotate by $0^\circ, 90^\circ, 180^\circ,$ or $270^\circ$.
3. Powers of the imaginary number $i$: $1, i, -1, -i$ under multiplication.

At first glance, clocks, cardboard squares, and complex numbers look like they belong in three different worlds. Yet if you compare how their actions combine, you discover something startling: they have the **exact same mathematical skeleton**. Doing a $90^\circ$ turn twice makes $180^\circ$, just as $1 + 1 = 2$ on the 4-hour clock, and $i \times i = -1$. Four $90^\circ$ turns bring you home, just as $1 + 1 + 1 + 1 \equiv 0 \pmod 4$ and $i^4 = 1$.

This is why mathematicians love **abstraction**. Abstraction is not about making math harder or cloudier — it is about throwing away distracting surface details (clock hands, cardboard corners, the letter $i$) so you can study the pure pattern underneath. Prove one theorem about the skeleton, and you instantly prove it for clocks, squares, complex numbers, Rubik's cubes, crystal lattices, and subatomic particles all at once. The first great skeleton of modern mathematics is called a **group**.

### Step-by-Step Exploration

#### Symbol Decoder

| Symbol | Spoken As | Plain-English Meaning |
| :--- | :--- | :--- |
| $(G, *)$ | "the group $G$ with operation star" | A set $G$ paired with a way $*$ of combining any two elements |
| $e$ | "identity element" | The "do-nothing" element ($a * e = e * a = a$) |
| $a^{-1}$ | "$a$-inverse" | The "undo" button for $a$ ($a * a^{-1} = e$) |
| $|G|$ | "order of $G$" | The number of elements in the group $G$ |
| $\mathbb{Z}_n$ | "Z mod $n$" | The clock-math set $\{0, 1, 2, \dots, n-1\}$ |
| $D_3$ | "dihedral group $D_3$" | All $6$ rotational and reflection symmetries of an equilateral triangle |
| $S_n$ | "symmetric group $S_n$" | All $n!$ ways to shuffle (permute) $n$ labeled items |

#### The Four Group Axioms

Think of a **group** as the mathematical blueprint of **reversible actions** (like symmetries or moves on a puzzle). Formally, a group is a nonempty set $G$ together with a binary operation $*$ (which takes any two elements $a, b \in G$ and produces $a * b$) satisfying four simple rules:

1. **Closure:** For every $a, b \in G$, the result $a * b$ is still inside $G$. *(You cannot fall out of the universe by combining two valid moves.)*
2. **Associativity:** For every $a, b, c \in G$, we have $(a * b) * c = a * (b * c)$. *(Grouping parentheses does not change the final result, even if changing the left-to-right order might!)*
3. **Identity:** There exists an element $e \in G$ such that $a * e = e * a = a$ for every $a \in G$. *(There is a "do-nothing" move.)*
4. **Inverses:** For every $a \in G$, there exists an element $a^{-1} \in G$ such that $a * a^{-1} = a^{-1} * a = e$. *(Every move has an exact "undo" button.)*

Notice one famous rule that is **missing** from the list: commutativity ($a * b = b * a$). Sometimes order does not matter — we call those **Abelian groups** (after Niels Henrik Abel). Often, as with putting on socks then shoes or turning two faces of a Rubik's Cube, order *does* matter — those are **non-Abelian groups**.

#### Concrete Groups You Already Know

Let us test the four axioms on familiar worlds:

- **Integers under addition, $(\mathbb{Z}, +)$:** Closed? Yes, integer $+$ integer $=$ integer. Associative? Yes. Identity? $e = 0$. Inverse of $a$? $-a$. Commutative? Yes! So $(\mathbb{Z}, +)$ is an infinite Abelian group.
- **Clock math under addition, $(\mathbb{Z}_4, +_4)$:** Elements are $\{0, 1, 2, 3\}$ with addition mod $4$. Identity is $0$. Inverses: $0^{-1} = 0$, $1^{-1} = 3$ (since $1 + 3 \equiv 0$), $2^{-1} = 2$, $3^{-1} = 1$. Order is $|\mathbb{Z}_4| = 4$.
- **Nonzero rational numbers under multiplication, $(\mathbb{Q} \setminus \{0\}, \times)$:** Identity is $1$. Every nonzero fraction $p/q$ has inverse $q/p$. We *must* remove $0$ because $0$ has no multiplicative inverse!
- **A light switch, $(\mathbb{Z}_2, +_2)$:** Two actions: `stay` ($0$) and `flip` ($1$). Flipping twice equals staying ($1 +_2 1 = 0$).

#### The Triangle Symmetry Group $D_3$ (Our First Non-Abelian Group!)

Cut an equilateral triangle out of cardboard and label its corners `1`, `2`, and `3`:

```text
          1
         / \
        /   \
       /     \
      2-------3
```

How many ways can you pick up this triangle, rotate or flip it, and set it right back down into the exact same triangular footprint? Exactly **$6$ ways** — forming the **dihedral group $D_3$**:

- $e$: do nothing.
- $r$: rotate counterclockwise by $120^\circ$ ($1 \to 2 \to 3 \to 1$).
- $r^2$: rotate counterclockwise by $240^\circ$ ($1 \to 3 \to 2 \to 1$).
- $s$: flip across the vertical line through corner $1$ (keeps $1$ fixed, swaps $2 \leftrightarrow 3$).
- $rs$: flip $s$ first, *then* rotate $r$ counterclockwise by $120^\circ$.
- $r^2 s$: flip $s$ first, *then* rotate $r^2$ counterclockwise by $240^\circ$.

**Convention check:** Just like function composition $a(b(x))$ in Volume 02, we read products $a \cdot b$ from **right to left**: do $b$ first, then $a$.

Let us test whether $r$ and $s$ commute! Follow where corner `1` ends up:
- In $rs$ (flip $s$ first, then rotate $r$): $1 \xrightarrow{s} 1 \xrightarrow{r} 2$; $2 \xrightarrow{s} 3 \xrightarrow{r} 1$; $3 \xrightarrow{s} 2 \xrightarrow{r} 3$. So $rs$ swaps corners $1 \leftrightarrow 2$ and fixes $3$.
- In $sr$ (rotate $r$ first, then flip $s$): $1 \xrightarrow{r} 2 \xrightarrow{s} 3$; $2 \xrightarrow{r} 3 \xrightarrow{s} 2$; $3 \xrightarrow{r} 1 \xrightarrow{s} 1$. So $sr$ swaps corners $1 \leftrightarrow 3$ and fixes $2$.

Wait — check $r^2 s$: $1 \xrightarrow{s} 1 \xrightarrow{r^2} 3$; $2 \xrightarrow{s} 3 \xrightarrow{r^2} 2$; $3 \xrightarrow{s} 2 \xrightarrow{r^2} 1$. That matches $sr$ exactly! So $sr = r^2 s \neq rs$. Order matters!

Here is the complete **Cayley table** (multiplication table) of $D_3$, where the entry in row $a$ and column $b$ is $a \cdot b$ (do $b$ first, then $a$):

| $\cdot$ | $e$ | $r$ | $r^2$ | $s$ | $rs$ | $r^2 s$ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **$e$** | $e$ | $r$ | $r^2$ | $s$ | $rs$ | $r^2 s$ |
| **$r$** | $r$ | $r^2$ | $e$ | $rs$ | $r^2 s$ | $s$ |
| **$r^2$** | $r^2$ | $e$ | $r$ | $r^2 s$ | $s$ | $rs$ |
| **$s$** | $s$ | $r^2 s$ | $rs$ | $e$ | $r^2$ | $r$ |
| **$rs$** | $rs$ | $s$ | $r^2 s$ | $r$ | $e$ | $r^2$ |
| **$r^2 s$** | $r^2 s$ | $rs$ | $s$ | $r^2$ | $r$ | $e$ |

Look at that table — it has a Sudoku property! Every element appears **once and only once** in every row and every column. Why? Because every element has an inverse, so $a \cdot x = c$ always has a unique solution $x = a^{-1} \cdot c$.

#### Permutation Groups $S_n$ and the Rubik's Cube

Every symmetry of our triangle merely shuffled the labels $\{1, 2, 3\}$. In general, all bijections (shuffles) of $\{1, 2, \dots, n\}$ under composition form the **symmetric group $S_n$**, which has order $|S_n| = n!$ (from Volume 04 combinatorics).

Mathematicians write shuffles compactly in **cycle notation**:
- $(1\ 2\ 3)$ means $1 \to 2$, $2 \to 3$, and $3 \to 1$ (that is our rotation $r$!).
- $(2\ 3)$ means swap $2$ and $3$, leaving $1$ untouched (that is our flip $s$!).
- $(1\ 2)(3\ 4)$ in $S_4$ swaps $1 \leftrightarrow 2$ and independently swaps $3 \leftrightarrow 4$.

And what is a $3 \times 3$ **Rubik's Cube**? Its six face-turns (`U, D, L, R, F, B`) generate a finite non-Abelian subgroup of the permutation group of its $48$ movable colored stickers! Its exact order is:
$$|G_{\text{Cube}}| = 43{,}252{,}003{,}274{,}489{,}856{,}000 \approx 4.3 \times 10^{19}.$$
Every time a speedcuber uses a **commutator** sequence $aba^{-1}b^{-1}$ to twist just two corner pieces without disturbing the rest of the cube, they are doing pure non-Abelian group theory with their fingertips.

#### Worked Example: Checking a Group from Scratch

**Problem:** Is $G = \{1, 2, 3, 4\}$ under multiplication modulo $5$ a group?

**Solution:** Build the multiplication table modulo $5$:

| $\times_5$ | $1$ | $2$ | $3$ | $4$ |
| :--- | :--- | :--- | :--- | :--- |
| **$1$** | $1$ | $2$ | $3$ | $4$ |
| **$2$** | $2$ | $4$ | $1$ | $3$ |
| **$3$** | $3$ | $1$ | $4$ | $2$ |
| **$4$** | $4$ | $3$ | $2$ | $1$ |

Check the four axioms:
1. **Closure:** Every entry is in $\{1, 2, 3, 4\}$ (never $0$, because $5$ is prime).
2. **Associativity:** Inherited directly from ordinary integer multiplication.
3. **Identity:** $e = 1$ (row $1$ and column $1$ leave every number unchanged).
4. **Inverses:** $1^{-1} = 1$, $2^{-1} = 3$ (since $2 \cdot 3 = 6 \equiv 1$), $3^{-1} = 2$, and $4^{-1} = 4$ (since $4 \cdot 4 = 16 \equiv 1$).

All four axioms hold, so $(\mathbb{Z}_5^\times, \times_5)$ is an Abelian group of order $4$! Notice something neat: $2^1 \equiv 2, 2^2 \equiv 4, 2^3 \equiv 3, 2^4 \equiv 1 \pmod 5$. It is our 4-hour clock skeleton in disguise again!

### Watch Out: Common Traps

- **Forgetting to remove zero under multiplication:** $(\mathbb{R}, \times)$ is **not** a group because $0 \cdot x = 1$ has no solution. You must write $(\mathbb{R} \setminus \{0\}, \times)$, often denoted $\mathbb{R}^\times$.
- **Assuming subtraction is a group operation:** On $\mathbb{Z}$, subtraction is closed and has $0$ on the right, **but** it fails associativity! $(10 - 5) - 2 = 3$, whereas $10 - (5 - 2) = 7$.
- **Assuming $a * b = b * a$:** Never swap the order of two group elements unless you have verified that the group is Abelian. In $D_3$, $rs \neq sr$.
- **Confusing the inverse of a product:** In a non-Abelian group, $(ab)^{-1}$ is **not** $a^{-1}b^{-1}$ — it is $b^{-1}a^{-1}$! Think of getting dressed: put on socks ($b$), then shoes ($a$). To undo it, take off shoes ($a^{-1}$) first, then socks ($b^{-1}$).

### Try It Yourself

1. **(Warm-up)** In the clock group $(\mathbb{Z}_6, +_6)$, list the inverse of every element $0, 1, 2, 3, 4, 5$. Then explain why $\{1, 2, 3, 4, 5\}$ under multiplication mod $6$ is **not** a group.
   <details><summary>Hint</summary>For addition mod $6$, find what adds to each number to give $0$ (or $6$). For multiplication mod $6$, test $2 \times 3$.</details>
   <details><summary>Step-by-Step Solution</summary>In $(\mathbb{Z}_6, +_6)$, the identity is $0$. The inverses are: $0^{-1} = 0$, $1^{-1} = 5$, $2^{-1} = 4$, $3^{-1} = 3$, $4^{-1} = 2$, $5^{-1} = 1$. Under multiplication mod $6$, the set $\{1,2,3,4,5\}$ fails **closure** right away because $2 \times 3 = 6 \equiv 0 \pmod 6$, and $0$ is not in the set! (Equivalently, $2, 3,$ and $4$ have no multiplicative inverses mod $6$.)</details>

2. **(Core)** Using the $D_3$ Cayley table above (right-to-left composition):
   (a) Compute $(rs) \cdot (r^2)$ and $(r^2) \cdot (rs)$.
   (b) Find the inverse of every element in $D_3$. Which elements are their own inverses?
   <details><summary>Hint</summary>Look up row $rs$, column $r^2$, then swap row and column. An element $x$ is its own inverse when $x \cdot x = e$ (look along the main diagonal of the Cayley table!).</details>
   <details><summary>Step-by-Step Solution</summary>(a) From the table, row $rs$, column $r^2$ gives $(rs) \cdot (r^2) = r^2 s$. Row $r^2$, column $rs$ gives $(r^2) \cdot (rs) = s$. (Notice $r^2 \cdot rs = r^3 s = e \cdot s = s$ algebraically!)
   (b) Looking for $e$ in each row: $e^{-1} = e$, $r^{-1} = r^2$, $(r^2)^{-1} = r$, $s^{-1} = s$, $(rs)^{-1} = rs$, $(r^2 s)^{-1} = r^2 s$. The identity $e$ and all three reflections ($s, rs, r^2 s$) are their own inverses — flipping a triangle twice across the same mirror always restores it.</details>

3. **(Stretch)** Using ONLY the four group axioms (not any specific example), prove two universal facts true in **every** group $(G, *)$:
   (a) The identity element $e$ is unique (there cannot be two different identities $e_1$ and $e_2$).
   (b) The "Shoes-and-Socks Law": for any $a, b \in G$, $(a * b)^{-1} = b^{-1} * a^{-1}$.
   <details><summary>Hint</summary>For (a), compute $e_1 * e_2$ in two ways. For (b), multiply $(a * b)$ by $(b^{-1} * a^{-1})$ on both sides and use associativity.</details>
   <details><summary>Step-by-Step Solution</summary>(a) Suppose both $e_1$ and $e_2$ are identities. Because $e_2$ is an identity, $e_1 * e_2 = e_1$. Because $e_1$ is an identity, $e_1 * e_2 = e_2$. Therefore $e_1 = e_1 * e_2 = e_2$.
   (b) Compute $(a * b) * (b^{-1} * a^{-1})$. By associativity, this equals $a * (b * b^{-1}) * a^{-1} = a * e * a^{-1} = a * a^{-1} = e$. Similarly, $(b^{-1} * a^{-1}) * (a * b) = b^{-1} * (a^{-1} * a) * b = b^{-1} * e * b = b^{-1} * b = e$. Because inverses are unique (if $x*y = e$ and $z*x = e$, then $z = z*(x*y) = (z*x)*y = y$), we conclude $(a * b)^{-1} = b^{-1} * a^{-1}$.</details>

### Bridge Forward

Now that we know what a group is, we want to open it up and inspect its internal organs: smaller groups living inside bigger ones, strict size laws they must obey, and how to recognize two groups wearing different disguises. That is Chapter 9.2.

---

## Chapter 9.2: Inside Groups — Subgroups, Lagrange's Theorem & Structure in Disguise

### The Big Picture

Inside the $6$-element symmetry group $D_3$ of a triangle, suppose you refuse to ever flip the triangle over — you only allow rotations $\{e, r, r^2\}$. Do those three moves still form a complete, self-contained group? Yes! Rotating twice stays a rotation, $e$ is there, and every rotation has a rotational undo.

A miniature group living inside a bigger group is called a **subgroup**. In this chapter you will discover three jaw-dropping ideas about the anatomy of groups:
1. **Lagrange's Theorem:** The size of any subgroup *must* evenly divide the size of the whole group — no exceptions!
2. **Isomorphisms:** The exact mathematical tool that says "these two groups are identical skeletons wearing different costumes."
3. **Quotient Groups:** How collapsing an entire subgroup into a single "super-element" lets you zoom out and see the big-picture behavior of a complicated group.

### Step-by-Step Exploration

#### Symbol Decoder

| Symbol | Spoken As | Plain-English Meaning |
| :--- | :--- | :--- |
| $H \le G$ | "$H$ is a subgroup of $G$" | $H \subseteq G$ and $H$ is itself a group under $G$'s operation |
| $gH$ | "left coset $g H$" | The shifted set $\{g * h \mid h \in H\}$ |
| $[G : H]$ | "index of $H$ in $G$" | Number of distinct cosets of $H$ in $G$ (equals $|G|/|H|$ when finite) |
| $\phi: G \to K$ | "homomorphism $\phi$ from $G$ to $K$" | A map preserving the group operation: $\phi(a * b) = \phi(a) \star \phi(b)$ |
| $G \cong K$ | "$G$ is isomorphic to $K$" | $G$ and $K$ have the exact same group structure |
| $\ker(\phi)$ | "kernel of $\phi$" | All elements of $G$ that $\phi$ sends to the identity $e_K$ |
| $N \trianglelefteq G$ | "$N$ is a normal subgroup of $G$" | A subgroup whose left and right cosets match ($gN = Ng$ for all $g \in G$) |
| $G / N$ | "$G$ mod $N$" | The quotient group whose elements are the cosets of $N$ |

#### Subgroups and Coset Tiling (Lagrange's Theorem!)

Let $G$ be a finite group and $H \le G$ a subgroup. Pick any element $g \in G$ and multiply every element of $H$ on the left by $g$. This creates the **left coset**:
$$gH = \{g * h \mid h \in H\}.$$

Let us tile $D_3$ using the rotation subgroup $R = \{e, r, r^2\}$:
- $eR = \{e, r, r^2\}$ (all $3$ rotations — triangle faces up).
- $sR = \{s \cdot e, s \cdot r, s \cdot r^2\} = \{s, r^2 s, rs\}$ (all $3$ reflections — triangle faces down).

Look at what happened when we also tile $D_3$ with the $2$-element flip subgroup $F = \{e, s\}$:

```text
Tiling D_3 by R (size 3):          Tiling D_3 by F (size 2):
+---------------------+            +-------------+-------------+-------------+
|  eR: { e, r, r^2 }  |  size 3    | eF: { e, s }| rF: {r, rs} |r^2F:{r^2,r^2s}|
+---------------------+            +-------------+-------------+-------------+
| sR: { s, rs, r^2s } |  size 3        size 2        size 2         size 2
+---------------------+
```

Notice two magical facts that hold for **every** finite group $G$ and **every** subgroup $H \le G$:
1. **Every left coset has the exact same size $|H|$**, because the map $h \mapsto g * h$ is a bijection from $H$ to $gH$ (undo it with $g^{-1}$).
2. **Any two left cosets are either identical or completely disjoint** (they never partially overlap! If $x \in g_1 H \cap g_2 H$, then $g_1 h_1 = g_2 h_2$, so $g_1 = g_2 h_2 h_1^{-1} \in g_2 H$, forcing $g_1 H = g_2 H$).

Since every element $g \in G$ belongs to its own coset $gH$ (as $g = g * e$), the distinct left cosets **partition $G$ into equal-sized tiles of size $|H|$**! Therefore:

> **Lagrange's Theorem:** If $G$ is a finite group and $H \le G$, then $|H|$ divides $|G|$. Specifically, $|G| = [G : H] \cdot |H|$.

**Immediate Superpower:** Suppose a group $G$ has prime order $p$ (say $|G| = 7$). By Lagrange's Theorem, the only possible subgroup sizes are $1$ and $7$. Pick any element $a \neq e$; the powers $\{e, a, a^2, \dots\}$ form a subgroup of size bigger than $1$, so it *must* have size $7$ and fill the whole group! Every group of prime order is automatically a simple clock group $\mathbb{Z}_p$!

And in any finite group $G$ of order $n$, the **order of an element** $a$ (the smallest positive integer $k$ with $a^k = e$) equals the size of the cyclic subgroup $\langle a \rangle = \{e, a, a^2, \dots, a^{k-1}\}$, so $k$ divides $n$, which immediately guarantees:
$$a^{|G|} = e \quad \text{for every } a \in G!$$
Remember that formula — in Chapter 9.4 it will hand us Fermat's Little Theorem and RSA encryption on a silver platter!

#### Homomorphisms and Isomorphisms ("Same Skeleton in Disguise")

A **homomorphism** between two groups $(G, *)$ and $(K, \star)$ is a function $\phi: G \to K$ that respects the group operation:
$$\phi(a * b) = \phi(a) \star \phi(b) \quad \text{for all } a, b \in G.$$
In plain English: *combining first in $G$ and then translating gives the exact same answer as translating first and then combining in $K$.*

- If a homomorphism $\phi$ is also a **bijection** (one-to-one and onto, Volume 04), it is called an **isomorphism**, and we write $G \cong K$. Isomorphic groups are algebraically indistinguishable — just relabeled copies of each other!

**Three Inspiring Examples:**
1. **Logarithms are an isomorphism!** The function $\ln: (\mathbb{R}_{>0}, \times) \to (\mathbb{R}, +)$ satisfies $\ln(xy) = \ln(x) + \ln(y)$ and has inverse $e^x$. Before calculators, engineers used slide rules because $\ln$ translated hard multiplication into easy addition!
2. **$D_3 \cong S_3$!** Every symmetry of a triangle with vertices $\{1, 2, 3\}$ corresponds bijectively to a permutation of $\{1, 2, 3\}$:
   $$e \leftrightarrow (), \quad r \leftrightarrow (1\ 2\ 3), \quad r^2 \leftrightarrow (1\ 3\ 2), \quad s \leftrightarrow (2\ 3), \quad rs \leftrightarrow (1\ 2), \quad r^2 s \leftrightarrow (1\ 3).$$
   Warning: $D_4$ (symmetries of a square, order $8$) is *not* isomorphic to $S_4$ (order $24$) — a square cannot swap two adjacent corners without ripping the cardboard!
3. **Determinant is a homomorphism (not an isomorphism)!** From Volume 06, $\det: GL_2(\mathbb{R}) \to (\mathbb{R}^\times, \times)$ (invertible $2 \times 2$ matrices to nonzero reals) satisfies $\det(AB) = \det(A)\det(B)$. Many matrices share the same determinant, so $\det$ compresses information while preserving multiplication.

#### Kernel, Normal Subgroups & Quotient Groups

Whenever you have a homomorphism $\phi: G \to K$, ask: *which elements of $G$ get crushed down to the identity $e_K$?* That set is the **kernel**:
$$\ker(\phi) = \{g \in G \mid \phi(g) = e_K\}.$$
For $\det: GL_2(\mathbb{R}) \to \mathbb{R}^\times$, the kernel is $SL_2(\mathbb{R})$ — all matrices with determinant $1$ (area-preserving transformations).

Now reverse the question: given a group $G$ and a subgroup $N \le G$, can we **collapse all of $N$ into a single super-element** and multiply cosets by the natural rule $(aN) \cdot (bN) = (ab)N$?

Let us test this on two subgroups of $D_3$:
- **Try $R = \{e, r, r^2\}$ (rotations):** The two cosets are `Face-Up` ($R = \{e, r, r^2\}$) and `Face-Down` ($sR = \{s, rs, r^2s\}$). Does `(Face-Down) * (Face-Down)` *always* equal `Face-Up`, no matter which specific flips you pick? Check: $s \cdot (rs) = r^2 \in R$, and $(rs) \cdot (r^2 s) = r^2 \in R$. YES! Collapsing $R$ gives a clean $2$-element **quotient group** $D_3 / R \cong \mathbb{Z}_2$ tracking only whether the triangle is face-up or face-down!
- **Try $F = \{e, s\}$:** Pick two representatives from $rF = \{r, rs\}$ and multiply them with $eF = \{e, s\}$:
  - $r \cdot e = r \in rF$,
  - $r \cdot s = rs \in rF$,
  - wait — try $(rF) \cdot (rF)$! Using $r \in rF$ twice gives $r \cdot r = r^2 \in r^2 F$. Using $rs \in rF$ twice gives $(rs) \cdot (rs) = e \in eF$! Two elements from the *same* coset gave *different* answer cosets! Multiplication breaks!

Why did $R$ work while $F$ broke? Because $R$ satisfies $gR = Rg$ for every $g \in D_3$ (equivalently $gRg^{-1} = R$), whereas $rF = \{r, rs\} \neq \{r, r^2 s\} = Fr$. A subgroup $N \le G$ with $gN = Ng$ for all $g \in G$ is called a **normal subgroup** ($N \trianglelefteq G$).

When $N \trianglelefteq G$, the cosets form a well-defined **quotient group** $G / N$ of order $|G| / |N|$! And you already know the most famous quotient group in history:
$$\mathbb{Z} / 12\mathbb{Z} \cong \mathbb{Z}_{12}.$$
The $12$-hour clock is literally the integers $\mathbb{Z}$ with the normal subgroup of all multiples of $12$ collapsed to zero! (In every Abelian group, *every* subgroup is automatically normal because $gh = hg$.)

### Watch Out: Common Traps

- **The converse of Lagrange's Theorem is FALSE!** Lagrange says if $H \le G$ then $|H|$ divides $|G|$. It does **not** say that for every divisor $d$ of $|G|$, a subgroup of size $d$ must exist! The famous counterexample is the alternating group $A_4$ (the $12$ even permutations of $4$ objects): $6$ divides $12$, yet $A_4$ has **no** subgroup of order $6$.
- **Assuming every subgroup yields a quotient group:** You can only build $G/N$ when $N$ is **normal** ($gN = Ng$). Always verify normality in non-Abelian groups!
- **Confusing homomorphism with isomorphism:** Every isomorphism is a homomorphism, but most homomorphisms lose information (like $\phi(n) = n \bmod 3$, which maps infinitely many integers onto just $3$ remainders).

### Try It Yourself

1. **(Warm-up)** Suppose $G$ is a finite group of order $15$. According to Lagrange's Theorem, what are the *only* possible orders of subgroups of $G$? What if $|G| = 13$?
   <details><summary>Hint</summary>Find all positive divisors of $15$ and of $13$.</details>
   <details><summary>Step-by-Step Solution</summary>The positive divisors of $15$ are $1, 3, 5,$ and $15$, so any subgroup of $G$ must have order $1, 3, 5,$ or $15$. Since $13$ is prime, its only positive divisors are $1$ and $13$, meaning the only subgroups of a group of order $13$ are $\{e\}$ and $G$ itself (and $G \cong \mathbb{Z}_{13}$).</details>

2. **(Core)** Consider the map $\phi: (\mathbb{Z}, +) \to (\mathbb{Z}_3, +_3)$ defined by $\phi(n) = n \bmod 3$ (the remainder in $\{0, 1, 2\}$ when $n$ is divided by $3$).
   (a) Verify that $\phi$ is a group homomorphism.
   (b) What is $\ker(\phi)$?
   (c) What is the quotient group $\mathbb{Z} / \ker(\phi)$ isomorphic to?
   <details><summary>Hint</summary>Use the rule from Vol 01 that $(a + b) \bmod 3 = ((a \bmod 3) + (b \bmod 3)) \bmod 3$. Which integers have remainder $0$ when divided by $3$?</details>
   <details><summary>Step-by-Step Solution</summary>(a) For any $a, b \in \mathbb{Z}$, write $a = 3q_1 + r_1$ and $b = 3q_2 + r_2$ with $r_1, r_2 \in \{0, 1, 2\}$. Then $a + b = 3(q_1 + q_2) + (r_1 + r_2)$, so $\phi(a + b) = (r_1 + r_2) \bmod 3 = \phi(a) +_3 \phi(b)$. Thus $\phi$ is a homomorphism.
   (b) The identity of $\mathbb{Z}_3$ is $0$, so $\ker(\phi) = \{n \in \mathbb{Z} \mid 3 \text{ divides } n\} = 3\mathbb{Z} = \{\dots, -6, -3, 0, 3, 6, \dots\}$.
   (c) The three cosets of $3\mathbb{Z}$ are $3\mathbb{Z}$ (remainder $0$), $1 + 3\mathbb{Z}$ (remainder $1$), and $2 + 3\mathbb{Z}$ (remainder $2$), so $\mathbb{Z} / 3\mathbb{Z} \cong \mathbb{Z}_3$ (this is an instance of the **First Isomorphism Theorem**: $G / \ker(\phi) \cong \text{Im}(\phi)$).</details>

3. **(Stretch)** Prove that in ANY group $G$, if a subgroup $H$ has index $[G : H] = 2$ (meaning $H$ contains exactly half the elements of $G$, like the rotations $R$ in $D_3$), then $H$ is **automatically** a normal subgroup of $G$!
   <details><summary>Hint</summary>There are only two left cosets ($H$ and $G \setminus H$) and only two right cosets ($H$ and $G \setminus H$). Compare $gH$ and $Hg$ in the two cases $g \in H$ and $g \notin H$.</details>
   <details><summary>Step-by-Step Solution</summary>Let $g \in G$.
   - **Case 1 ($g \in H$):** Since $H$ is a subgroup, $gH = H$ and $Hg = H$, so $gH = Hg$.
   - **Case 2 ($g \notin H$):** Because $[G : H] = 2$, the left cosets partition $G$ into exactly two disjoint pieces: $H$ itself and the complement $G \setminus H$. Since $g \notin H$, its left coset $gH$ cannot be $H$, so it must be $G \setminus H$. By the exact same reasoning on the right, $Hg$ must also be $G \setminus H$. Hence $gH = G \setminus H = Hg$.
   Because $gH = Hg$ for every $g \in G$, $H$ is normal in $G$!</details>

### Bridge Forward

Groups capture a universe with *one* operation. What happens when we bring back *two* operations — addition AND multiplication — like the integers, polynomials, and matrices? We enter the world of **rings**, **fields**, and one of the most dramatic stories in mathematical history: Évariste Galois and the unsolvable quintic.

---

## Chapter 9.3: Rings, Fields, Polynomials & Galois's Impossible Quintic

### The Big Picture

In Volume 02, you derived the quadratic formula for solving $ax^2 + bx + c = 0$:
$$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}.$$
In the 1500s, Italian mathematicians fought public math duels and discovered giant formulas — using only $+, -, \times, \div$, and roots $\sqrt[n]{\phantom{x}}$ — for **cubic** (degree $3$) and **quartic** (degree $4$) equations. Naturally, everyone assumed a **quintic** (degree $5$) formula was right around the corner.

For **three hundred years**, the sharpest minds on Earth failed to find one. Then, in the 1820s and 1830s, Niels Henrik Abel and a fiery French teenager named **Évariste Galois** (who died in a duel at age 20!) proved something far wilder than "we haven't found it yet": **no general radical formula for degree $5$ can ever exist.** To see how Galois cracked a 300-year-old mystery using group theory, we first need the two-operation cousins of groups: **rings** and **fields**.

### Step-by-Step Exploration

#### Symbol Decoder

| Symbol | Spoken As | Plain-English Meaning |
| :--- | :--- | :--- |
| $(R, +, \times)$ | "ring $R$" | A set with addition (Abelian group) and associative multiplication that distributes |
| $\mathbb{F}_p$ | "finite field of order $p$" | Clock math $\mathbb{Z}_p$ when $p$ is prime (every nonzero element has a reciprocal) |
| $F[x]$ | "polynomial ring over $F$" | All polynomials in $x$ with coefficients from field $F$ |
| $I \trianglelefteq R$ | "ideal $I$ of ring $R$" | A subring that absorbs multiplication from any element of $R$ |
| $R / I$ | "quotient ring $R$ mod $I$" | Arithmetic on remainders modulo the ideal $I$ |
| $A_5$ | "alternating group $A_5$" | The $60$ even permutations of $5$ objects |

#### Rings vs. Fields: Generalizing Arithmetic

Think of algebraic structures as a ladder where we add more arithmetic comforts on each rung:

```text
  [ GROUP ]  One operation (+), inverses exist
       |
       v  Add a second operation (x) that is associative and distributes over +
  [  RING ]  Examples: integers Z, polynomials R[x], 2x2 matrices M_2(R), clocks Z_n
       |
       v  Require x to be commutative, 1 != 0, and EVERY nonzero element to have a x-inverse
  [ FIELD ]  Examples: Q, R, C, and finite fields F_p (for p prime!)
```

- **Integers $\mathbb{Z}$** form a commutative ring with $1$, **not** a field (because $2$ has no integer reciprocal $1/2 \notin \mathbb{Z}$).
- **$2 \times 2$ Matrices $M_2(\mathbb{R})$** form a **non-commutative** ring that even has **zero divisors** — nonzero matrices multiplying to zero! For example:
  $$\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}.$$
- **Finite Clock Rings $\mathbb{Z}_n$:** When $n$ is composite (like $\mathbb{Z}_6$), we get zero divisors ($2 \cdot 3 \equiv 0 \pmod 6$), so $\mathbb{Z}_6$ is only a ring. When $p$ is **prime**, Bézout's identity (from Volume 01's Euclidean algorithm!) guarantees that for every $a \in \{1, \dots, p-1\}$, $\gcd(a, p) = 1$, so there exist integers $u, v$ with $au + pv = 1$, meaning $au \equiv 1 \pmod p$! Thus $\mathbb{Z}_p$ is a **finite field**, written $\mathbb{F}_p$.

#### Polynomials, Ideals & Building $\mathbb{C}$ Without Magic

Polynomials $F[x]$ behave almost identically to the integers $\mathbb{Z}$:
- You can divide $f(x)$ by a nonzero $g(x)$ to get a quotient and remainder of smaller degree.
- **Irreducible polynomials** (ones that cannot factor into lower-degree polynomials over $F$, like $x^2 + 1$ over $\mathbb{R}$) play the exact role of **prime numbers**!

Just as normal subgroups let us form quotient groups $G/N$, **ideals** let us form quotient rings $R/I$. An **ideal** $I \subseteq R$ is an additive subgroup that **absorbs multiplication** from the entire ring: for every $r \in R$ and $a \in I$, both $ra$ and $ar$ land back inside $I$.
- In $\mathbb{Z}$, the multiples of $5$, written $(5) = 5\mathbb{Z}$, form an ideal: integer $\times$ multiple of $5$ $=$ multiple of $5$. Modding out gives $\mathbb{Z}/5\mathbb{Z} = \mathbb{F}_5$.
- In $\mathbb{R}[x]$, all multiples of $x^2 + 1$, written $(x^2 + 1)$, form an ideal!

Now watch one of the coolest magic tricks in algebra. What is the quotient ring $\mathbb{R}[x] / (x^2 + 1)$?
Every polynomial, divided by $x^2 + 1$, leaves a linear remainder $a + bx$ (where $a, b \in \mathbb{R}$), and modding out by $x^2 + 1$ enforces one single rule:
$$x^2 + 1 \equiv 0 \quad \Longleftrightarrow \quad x^2 \equiv -1!$$
Let us multiply two remainders $(2 + 3x)$ and $(4 + x)$ modulo $x^2 + 1$:
$$(2 + 3x)(4 + x) = 8 + 14x + 3x^2 \equiv 8 + 14x + 3(-1) = 5 + 14x \pmod{x^2 + 1}.$$
Compare that with multiplying complex numbers $(2 + 3i)(4 + i) = 5 + 14i$. They are **identical**!
$$\mathbb{R}[x] / (x^2 + 1) \cong \mathbb{C}.$$
We didn't have to "wish" an imaginary square root of $-1$ into existence — ring theory *constructs* the field $\mathbb{C}$ out of ordinary real polynomials! And in the exact same way, modding $\mathbb{F}_2[x]$ by the irreducible polynomial $x^2 + x + 1$ builds a brand-new finite field $\mathbb{F}_4$ with $4$ elements (used in error-correcting codes on QR codes and Wi-Fi!).

#### Galois Theory: Why Degree 5 Breaks the Formula

Suppose you have a polynomial $f(x)$ with rational coefficients $\mathbb{Q}$, and its roots are $r_1, r_2, \dots, r_n \in \mathbb{C}$.

Galois asked an astonishingly original question: **What are the hidden symmetries among the roots?**
A **Galois symmetry** is an automorphism of the expanded field $\mathbb{Q}(r_1, \dots, r_n)$ that leaves every rational number untouched. Because it preserves addition and multiplication, it can *only* permute the roots $\{r_1, \dots, r_n\}$! These symmetries form a finite subgroup of $S_n$ called the **Galois group** $\text{Gal}(f)$.

- For $x^2 - 2 = 0$, the roots are $\sqrt{2}$ and $-\sqrt{2}$. Swapping $\sqrt{2} \leftrightarrow -\sqrt{2}$ leaves every rational number unchanged (for example, $(3 + \sqrt{2})(3 - \sqrt{2}) = 7$ stays $7$). So $\text{Gal}(x^2 - 2) \cong \mathbb{Z}_2 = S_2$.

Now connect solving by radicals to group chains! Every time you adjoin an $n$-th root $\sqrt[n]{\alpha}$ to your field (one step of a radical formula), Galois proved that the Galois group **shrinks down to a normal subgroup whose quotient group is Abelian**!

Therefore, a polynomial $f(x)$ can be solved by radicals **if and only if** its Galois group $G$ is **solvable** — meaning you can dismantle $G$ step-by-step down to the trivial group $\{e\}$ through a chain of normal subgroups whose successive quotients are all Abelian:
$$G = G_0 \trianglerighteq G_1 \trianglerighteq G_2 \trianglerighteq \dots \trianglerighteq G_k = \{e\}, \qquad G_i / G_{i+1} \text{ is Abelian.}$$

Now watch the punchline across degrees $2, 3, 4,$ and $5$:
- **Degree 2 ($S_2$, order $2$):** Already Abelian! ($S_2 \trianglerighteq \{e\}$). Quadratic formula exists.
- **Degree 3 ($S_3$, order $6$):** $S_3 \trianglerighteq A_3 \trianglerighteq \{e\}$, quotients $\mathbb{Z}_2$ and $\mathbb{Z}_3$ (both Abelian!). Cubic formula exists.
- **Degree 4 ($S_4$, order $24$):** $S_4 \trianglerighteq A_4 \trianglerighteq V_4 \trianglerighteq \mathbb{Z}_2 \trianglerighteq \{e\}$ (where $V_4 = \{(), (12)(34), (13)(24), (14)(23)\}$), quotients $\mathbb{Z}_2, \mathbb{Z}_3, \mathbb{Z}_2, \mathbb{Z}_2$ (all Abelian!). Quartic formula exists.
- **Degree 5 ($S_5$, order $120$):** $S_5 \trianglerighteq A_5$ (order $60$, quotient $\mathbb{Z}_2$), and then **YOU HIT A SOLID WALL!**

The $60$-element group $A_5$ (which happens to be the rotational symmetry group of a soccer ball / icosahedron!) is a **non-Abelian simple group**: it has **no** normal subgroups other than $\{e\}$ and $A_5$ itself, and it is not Abelian. You cannot break $A_5$ down into Abelian pieces!

**Concrete Unsolvable Quintic:** Consider $f(x) = x^5 - 4x + 2$.
1. It is irreducible over $\mathbb{Q}$ (by Eisenstein's Criterion with prime $p = 2$: $2$ divides $-4$ and $2$, $2$ does not divide the leading $1$, and $2^2 = 4$ does not divide $2$).
2. Calculus (Volume 05!) shows $f'(x) = 5x^4 - 4 = 0$ at $x = \pm (4/5)^{1/4} \approx \pm 0.946$, where $f(-0.946) \approx +5.03 > 0$ and $f(0.946) \approx -1.03 < 0$. So $f(x)$ crosses the $x$-axis **exactly $3$ times**, leaving **$2$ non-real complex conjugate roots**.
3. Complex conjugation swaps those $2$ non-real roots (giving a transposition in $\text{Gal}(f)$), and irreducibility of prime degree $5$ gives a $5$-cycle. A transposition and a $5$-cycle generate all of $S_5$!

Since $\text{Gal}(x^5 - 4x + 2) \cong S_5$ is not solvable, the roots of $x^5 - 4x + 2 = 0$ **cannot be written with any combination of $+, -, \times, \div,$ and $n$-th roots** — ever!

### Watch Out: Common Traps

- **"Unsolvable by radicals" does NOT mean "has no roots"!** By the Fundamental Theorem of Algebra, $x^5 - 4x + 2 = 0$ still has $5$ well-defined complex roots (3 real, 2 complex), and Newton's Method (Volume 05) finds them to a thousand decimal places in milliseconds. What is impossible is expressing them using finite radical formulas.
- **Some degree-5 equations ARE solvable by radicals!** For instance, $x^5 - 32 = 0$ easily solves to $x = 2$ (and $2 e^{2\pi i k/5}$), because its Galois group is small and Abelian — much smaller than $S_5$. Galois's theorem rules out a *general* quintic formula.
- **Not every subring is an ideal:** $\mathbb{Z}$ is a subring of $\mathbb{Q}$, yet $\mathbb{Z}$ is **not** an ideal of $\mathbb{Q}$, because multiplying $1 \in \mathbb{Z}$ by $\frac{1}{2} \in \mathbb{Q}$ throws you out of $\mathbb{Z}$!

### Try It Yourself

1. **(Warm-up)** In the finite field $\mathbb{F}_7 = \{0, 1, 2, 3, 4, 5, 6\}$, find the multiplicative inverse of every nonzero element. Then find two nonzero elements in the ring $\mathbb{Z}_8$ whose product is $0 \pmod 8$ (zero divisors).
   <details><summary>Hint</summary>For $\mathbb{F}_7$, look for pairs whose product leaves remainder $1$ when divided by $7$. For $\mathbb{Z}_8$, look for factors of $8$.</details>
   <details><summary>Step-by-Step Solution</summary>In $\mathbb{F}_7$: $1^{-1} = 1$, $2^{-1} = 4$ (since $2 \cdot 4 = 8 \equiv 1$), $3^{-1} = 5$ (since $3 \cdot 5 = 15 \equiv 1$), $4^{-1} = 2$, $5^{-1} = 3$, and $6^{-1} = 6$ (since $6 \cdot 6 = 36 \equiv 1$). Every nonzero element has an inverse because $7$ is prime.
   In $\mathbb{Z}_8$, $2 \cdot 4 = 8 \equiv 0 \pmod 8$ (also $4 \cdot 4 \equiv 0$ and $4 \cdot 6 \equiv 0$). Because $2$ and $4$ are nonzero yet multiply to $0$, they are zero divisors, so $\mathbb{Z}_8$ is not a field.</details>

2. **(Core)** In the quotient ring $\mathbb{R}[x] / (x^2 + 1)$, compute the remainder of $(x + 3)(2x - 5)$ modulo $x^2 + 1$. Then check that your answer matches the complex number product $(3 + i)(-5 + 2i)$.
   <details><summary>Hint</summary>Expand $(x + 3)(2x - 5)$ normally, then replace $x^2$ with $-1$.</details>
   <details><summary>Step-by-Step Solution</summary>First expand: $(x + 3)(2x - 5) = 2x^2 + x - 15$. Since $x^2 + 1 \equiv 0$, we substitute $x^2 \equiv -1$:
   $$2(-1) + x - 15 = x - 17.$$
   Now multiply the corresponding complex numbers (putting the constant term first): $(3 + i)(-5 + 2i) = -15 + 6i - 5i + 2i^2 = -15 + i - 2 = -17 + i$. Exact match!</details>

3. **(Stretch)** Build the $4$-element finite field $\mathbb{F}_4 = \mathbb{F}_2[x] / (x^2 + x + 1)$, whose four elements are $\{0, 1, x, x + 1\}$ with coefficients reduced mod $2$ (so $1 + 1 = 0$ and $-1 = 1$).
   (a) What is $x^2$ reduced modulo $x^2 + x + 1$ over $\mathbb{F}_2$?
   (b) Compute $x \cdot (x + 1)$ and $(x + 1) \cdot (x + 1)$ in $\mathbb{F}_4$. Does every nonzero element have a multiplicative inverse?
   <details><summary>Hint</summary>Because $x^2 + x + 1 \equiv 0$ and $+1 \equiv -1$ mod $2$, add $x + 1$ to both sides to get $x^2 \equiv x + 1$.</details>
   <details><summary>Step-by-Step Solution</summary>(a) In $\mathbb{F}_2[x]/(x^2+x+1)$, $x^2 + x + 1 \equiv 0$. Adding $x + 1$ to both sides (remember $2 \equiv 0 \pmod 2$) gives $x^2 \equiv x + 1$.
   (b) Multiply $x \cdot (x + 1) = x^2 + x \equiv (x + 1) + x = 2x + 1 \equiv 1$!
   And $(x + 1)(x + 1) = x^2 + 2x + 1 \equiv x^2 + 1 \equiv (x + 1) + 1 = x + 2 \equiv x$.
   Check inverses of the three nonzero elements $\{1, x, x+1\}$: $1^{-1} = 1$, $x^{-1} = x + 1$, and $(x+1)^{-1} = x$. Every nonzero element has an inverse — so $\mathbb{F}_4$ really is a $4$-element field (completely different from $\mathbb{Z}_4$, which has zero divisor $2 \cdot 2 \equiv 0$!).</details>

### Bridge Forward

Notice how prime numbers kept popping up as the secret ingredient turning clock rings $\mathbb{Z}_p$ into fields? In Chapter 9.4 we turn group theory and finite fields directly onto the integers — discovering how Fermat, Euler, and ancient Chinese remainder puzzles power the encryption protecting every secure website you visit today.

---

## Chapter 9.4: Deeper Number Theory, Primes & The Secret of RSA Cryptography

### The Big Picture

Every time you log in to a school portal, message a friend, or buy something online, a tiny padlock appears in the browser bar. Think about how bizarre that problem is: your computer and a server thousands of miles away have **never met in secret to share a password**, and eavesdroppers can see *every single bit* sent across the Wi-Fi! How can two strangers lock a box in public so anyone can snap it shut, yet **only one person on Earth** can open it?

The astonishing answer comes straight from 17th- and 18th-century pure number theory: **Fermat's Little Theorem**, **Euler's Totient Function**, and the **Chinese Remainder Theorem**. What mathematicians once studied purely for the beauty of prime numbers turned out to be the foundation of **RSA public-key cryptography** — and leads directly toward the deepest unsolved mystery about primes, the Riemann Zeta function.

### Step-by-Step Exploration

#### Symbol Decoder

| Symbol | Spoken As | Plain-English Meaning |
| :--- | :--- | :--- |
| $p \nmid a$ | "$p$ does not divide $a$" | $a$ is not a multiple of $p$ |
| $\phi(n)$ | "Euler's phi of $n$" (or "totient of $n$") | Count of integers in $\{1, 2, \dots, n\}$ with $\gcd(k, n) = 1$ |
| $\mathbb{Z}_n^\times$ | "units mod $n$" | The multiplicative group of numbers mod $n$ coprime to $n$ |
| $\pi(x)$ | "prime counting function" | Number of prime numbers less than or equal to $x$ |
| $\zeta(s)$ | "Riemann zeta of $s$" | The infinite sum $\sum_{n=1}^\infty \frac{1}{n^s}$ (for $\text{Re}(s) > 1$) |

#### Fermat's Little Theorem (Proved in Three Lines Using Lagrange!)

Take any prime $p$ and any integer $a$ not divisible by $p$ ($p \nmid a$). Look at the multiplicative group of nonzero remainders modulo $p$, $\mathbb{Z}_p^\times = \{1, 2, \dots, p-1\}$. Its order is $|\mathbb{Z}_p^\times| = p - 1$.

In Chapter 9.2, Lagrange's Theorem handed us the universal law $x^{|G|} = e$ for every element of a finite group $G$. Apply it directly to $G = \mathbb{Z}_p^\times$:

> **Fermat's Little Theorem:** If $p$ is prime and $p \nmid a$, then
> $$a^{p-1} \equiv 1 \pmod p.$$
> Multiplying both sides by $a$ gives $a^p \equiv a \pmod p$, which holds for *every* integer $a$ (even when $p \mid a$).

**Quick Power Demo:** What is the remainder of $3^{100}$ divided by $7$?
Since $7$ is prime and $7 \nmid 3$, Fermat guarantees $3^6 \equiv 1 \pmod 7$. Write $100 = 6 \cdot 16 + 4$:
$$3^{100} = (3^6)^{16} \cdot 3^4 \equiv 1^{16} \cdot 81 \equiv 4 \pmod 7.$$
In two lines we tamed a 48-digit number!

#### Euler's Totient Function $\phi(n)$ & Euler's Theorem

What if the modulus $n$ is **not** prime? Which numbers in $\{1, 2, \dots, n\}$ have a multiplicative inverse mod $n$? Exactly the ones sharing no common factor with $n$ — that is, $\gcd(k, n) = 1$. They form the multiplicative group $\mathbb{Z}_n^\times$, and its size is **Euler's totient function $\phi(n)$**:

- For a prime $p$: every number $1, 2, \dots, p-1$ is coprime to $p$, so $\phi(p) = p - 1$.
- For a prime power $p^k$: only the $p^{k-1}$ multiples of $p$ share a factor with $p^k$, so $\phi(p^k) = p^k - p^{k-1} = p^{k-1}(p - 1)$. (Check: $\phi(9) = 9 - 3 = 6$: $\{1, 2, 4, 5, 7, 8\}$.)
- For two **distinct primes** $p$ and $q$ ($n = pq$):
  $$\phi(pq) = (p - 1)(q - 1).$$
  *(Why? Out of $pq$ numbers, remove the $q$ multiples of $p$ and the $p$ multiples of $q$, then add back $pq$ which was subtracted twice: $pq - q - p + 1 = (p - 1)(q - 1)$!)*
- In general, if $n = p_1^{a_1} p_2^{a_2} \cdots p_r^{a_r}$, then $\phi(n) = n \prod_{i=1}^r \left(1 - \frac{1}{p_i}\right)$.

Applying Lagrange's Theorem to $\mathbb{Z}_n^\times$ (of order $\phi(n)$) immediately yields **Euler's Theorem**:

> **Euler's Theorem:** If $\gcd(a, n) = 1$, then $a^{\phi(n)} \equiv 1 \pmod n$.

#### The Chinese Remainder Theorem (CRT)

Over 1,500 years ago, the Chinese mathematician Sunzi posed this puzzle: *"There are certain things whose number is unknown. Counted by threes, $2$ are left; by fives, $3$ are left; by sevens, $2$ are left. How many things are there?"*

In modern modular notation, we want $x$ satisfying:
$$x \equiv 2 \pmod 3, \qquad x \equiv 3 \pmod 5, \qquad x \equiv 2 \pmod 7.$$

> **Chinese Remainder Theorem:** If positive integers $n_1, n_2, \dots, n_k$ are **pairwise coprime** ($\gcd(n_i, n_j) = 1$ for $i \neq j$), then any system of congruences $x \equiv a_i \pmod{n_i}$ has a **unique solution modulo $N = n_1 n_2 \cdots n_k$**. Algebraically, $\mathbb{Z}_{n_1 n_2 \cdots n_k} \cong \mathbb{Z}_{n_1} \times \mathbb{Z}_{n_2} \times \cdots \times \mathbb{Z}_{n_k}$ as rings!

Let us solve Sunzi's puzzle constructively:
1. From $x \equiv 2 \pmod 3$ and $x \equiv 2 \pmod 7$, notice $x - 2$ is divisible by both $3$ and $7$ (coprime!), so $x \equiv 2 \pmod{21}$.
2. List candidates $2, 23, 44, 65, 86$: check which leaves remainder $3$ mod $5$.
3. $23 = 4 \cdot 5 + 3 \equiv 3 \pmod 5$! Check all three: $23 = 7(3) + 2$, $23 = 4(5) + 3$, $23 = 3(7) + 2$.
So the unique solution modulo $3 \cdot 5 \cdot 7 = 105$ is **$x \equiv 23 \pmod{105}$**!

#### How RSA Public-Key Encryption Keeps the Internet Safe

In 1977, Ron Rivest, Adi Shamir, and Leonard Adleman turned Euler's Theorem into a digital trapdoor. The trapdoor relies on a dramatic asymmetry:
- **Easy direction:** Multiplying two $300$-digit primes $p$ and $q$ to get $N = pq$ takes a laptop microseconds.
- **Hard direction:** Given only $N$, factoring it back into $p$ and $q$ takes classical supercomputers longer than the age of the universe! (And without $p$ and $q$, nobody knows how to compute $\phi(N) = (p-1)(q-1)$!)

```text
   BOB (Receiver)                                     ALICE (Sender)
   1. Picks secret primes p, q                        (Only sees public key N, e!)
   2. Computes N = p*q and phi(N) = (p-1)(q-1)
   3. Picks public exponent e coprime to phi(N)
   4. Computes SECRET key d with e*d = 1 mod phi(N)
   5. Publishes PUBLIC KEY (N, e) ------------------> 6. Converts message to number M < N
                                                      7. Encrypts: C = M^e mod N
   8. Decrypts: C^d mod N = M  <---- sends C --------    (Eavesdropper sees N, e, C — stuck!)
```

**Why does decryption always recover $M$?** Because $ed \equiv 1 \pmod{\phi(N)}$, write $ed = 1 + k \cdot \phi(N)$ for some integer $k \ge 1$.
- If $\gcd(M, N) = 1$, Euler's Theorem gives:
  $$C^d \equiv (M^e)^d = M^{ed} = M^{1 + k\phi(N)} = M \cdot (M^{\phi(N)})^k \equiv M \cdot 1^k = M \pmod N!$$
- *(Bonus rigor check!)* What if by freak coincidence $M$ shares a factor with $N$ (say $p \mid M$)? By Fermat's Little Theorem mod $p$ and mod $q$ separately, $M^{1 + k(p-1)(q-1)} \equiv M \pmod p$ (both $0$) and $\equiv M \pmod q$ (by Fermat since $q \nmid M$, or both $0$), so by the **Chinese Remainder Theorem**, $M^{ed} \equiv M \pmod{pq}$ STILL holds for EVERY $0 \le M < N$!

#### Worked Example: A Complete Toy RSA Exchange by Hand

Let Bob pick tiny primes $p = 5$ and $q = 11$:
1. **Modulus:** $N = 5 \times 11 = 55$.
2. **Secret Totient:** $\phi(55) = (5 - 1)(11 - 1) = 4 \times 10 = 40$.
3. **Public Exponent:** Pick $e = 3$ (check: $\gcd(3, 40) = 1$). Bob publishes $(N, e) = (55, 3)$.
4. **Private Key:** Find $d$ such that $3d \equiv 1 \pmod{40}$. Since $3 \times 27 = 81 = 2(40) + 1$, Bob's secret key is $d = 27$.
5. **Alice encrypts message $M = 4$:**
   $$C = 4^3 \bmod 55 = 64 \bmod 55 = 9.$$
   Alice sends `9` over the public internet.
6. **Bob decrypts $C = 9$ using repeated squaring ($27 = 16 + 8 + 2 + 1$):**
   - $9^1 \equiv 9 \pmod{55}$
   - $9^2 = 81 \equiv 26 \pmod{55}$
   - $9^4 \equiv 26^2 = 676 = 12(55) + 16 \equiv 16 \pmod{55}$
   - $9^8 \equiv 16^2 = 256 = 4(55) + 36 \equiv 36 \pmod{55}$
   - $9^{16} \equiv 36^2 = 1296 = 23(55) + 31 \equiv 31 \pmod{55}$
   Multiply the needed powers:
   $$9^{27} = 9^{16} \cdot 9^8 \cdot 9^2 \cdot 9^1 \equiv 31 \cdot 36 \cdot 26 \cdot 9 \pmod{55}.$$
   Step by step: $31 \cdot 36 = 1116 \equiv 16$; then $16 \cdot 26 = 416 \equiv 31$; then $31 \cdot 9 = 279 = 5(55) + 4 \equiv \mathbf{4} \pmod{55}$!
   Bob recovers $M = 4$ intact! *(Real-world RSA uses 2048-bit $N$ plus randomized padding so attackers cannot guess tiny messages.)*

#### How Many Primes Are Out There? PNT & The Riemann Zeta Function

Primes seem wildly irregular up close ($2, 3, 5, 7, 11, 13, 17, 19, 23, 29, \dots$). Yet zoom out to millions or billions, and an eerie smoothness emerges! Define $\pi(x)$ as the count of primes $\le x$:

| $x$ | Actual $\pi(x)$ | Estimate $x / \ln(x)$ | Ratio $\pi(x) / (x / \ln x)$ |
| :--- | :--- | :--- | :--- |
| $100$ | $25$ | $21.7$ | $1.151$ |
| $10{,}000$ | $1{,}229$ | $1{,}085.7$ | $1.132$ |
| $1{,}000{,}000$ | $78{,}498$ | $72{,}382.4$ | $1.084$ |
| $10^9$ | $50{,}847{,}534$ | $48{,}254{,}942.4$ | $1.054$ |

In 1896, Jacques Hadamard and Charles de la Vallée Poussin independently proved the **Prime Number Theorem**:
$$\lim_{x \to \infty} \frac{\pi(x)}{x / \ln x} = 1 \qquad \left(\text{written } \pi(x) \sim \frac{x}{\ln x}\right).$$
How did continuous calculus and logarithms sneak into discrete prime numbers? Through Leonhard Euler's 1737 **Product Formula** for the **Riemann Zeta Function** (for complex $s$ with $\text{Re}(s) > 1$):
$$\zeta(s) = \sum_{n=1}^{\infty} \frac{1}{n^s} = 1 + \frac{1}{2^s} + \frac{1}{3^s} + \frac{1}{4^s} + \cdots = \prod_{p \text{ prime}} \frac{1}{1 - p^{-s}}.$$
Why are those equal? Expand each geometric series $\frac{1}{1 - p^{-s}} = 1 + p^{-s} + p^{-2s} + \cdots$ and multiply them all together! By the **Fundamental Theorem of Arithmetic** (Volume 01), every positive integer $n$ appears **once and only once** via its unique prime factorization! Bernhard Riemann (1859) extended $\zeta(s)$ into the complex plane (Volume 08) and revealed that the hidden zeros of $\zeta(s)$ act like musical frequencies controlling the exact wiggle of the prime numbers — launching the million-dollar **Riemann Hypothesis** we will visit in Volume 10.

### Watch Out: Common Traps

- **Forgetting the coprime condition:** $2^{6-1} = 32 \equiv 2 \not\equiv 1 \pmod 6$ (because $6$ is not prime!). And $2^{\phi(6)} = 2^2 = 4 \not\equiv 1 \pmod 6$ (because $\gcd(2, 6) = 2 \neq 1$!).
- **Computing $\phi(p^2)$ wrong:** $\phi(25)$ is **not** $(5-1)(5-1) = 16$! The formula $\phi(pq) = (p-1)(q-1)$ requires **distinct** primes $p \neq q$. For $25 = 5^2$, $\phi(5^2) = 5^2 - 5 = 20$.
- **Applying CRT to non-coprime moduli:** $x \equiv 1 \pmod 4$ and $x \equiv 2 \pmod 6$ has **no** solution, because the first says $x$ is odd while the second says $x$ is even! CRT guarantees a solution only when moduli are pairwise coprime.

### Try It Yourself

1. **(Warm-up)** Compute $\phi(12)$, $\phi(15)$, and $\phi(25)$. Then use Fermat's Little Theorem to find $2^{100} \bmod 11$.
   <details><summary>Hint</summary>Factor each number into prime powers: $12 = 2^2 \cdot 3$, $15 = 3 \cdot 5$, $25 = 5^2$. For $2^{100} \bmod 11$, note $11$ is prime so $2^{10} \equiv 1 \pmod{11}$.</details>
   <details><summary>Step-by-Step Solution</summary>- $\phi(12) = \phi(2^2)\phi(3) = (4 - 2)(3 - 1) = 2 \cdot 2 = 4$ (the numbers $\{1, 5, 7, 11\}$).
   - $\phi(15) = \phi(3)\phi(5) = 2 \cdot 4 = 8$.
   - $\phi(25) = 5^2 - 5^1 = 20$.
   - For $2^{100} \bmod 11$: since $11$ is prime and $11 \nmid 2$, Fermat gives $2^{10} \equiv 1 \pmod{11}$. Thus $2^{100} = (2^{10})^{10} \equiv 1^{10} = 1 \pmod{11}$.</details>

2. **(Core)** Use the Chinese Remainder Theorem to find the smallest positive integer $x$ satisfying:
   $$x \equiv 3 \pmod 4 \qquad \text{and} \qquad x \equiv 1 \pmod 5.$$
   <details><summary>Hint</summary>Since $\gcd(4, 5) = 1$, there is a unique solution modulo $20$. Write $x = 5k + 1$ and test $k = 0, 1, 2, 3$ modulo $4$.</details>
   <details><summary>Step-by-Step Solution</summary>From $x \equiv 1 \pmod 5$, list candidates below $20$: $1, 6, 11, 16$. Check each mod $4$:
   - $1 \equiv 1 \pmod 4$ (no)
   - $6 \equiv 2 \pmod 4$ (no)
   - $11 = 2(4) + 3 \equiv 3 \pmod 4$ (YES!).
   So the smallest positive solution is $x = 11$ (and all solutions are $x \equiv 11 \pmod{20}$).</details>

3. **(Stretch)** Run a mini RSA round with $p = 3$ and $q = 11$:
   (a) Find $N$ and $\phi(N)$.
   (b) If public exponent $e = 7$, verify that $d = 3$ is the matching private key.
   (c) Encrypt message $M = 2$ to get ciphertext $C = M^e \bmod N$, and then decrypt $C^d \bmod N$ to verify you get $2$ back!
   <details><summary>Hint</summary>Check $e \cdot d \bmod \phi(N) = 1$. For decryption, notice $29 \equiv -4 \pmod{33}$ makes cubing super fast!</details>
   <details><summary>Step-by-Step Solution</summary>(a) $N = 3 \times 11 = 33$, and $\phi(33) = (3 - 1)(11 - 1) = 2 \times 10 = 20$.
   (b) Check $e \cdot d = 7 \times 3 = 21 = 1(20) + 1 \equiv 1 \pmod{20}$, and $\gcd(7, 20) = 1$. Confirmed!
   (c) **Encrypt:** $C = 2^7 \bmod 33 = 128 \bmod 33$. Since $3 \times 33 = 99$, $128 - 99 = 29$, so $C = 29$.
   **Decrypt:** Compute $29^3 \bmod 33$. Using $29 \equiv -4 \pmod{33}$, we get $29^3 \equiv (-4)^3 = -64$. Add $2 \times 33 = 66$: $-64 + 66 = \mathbf{2} \pmod{33}$! (Check directly: $29^2 = 841 = 25(33) + 16 \equiv 16$, and $16 \cdot 29 = 464 = 14(33) + 2 \equiv 2$.) Message recovered!</details>

### Bridge Forward

In Chapters 9.1–9.4 we abstracted *algebra* away from specific numbers. Now let us perform the exact same superpower on *geometry*: throw away rulers, protractors, and rigid shapes, and ask what survives when space itself becomes stretchable rubber! Welcome to **Topology**.

---

## Chapter 9.5: Topology — Rubber-Sheet Geometry & Invariants

### The Big Picture

In Euclidean geometry (Volume 03), a square and a circle are completely different: one has four $90^\circ$ corners and straight sides, the other is smooth and round. Now imagine both shapes are made out of infinitely stretchable clay or rubber. Without ever **ripping** a hole or **gluing** two separate pieces together, you can gently round the square's four corners until it becomes a perfect circle!

**Topology** is often nicknamed "rubber-sheet geometry": the study of properties of shapes and spaces that survive continuous stretching, squishing, bending, and twisting — with **no tearing and no gluing**. To a topologist, a coffee mug and a solid donut (torus) are literally the exact same shape, because you can push the mug's bowl up into a flat rim while keeping the handle's single hole intact:

```text
   Coffee Mug                 Squishing the bowl...            Donut (Torus)
    _______                    _______                          _________
   |       |--.               /       \--.                     /   ___   \
   |       |  |    ====>     |   ___   |  |       ====>       |   (   )   |
   |_______|--'               \_______/--'                     \_________/
     (1 hole)                   (1 hole)                         (1 hole)
```

Yet no matter how cleverly you mold clay without poking or sealing holes, you can **never** turn a solid ball (0 holes) into a donut (1 hole). Let us make this crystal clear and mathematically airtight!

### Step-by-Step Exploration

#### Symbol Decoder

| Symbol | Spoken As | Plain-English Meaning |
| :--- | :--- | :--- |
| $(X, \mathcal{T})$ | "topological space $X$ with topology $\mathcal{T}$" | A set of points $X$ together with a collection $\mathcal{T}$ of "open sets" |
| $f^{-1}(U)$ | "preimage of $U$ under $f$" | All points $x \in X$ whose output $f(x)$ lands inside $U$ |
| $X \approx Y$ | "$X$ is homeomorphic to $Y$" | $X$ and $Y$ are topological twins (same up to rubber deformation) |
| $S^1, S^2$ | "1-sphere, 2-sphere" | The circle ($S^1$) and the hollow surface of a ball ($S^2$) |
| $T^2$ | "2-torus" | The hollow surface of a donut |
| $\chi$ | "chi" (Euler characteristic) | The topological invariant $V - E + F$ |
| $g$ | "genus" | The number of donut-handles (holes) on a closed orientable surface |

#### Open Sets & Continuity Without Rulers

In Calculus and Analysis (Volumes 05 & 08), we defined continuity using distances $|x - a| < \delta$. How can we define "continuous" (no tearing!) on a weird abstract space that has *no ruler at all*?

Mathematicians noticed that all you really need is a notion of **neighborhoods** — sets called **open sets** (like open intervals $(a, b)$ on $\mathbb{R}$, which contain a tiny cushion around every point inside them). A **topological space** is a set $X$ paired with a collection $\mathcal{T}$ of subsets of $X$ (declared to be "open") obeying just three rules:
1. Both the empty set $\emptyset$ and the whole space $X$ are open ($\emptyset, X \in \mathcal{T}$).
2. The union of *any* collection (finite or infinite) of open sets is open.
3. The intersection of any *finite* number of open sets is open. *(Why finite? On $\mathbb{R}$, the infinite intersection $\bigcap_{n=1}^\infty (-1/n, 1/n) = \{0\}$ collapses to a single closed point!)*

With open sets in hand, **continuity** gets a breathtaking one-line definition with zero distances:
> A function $f: X \to Y$ is **continuous** if for every open set $U \subseteq Y$, its preimage $f^{-1}(U) = \{x \in X \mid f(x) \in U\}$ is an open set in $X$.

On $\mathbb{R}$ with ordinary open intervals, this matches the $\epsilon$-$\delta$ definition from Volume 08 *word for word* — yet it works on spheres, networks, and abstract function spaces alike!

#### Homeomorphisms: Topological Twins

When are two spaces $X$ and $Y$ considered "the same" in topology? When there is a **homeomorphism** $f: X \to Y$ — a function that is:
1. **Bijective** (one-to-one and onto: no two points glued together, nothing left out),
2. **Continuous** (no tearing going forward), AND
3. Whose inverse $f^{-1}: Y \to X$ is **also continuous** (no tearing going backward!).

- Example: The open interval $(-1, 1)$ is homeomorphic to the **entire infinite real line** $\mathbb{R}$ via $f(x) = \tan\left(\frac{\pi x}{2}\right)$! Size and length are invisible to topology.

#### The Detective's Fingerprint Kit: Topological Invariants

To prove two spaces are *not* homeomorphic, you cannot test every possible deformation — there are infinitely many! Instead, topologists find a **topological invariant**: a property that *every* homeomorphism must preserve. If $X$ has property $P$ and $Y$ does not, then $X \not\approx Y$, case closed!

1. **Connectedness:** A space is *connected* if it cannot be split into two disjoint nonempty open pieces (one unbroken piece).
   - **Awesome trick ("Cut-Point Invariant"):** Is the line $\mathbb{R}$ homeomorphic to the circle $S^1$? Suppose $f: \mathbb{R} \to S^1$ were a homeomorphism. Delete one point $p$ from $\mathbb{R}$, and delete $f(p)$ from $S^1$: the remaining spaces would still have to be homeomorphic! Yet $\mathbb{R} \setminus \{p\}$ splits into **2 disconnected rays**, while $S^1 \setminus \{f(p)\}$ stays **1 connected arc**! Contradiction — so $\mathbb{R} \not\approx S^1$!

2. **Compactness:** Intuitively, a compact space is "self-contained with no missing boundary holes and no escape routes to infinity." Formally, every collection of open sets covering $X$ has a *finite* sub-collection that still covers $X$. In $\mathbb{R}^n$, the **Heine-Borel Theorem** says a set is compact if and only if it is **closed and bounded**!
   - Thus the closed interval $[0, 1]$ (compact) is **not** homeomorphic to the open interval $(0, 1)$ (not compact).

3. **Euler Characteristic $\chi = V - E + F$ and Genus $g$:** Back in Volume 04, you saw Euler's planar graph formula $V - E + F = 2$ for any convex polyhedron (topologically a sphere $S^2$). Slice any closed surface into polygons (vertices $V$, edges $E$, faces $F$), and no matter how finely or weirdly you tile it, $\chi = V - E + F$ stays **completely constant**!
   For any closed, two-sided (orientable) surface with **$g$ holes (genus $g$)**, its Euler characteristic obeys:
   $$\chi = 2 - 2g.$$

| Surface | Genus $g$ | Euler Characteristic $\chi = 2 - 2g$ | Concrete Tiling Check |
| :--- | :--- | :--- | :--- |
| Sphere $S^2$ (hollow ball) | $0$ | $\chi = 2$ | Cube: $V = 8, E = 12, F = 6 \implies 8 - 12 + 6 = 2$ |
| Torus $T^2$ (hollow donut) | $1$ | $\chi = 0$ | $3 \times 3$ wraparound grid: $V = 9, E = 18, F = 9 \implies 9 - 18 + 9 = 0$ |
| Double Torus (2-hole pretzel) | $2$ | $\chi = -2$ | Two tori joined along a removed disk: $0 + 0 - 2 = -2$ |

Because $\chi(S^2) = 2 \neq 0 = \chi(T^2)$, a sphere and a donut can **never** be homeomorphic!

#### One-Sided Worlds: The Möbius Strip & The Klein Bottle

Take a flat paper strip of length $L$, give one end a single **half-twist ($180^\circ$)**, and tape the two ends together. You have built a **Möbius strip**!

```text
  Flat strip (glue arrows matching):       Half-twist -> Mobius Strip!
  +------------------------+
  ^                        |                - Only 1 side! (An ant paints BOTH
  |   glue left edge       v                  "faces" without crossing an edge!)
  |   to right edge       (flipped!)        - Only 1 continuous boundary edge!
  +------------------------+                - Non-orientable: a left glove pushed
                                              once around returns as a RIGHT glove!
```

**Mind-bending experiment (try it with paper and scissors!):** What happens if you cut a Möbius strip right down its centerline all the way around? Most people predict two skinny rings. Instead, you get **ONE single giant loop** twice as long — and it now has two sides (with two full twists — four half-twists, $720^\circ$)!

Now ask: what if you glue *two* Möbius strips together along their single boundary edges (or glue opposite edges of a square — one pair straight, one pair flipped)? You get a **Klein bottle**: a closed surface with **no boundary**, **no inside**, and **no outside**! In 3D space, a glass Klein bottle has to pass through itself, just like a 2D drawing of a knot has to cross itself on paper. In **4D space**, the Klein bottle sits cleanly with zero self-intersections!

### Watch Out: Common Traps

- **A continuous bijection is NOT automatically a homeomorphism!** Consider $f: [0, 2\pi) \to S^1$ defined by $f(t) = (\cos t, \sin t)$. It is continuous and bijective (every point on the circle is hit once). Yet its inverse $f^{-1}$ has to **rip** the circle open at $(1, 0)$ to unwrap it back into $[0, 2\pi)$, so $f^{-1}$ is discontinuous! (Wait: $[0, 2\pi)$ is not compact, while $S^1$ is compact — another instant proof they are not homeomorphic!)
- **"Closed" is NOT the opposite of "open"!** In topology, a set is *closed* if its complement is open. Sets can be open only, closed only, *neither* (like $[0, 1)$ in $\mathbb{R}$), or *both* ("clopen" — like $\emptyset$ and the whole space $X$!).
- **Thick 3D letters vs. 1D wireframe letters:** A hollow 3D balloon shaped like the letter `I` is a sphere, while a 1D wireframe line segment `I` has two endpoints! Always be clear about the dimension of the object you are comparing.

### Try It Yourself

1. **(Warm-up)** Imagine the capital letters `C`, `I`, `O`, `P`, and `B` drawn as thin 1-dimensional wireframes (zero thickness). Group them into homeomorphism classes — which letters can be smoothly bent into each other without cutting or gluing?
   <details><summary>Hint</summary>Count closed loops and count "T-junctions" (points where 3 or 4 wire segments meet).</details>
   <details><summary>Step-by-Step Solution</summary>- **`C` and `I` are homeomorphic** (both are just a single curve with two endpoints, homeomorphic to $[0, 1]$ — simply straighten the curve of `C`).
   - **`O` is in its own class** (1 closed loop, zero endpoints, zero junctions: $S^1$).
   - **`P` is in its own class** (1 closed loop plus 1 dangling tail attached at a 3-way junction).
   - **`B` is in its own class** (2 closed loops glued along a vertical spine with two 3-way junctions).
   So there are $4$ distinct topological classes: `{C, I}`, `{O}`, `{P}`, and `{B}`.</details>

2. **(Core)** Compute the Euler characteristic $\chi = V - E + F$ for:
   (a) A triangular prism (two triangle bases connected by three rectangular sides).
   (b) A torus tiled by a $4 \times 4$ grid of squares (remember the top edge wraps to the bottom edge, and the left edge wraps to the right edge!).
   Verify that your results match $\chi = 2 - 2g$ for $g = 0$ and $g = 1$.
   <details><summary>Hint</summary>On a wraparound $4 \times 4$ torus grid, each of the $4 \times 4 = 16$ squares owns its bottom-left corner vertex, its bottom edge, and its left edge (no double-counting!).</details>
   <details><summary>Step-by-Step Solution</summary>(a) **Triangular prism:** $V = 6$ vertices ($3$ on top, $3$ on bottom), $E = 9$ edges ($3$ top, $3$ bottom, $3$ vertical), $F = 5$ faces ($2$ triangles, $3$ rectangles). Thus $\chi = 6 - 9 + 5 = \mathbf{2}$, matching genus $g = 0$ ($\chi = 2 - 0 = 2$, topologically a sphere!).
   (b) **$4 \times 4$ torus grid:** Because the $5$th row merges with the $1$st row and the $5$th column merges with the $1$st column, there are $V = 4 \times 4 = 16$ unique vertices, $F = 4 \times 4 = 16$ square faces, and $E = 16 \text{ horizontal} + 16 \text{ vertical} = 32$ unique edges. Thus $\chi = 16 - 32 + 16 = \mathbf{0}$, matching genus $g = 1$ ($\chi = 2 - 2(1) = 0$).</details>

3. **(Stretch)** Use the "delete-one-point" (cut-point) connectedness invariant to prove that the 1D wireframe letter `Y` (three line segments meeting at a central hub) is **not** homeomorphic to the closed interval $[0, 1]$ and **not** homeomorphic to the circle $S^1$.
   <details><summary>Hint</summary>What happens when you remove the central hub point from `Y`? How many connected pieces can you get by deleting a single point from $[0, 1]$ or from $S^1$?</details>
   <details><summary>Step-by-Step Solution</summary>If $f: \text{Y} \to X$ were a homeomorphism, then deleting the central hub $c$ from `Y` and deleting $f(c)$ from $X$ would leave homeomorphic spaces, which must have the exact same number of connected pieces.
   - Deleting the hub $c$ from `Y` breaks it into **3** separate connected pieces (the three arms).
   - Deleting ANY single point from $[0, 1]$ leaves at most **2** connected pieces (1 piece if you delete an endpoint, 2 pieces if you delete an interior point).
   - Deleting ANY single point from $S^1$ leaves only **1** connected piece.
   Since $3 \neq 2$ and $3 \neq 1$, `Y` cannot be homeomorphic to $[0, 1]$ or $S^1$!</details>

### Bridge Forward

Counting holes with $\chi = V - E + F$ is powerful, yet in higher dimensions (3D, 4D, and beyond) we need an even sharper X-ray machine for shapes. What happens when we fuse **Group Theory** (Chapter 9.1) directly with **Topology** (Chapter 9.5) — and then put rulers *back* onto curved spaces to understand Einstein's gravity? That is the grand finale of Volume 09 in Chapter 9.6!

---

## Chapter 9.6: Algebraic Topology, Knots & Curved Manifolds

### The Big Picture

Imagine you are a blindfolded explorer standing on a giant invisible landscape, holding an infinitely stretchy rubber lasso. You toss your lasso out across the landscape and reel it back to your hand. If the landscape is a flat desert or a round sphere, your lasso always reels smoothly all the way back to a single point. Yet if there is a **pillar or hole** sticking through the landscape, your lasso can snag around it!

That single vivid idea created **Algebraic Topology**: turning floppy geometric shapes into crisp algebraic **groups**! From there, we will untangle **Knot Theory** (why a trefoil knot can never be untied without scissors) and step into **Manifolds and Differential Geometry** — discovering how an ant living on a curved surface can detect curvature without ever looking into a higher dimension, and how Einstein turned that exact geometry into our modern theory of gravity.

### Step-by-Step Exploration

#### Symbol Decoder

| Symbol | Spoken As | Plain-English Meaning |
| :--- | :--- | :--- |
| $\pi_1(X, x_0)$ | "pi-one of $X$ at $x_0$" | The **fundamental group** of loops in $X$ starting and ending at $x_0$ |
| $\mathbb{Z} \times \mathbb{Z}$ | "Z cross Z" | Group of pairs of integers $(m, n)$ under componentwise addition |
| $F_2$ | "free group on $2$ generators" | All reduced words built from two non-commuting loops $a, b$ and their inverses |
| $K$ | "Gaussian curvature" | Intrinsic curvature of a 2D surface ($K > 0$ sphere, $K = 0$ flat, $K < 0$ saddle) |
| $g_{ij}$ | "metric tensor" | Local ruler table telling you distances and angles at every point of a curved manifold |

#### The Fundamental Group $\pi_1$: Lassoing Holes

Pick a starting point $x_0$ in a path-connected space $X$. Consider all **loops** that begin at $x_0$, wander through $X$, and return to $x_0$. Declare two loops **equivalent (homotopic)** if you can continuously slide one loop into the other without leaving $X$ or detaching the ends from $x_0$.

Now define a **group operation** on equivalence classes of loops:
- **Multiply** loop $\alpha$ and loop $\beta$: walk around $\alpha$ first, then immediately walk around $\beta$!
- **Identity ($e$):** Stay put at $x_0$ (or any loop that shrinks smoothly down to $x_0$).
- **Inverse ($\alpha^{-1}$):** Walk around loop $\alpha$ **backward**! (Going forward then immediately retracing your steps backward reels smoothly back to $x_0$!)

This forms the **fundamental group** $\pi_1(X, x_0)$ — a spectacular topological invariant! Homeomorphic spaces *must* have isomorphic fundamental groups!

```text
  Plane R^2 or Sphere S^2       Circle S^1 (1 hole)         Torus T^2 (2 loop types)
     .---.                        .---.                       .-------.
    (  o  )  shrinks to pt!      /  *  \  counts windings    /  (a)  / \
     '---'                       \     /  m in Z            |   o   | b |
  pi_1 = {e} (trivial)            '---'                      \       \ /
  "Simply connected!"         pi_1(S^1) = Z                   '-------'
                                                          pi_1(T^2) = Z x Z
```

Let us compare four famous spaces through their fundamental groups:
- **Plane $\mathbb{R}^2$ and Sphere $S^2$:** Every loop shrinks to a point, so $\pi_1(\mathbb{R}^2) = \pi_1(S^2) = \{e\}$. We call spaces with trivial $\pi_1$ **simply connected**.
- **Circle $S^1$ (and punctured plane $\mathbb{R}^2 \setminus \{(0,0)\}$):** A loop can wind $m$ times counterclockwise ($m > 0$), clockwise ($m < 0$), or $0$ times. Concatenating loops adds their winding numbers! Thus $\pi_1(S^1) \cong (\mathbb{Z}, +)$.
- **Torus $T^2$:** You can wind $m$ times around the tube ($a$) and $n$ times through the donut hole ($b$). On a torus, sliding loop $a$ across the surface commutes with $b$ ($ab = ba$), so $\pi_1(T^2) \cong \mathbb{Z} \times \mathbb{Z}$.
- **Figure-Eight (two circles glued at $x_0$):** Call the left loop $a$ and the right loop $b$. Now $ab$ (left then right) CANNOT slide into $ba$ (right then left)! So $\pi_1(\text{Figure-8}) \cong F_2$, an infinite **non-Abelian** group!

#### Knot Theory & The 3-Coloring Trick

A mathematical **knot** is a closed loop of string embedded in 3D space $\mathbb{R}^3$ (with its ends glued together so it cannot slip free). Think of the plain circle (the **unknot**) vs. the classic overhand loop glued shut (the **trefoil knot**).

Careful! As an *abstract* 1D topological space, a trefoil knot **is** homeomorphic to a circle $S^1$ (just trace along the string!). What makes a trefoil different from the unknot is **how it sits inside 3D space**: you cannot deform all of $\mathbb{R}^3$ continuously (an *ambient isotopy*) to turn the trefoil into a flat circle without passing the string through itself! *(Fun twist: in 4D space $\mathbb{R}^4$, every 1D knot effortlessly unties by lifting a strand slightly into the 4th dimension!)*

In 1927, Kurt Reidemeister proved that two 2D knot drawings represent the same 3D knot if and only if one can be changed into the other using just **three elementary diagram moves**:
- **Move I (Twist/Untwist):** Adding or removing a single kink.
- **Move II (Poke):** Sliding one strand smoothly over another strand (creating/removing two crossings).
- **Move III (Slide):** Sliding a strand across an existing crossing.

Now here is an ingenious invariant called **Tricolorability**! A knot diagram is **tricolorable** if you can color each uninterrupted arc (from one under-crossing to the next) using Red (`R`), Green (`G`), or Blue (`B`) such that:
1. At least **two** colors are used in total, AND
2. At **every crossing**, the three meeting arcs (1 over-strand + 2 under-strands) are either **all the same color** or **all three different colors**.

```text
  Unknot (1 arc total)               Trefoil Knot (3 arcs: R, G, B)
       _____                                   R
      /     \                                /   \
     |   R   |                              G  X  B   <-- At each of the 3
      \_____/                               \ / \ /       crossings, R, G, and B
  Only 1 color possible                      X---X        all meet!
  -> NOT tricolorable!                 -> TRICOLORABLE!
```

Amazing fact: you can check directly on the three Reidemeister moves that **tricolorability never changes** under Moves I, II, or III! (If a diagram is tricolorable before a move, you can always recolor the tiny local patch after the move to stay validly tricolored.)
- The **unknot** (drawn with $0$ crossings) has only $1$ arc, so it can only use $1$ color — **not tricolorable**!
- The **trefoil knot** has $3$ arcs; color them `R`, `G`, and `B`. At each of its $3$ crossings, one arc goes over and the other two meet underneath — all three colors appear at every crossing! So the trefoil **is tricolorable**!
- **Proof complete:** Because tricolorability is a Reidemeister invariant, the trefoil knot can **never** be untied into the unknot!

#### Manifolds & Gauss's *Theorema Egregium* ("Remarkable Theorem")

Now bring rulers and calculus (Volumes 05 & 08) back onto topological spaces! An **$n$-dimensional manifold** is a space that **looks just like flat Euclidean $\mathbb{R}^n$ when you zoom in closely around any point**, even if globally it curves or wraps back on itself!
- **1-manifolds:** Lines, circles (zoom in on a circle — it looks like a straight line segment!).
- **2-manifolds (surfaces):** Earth's sphere $S^2$ (looks flat from your backyard!), a torus $T^2$, a saddle.
- **3-manifolds:** Candidate global shapes of 3D space itself! (For example, a 3-sphere $S^3$ or a 3-torus where flying straight far enough brings you back from behind!)

In 1827, Carl Friedrich Gauss discovered something so astonishing he named it the ***Theorema Egregium*** ("Remarkable Theorem"): **Gaussian curvature $K$ is intrinsic!**

At any point on a smooth 2D surface in 3D, look at the tightest and loosest curving directions (the principal curvatures $\kappa_1$ and $\kappa_2$). Their product is the **Gaussian curvature**:
$$K = \kappa_1 \kappa_2.$$

- **Sphere of radius $R$:** Curves the same way in both directions ($\kappa_1 = \kappa_2 = 1/R$), so $K = +\frac{1}{R^2} > 0$.
- **Cylinder of radius $R$:** Curves around the tube ($\kappa_1 = 1/R$), yet is completely straight lengthwise ($\kappa_2 = 0$), so $K = \frac{1}{R} \cdot 0 = \mathbf{0}$!
- **Saddle (Pringle chip):** Curves upward along one axis ($\kappa_1 > 0$) and downward along the other ($\kappa_2 < 0$), so $K < 0$.

Gauss proved that **you cannot change $K$ without stretching or tearing the surface**! Because a flat sheet of paper has $K = 0$, you can roll it smoothly into a cylinder ($K = 0$) with zero crinkles — yet you can **never** wrap a flat sheet cleanly around a sphere ($K > 0$) without stretching or cutting (the exact mathematical reason every flat world map distorts Greenland or Antarctica!). Even better, a tiny 2D ant who can *never* leave the surface can measure $K$ just by drawing a triangle and measuring its interior angles (Volume 03!):
- Angle sum $> 180^\circ \implies K > 0$ (sphere-like)
- Angle sum $= 180^\circ \implies K = 0$ (flat)
- Angle sum $< 180^\circ \implies K < 0$ (saddle-like)

#### Riemannian Geometry & Einstein's General Relativity

Gauss's brilliant student **Bernhard Riemann** generalized this idea to manifolds of *any* dimension $n$ without needing any outside higher-dimensional space at all! You simply place a smooth local ruler — the **metric tensor $g_{ij}$** — at every point of the manifold, specifying how to measure tiny distances $ds^2 = \sum_{i,j} g_{ij} \, dx^i dx^j$ and angles locally.

Sixty years later, **Albert Einstein** realized this exact mathematics describes the universe itself! In **General Relativity** (1915):
- Space and time form a curved **4-dimensional pseudo-Riemannian manifold** (spacetime).
- Planets, apples, and starlight aren't being tugged by an invisible Newton tether — they simply follow **geodesics**, the straightest possible paths through curved spacetime!
- Mass and energy curve the metric $g_{ij}$ via Einstein's field equations, beautifully summarized by physicist John Wheeler: *"Spacetime tells matter how to move; matter tells spacetime how to curve."*

Every time your phone's GPS pinpoints your location, its software corrects satellite clocks for spacetime curvature — pure differential geometry running in your pocket!

### Watch Out: Common Traps

- **Thinking a cylinder has positive Gaussian curvature:** Visually a cylinder looks "curved" in 3D (that's *extrinsic* mean curvature!), yet its *intrinsic* Gaussian curvature is $K = 0$ because one principal curvature is $0$ — an ant on a cylinder measures triangle angles summing to an exact $180^\circ$!
- **Saying "a trefoil knot is not homeomorphic to a circle":** Careful! As an isolated 1D curve, a trefoil knot *is* homeomorphic to $S^1$. What differs is the **embedding** of $S^1$ inside $\mathbb{R}^3$ (equivalently, the **complement** space $\mathbb{R}^3 \setminus \text{Knot}$ has different fundamental groups: $\pi_1(\mathbb{R}^3 \setminus \text{Unknot}) \cong \mathbb{Z}$, whereas $\pi_1(\mathbb{R}^3 \setminus \text{Trefoil})$ is non-Abelian!).
- **Thinking a manifold must sit inside a bigger Euclidean space:** Intrinsic Riemannian geometry defines distances and curvature purely inside the manifold itself — our 3D universe does not need a "4th spatial dimension" to curve!

### Try It Yourself

1. **(Warm-up)** Identify the fundamental group $\pi_1(X)$ for each of the following spaces (hint: imagine shrinking or expanding the space without tearing or filling in any holes!):
   (a) The hollow surface of a soccer ball ($S^2$).
   (b) A flat metal washer (an annulus: a disk with a smaller circular hole punched out of the center).
   (c) The entire plane with the origin removed: $\mathbb{R}^2 \setminus \{(0, 0)\}$.
   <details><summary>Hint</summary>A washer and a punctured plane can both continuously squeeze down radially onto a single circle $S^1$ (a deformation retraction) without cutting or gluing!</details>
   <details><summary>Step-by-Step Solution</summary>(a) On a sphere $S^2$, every loop can slide off one side and shrink to a single point, so $\pi_1(S^2) = \{e\}$ (trivial group).
   (b) A flat washer continuously contracts radially onto its inner circle $S^1$, so every loop is determined solely by how many times it winds around the center hole: $\pi_1(\text{washer}) \cong \mathbb{Z}$.
   (c) The punctured plane $\mathbb{R}^2 \setminus \{(0, 0)\}$ also contracts radially onto the unit circle $S^1$, so $\pi_1(\mathbb{R}^2 \setminus \{(0,0)\}) \cong \mathbb{Z}$!</details>

2. **(Core)** Suppose we test **Move I** (adding a simple twist/kink to a single strand of color `R`) in our Tricolorability knot invariant. Show that a valid 3-coloring before Move I remains a valid 3-coloring after Move I, and verify that the trefoil knot satisfies both tricolorability rules.
   <details><summary>Hint</summary>In Move I, one single strand loops over itself, so all three segments meeting at the new crossing belong to the *same* strand.</details>
   <details><summary>Step-by-Step Solution</summary>When you add a single kink (Move I) to a strand colored `R`, the over-strand is `R` and the two under-pieces on either side of the kink stay `R`. At that crossing, all three meeting strands have color `R` ("all the same color"), which is allowed by Rule 2! And the rest of the knot still uses at least two colors, preserving Rule 1. Conversely, if a diagram with a kink is validly tricolored, the two under-strands of the kink actually connect into the same continuous loop piece on one side, forcing all three meeting strands at the kink to share one color — so untwisting leaves a valid coloring!
   For the trefoil knot, its $3$ arcs are colored `R`, `G`, and `B`. Rule 1 holds ($3 \ge 2$ colors used), and at each of the $3$ crossings, one color passes over while the other two meet underneath, so all three colors meet at every crossing (Rule 2 holds!). Since the unknot cannot be tricolored, the trefoil cannot be untied.</details>

3. **(Stretch)** Here is a delicious application of Gauss's *Theorema Egregium*: when you hold a floppy flat slice of New York pizza by its crust, the tip droops down. Yet if you fold the crust lengthwise into a gentle U-shape (curving it from left to right), the tip suddenly stands straight out like a rigid plank! Explain why using Gaussian curvature $K = \kappa_1 \kappa_2$.
   <details><summary>Hint</summary>A flat slice of pizza starts with $K = 0$, and dough resists stretching (so $K$ wants to stay $0$!). What happens to $\kappa_2$ (drooping forward) when you force $\kappa_1 \neq 0$ (curving left-to-right)?</details>
   <details><summary>Step-by-Step Solution</summary>A flat slice of pizza starts with Gaussian curvature $K = 0$. Bending the dough takes almost no energy, whereas *stretching* or tearing the dough takes lots of force — so by Gauss's *Theorema Egregium*, the slice strongly prefers shapes that keep $K = \kappa_1 \kappa_2 = 0$.
   - When the crust is flat ($\kappa_1 = 0$), the tip can easily droop downward ($\kappa_2 \neq 0$) because $0 \cdot \kappa_2 = 0$ (no stretching needed!).
   - When you curl the crust into a U-shape from left to right, you force $\kappa_1 \neq 0$. Now, to keep $K = \kappa_1 \kappa_2 = 0$, the pizza **must** keep $\kappa_2 = 0$ — straight along its length! To droop while folded, the dough would have to stretch into a saddle ($K < 0$), which resists gravity. Pure differential geometry saving your shirt from marinara sauce!</details>

### Bridge Forward

You have now climbed through nine whole volumes of mathematics — from counting apples to groups, Galois theory, RSA encryption, rubber-sheet topology, and curved spacetime. Only one grand altitude remains! In **Volume 10: Foundations, Computation, Category Theory & Frontiers**, we inspect the logical bedrock underneath *all* of mathematics (Russell's Paradox, Gödel's Incompleteness, Turing's Halting Problem), see how calculus and linear algebra power modern AI, zoom all the way out to Category Theory ("the mathematics of mathematics"), and survey the seven million-dollar unsolved frontiers waiting for the next generation.
