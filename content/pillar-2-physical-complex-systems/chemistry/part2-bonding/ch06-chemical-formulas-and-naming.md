# Chapter 6: Chemical Formulas & Naming — Speaking the Language of Chemistry

> **Big Idea in One Sentence:** A chemical formula is a compact recipe of exact atom counts, and chemical naming follows a simple decision tree based on bond type—using charge balance for ionic salts, Greek prefixes for covalent molecules, and clever suffix patterns for polyatomic ions, acids, and hydrates.

> **Prerequisites:** Chapter 4 (element groups & common ion charges) and Chapter 5 (ionic vs. covalent bonds and formula units vs. molecules).

---

## 1. The Everyday Hook

Suppose you grab two bottles in a kitchen or lab. One says **$\text{CO}$** and the other says **$\text{CO}_2$**. They differ by just *one* tiny subscript `2`, yet $\text{CO}_2$ is the harmless fizz in sparkling water while $\text{CO}$ (carbon monoxide) is a silent, deadly poison.

Or compare **$\text{FeCl}_2$** (a pale green solid) and **$\text{FeCl}_3$** (a rusty brown-orange solid used to etch circuit boards). If a chemist only wrote "iron chloride" on a shipping label, nobody would know which compound was inside the jar!

Old alchemists invented poetic, impossible-to-remember nicknames like *oil of vitriol*, *spirits of hartshorn*, and *sugar of lead*. Modern chemistry replaced that chaos with **IUPAC nomenclature**—a logical global code where every formula maps to **one exact name**, and every name lets you reconstruct **one exact formula**. Once you learn the decision tree, you don't need brute-force memorization—you just follow the pattern!

---

## 2. Step-by-Step Story

### Reading Chemical Formulas Like a Chemist

Every chemical formula uses three punctuation tools: **element symbols**, **subscripts**, and **coefficients** (plus **parentheses** when a group repeats).

- **Subscripts** (small lowered numbers right after a symbol) tell you how many atoms of *that* element sit inside **one** molecule or formula unit. If no subscript is written, it means **$1$**.
- **Parentheses** bundle a group of atoms together; the subscript *outside* multiplies every atom *inside*.
- **Coefficients** (big normal-sized numbers in *front* of the entire formula) tell you how many separate copies of the whole unit you have.

Let's read **$3\text{ Ca(OH)}_2$** piece by piece:

```text
   3  Ca(OH)2
   ^   ^  ^ ^
   |   |  | +-- Subscript 2 outside parentheses: 2 x (OH) = 2 O and 2 H per unit!
   |   |  +---- Polyatomic group (OH) bundled together
   |   +------- 1 Ca per unit (no subscript = 1)
   +----------- Coefficient 3: THREE complete Ca(OH)2 units!

   Total atoms in 3 Ca(OH)2:
     Ca: 3 x 1 = 3 atoms
     O:  3 x 2 = 6 atoms
     H:  3 x 2 = 6 atoms
```

**Crucial rule:** Never change a *subscript* when counting or balancing—changing $\text{H}_2\text{O}$ to $\text{H}_2\text{O}_2$ turns drinkable water into hair-bleaching hydrogen peroxide! Only *coefficients* change how many copies you have.

---

### The Master Naming Decision Tree

Before naming *any* compound, ask **one** starting question: *What type of compound is this?*

```mermaid
flowchart TD
    Start["Look at the Chemical Formula"] --> Q1{"Starts with H (and acts as an acid in water)?"}
    Q1 -->|Yes| Acid["ACID: No O -> hydro-...-ic acid; Has O -> -ate to -ic, -ite to -ous"]
    Q1 -->|No| Q2{"Contains a Metal or Ammonium (NH4+)?"}
    Q2 -->|Yes| Ionic["IONIC: Balance charges, NO Greek prefixes; Variable-charge metal -> Roman numeral"]
    Q2 -->|No - All Nonmetals| Cov["COVALENT: Use Greek prefixes (mono-, di-, tri-...); Drop mono- on first element"]
    Ionic --> Hyd{"Has · n H2O attached?"}
    Hyd -->|Yes| HydName["Add Greek prefix + hydrate (e.g., pentahydrate)"]
    Hyd -->|No| Done["Done!"]
```

Let's walk through each branch cleanly!

---

### Branch 1: Ionic Compounds (Charge Balance Rules Everything)

