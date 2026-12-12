# Chapter 10: Chemical Equations & Reaction Types

> **Big Idea in One Sentence:** A balanced chemical equation is nature's strict accounting ledger—every single atom on the reactant side is rearranged into products with zero atoms lost or created, and nearly every reaction falls into one of six predictable patterns.
>
> **Prerequisites:** Chemical formulas and naming ([Ch 6](../part2-bonding/ch06-chemical-formulas-and-naming.md)), the mole ([Ch 9](ch09-the-mole-and-counting-atoms.md)), and the Polyatomic Ions, Solubility Rules, and Activity Series tables in [Chemistry Cheat Sheets](../reference/chemistry-cheat-sheets.md).

---

## 1. The Everyday Hook

Drop a glowing log into a campfire, and an hour later only a tiny scoop of gray ash remains. For centuries, people assumed the missing wood had simply vanished into nothingness!

Then in the late 1700s, French chemist Antoine Lavoisier ran reactions inside sealed glass vessels and weighed everything *before* and *after*. His result shook science: the total mass never changed by even a speck. The "missing" wood hadn't disappeared—its carbon and hydrogen atoms had partnered up with oxygen from the air and floated away as invisible carbon dioxide ($\text{CO}_2$) and water vapor ($\text{H}_2\text{O}$)!

Chemical reactions are not magic tricks where matter disappears. They are atomic rearrangements—and **chemical equations** are the compact, universal language chemists use to write down every rearrangement cleanly.

---

## 2. Step-by-Step Story

### 2.1 Anatomy of a Chemical Equation

A chemical equation is a one-line sentence describing a reaction from start to finish:

```text
   Coefficient            Physical State       Catalyst / Condition
       |                        |                      |
       v                        v                      v
       2 H2O2 (aq)   ----------------------[ MnO2 ]------>   2 H2O (l)  +  O2 (g)
       \_________/                                           \__________________/
        REACTANTS                                                  PRODUCTS
      (Starting ingredients)                                  (New substances made)
```

Let's decode every symbol you will see in a chemical equation:

| Symbol | Meaning | Example |
|:---:|:---|:---|
| $\rightarrow$ | "Yields" or "reacts to form" (one-way reaction) | $\text{C} + \text{O}_2 \rightarrow \text{CO}_2$ |
| $\rightleftharpoons$ | Reversible reaction (goes forward AND backward — Ch 14) | $\text{N}_2 + 3\text{H}_2 \rightleftharpoons 2\text{NH}_3$ |
| `(s)` | Solid (including an insoluble **precipitate**) | $\text{AgCl}(s)$ |
| `(l)` | Pure liquid (NOT dissolved in water!) | $\text{H}_2\text{O}(l)$ |
| `(g)` | Gas | $\text{CO}_2(g)$ |
| `(aq)` | **Aqueous**—dissolved in water | $\text{NaCl}(aq)$ |
| $\xrightarrow{\Delta}$ | Heat is applied to drive the reaction | $\text{CaCO}_3(s) \xrightarrow{\Delta} \text{CaO}(s) + \text{CO}_2(g)$ |
| $\xrightarrow{\text{Pt}}$ or $\xrightarrow{\text{MnO}_2}$ | **Catalyst**—speeds up the reaction without being used up | Decomposition of $\text{H}_2\text{O}_2$ using $\text{MnO}_2$ |

### 2.2 Conservation of Mass: Coefficients vs. Subscripts

Lavoisier's discovery became the **Law of Conservation of Mass**: in any ordinary chemical reaction, atoms are neither created nor destroyed—only rearranged into new partnerships. Therefore, **the number of atoms of every element on the left (reactants) must exactly equal the number on the right (products)**.

Imagine building a LEGO castle and then rebuilding the exact same bricks into a spaceship. You must finish with the exact same count of red 2×4s and blue 1×2s that you started with!

> **Where the LEGO Analogy Breaks Down:** LEGO bricks simply click together mechanically without changing their insides. In real chemical reactions, atoms share or transfer valence electrons, breaking old chemical bonds (which absorbs energy) and forming new bonds (which releases energy)—creating totally new substances with brand-new colors, textures, and boiling points!

To balance an equation, you have ONE golden rule that you must **NEVER** break:

- **Adjust COEFFICIENTS** (the big numbers *in front* of formulas)—they change *how many* molecules or moles participate: $2\text{H}_2\text{O}$ means two whole water molecules.
- **NEVER change SUBSCRIPTS** (the small numbers *inside* formulas)—changing a subscript changes the *identity* of the chemical! Turning $\text{H}_2\text{O}$ (refreshing water) into $\text{H}_2\text{O}_2$ (bleaching hydrogen peroxide) creates a completely different, hazardous substance!

### 2.3 The Foolproof 5-Step Balancing Strategy

Guessing random numbers wastes time. Follow this exact order, and even nasty equations fall into place smoothly:

1. **Write accurate formulas first** (never alter subscripts again once formulas are right!).
2. **Start with the most complex compound** (or an element that appears in only *one* reactant and *one* product).
3. **Treat intact polyatomic ions as single chunks!** If $\text{SO}_4^{2-}$ appears on both sides unchanged, count "whole sulfates" instead of splitting sulfur and oxygen apart.
4. **Save $\text{H}$, $\text{O}$, and lone elements (like $\text{O}_2$ or $\text{Fe}$) for last.** Why? Changing a coefficient in front of a solo element like $\text{O}_2$ adjusts oxygen *without* messing up anything else you already balanced!
5. **Clear fractions cleanly & check lowest ratio.** If you need a half-number like $\frac{13}{2}\text{ O}_2$, write it temporarily and then multiply **every coefficient in the entire equation by $2$**. Finally, tally every element on both sides and confirm the coefficients cannot all be divided by a common factor (for example, reduce $2:4:2$ to $1:2:1$).

### 2.4 The 6 Core Reaction Types

Millions of chemical reactions happen across labs, kitchens, engines, and living cells, yet almost every introductory reaction fits one of **six classic families**:

```mermaid
flowchart TD
    Q["What kind of reaction is it?"]
    Q --> S["1. Synthesis: A + B -> AB"]
    Q --> D["2. Decomposition: AB -> A + B"]
    Q --> SR["3. Single Replacement: A + BC -> AC + B"]
    Q --> DR["4. Double Replacement: AB + CD -> AD + CB"]
    Q --> C["5. Combustion: Fuel + O2 -> CO2 + H2O"]
    Q --> AB["6. Acid-Base: Acid + Base -> Salt + H2O"]
```

| # | Reaction Type | General Pattern | Real-World Example (Balanced) | How to Spot / Predict It |
|---:|:---|:---:|:---|:---|
| 1 | **Synthesis** (Combination) | $A + B \rightarrow AB$ | $2\text{Na}(s) + \text{Cl}_2(g) \rightarrow 2\text{NaCl}(s)$ | Two or more simple substances combine into **one** product. |
| 2 | **Decomposition** | $AB \rightarrow A + B$ | $2\text{H}_2\text{O}_2(aq) \xrightarrow{\text{MnO}_2} 2\text{H}_2\text{O}(l) + \text{O}_2(g)$ | **One** reactant breaks down into two or more simpler products (often needs heat, light, or electricity). |
| 3 | **Single Replacement** | $A + BC \rightarrow AC + B$ | $\text{Mg}(s) + 2\text{HCl}(aq) \rightarrow \text{MgCl}_2(aq) + \text{H}_2(g)$ | A lone element kicks out a less reactive partner. **Check the Activity Series!** |
| 4 | **Double Replacement** (Precipitation) | $AB + CD \rightarrow AD + CB$ | $\text{AgNO}_3(aq) + \text{NaCl}(aq) \rightarrow \text{AgCl}(s) + \text{NaNO}_3(aq)$ | Two aqueous ionic compounds swap partners. Happens if a solid `(s)`, gas `(g)`, or liquid `(l)` forms (**Check Solubility Rules!**). |
| 5 | **Combustion** | $\text{C}_x\text{H}_y + \text{O}_2 \rightarrow \text{CO}_2 + \text{H}_2\text{O}$ | $\text{CH}_4(g) + 2\text{O}_2(g) \rightarrow \text{CO}_2(g) + 2\text{H}_2\text{O}(g)$ | Fuel burns rapidly with $\text{O}_2(g)$, releasing heat/light. *(Limited $\text{O}_2$ causes dangerous **incomplete combustion** producing toxic $\text{CO}$ gas!)* |
| 6 | **Acid–Base Neutralization** | $\text{HA} + \text{BOH} \rightarrow \text{BA} + \text{H}_2\text{O}$ | $\text{HCl}(aq) + \text{NaOH}(aq) \rightarrow \text{NaCl}(aq) + \text{H}_2\text{O}(l)$ | Special double replacement where an acid ($\text{H}^+$) and base ($\text{OH}^-$) produce an ionic **salt** and liquid **water**! |