Ionic compounds are built from positively charged **cations** (metals or $\text{NH}_4^+$) and negatively charged **anions** (nonmetals or negative polyatomic ions). Every ionic compound is **electrically neutral overall**:

$$\text{Total Positive Charge} + \text{Total Negative Charge} = 0$$

#### Fixed-Charge Main-Group Ions (Read Straight from the Periodic Table!)

| Group | 1 | 2 | 13 ($\text{Al}$) | 15 ($\text{N, P}$) | 16 ($\text{O, S, Se}$) | 17 ($\text{F, Cl, Br, I}$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Ion Charge** | $+1$ | $+2$ | $+3$ | $-3$ | $-2$ | $-1$ |
| **Examples** | $\text{Li}^+, \text{Na}^+, \text{K}^+$ | $\text{Mg}^{2+}, \text{Ca}^{2+}, \text{Ba}^{2+}$ | $\text{Al}^{3+}$ | $\text{N}^{3-}, \text{P}^{3-}$ | $\text{O}^{2-}, \text{S}^{2-}$ | $\text{F}^-, \text{Cl}^-, \text{Br}^-, \text{I}^-$ |

*(Three handy fixed-charge transition metals to recognize: **silver** is always $\text{Ag}^+$, and **zinc** and **cadmium** are always $\text{Zn}^{2+}$ and $\text{Cd}^{2+}$.)*

#### Writing Ionic Formulas: Balance Charge (and the Criss-Cross Check!)

Suppose we combine aluminum ($\text{Al}^{3+}$) and oxygen ($\text{O}^{2-}$). What is the smallest neutral combo?
- Two $\text{Al}^{3+}$ ions give $+6$; three $\text{O}^{2-}$ ions give $-6$. Sum: $(+6) + (-6) = 0 \implies \mathbf{\text{Al}_2\text{O}_3}$.

Notice the fast **criss-cross shortcut**: take the *number* (magnitude) of each ion's charge and swap it down as the *other* ion's subscript—**then ALWAYS check if the subscripts can be simplified to lowest whole numbers!**

```text
   Al(3+)  and  O(2-)   --criss-cross-->  Al2O3  (2 and 3 can't simplify -> Al2O3!)
   Mg(2+)  and  O(2-)   --criss-cross-->  Mg2O2  --SIMPLIFY by 2-->  MgO!
   Pb(4+)  and  O(2-)   --criss-cross-->  Pb2O4  --SIMPLIFY by 2-->  PbO2!
```

#### Naming Binary Ionic Compounds (Metal + Single Nonmetal)
1. Name the **metal cation** first (unchanged element name).
2. Name the **nonmetal anion** second, changing its ending to **`-ide`**:
   - $\text{O}^{2-} \rightarrow$ ox**ide**, $\text{Cl}^- \rightarrow$ chlor**ide**, $\text{S}^{2-} \rightarrow$ sulf**ide**, $\text{N}^{3-} \rightarrow$ nitr**ide**, $\text{P}^{3-} \rightarrow$ phosph**ide**.
3. **NEVER use Greek prefixes** (di-, tri-) for ionic compounds! Why? Because fixed ion charges already force only *one* possible formula:
   - $\text{NaCl}$ = **sodium chloride**
   - $\text{MgCl}_2$ = **magnesium chloride** *(NOT magnesium dichloride!)*
   - $\text{Al}_2\text{O}_3$ = **aluminum oxide**

#### Transition Metals & the Stock System (Roman Numerals!)

Most **transition metals** (like iron, copper, chromium, manganese) and heavy post-transition metals (tin $\text{Sn}$, lead $\text{Pb}$) can form **more than one** stable positive ion—for example, iron forms both $\text{Fe}^{2+}$ and $\text{Fe}^{3+}$!

To tell them apart, we use the **Stock system**: place the **charge of ONE metal ion** as a **Roman numeral** in parentheses right after the metal's name (with no space before the parenthesis):
- $\text{FeCl}_2$: Two $\text{Cl}^-$ ions give $-2$, so the single iron ion must be $\text{Fe}^{2+} \rightarrow$ **iron(II) chloride**.
- $\text{FeCl}_3$: Three $\text{Cl}^-$ ions give $-3$, so the single iron ion must be $\text{Fe}^{3+} \rightarrow$ **iron(III) chloride**.
- $\text{Cu}_2\text{O}$: One $\text{O}^{2-}$ gives $-2$, split equally across *two* copper ions $\rightarrow$ each copper is $\text{Cu}^+ \rightarrow$ **copper(I) oxide**. *(Notice the Roman numeral `(I)` is the **charge**, NOT the subscript `2`!)*

---

### Polyatomic Ions: Pattern Tricks Instead of Mindless Memorization!

A **polyatomic ion** is a team of two or more covalently bonded atoms that travels together as a *single charged unit* (like $\text{OH}^-$ or $\text{SO}_4^{2-}$). If a formula needs more than one copy of a polyatomic ion, wrap it in parentheses: $\text{Ca(OH)}_2$, $\text{Al}_2(\text{SO}_4)_3$. Never write a polyatomic ion's own subscript outside—it stays safely inside the parentheses!

Students often dread memorizing 30 polyatomic ions. Good news: you only need a tiny core set because **three simple patterns** generate almost all the rest!

#### Pattern 1: The "Inner 4, Outer 3" `-ate` Map
Look at the nonmetals $\text{C}, \text{N}, \text{P}, \text{S}, \text{Cl}, \text{Br}, \text{I}$ on the periodic table:
- The **outer-rim** elements ($\text{C}, \text{N}, \text{Cl}, \text{Br}, \text{I}$) have **3 oxygens** in their standard `-ate` ion: $\text{CO}_3^{2-}$, $\text{NO}_3^-$, $\text{ClO}_3^-$, $\text{BrO}_3^-$, $\text{IO}_3^-$.
- The **tucked-inside** elements ($\text{P}, \text{S}$) have **4 oxygens** in their `-ate` ion: $\text{PO}_4^{3-}$, $\text{SO}_4^{2-}$.

#### Pattern 2: The Oxygen Ladder (Same Charge, Different Oxygen Count!)
Start from any **`-ate`** ion and walk up or down by one oxygen—the **charge NEVER changes**!

| Oxygen Change | Prefix / Suffix | Chlorine Family Example | Sulfur Family Example | Nitrogen Family Example |
| :--- | :--- | :--- | :--- | :--- |
| $+1$ oxygen | **`per-___-ate`** | $\text{ClO}_4^-$ **per**chlor**ate** | — | — |
| **Baseline** | **`___-ate`** | $\text{ClO}_3^-$ chlor**ate** | $\text{SO}_4^{2-}$ sulf**ate** | $\text{NO}_3^-$ nitr**ate** |
| $-1$ oxygen | **`___-ite`** | $\text{ClO}_2^-$ chlor**ite** | $\text{SO}_3^{2-}$ sulf**ite** | $\text{NO}_2^-$ nitr**ite** |
| $-2$ oxygens | **`hypo-___-ite`** | $\text{ClO}^-$ **hypo**chlor**ite** | — | — |

#### Pattern 3: Adding $\text{H}^+$ Raises the Charge by $+1$
Stick an $\text{H}^+$ ion onto a polyatomic anion, add **$+1$** to the charge, and put **"hydrogen"** (or old-fashioned **"bi-"**) in front:
- $\text{CO}_3^{2-}$ (carbonate) $+ \text{H}^+ \rightarrow \text{HCO}_3^-$ (**hydrogen carbonate** / **bicarbonate** — baking soda is $\text{NaHCO}_3$!)
- $\text{SO}_4^{2-}$ (sulfate) $+ \text{H}^+ \rightarrow \text{HSO}_4^-$ (**hydrogen sulfate**)
- $\text{PO}_4^{3-}$ (phosphate) $\rightarrow \text{HPO}_4^{2-}$ (**hydrogen phosphate**) $\rightarrow \text{H}_2\text{PO}_4^-$ (**dihydrogen phosphate**)

#### Your Essential Polyatomic Ion Starter Kit
Aside from the oxyanion families above, keep these five super-common teammates handy:

| Formula | Name | Everyday Spot |
| :--- | :--- | :--- |
| $\text{NH}_4^+$ | **ammonium** *(the famous positive one!)* | Fertilizers, window cleaners |
| $\text{OH}^-$ | **hydroxide** | Soaps, drain cleaners, antacids |
| $\text{CN}^-$ | **cyanide** | Tiny natural traces in apple seeds |
| $\text{C}_2\text{H}_3\text{O}_2^-$ (or $\text{CH}_3\text{COO}^-$) | **acetate** | Vinegar |
| $\text{MnO}_4^-$ | **permanganate** | Deep purple lab oxidizer |

To name an ionic compound with a polyatomic ion, just read the cation name + the polyatomic ion name (never change `-ate` or `-ite` to `-ide`!):
- $\text{KNO}_3$ = **potassium nitrate**
- $\text{CuSO}_4$ = **copper(II) sulfate**
- $(\text{NH}_4)_2\text{CO}_3$ = **ammonium carbonate**

---

### Branch 2: Binary Covalent Molecules (Greek Prefixes!)

When **two nonmetals** bond covalently (like carbon and oxygen, or nitrogen and oxygen), there are no fixed ion charges—the exact same two elements can combine in *multiple* different molecules ($\text{NO}, \text{NO}_2, \text{N}_2\text{O}, \text{N}_2\text{O}_4, \text{N}_2\text{O}_5$)!

So covalent naming tells you the exact atom counts using **Greek prefixes**:

| Count | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Prefix** | **mono-** | **di-** | **tri-** | **tetra-** | **penta-** | **hexa-** | **hepta-** | **octa-** | **nona-** | **deca-** |

**Three quick rules for binary covalent molecules:**
1. First element: **prefix + element name** — **EXCEPT drop `mono-` on the first element!** ($\text{CO}_2$ is **carbon dioxide**, never *monocarbon dioxide*.)
2. Second element: **prefix + element root + `-ide`** (keep `mono-` on the second element!).
3. **Vowel smoothing:** Drop the trailing `a` or `o` of a prefix before `oxide` so it flows cleanly (`mono` + `oxide` $\rightarrow$ **monoxide**; `penta` + `oxide` $\rightarrow$ **pentoxide**; keep `i` in **dioxide** and **trioxide**).

Examples:
- $\text{CO}$ = **carbon monoxide**
- $\text{N}_2\text{O}_5$ = **dinitrogen pentoxide**
- $\text{SF}_6$ = **sulfur hexafluoride** *(the dense gas that makes voices sound hilariously deep!)*
- $\text{P}_4\text{O}_{10}$ = **tetraphosphorus decoxide**

*(Note: A few famous molecules keep their universal common names: $\text{H}_2\text{O}$ is **water**, $\text{NH}_3$ is **ammonia**, and $\text{CH}_4$ is **methane**.)*

---

### Branch 3: Acids (Hydrogen Donors in Water)

An **acid** (for naming purposes here) is a compound whose formula begins with $\text{H}$ and releases $\text{H}^+$ ions when dissolved in water (marked `(aq)` for *aqueous*). Naming acids hinges on **one yes/no question: Does the acid contain oxygen?**

#### Type A: Binary Acids (NO Oxygen — $\text{H}$ + Nonmetal Anion ending in `-ide`)
- **Rule:** **`hydro-` + nonmetal root + `-ic acid`**
- $\text{HCl(aq)}$ (chlor**ide**) $\rightarrow$ **hydro**chlor**ic acid** *(stomach acid!)*
- $\text{HBr(aq)}$ (brom**ide**) $\rightarrow$ **hydro**brom**ic acid**
- $\text{H}_2\text{S(aq)}$ (sulf**ide**) $\rightarrow$ **hydro**sulfur**ic acid** *(rotten-egg smell!)*
- $\text{HCN(aq)}$ (cyan**ide**, no oxygen!) $\rightarrow$ **hydro**cyan**ic acid**

*(Note: As a pure gas before dissolving in water, $\text{HCl(g)}$ is named like a regular binary compound: **hydrogen chloride**.)*

#### Type B: Oxyacids (HAS Oxygen — $\text{H}^+$ + Polyatomic Oxyanion)
- **NEVER use `hydro-` for an oxyacid!** Instead, swap the anion's suffix with this unforgettable rhyme:
  - **`-ate` $\longrightarrow$ `-ic acid`** (*"I **ate** something **ic**ky!"*)
  - **`-ite` $\longrightarrow$ `-ous acid`** (*"Sp**ite** is danger**ous**!"*)
  - Keep any `per-` or `hypo-` prefix right where it is!

| Anion | Anion Name | Acid Formula | Oxyacid Name |
| :--- | :--- | :---: | :--- |
| $\text{NO}_3^-$ | nitr**ate** | $\text{HNO}_3$ | nitr**ic acid** |
| $\text{NO}_2^-$ | nitr**ite** | $\text{HNO}_2$ | nitr**ous acid** |
| $\text{SO}_4^{2-}$ | sulf**ate** | $\text{H}_2\text{SO}_4$ | sulfur**ic acid** *(adds "-ur-" for smooth sound)* |
| $\text{SO}_3^{2-}$ | sulf**ite** | $\text{H}_2\text{SO}_3$ | sulfur**ous acid** |
| $\text{PO}_4^{3-}$ | phosph**ate** | $\text{H}_3\text{PO}_4$ | phosphor**ic acid** *(adds "-or-" for smooth sound)* |
| $\text{ClO}_4^-$ | **per**chlor**ate** | $\text{HClO}_4$ | **per**chlor**ic acid** |
| $\text{ClO}^-$ | **hypo**chlor**ite** | $\text{HClO}$ | **hypo**chlor**ous acid** |

---

### Bonus Branch: Hydrates (Crystals with Trapped Water!)

Many ionic crystals naturally trap a fixed number of water molecules inside their lattice structure as they crystallize from solution. We call these **hydrates**, and we write a raised center dot ($\cdot$) between the ionic salt and its water molecules:

- **$\text{CuSO}_4 \cdot 5\text{H}_2\text{O}$** = **copper(II) sulfate pentahydrate** *(vivid electric-blue crystals! Heat them to drive off the water and you get chalky white **anhydrous** $\text{CuSO}_4$!)*
- **$\text{MgSO}_4 \cdot 7\text{H}_2\text{O}$** = **magnesium sulfate heptahydrate** *(Epsom bath salts!)*
- **$\text{CaSO}_4 \cdot 2\text{H}_2\text{O}$** = **calcium sulfate dihydrate** *(gypsum, used in drywall!)*

**Quick rule:** Name the ionic salt normally, then add the **Greek prefix + `hydrate`** for the trapped water molecules. And remember—that dot ($\cdot$) means *"bound together in the crystal,"* **not** multiplication!

---

## 3. Gentle Math & Worked Examples

### Worked Example 1: Counting Atoms in Complex Formulas (Including Hydrates!)

Count the exact number of atoms of **every element** in:
(a) $2\text{ Al}_2(\text{SO}_4)_3$  |  (b) $\text{CuSO}_4 \cdot 5\text{H}_2\text{O}$

**Step-by-step:**
- **(a) $2\text{ Al}_2(\text{SO}_4)_3$:**
  First count atoms inside **one** formula unit of $\text{Al}_2(\text{SO}_4)_3$:
  - $\text{Al}$: $2$
  - $\text{S}$: $1 \times 3 = 3$ (the subscript `3` outside parentheses multiplies everything inside)
  - $\text{O}$: $4 \times 3 = 12$
  Now multiply every count by the front coefficient **$2$**:
  - $\text{Al}: 2 \times 2 = \mathbf{4}$  |  $\text{S}: 2 \times 3 = \mathbf{6}$  |  $\text{O}: 2 \times 12 = \mathbf{24}$  (Total = $34$ atoms.)
- **(b) $\text{CuSO}_4 \cdot 5\text{H}_2\text{O}$:**
  Count atoms in the salt part ($\text{CuSO}_4$) and **add** the atoms in $5$ water molecules ($5\text{ H}_2\text{O}$):
  - $\text{Cu}$: $\mathbf{1}$
  - $\text{S}$: $\mathbf{1}$
  - $\text{H}$: $5 \times 2 = \mathbf{10}$
  - $\text{O}$: $4$ (from $\text{SO}_4$) $+ 5 \times 1$ (from $5\text{ H}_2\text{O}$) $= \mathbf{9}$  (Total = $21$ atoms.)

---

### Worked Example 2: Finding the Unknown Transition-Metal Charge (Reverse Charge Balance)

Name these two transition-metal compounds: (a) $\text{Fe}_2\text{O}_3$ (rust!) and (b) $\text{Sn(SO}_4)_2$.

**Step-by-step:**
- **(a) $\text{Fe}_2\text{O}_3$:**
  1. Oxygen's ion charge is fixed: $\text{O}^{2-}$. Three oxides contribute $3 \times (-2) = -6$.
  2. To keep the compound neutral, the two iron ions must total $+6$. Let $x$ be the charge of **one** iron ion:
     $$2x + (-6) = 0 \implies 2x = +6 \implies x = +3$$
  3. Each iron is $\text{Fe}^{3+}$, so $\text{Fe}_2\text{O}_3$ is **iron(III) oxide**.
- **(b) $\text{Sn(SO}_4)_2$:**
  1. Sulfate ($\text{SO}_4^{2-}$) has a charge of $-2$. Two sulfates contribute $2 \times (-2) = -4$.
  2. The single tin ion ($\text{Sn}$) must balance $-4$:
     $$x + (-4) = 0 \implies x = +4$$
  3. Tin is $\text{Sn}^{4+}$, so $\text{Sn(SO}_4)_2$ is **tin(IV) sulfate**.

---

### Worked Example 3: Going From Name Back to Formula (All Branches!)

Write the exact chemical formula for: (a) **calcium phosphate**, (b) **chromium(III) hydroxide**, (c) **diphosphorus trioxide**, and (d) **sulfurous acid**.

**Step-by-step:**
- **(a) Calcium phosphate (Ionic, fixed metal + polyatomic):**
  - Ions: $\text{Ca}^{2+}$ (Group 2) and $\text{PO}_4^{3-}$.
  - Balance charge (least common multiple of $2$ and $3$ is $6$): $3\ \text{Ca}^{2+}$ ($+6$) + $2\ \text{PO}_4^{3-}$ ($-6$) $= 0$.
  - Wrap $\text{PO}_4$ in parentheses: **$\text{Ca}_3(\text{PO}_4)_2$**.
- **(b) Chromium(III) hydroxide (Ionic, Stock metal + polyatomic):**
  - Roman numeral `(III)` tells us $\text{Cr}^{3+}$; hydroxide is $\text{OH}^-$.
  - Need $3\ \text{OH}^-$ ions to cancel $+3$: wrap $\text{OH}$ in parentheses $\rightarrow$ **$\text{Cr(OH)}_3$**. *(Watch out: $\text{CrOH}_3$ without parentheses would wrongly mean 1 oxygen and 3 hydrogens!)*
- **(c) Diphosphorus trioxide (Binary covalent — Greek prefixes!):**
  - `di-` = $2$ phosphorus, `tri-` = $3$ oxygen $\rightarrow$ **$\text{P}_2\text{O}_3$**. *(Do NOT look up ion charges or try to criss-cross for covalent molecules!)*
- **(d) Sulfurous acid (Oxyacid — NO `hydro-`, ends in `-ous`!):**
  - `-ous acid` came from an **`-ite`** ion $\rightarrow$ **sulfite** = $\text{SO}_3^{2-}$ (one less oxygen than sulfate $\text{SO}_4^{2-}$!).
  - Balance the $-2$ charge with $2\ \text{H}^+$ ions $\rightarrow$ **$\text{H}_2\text{SO}_3$**.

---

## 4. Watch Out! Common Traps

1. **Trap: Thinking the Roman numeral is the subscript!**
   - **Reality:** In **iron(III) oxide**, `(III)` means each iron ion carries a **$+3$ charge** ($\text{Fe}^{3+}$), *not* that there are three iron atoms! The actual formula is $\text{Fe}_2\text{O}_3$ (only *two* irons!).
2. **Trap: Using Greek prefixes on ionic compounds (like "calcium dichloride").**
   - **Reality:** Reserve `mono-`, `di-`, `tri-` strictly for **covalent molecules** (nonmetal + nonmetal) and the water count of **hydrates**. Ionic salts like $\text{CaCl}_2$ are simply **calcium chloride**—never mix the two systems!
3. **Trap: Putting `hydro-` in front of an oxyacid (calling $\text{H}_2\text{SO}_4$ "hydrosulfuric acid").**
   - **Reality:** `hydro-` means **NO oxygen**! $\text{H}_2\text{S(aq)}$ is *hydrosulfuric acid*, whereas $\text{H}_2\text{SO}_4$ (from sulf**ate**, containing oxygen) is simply **sulfuric acid**.
4. **Trap: Forgetting parentheses around repeated polyatomic ions or forgetting to simplify criss-cross ratios.**
   - **Reality:** Writing $\text{CaOH}_2$ instead of $\text{Ca(OH)}_2$ changes the oxygen count from $2$ to $1$! And criss-crossing $\text{Ca}^{2+}$ with $\text{O}^{2-}$ gives $\text{Ca}_2\text{O}_2$, which *must* be simplified to **$\text{CaO}$**.

---

## 5. Quick Summary Cheat Card

| Compound Family | How to Spot It | Naming Formula | Example |
| :--- | :--- | :--- | :--- |
| **Fixed Ionic** | Group 1, 2, $\text{Al}, \text{Zn}, \text{Cd}, \text{Ag}$ + anion | Metal + anion (`-ide` or polyatomic) | $\text{K}_2\text{S}$ = potassium sulfide |
| **Variable Ionic** | Transition metal / $\text{Sn}, \text{Pb}$ + anion | Metal(**charge**) + anion | $\text{PbO}_2$ = lead(IV) oxide |
| **Binary Covalent** | Two nonmetals | Prefix-Elem1 + Prefix-Elem2-`ide` *(no first `mono-`)* | $\text{N}_2\text{O}_4$ = dinitrogen tetroxide |
| **Binary Acid** | $\text{H}_x\text{X(aq)}$ (NO oxygen) | `hydro-` + root + `-ic acid` | $\text{HF(aq)}$ = hydrofluoric acid |
| **Oxyacid** | $\text{H}_x\text{XO}_y\text{(aq)}$ (HAS oxygen) | `-ate` $\rightarrow$ `-ic acid`; `-ite` $\rightarrow$ `-ous acid` | $\text{HClO}_2$ = chlorous acid |
| **Hydrate** | Ionic salt $\cdot n\text{H}_2\text{O}$ | Salt name + Greek prefix + `hydrate` | $\text{BaCl}_2 \cdot 2\text{H}_2\text{O}$ = barium chloride dihydrate |

- **Oxyanion Ladder (charge stays constant!):** `per-___-ate` ($+1\text{ O}$) $\leftarrow$ **`___-ate`** $\rightarrow$ `___-ite` ($-1\text{ O}$) $\rightarrow$ `hypo-___-ite` ($-2\text{ O}$).

---

## 6. Check Yourself

1. **(Formula Reading)** Count the total atoms of each element in $4\text{ (NH}_4)_2\text{CO}_3$.
2. **(Ionic Naming & Formulas)** (a) Name $\text{Mg}_3\text{N}_2$ and $\text{CuCl}_2$. (b) Write the formulas for **barium hydroxide** and **lead(IV) sulfide** (watch the ratio!).
3. **(Polyatomic Patterns)** Given that **bromate** is $\text{BrO}_3^-$, use the oxygen ladder pattern to write the formulas and names of the ions with $4$, $2$, and $1$ oxygen atom(s).
4. **(Covalent vs. Ionic Mix)** Name each compound—carefully deciding first whether it is ionic or covalent!
   (a) $\text{PCl}_5$  |  (b) $\text{AlCl}_3$  |  (c) $\text{N}_2\text{O}$  |  (d) $\text{Fe(NO}_3)_3$
5. **(Acids & Hydrates)** Name: (a) $\text{HI(aq)}$, (b) $\text{H}_3\text{PO}_3\text{(aq)}$ (hint: $\text{PO}_4^{3-}$ is phosphate!), (c) $\text{Na}_2\text{CO}_3 \cdot 10\text{H}_2\text{O}$ (washing soda!).
6. **(Stretch — Detective Challenge)** A classmate wrote the following four formulas/names on a lab report, and **every single one has a mistake**. Spot each error and write the corrected version:
   (a) "calcium dinitrate" for $\text{Ca(NO}_3)_2$
   (b) "$\text{Cu}_2\text{O}$ = copper(II) oxide"
   (c) "$\text{Mg(PO}_4)_2$ = magnesium phosphate"
   (d) "$\text{HNO}_3$ = hydronitric acid"

---

## 7. Step-by-Step Solutions

<details>
<summary>Click to reveal step-by-step solutions</summary>

1. **Atom counts in $4\text{ (NH}_4)_2\text{CO}_3$:**
   - Inside **one** unit of $(\text{NH}_4)_2\text{CO}_3$:
     - $\text{N}$: $1 \times 2 = 2$
     - $\text{H}$: $4 \times 2 = 8$
     - $\text{C}$: $1$
     - $\text{O}$: $3$
   - Multiply everything by the front coefficient **$4$**:
     - **$\text{N}: 8$**, **$\text{H}: 32$**, **$\text{C}: 4$**, **$\text{O}: 12$** (Total = $56$ atoms).

2. **Ionic naming and formulas:**
   - **(a)** $\text{Mg}_3\text{N}_2$: $\text{Mg}$ is a fixed-charge Group 2 metal ($\text{Mg}^{2+}$), $\text{N}^{3-}$ is nitride $\rightarrow$ **magnesium nitride** (no Roman numeral, no prefixes!).
     $\text{CuCl}_2$: Two $\text{Cl}^-$ ions give $-2$, so copper is $\text{Cu}^{2+}$ $\rightarrow$ **copper(II) chloride**.
   - **(b)** **Barium hydroxide:** $\text{Ba}^{2+}$ + $2\ \text{OH}^- \rightarrow$ **$\text{Ba(OH)}_2$** (parentheses required!).
     **Lead(IV) sulfide:** $\text{Pb}^{4+}$ and $\text{S}^{2-}$. Criss-cross gives $\text{Pb}_2\text{S}_4$; divide both subscripts by $2$ to simplify $\rightarrow$ **$\text{PbS}_2$** (check: $(+4) + 2(-2) = 0$!).

3. **Bromine oxyanion ladder (starting from $\text{BrO}_3^-$ = bromate, charge stays $-1$!):**
   - $4$ oxygens ($+1$): **$\text{BrO}_4^-$ = perbromate**
   - $2$ oxygens ($-1$): **$\text{BrO}_2^-$ = bromite**
   - $1$ oxygen ($-2$): **$\text{BrO}^-$ = hypobromite**

4. **Covalent vs. Ionic mix:**
   - **(a) $\text{PCl}_5$:** Two nonmetals (covalent) $\rightarrow$ **phosphorus pentachloride** (drop `mono-` on first element!).
   - **(b) $\text{AlCl}_3$:** Fixed-charge metal ($\text{Al}^{3+}$) + nonmetal (ionic) $\rightarrow$ **aluminum chloride** (NO `tri-`!).
   - **(c) $\text{N}_2\text{O}$:** Two nonmetals (covalent) $\rightarrow$ **dinitrogen monoxide** (laughing gas!).
   - **(d) $\text{Fe(NO}_3)_3$:** Transition metal + $3$ nitrate ions ($3 \times (-1) = -3$, so $\text{Fe}^{3+}$) $\rightarrow$ **iron(III) nitrate**.

5. **Acids and Hydrates:**
   - **(a) $\text{HI(aq)}$:** Binary acid (no oxygen, from iod**ide**) $\rightarrow$ **hydroiodic acid**.
   - **(b) $\text{H}_3\text{PO}_3\text{(aq)}$:** Oxyacid! Since $\text{PO}_4^{3-}$ is phosphate, $\text{PO}_3^{3-}$ (one less oxygen) is **phosphite**. Swap `-ite` $\rightarrow$ `-ous acid`: **phosphorous acid**.
   - **(c) $\text{Na}_2\text{CO}_3 \cdot 10\text{H}_2\text{O}$:** $\text{Na}_2\text{CO}_3$ is sodium carbonate, and $10$ waters = `deca-` + `hydrate` $\rightarrow$ **sodium carbonate decahydrate**.

6. **Lab report detective fixes:**
   - **(a)** Ionic compounds never use Greek prefixes (`di-`). **Fix:** **calcium nitrate**.
   - **(b)** In $\text{Cu}_2\text{O}$, one $\text{O}^{2-}$ ($-2$) is balanced by *two* copper ions, so each copper is $\text{Cu}^+$ ($+1$), not $+2$! The classmate mistook the subscript `2` for the charge. **Fix:** **copper(I) oxide**.
   - **(c)** Magnesium is $\text{Mg}^{2+}$ and phosphate is $\text{PO}_4^{3-}$. In $\text{Mg(PO}_4)_2$, total charge would be $(+2) + 2(-3) = -4 \neq 0$! We need $3\ \text{Mg}^{2+}$ ($+6$) and $2\ \text{PO}_4^{3-}$ ($-6$). **Fix:** **$\text{Mg}_3(\text{PO}_4)_2$**.
   - **(d)** $\text{HNO}_3$ contains oxygen (from nitr**ate**, $\text{NO}_3^-$), so it must NEVER take the `hydro-` prefix! **Fix:** **nitric acid**.

</details>

---

## Bridge to the Next Chapter

You can now write and read the exact chemical recipe of almost any compound on Earth. Wait—a flat formula like $\text{H}_2\text{O}$ or $\text{CO}_2$ tells you *which* atoms are present, but it hides something life-or-death important: **their 3D shape!**

Why is $\text{CO}_2$ straight like an arrow while $\text{H}_2\text{O}$ is bent like a boomerang—and how does that tiny bend make life on Earth possible? In **[Chapter 7: Molecular Shapes & Lewis Structures](./ch07-molecular-shapes-and-lewis.md)**, you will turn flat 2D formulas into real 3D sculptures using Lewis dot diagrams, resonance, VSEPR balloon-pushing geometry, and molecular polarity!