#### Using Your Cheat Sheets to Predict Single & Double Replacement

- **Single Replacement & the Activity Series:** Think of the **Metal Activity Series** (Section C of [Chemistry Cheat Sheets](../reference/chemistry-cheat-sheets.md)) as a "reactivity ladder." A **higher** metal can kick a **lower** metal ion out of its compound—but a lower metal cannot kick out a higher one!
  - Will iron replace copper in $\text{CuSO}_4(aq)$? Check the ladder: $\text{Fe}$ is **above** $\text{Cu}$, so **YES!** $\text{Fe}(s) + \text{CuSO}_4(aq) \rightarrow \text{FeSO}_4(aq) + \text{Cu}(s)$.
  - Will silver replace copper in $\text{CuSO}_4(aq)$? Check the ladder: $\text{Ag}$ is **below** $\text{Cu}$, so **No Reaction (NR)**!
  - Same idea for halogens: $\text{F}_2 > \text{Cl}_2 > \text{Br}_2 > \text{I}_2$.
- **Double Replacement & Solubility Rules:** Swap the positive cations between the two compounds, build valid neutral formulas using their charges (do NOT blindly copy subscripts like the `2` in $\text{Cl}_2$ unless charges require it!), and check the **Solubility Rules** in [Chemistry Cheat Sheets](../reference/chemistry-cheat-sheets.md). If one product is **insoluble**, mark it `(s)`—it crashes out of solution as a cloudy solid called a **precipitate**! If *both* products stay `(aq)` (and no water or gas forms), nothing actually reacted—every ion just keeps swimming freely!

### 2.5 Complete Ionic & Net Ionic Equations (Spotting the Spectators!)

When an ionic compound like $\text{NaCl}(aq)$ dissolves in water, the $\text{Na}^+$ and $\text{Cl}^-$ ions do not stay glued together—water pulls them apart so they swim independently. A **molecular equation** hides this reality by writing compounds together; ionic equations zoom in on what actually happens!

1. **Molecular Equation:** Shows complete neutral formulas with states `(s)`, `(l)`, `(g)`, `(aq)`.
2. **Complete Ionic Equation:** Split **ONLY strong soluble electrolytes marked `(aq)`** (soluble ionic salts, strong acids like $\text{HCl}$, $\text{HNO}_3$, $\text{H}_2\text{SO}_4$, and strong bases like $\text{NaOH}$, $\text{KOH}$) into their separate aqueous ions. **NEVER split solids `(s)`, pure liquids `(l)`, or gases `(g)`!**
3. **Net Ionic Equation:** Cross out **spectator ions**—ions that appear *identical* on both sides of the arrow. Like fans sitting in stadium bleachers watching a basketball game, spectator ions are present in the beaker, but they don't participate in the actual chemical change!

**Crucial check:** A true net ionic equation must balance **both atoms AND total electric charge** on left and right!

### 2.6 Five Visual Clues of a Chemical Reaction

In the lab, how can you tell a chemical reaction is probably happening before running chemical tests? Watch for five classic clues:

1. **Gas formation** (fizzing, bubbling, or smoke when no heat is boiling a liquid—like baking soda + vinegar making $\text{CO}_2$).
2. **Precipitate formation** (two crystal-clear liquids suddenly turn cloudy or drop colorful solid crystals).
3. **Unexpected color change** (a clear solution turning bright pink, or shiny gray iron turning crumbly red-brown rust).
4. **Energy change** (getting noticeably hotter or colder on its own, or glowing like a glow stick or firework).
5. **New odor** (like bread baking or milk souring).

*Important scientist note:* These five clues are **strong hints, not 100% proof**! Boiling water makes bubbles (physical state change), and mixing blue and yellow food coloring turns green (physical mixing). True proof of a chemical reaction is always the formation of **new substances with new chemical formulas**.

---

## 3. Gentle Math & Worked Examples

### Worked Example 1: Balancing with Polyatomic Ion Chunks

**Problem:** Water-treatment plants sometimes react aqueous aluminum sulfate with aqueous sodium hydroxide to create sticky aluminum hydroxide flocs that trap dirt particles. Balance the equation:
$$\text{Al}_2(\text{SO}_4)_3(aq) + \text{NaOH}(aq) \rightarrow \text{Al(OH)}_3(s) + \text{Na}_2\text{SO}_4(aq)$$

**Step 1 — Spot intact polyatomic chunks:**
Notice that sulfate ($\text{SO}_4^{2-}$) and hydroxide ($\text{OH}^-$) stay completely intact on both sides! Let's count four items: $\text{Al}$, $\text{SO}_4$, $\text{Na}$, and $\text{OH}$.

**Step 2 — Start with the most complex formula, $\text{Al}_2(\text{SO}_4)_3$ (keep coefficient $1$ for now):**
- Left has **$2\text{ Al}$** $\rightarrow$ put **$2$** in front of $\text{Al(OH)}_3$:
  $$\text{Al}_2(\text{SO}_4)_3(aq) + \text{NaOH}(aq) \rightarrow 2\text{Al(OH)}_3(s) + \text{Na}_2\text{SO}_4(aq)$$
- Left has **$3\text{ SO}_4$** chunks $\rightarrow$ put **$3$** in front of $\text{Na}_2\text{SO}_4$:
  $$\text{Al}_2(\text{SO}_4)_3(aq) + \text{NaOH}(aq) \rightarrow 2\text{Al(OH)}_3(s) + 3\text{Na}_2\text{SO}_4(aq)$$

**Step 3 — Balance the remaining ions ($\text{Na}$ and $\text{OH}$):**
- Right now has $3 \times 2 = \mathbf{6\text{ Na}}$ and $2 \times 3 = \mathbf{6\text{ OH}}$!
- Put **$6$** in front of $\text{NaOH}$:
  $$\mathbf{\text{Al}_2(\text{SO}_4)_3(aq) + 6\text{NaOH}(aq) \rightarrow 2\text{Al(OH)}_3(s) + 3\text{Na}_2\text{SO}_4(aq)}$$

**Step 4 — Final atom ledger check:**

| Element / Chunk | Left Side | Right Side | Balanced? |
|:---|:---:|:---:|:---:|
| $\text{Al}$ | $2$ | $2$ | Yes |
| $\text{SO}_4$ | $3$ | $3$ | Yes |
| $\text{Na}$ | $6$ | $3 \times 2 = 6$ | Yes |
| $\text{OH}$ | $6$ | $2 \times 3 = 6$ | Yes |

Lowest whole-number ratio ($1:6:2:3$). Done in 30 seconds without ever splitting an oxygen atom!

---

### Worked Example 2: Balancing Combustion Using the Fraction Trick

**Problem:** Balance the complete combustion of butane gas ($\text{C}_4\text{H}_{10}$), the fuel inside pocket lighters:
$$\text{C}_4\text{H}_{10}(g) + \text{O}_2(g) \rightarrow \text{CO}_2(g) + \text{H}_2\text{O}(g)$$

**Step 1 — Balance Carbon (C) first:**
Left has $4\text{ C}$ $\rightarrow$ put **$4$** in front of $\text{CO}_2$:
$$\text{C}_4\text{H}_{10}(g) + \text{O}_2(g) \rightarrow 4\text{CO}_2(g) + \text{H}_2\text{O}(g)$$

**Step 2 — Balance Hydrogen (H) second:**
Left has $10\text{ H}$, and each $\text{H}_2\text{O}$ holds $2\text{ H}$ $\rightarrow$ put **$5$** in front of $\text{H}_2\text{O}$:
$$\text{C}_4\text{H}_{10}(g) + \text{O}_2(g) \rightarrow 4\text{CO}_2(g) + 5\text{H}_2\text{O}(g)$$

**Step 3 — Balance Oxygen (O) last:**
Count total O atoms on the right: $(4 \times 2) + (5 \times 1) = 8 + 5 = \mathbf{13\text{ O atoms}}$.
Because oxygen arrives in pairs ($\text{O}_2$), we need $\frac{13}{2}$ molecules of $\text{O}_2$:
$$\text{C}_4\text{H}_{10}(g) + \frac{13}{2}\text{O}_2(g) \rightarrow 4\text{CO}_2(g) + 5\text{H}_2\text{O}(g)$$

**Step 4 — Multiply every coefficient by $2$ to clear the fraction:**
$$\mathbf{2\text{C}_4\text{H}_{10}(g) + 13\text{O}_2(g) \rightarrow 8\text{CO}_2(g) + 10\text{H}_2\text{O}(g)}$$

**Step 5 — Final check:**
- **C:** $2 \times 4 = 8$ left; $8 \times 1 = 8$ right.
- **H:** $2 \times 10 = 20$ left; $10 \times 2 = 20$ right.
- **O:** $13 \times 2 = 26$ left; $(8 \times 2) + (10 \times 1) = 16 + 10 = 26$ right. Perfect!

---

### Worked Example 3: "Golden Rain" — Predicting Products & Net Ionic Equation

**Problem:** In a famous chemistry demonstration called "Golden Rain," two clear colorless solutions—lead(II) nitrate, $\text{Pb(NO}_3)_2(aq)$, and potassium iodide, $\text{KI}(aq)$—are mixed, instantly creating shimmering golden-yellow crystals. Write the balanced **molecular**, **complete ionic**, and **net ionic** equations.

**Step 1 — Identify ions and swap partners (Double Replacement):**
- Reactant ions: $\text{Pb}^{2+}$, $\text{NO}_3^-$, $\text{K}^+$, and $\text{I}^-$.
- Swap partners and balance charges for each new formula:
  - $\text{Pb}^{2+}$ with $\text{I}^-$ $\rightarrow$ **$\text{PbI}_2$** (needs two $-1$ iodides to balance $+2$ lead).
  - $\text{K}^+$ with $\text{NO}_3^-$ $\rightarrow$ **$\text{KNO}_3$** ($+1$ and $-1$ balance $1:1$).

**Step 2 — Check Solubility Rules ([Chemistry Cheat Sheets](../reference/chemistry-cheat-sheets.md)):**
- $\text{KNO}_3$: Group 1 metal ($\text{K}^+$) AND nitrate ($\text{NO}_3^-$) $\rightarrow$ always **soluble `(aq)`**.
- $\text{PbI}_2$: Halides ($\text{Cl}^-, \text{Br}^-, \text{I}^-$) are usually soluble, **EXCEPT** with $\text{Ag}^+, \text{Pb}^{2+}, \text{Hg}_2^{2+}$ $\rightarrow$ **insoluble precipitate `(s)`**! That's the golden crystal!

**Step 3 — Balance the molecular equation:**
$$\mathbf{\text{Pb(NO}_3)_2(aq) + 2\text{KI}(aq) \rightarrow \text{PbI}_2(s) + 2\text{KNO}_3(aq)}$$
*(Check: $1\text{ Pb}$, $2\text{ NO}_3$, $2\text{ K}$, $2\text{ I}$ on both sides.)*

**Step 4 — Write the complete ionic equation (split all `(aq)` ionic salts, keep `(s)` intact!):**
Notice how subscripts on separate ions become **coefficients**: $\text{Pb(NO}_3)_2$ breaks into $1\text{ Pb}^{2+}$ and **$2\text{ NO}_3^-$** (NOT $(\text{NO}_3)_2^{2-}$!).
$$\text{Pb}^{2+}(aq) + 2\text{NO}_3^-(aq) + 2\text{K}^+(aq) + 2\text{I}^-(aq) \rightarrow \text{PbI}_2(s) + 2\text{K}^+(aq) + 2\text{NO}_3^-(aq)$$

**Step 5 — Cancel spectator ions ($2\text{K}^+(aq)$ and $2\text{NO}_3^-(aq)$) for the net ionic equation:**
$$\mathbf{\text{Pb}^{2+}(aq) + 2\text{I}^-(aq) \rightarrow \text{PbI}_2(s)}$$

**Final Charge & Atom Check:**
- Atoms: $1\text{ Pb}$, $2\text{ I}$ on left $\rightarrow$ $1\text{ Pb}$, $2\text{ I}$ on right.
- Total charge: $(+2) + 2(-1) = 0$ on left $\rightarrow$ $0$ on right. Balanced in atoms AND charge!

---

## 4. Watch Out! Common Traps

1. **Trap: Changing subscripts to make an equation balance.**
   - *Reality:* Changing $\text{H}_2\text{O}$ to $\text{H}_2\text{O}_2$ or $\text{O}_2$ to $\text{O}_3$ (ozone) invents a totally different reaction! You may ONLY change coefficients out front.
2. **Trap: Blindly carrying subscripts across the arrow in replacement reactions.**
   - *Reality:* In $\text{Mg}(s) + \text{HCl}(aq) \rightarrow \text{MgCl}_2(aq) + \text{H}_2(g)$, why is there a `2` in $\text{MgCl}_2$ when $\text{HCl}$ only had one $\text{Cl}$? Because magnesium forms $\text{Mg}^{2+}$ and chloride is $\text{Cl}^-$, so a neutral formula MUST be $\text{MgCl}_2$! Always build product formulas from **ion charges** (and remember the **7 diatomic elements**: $\text{H}_2, \text{N}_2, \text{O}_2, \text{F}_2, \text{Cl}_2, \text{Br}_2, \text{I}_2$—mnemonic **"HOFBrINCl"**!), then balance with coefficients afterward.
3. **Trap: Splitting solids `(s)`, liquids `(l)`, or gases `(g)` in a complete ionic equation.**
   - *Reality:* Only dissolved **strong electrolytes `(aq)`** break into separated ions. Liquid water $\text{H}_2\text{O}(l)$, solid precipitates like $\text{AgCl}(s)$, and gases like $\text{CO}_2(g)$ stay written together as neutral formulas!
4. **Trap: Thinking every single-replacement or double-replacement mixture actually reacts.**
   - *Reality:* Always check your two referees! If a lone metal is *below* the ion's metal on the Activity Series, or if both swapped double-replacement products stay soluble `(aq)` (with no water or gas formed), the honest answer is **No Reaction**.

---

## 5. Quick Summary Cheat Card

| Skill | Golden Rule | Quick Check |
|:---|:---|:---|
| **Balancing** | Change **coefficients only**—NEVER subscripts! | Start complex $\rightarrow$ polyatomic chunks $\rightarrow$ H & O last $\rightarrow$ clear fractions |
| **Diatomic 7** | Free elements that travel in pairs: $\text{H}_2, \text{N}_2, \text{O}_2, \text{F}_2, \text{Cl}_2, \text{Br}_2, \text{I}_2$ | Remember **HOFBrINCl** (or "Have No Fear Of Ice Cold Beverage") |
| **6 Reaction Types** | Synthesis, Decomposition, Single Repl., Double Repl., Combustion, Acid–Base | Count reactants/products and watch for $\text{O}_2$ or $\text{H}^+/\text{OH}^-$ |
| **Single Replacement** | Higher metal replaces lower metal ion (or $\text{H}^+$ in acid) | Check the **Activity Series** in [Cheat Sheets](../reference/chemistry-cheat-sheets.md) |
| **Precipitation** | Swap cations, build charge-balanced formulas, test solubility | Check **Solubility Rules**; insoluble product gets `(s)` |
| **Net Ionic** | Split `(aq)` strong electrolytes, keep `(s)/(l)/(g)` whole, drop spectators | Must balance **both atoms AND total charge**! |

---

## 6. Check Yourself

Grab your [Chemistry Cheat Sheets](../reference/chemistry-cheat-sheets.md) for the Activity Series and Solubility Rules, and solve all 6 problems before peeking!

1. **Conceptual (Subscripts vs. Coefficients):** To balance the reaction of hydrogen gas and oxygen gas forming liquid water, a student writes:
   $$\text{H}_2(g) + \text{O}_2(g) \rightarrow \text{H}_2\text{O}_2(l)$$
   Every element matches ($2\text{ H}$ and $2\text{ O}$ on each side). Explain what is wrong with this equation, and write the correct balanced equation for making water.
2. **Balancing & Classifying:** Balance each equation and name its reaction type:
   - (a) $\text{Fe}(s) + \text{O}_2(g) \rightarrow \text{Fe}_2\text{O}_3(s)$
   - (b) $\text{KClO}_3(s) \xrightarrow{\Delta} \text{KCl}(s) + \text{O}_2(g)$
   - (c) $\text{C}_3\text{H}_8(g) + \text{O}_2(g) \rightarrow \text{CO}_2(g) + \text{H}_2\text{O}(g)$
3. **Polyatomic Ion Balancing:** Balance this acid–base neutralization reaction by keeping the phosphate ion ($\text{PO}_4^{3-}$) intact:
   $$\text{H}_3\text{PO}_4(aq) + \text{Ca(OH)}_2(aq) \rightarrow \text{Ca}_3(\text{PO}_4)_2(s) + \text{H}_2\text{O}(l)$$
4. **Single Replacement Predictor:** Use the Metal Activity Series to predict whether each reaction occurs. If it does, write the balanced equation with states; if not, write **No Reaction** and explain why:
   - (a) $\text{Zn}(s) + \text{CuSO}_4(aq) \rightarrow \text{?}$
   - (b) $\text{Cu}(s) + \text{HCl}(aq) \rightarrow \text{?}$
5. **Precipitation & Net Ionic Equation:** You mix aqueous silver nitrate, $\text{AgNO}_3(aq)$, with aqueous sodium chloride, $\text{NaCl}(aq)$, forming a snowy white precipitate.
   - (a) Write the balanced **molecular equation** with states `(aq)` and `(s)`.
   - (b) Write the **complete ionic equation** and list the **spectator ions**.
   - (c) Write the **net ionic equation** and verify both atom and charge balance.
6. **Stretch (Oxygen-Containing Combustion & Universal Neutralization):**
   - (a) Balance the complete combustion of ethanol (fuel alcohol):
     $$\text{C}_2\text{H}_5\text{OH}(l) + \text{O}_2(g) \rightarrow \text{CO}_2(g) + \text{H}_2\text{O}(g)$$
     *(Hint: Do not forget the 1 oxygen atom already inside $\text{C}_2\text{H}_5\text{OH}$!)*
   - (b) Write the balanced molecular, complete ionic, and net ionic equations for mixing strong acid $\text{HCl}(aq)$ with strong base $\text{NaOH}(aq)$. What is special about that net ionic equation?

---

## 7. Step-by-Step Solutions

<details>
<summary>Click to reveal step-by-step solutions</summary>

### Problem 1
- **What is wrong:** The student changed a **subscript** on water from $\text{H}_2\text{O}$ to $\text{H}_2\text{O}_2$. That turned water into **hydrogen peroxide**—a completely different chemical compound!
- **Correct balanced equation (using coefficients only):**
  $$2\text{H}_2(g) + \text{O}_2(g) \rightarrow 2\text{H}_2\text{O}(l)$$
  *(Check: $4\text{ H}$ and $2\text{ O}$ on both sides.)*

### Problem 2
- **(a) Synthesis:**
  $$4\text{Fe}(s) + 3\text{O}_2(g) \rightarrow 2\text{Fe}_2\text{O}_3(s)$$
  *(Start with O: LCM of $2$ and $3$ is $6$, so $3\text{O}_2$ and $2\text{Fe}_2\text{O}_3$; then $4\text{Fe}$. Check: $4\text{ Fe}$, $6\text{ O}$ both sides.)*
- **(b) Decomposition:**
  $$2\text{KClO}_3(s) \xrightarrow{\Delta} 2\text{KCl}(s) + 3\text{O}_2(g)$$
  *(Balance O using LCM of $3$ and $2$ = $6$: $2\text{KClO}_3$ and $3\text{O}_2$; then $2\text{KCl}$. Check: $2\text{ K}$, $2\text{ Cl}$, $6\text{ O}$ both sides.)*
- **(c) Combustion (propane):**
  $$\text{C}_3\text{H}_8(g) + 5\text{O}_2(g) \rightarrow 3\text{CO}_2(g) + 4\text{H}_2\text{O}(g)$$
  *(Balance C $\rightarrow 3\text{CO}_2$, H $\rightarrow 4\text{H}_2\text{O}$; right has $3(2)+4(1)=10\text{ O}$ $\rightarrow 5\text{O}_2$. Check: $3\text{ C}$, $8\text{ H}$, $10\text{ O}$ both sides.)*

### Problem 3
Start with the most complex formula, $\text{Ca}_3(\text{PO}_4)_2$:
1. $3\text{ Ca}$ on right $\rightarrow$ put **$3$** in front of $\text{Ca(OH)}_2$.
2. $2\text{ PO}_4$ chunks on right $\rightarrow$ put **$2$** in front of $\text{H}_3\text{PO}_4$.
3. Count $\text{H}^+$ and $\text{OH}^-$ combining to make $\text{H}_2\text{O}$: $2(3) = 6\text{ H}$ from the acid plus $3(2) = 6\text{ OH}$ from the base make **$6\text{ H}_2\text{O}$**!
$$2\text{H}_3\text{PO}_4(aq) + 3\text{Ca(OH)}_2(aq) \rightarrow \text{Ca}_3(\text{PO}_4)_2(s) + 6\text{H}_2\text{O}(l)$$
*(Check: $12\text{ H}$, $2\text{ P}$, $14\text{ O}$, $3\text{ Ca}$ on both sides!)*

### Problem 4
- **(a) Reaction OCCURS!** Zinc ($\text{Zn}$) sits **above** copper ($\text{Cu}$) on the Metal Activity Series, so zinc displaces $\text{Cu}^{2+}$ (making $\text{ZnSO}_4(aq)$, since $\text{Zn}^{2+}$ and $\text{SO}_4^{2-}$ balance $1:1$ and sulfates are soluble with zinc):
  $$\text{Zn}(s) + \text{CuSO}_4(aq) \rightarrow \text{ZnSO}_4(aq) + \text{Cu}(s)$$
  *(Already balanced! $1\text{ Zn}$, $1\text{ Cu}$, $1\text{ SO}_4$ on both sides.)*
- **(b) No Reaction (NR)!** Copper ($\text{Cu}$) sits **below** hydrogen ($\text{H}_2$) on the Metal Activity Series, so copper cannot displace $\text{H}^+$ ions from hydrochloric acid.

### Problem 5
- **(a) Molecular equation:** Swapping partners gives $\text{AgCl}$ and $\text{NaNO}_3$. By Solubility Rules, $\text{NaNO}_3$ is `(aq)` (Group 1 + nitrate) and $\text{AgCl}$ is `(s)` (halides are insoluble with $\text{Ag}^+$):
  $$\text{AgNO}_3(aq) + \text{NaCl}(aq) \rightarrow \text{AgCl}(s) + \text{NaNO}_3(aq)$$
- **(b) Complete ionic equation:**
  $$\text{Ag}^+(aq) + \text{NO}_3^-(aq) + \text{Na}^+(aq) + \text{Cl}^-(aq) \rightarrow \text{AgCl}(s) + \text{Na}^+(aq) + \text{NO}_3^-(aq)$$
  **Spectator ions:** $\text{Na}^+(aq)$ and $\text{NO}_3^-(aq)$.
- **(c) Net ionic equation:**
  $$\text{Ag}^+(aq) + \text{Cl}^-(aq) \rightarrow \text{AgCl}(s)$$
  *(Check: $1\text{ Ag}$, $1\text{ Cl}$ on both sides; charge is $(+1)+(-1)=0$ on left and $0$ on right.)*

### Problem 6
- **(a) Combustion of ethanol:**
  1. Balance C: $2\text{ C}$ on left $\rightarrow$ $2\text{CO}_2$.
  2. Balance H: $5 + 1 = 6\text{ H}$ on left $\rightarrow$ $3\text{H}_2\text{O}$.
  3. Balance O: Right side has $2(2) + 3(1) = 7\text{ O}$ atoms. Ethanol ALREADY supplies **$1\text{ O}$**, so $\text{O}_2$ only needs to supply $7 - 1 = 6\text{ O}$ atoms $\rightarrow$ **$3\text{O}_2$**!
  $$\text{C}_2\text{H}_5\text{OH}(l) + 3\text{O}_2(g) \rightarrow 2\text{CO}_2(g) + 3\text{H}_2\text{O}(g)$$
  *(Check: $2\text{ C}$, $6\text{ H}$, $7\text{ O}$ on both sides!)*
- **(b) Strong acid + strong base:**
  - Molecular: $\text{HCl}(aq) + \text{NaOH}(aq) \rightarrow \text{NaCl}(aq) + \text{H}_2\text{O}(l)$
  - Complete ionic: $\text{H}^+(aq) + \text{Cl}^-(aq) + \text{Na}^+(aq) + \text{OH}^-(aq) \rightarrow \text{Na}^+(aq) + \text{Cl}^-(aq) + \text{H}_2\text{O}(l)$
  - Net ionic (dropping spectators $\text{Na}^+$ and $\text{Cl}^-$):
    $$\text{H}^+(aq) + \text{OH}^-(aq) \rightarrow \text{H}_2\text{O}(l)$$
  - **Why it is special:** Every single strong acid–strong base neutralization boils down to this exact same reaction—protons combining with hydroxide ions to make pure liquid water!

</details>

---

## Bridge to the Next Chapter

You now know how to count atoms with **moles** ([Chapter 9](ch09-the-mole-and-counting-atoms.md)) and how to write balanced atomic **recipes** ([Chapter 10](ch10-chemical-equations-and-reaction-types.md)).

Next comes the payoff where both superpowers fuse together! In [Chapter 11: Stoichiometry & Solutions](ch11-stoichiometry-and-solutions.md), you will calculate **exact amounts** of products a reaction can make, discover which ingredient runs out first (the limiting reactant), measure how concentrated dissolved solutions are with **molarity**, and learn why sprinkling salt melts icy sidewalks.
