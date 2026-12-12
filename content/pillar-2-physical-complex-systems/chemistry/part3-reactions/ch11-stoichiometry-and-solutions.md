# Chapter 11: Stoichiometry & Solutions

> **Big Idea in One Sentence:** Balanced chemical equations act as exact **mole recipes** that let you predict how much product a reaction can make—whether the ingredients are weighed on a scale or dissolved inside a liquid solution.
>
> **Prerequisites:** Intermolecular forces ([Ch 8](../part2-bonding/ch08-intermolecular-forces-and-phases.md)), the mole and molar mass ([Ch 9](ch09-the-mole-and-counting-atoms.md)), balanced chemical equations ([Ch 10](ch10-chemical-equations-and-reaction-types.md)), and dimensional analysis ([Math Survival Kit](../reference/math-survival-kit.md)).

---

## 1. The Everyday Hook

Suppose you are running a backyard grilled-cheese stand with one strict recipe:

$$2\text{ slices of bread} + 1\text{ slice of cheese} \rightarrow 1\text{ grilled-cheese sandwich}$$

You open your cooler and find **$10$ slices of bread** and **$3$ slices of cheese**. How many full sandwiches can you make? Just **$3$**—because the cheese runs out first, leaving **$4$ slices of bread** sitting unused on the counter!

Congratulations: you just performed **limiting-reactant stoichiometry**! That intimidating Greek word—*stoichiometry* (*stoicheion* = element, *metron* = measure)—is simply the kitchen math of chemistry. Instead of counting bread and cheese slices, chemists use balanced equations to count **moles**, whether ingredients are solid powders on a scale or ions swimming in water.

---

## 2. Step-by-Step Story

### 2.1 Stoichiometry: Coefficients Are Mole Ratios (Never Gram Ratios!)

Look at the balanced equation for synthesizing ammonia:

$$\text{N}_2(g) + 3\text{H}_2(g) \rightarrow 2\text{NH}_3(g)$$

Those front coefficients ($1 : 3 : 2$) tell you the exact **mole ratio** between every pair of substances:
- $1\text{ mol }\text{N}_2$ reacts with $3\text{ mol }\text{H}_2$
- $1\text{ mol }\text{N}_2$ produces $2\text{ mol }\text{NH}_3$
- $3\text{ mol }\text{H}_2$ produces $2\text{ mol }\text{NH}_3$

You can write any of these as a **mole-ratio conversion bridge**, such as $\frac{2\text{ mol NH}_3}{3\text{ mol H}_2}$. Notice that $1\text{ g}$ of $\text{N}_2$ does **NOT** react with $3\text{ g}$ of $\text{H}_2$, because nitrogen and hydrogen molecules have totally different molar masses!

### 2.2 The 4-Step Stoichiometry Roadmap

To jump from the mass of one chemical (**Substance A**) to the mass of any other chemical (**Substance B**) in the same reaction, you MUST cross the **Mole Ratio Bridge**:

```text
  +-------------+      ÷ Molar Mass A      +-------------+
  |  Grams of A | -----------------------> |  Moles of A |
  +-------------+                          +-------------+
                                                  |
                                                  |  × Mole Ratio
                                                  |    (coeff B / coeff A)
                                                  v
  +-------------+      × Molar Mass B      +-------------+
  |  Grams of B | <----------------------- |  Moles of B |
  +-------------+                          +-------------+
```

Here is the same master route (including gas volume and solution molarity entry ramps!) in one unified chart:

```mermaid
flowchart LR
    GA["Grams A"] -- "÷ Molar Mass A" --> MA["Moles A"]
    VA["Solution A (L, M)"] -- "× Molarity A" --> MA
    MA -- "× (coeff B / coeff A)" --> MB["Moles B"]
    MB -- "× Molar Mass B" --> GB["Grams B"]
    MB -- "÷ Molarity B" --> VB["Solution B (L)"]
    MB -- "× 22.4 L/mol (gas STP)" --> GasB["Gas B (L at STP)"]
```

**Notice the golden pattern:** No matter what unit you start with (grams, liters of gas at STP, or milliliters of solution), **convert to Moles of A first**, cross the **Mole Ratio Bridge** to **Moles of B**, and then convert to whatever unit the question wants!

### 2.3 Limiting Reactant, Excess Reactant & Percent Yield

In real labs, you almost never mix reactants in the *exact* stoichiometric ratio—one ingredient runs out first!

- **Limiting Reactant (LR):** The reactant that gets completely used up first. It **controls** the maximum amount of product you can make (like the $3$ slices of cheese in our grilled-cheese stand).
- **Excess Reactant (ER):** The reactant with leftovers remaining after the reaction stops (like the $4$ extra slices of bread).

**Foolproof Method to Find the Limiting Reactant:**
1. Convert the starting amount of **each** reactant into moles.
2. Calculate how many **moles of product** each reactant *could* make on its own.
3. Whichever reactant produces the **smaller** amount of product is the **limiting reactant**—and that smaller number IS the maximum product you can make!
4. To find leftover excess reactant: start from the limiting reactant's moles, use the mole ratio to find how much excess reactant was actually **consumed**, and subtract **consumed** from **starting amount**.

> **Where the Grilled-Cheese Analogy Breaks Down:** When you run out of cheese, leftover bread slices sit neatly separated on the cutting board. Inside a chemical flask, leftover excess reactant stays physically mixed right in with the products (so chemical engineers have to filter, distill, or crystallize to purify the product!), and in reversible reactions ([Ch 14](../part4-physical/ch14-chemical-equilibrium.md)) the reaction can even reach a standstill *before* the limiting reactant completely hits zero.

#### Theoretical, Actual & Percent Yield

Even when your limiting-reactant math says you should make $34.0\text{ g}$ of product, the real lab scale almost always reads slightly less! Why? Tiny droplets stick to glassware during transfers, side reactions steal a few percent of reactant, or the reaction stops short of $100\%$ completion.

- **Theoretical Yield:** The maximum amount of product predicted by stoichiometry (from the limiting reactant).
- **Actual Yield:** The amount of pure product you *actually* weigh in the lab.
- **Percent Yield:** Your reaction's real-world batting average:

$$\%\text{ yield} = \frac{\text{actual yield}}{\text{theoretical yield}} \times 100\%$$

*(Tip: A percent yield above $100\%$ does NOT mean you broke Conservation of Mass—it almost always means your collected sample is still wet with water or contaminated with impurities!)*

### 2.4 How Solutions Form: "Like Dissolves Like"

Most chemistry in labs and living bodies does not happen between dry powders—it happens inside **solutions** (homogeneous mixtures). Every solution has two parts:
- **Solute:** The substance being dissolved (usually the smaller amount—like salt or sugar).
- **Solvent:** The substance doing the dissolving (usually the larger amount—most often water, making an **aqueous** solution `(aq)`).

**Why does salt dissolve effortlessly in water while oil floats stubbornly on top?** Remember intermolecular forces from [Chapter 8](../part2-bonding/ch08-intermolecular-forces-and-phases.md)!

Water molecules are strongly **polar** (negative $\delta^-$ oxygen end, positive $\delta^+$ hydrogen ends). When table salt ($\text{NaCl}$) enters water, the oxygen ends of water swarm around $\text{Na}^+$ ions while the hydrogen ends swarm around $\text{Cl}^-$ ions—a tug-of-war powered by strong **ion–dipole forces** called **hydration**:

```text
         Hydrating a Cation (Na+)                     Hydrating an Anion (Cl-)

               H(δ+)   H(δ+)                                   O(δ-)
                  \     /                                     /     \
                   O(δ-)                                   H(δ+)   H(δ+)
                     :                                          :
   H(δ+)             v             H(δ+)    H(δ+)               v               H(δ+)
     \            +-----+            /        \              +-----+              /
      O(δ-) ···>  | Na+ |  <··· O(δ-)         O(δ-)-H(δ+) ·> | Cl- | <· H(δ+)-O(δ-)
     /            +-----+            \                       +-----+
   H(δ+)             ^             H(δ+)                        ^
                     :                                          :
                   O(δ-)                                   H(δ+)   H(δ+)
                  /     \                                     \     /
               H(δ+)   H(δ+)                                   O(δ-)

   Negative O(δ-) ends face positive Na+      Positive H(δ+) ends face negative Cl-
```

That gives us the famous rule **"like dissolves like"**:
- **Polar solvents** (like water) dissolve **polar molecules** (sugar, ethanol) and many **ionic compounds** ($\text{NaCl}$), because strong new dipole–dipole, H-bond, or ion–dipole attractions replace the old attractions.
- **Nonpolar solvents** (like hexane or cooking oil) dissolve **nonpolar solutes** (wax, grease, paint). Water refuses to mix with oil not because water "hates" oil, but because water molecules cling so tightly to *each other* via hydrogen bonds that they squeeze nonpolar oil molecules out!

### 2.5 Electrolytes, Saturation & Solubility Curves

#### Electrolytes vs. Nonelectrolytes
Dissolved substances behave very differently toward electricity depending on whether they release free-moving **ions**:

| Type | What Happens in Water | Conducts Electricity? | Examples |
|:---|:---|:---:|:---|
| **Strong Electrolyte** | Splits $\approx 100\%$ into free ions | **Brightly** (strong) | Soluble salts ($\text{NaCl}$), strong acids ($\text{HCl}$), strong bases ($\text{NaOH}$) |
| **Weak Electrolyte** | Only a small fraction splits into ions | **Dimly** (weak) | Vinegar (acetic acid, $\text{CH}_3\text{COOH}$), ammonia ($\text{NH}_3$) |
| **Nonelectrolyte** | Dissolves as intact neutral molecules (zero ions!) | **No** | Table sugar ($\text{C}_{12}\text{H}_{22}\text{O}_{11}$), ethanol, rubbing alcohol |

#### Saturation & Temperature/Pressure Effects
Keep stirring sugar into iced tea and eventually extra crystals pile up at the bottom. At a given temperature:
- **Unsaturated:** Holds *less* solute than the maximum; more dissolves if added.
- **Saturated:** Holds the exact maximum solute at equilibrium (rate of dissolving = rate of crystallizing).
- **Supersaturated:** Temporarily holds *more* than the normal limit (made by saturating hot water and cooling gently—drop in one seed crystal and dazzling rock candy or hand-warmer crystals shoot out instantly!).

Watch how **temperature** and **pressure** affect solubility differently for **solids** versus **gases**:

| Factor | Effect on Most **Solid** Solutes in Water | Effect on **Gas** Solutes in Water (e.g., $\text{CO}_2$ in soda) |
|:---|:---|:---|
| **Higher Temperature** | Usually **MORE** soluble (hot tea dissolves way more sugar than iced tea) | **LESS** soluble! Faster gas molecules escape the liquid (warm soda goes flat fast; warm lakes hold less dissolved $\text{O}_2$ for fish!) |
| **Higher Pressure** | Almost **no effect** | **MORE** soluble! (**Henry's Law:** $S \propto P$—sealing soda under high $\text{CO}_2$ pressure forces bubbles in; popping the cap drops pressure and bubbles fizz out!) |

### 2.6 Concentration, Molarity & Dilutions

Saying a solution is "salty" isn't precise enough for stoichiometry. Chemists measure exact concentration using **molarity ($M$)**—the number of **moles of solute** per **liter of total solution**:

$$M = \frac{n_{\text{solute}}}{V_{\text{solution (in L)}}} \qquad \text{(units: mol/L, read as "molar")}$$

Notice the denominator is **total volume of the final solution**, NOT the volume of pure water you poured in! That is why chemists make exact solutions in a **volumetric flask** ([Chemistry Cheat Sheets](../reference/chemistry-cheat-sheets.md)): dissolve the weighed solid in a *little* water first, then add more water carefully **up to the calibration line**.

#### Making Dilutions ($M_1V_1 = M_2V_2$)
When you add pure water to concentrated orange juice (or a lab stock acid), the solution gets weaker—but **the total moles of solute inside never change**! Since $n = M \times V$, moles before dilution ($M_1V_1$) must equal moles after dilution ($M_2V_2$):

$$M_1 V_1 = M_2 V_2$$

Because $V_1$ and $V_2$ sit on opposite sides, you can use **either** $\text{mL}$ or $\text{L}$—as long as both sides match! *(Warning: $M_1V_1 = M_2V_2$ works ONLY for diluting ONE substance—never use it blindly for a chemical reaction with a $2:1$ or $3:1$ mole ratio!)*

### 2.7 Colligative Properties: Why Salt Melts Icy Sidewalks

Some solution properties don't care *what* chemical you dissolved—only **how many dissolved particles** are swimming around! These particle-counting effects are called **colligative properties**:

1. **Freezing-Point Depression ($\Delta T_f = i K_f m$):** Dissolved solute particles physically get in the way of water molecules trying to lock into an orderly ice crystal lattice. Water must get *colder* to freeze!
   - Here $m$ is **molality** ($\frac{\text{moles solute}}{\text{kg solvent}}$), $K_f$ is the solvent's freezing constant ($1.86^\circ\text{C}\cdot\text{kg/mol}$ for water), and **$i$ is the van't Hoff factor**—the number of dissolved particles each formula unit splits into!
   - Sugar ($\text{C}_{12}\text{H}_{22}\text{O}_{11}$, nonelectrolyte): **$i = 1$** particle per molecule.
   - Table salt ($\text{NaCl} \rightarrow \text{Na}^+ + \text{Cl}^-$): ideal **$i = 2$** ions per unit.
   - Calcium chloride ($\text{CaCl}_2 \rightarrow \text{Ca}^{2+} + 2\text{Cl}^-$): ideal **$i = 3$** ions per unit!
   - That's why winter road crews love $\text{CaCl}_2$—mole for mole, it unleashes **3× as many ice-blocking particles** as a nonelectrolyte! *(Note: In real concentrated solutions, opposite ions briefly pair up, so measured $i$ is slightly smaller than the ideal integer.)*
2. **Boiling-Point Elevation ($\Delta T_b = i K_b m$):** Dissolved solute particles crowd the liquid surface, making it harder for solvent molecules to escape as vapor. So the liquid needs a *higher* temperature to boil! (Car radiator antifreeze both prevents winter freezing *and* raises the summer boiling point.)
3. **Osmosis:** When a **semipermeable membrane** (like a living cell membrane) lets tiny water molecules pass through but blocks larger solute particles, water flows naturally from the **more dilute side** (higher free-water concentration) toward the **more concentrated side** to equalize concentrations! That is why wilted lettuce crisps back up in cold fresh water—and why drinking salty ocean water pulls water *out* of your cells and dehydrates you!

---

## 3. Gentle Math & Worked Examples

### Worked Example 1: Limiting Reactant, Leftover Excess & Percent Yield

**Problem:** Ammonia ($\text{NH}_3$) is synthesized by the Haber–Bosch process:
$$\text{N}_2(g) + 3\text{H}_2(g) \rightarrow 2\text{NH}_3(g)$$
A reactor is loaded with **$28.0\text{ g}$ of $\text{N}_2$** and **$8.00\text{ g}$ of $\text{H}_2$**.
(a) Which reactant is the **limiting reactant**?
(b) What is the **theoretical yield** of $\text{NH}_3$ in grams?
(c) How many grams of the **excess reactant** remain left over?
(d) If the lab actually collects **$29.5\text{ g}$ of $\text{NH}_3$**, what is the **percent yield**?

**Step 1 — Calculate molar masses from [Chemistry Cheat Sheets](../reference/chemistry-cheat-sheets.md):**
- $M(\text{N}_2) = 2(14.007) = 28.014\text{ g/mol}$
- $M(\text{H}_2) = 2(1.008) = 2.016\text{ g/mol}$
- $M(\text{NH}_3) = 14.007 + 3(1.008) = 17.031\text{ g/mol}$

**Step 2 — Convert BOTH starting masses to moles:**
$$n_{\text{N}_2} = 28.0\text{ g N}_2 \times \frac{1\text{ mol N}_2}{28.014\text{ g N}_2} = 0.99950\text{ mol N}_2$$
$$n_{\text{H}_2} = 8.00\text{ g H}_2 \times \frac{1\text{ mol H}_2}{2.016\text{ g H}_2} = 3.9683\text{ mol H}_2$$

**Step 3 — Test how many moles of $\text{NH}_3$ each reactant could make (Part a):**
- From $\text{N}_2$: $0.99950\text{ mol N}_2 \times \frac{2\text{ mol NH}_3}{1\text{ mol N}_2} = \mathbf{1.9990\text{ mol NH}_3}$ *(smaller!)*
- From $\text{H}_2$: $3.9683\text{ mol H}_2 \times \frac{2\text{ mol NH}_3}{3\text{ mol H}_2} = 2.6455\text{ mol NH}_3$

Look at that surprise: even though we started with a *larger* mass of $\text{N}_2$ ($28.0\text{ g}$ vs. $8.00\text{ g}$), **$\text{N}_2$ is the limiting reactant** because its molar mass is 14 times bigger!

**Step 4 — Theoretical yield of $\text{NH}_3$ in grams (Part b):**
$$m_{\text{NH}_3} = 1.9990\text{ mol NH}_3 \times \frac{17.031\text{ g NH}_3}{1\text{ mol NH}_3} = 34.045\text{ g} \approx \mathbf{34.0\text{ g NH}_3}$$

**Step 5 — Leftover excess $\text{H}_2$ (Part c):**
First find how much $\text{H}_2$ was *consumed* by our $0.99950\text{ mol}$ of limiting $\text{N}_2$:
$$n_{\text{H}_2\text{ used}} = 0.99950\text{ mol N}_2 \times \frac{3\text{ mol H}_2}{1\text{ mol N}_2} = 2.9985\text{ mol H}_2$$
$$m_{\text{H}_2\text{ used}} = 2.9985\text{ mol H}_2 \times 2.016\text{ g/mol} = 6.045\text{ g H}_2$$
Subtract consumed from starting amount:
$$m_{\text{H}_2\text{ left}} = 8.00\text{ g} - 6.045\text{ g} = 1.955\text{ g} \approx \mathbf{1.96\text{ g H}_2\text{ left over}}$$

*Conservation of Mass check:* Starting mass $= 28.0 + 8.00 = 36.00\text{ g}$. Product + leftover $= 34.045 + 1.955 = 36.000\text{ g}$. Exact!

**Step 6 — Percent yield (Part d):**
$$\%\text{ yield} = \frac{29.5\text{ g}}{34.045\text{ g}} \times 100\% = 86.65\% \approx \mathbf{86.7\%}$$

---

### Worked Example 2: Preparing a Salt Solution & Diluting It

**Problem:**
(a) You dissolve **$29.22\text{ g}$ of $\text{NaCl}$** ($M = 58.440\text{ g/mol}$) in enough water to make **$250.0\text{ mL}$** of total solution. What is its molarity?
(b) Next, you need **$500.0\text{ mL}$ of $0.500\text{ M }\text{NaCl}$** for an osmosis experiment. How many milliliters of your stock solution from Part (a) do you need?

**Part (a) — Molarity:**
1. Convert grams of $\text{NaCl}$ to moles:
   $$n = 29.22\text{ g NaCl} \times \frac{1\text{ mol NaCl}}{58.440\text{ g NaCl}} = 0.5000\text{ mol NaCl}$$
2. Convert solution volume from $\text{mL}$ to **liters**:
   $$V = 250.0\text{ mL} \times \frac{1\text{ L}}{1000\text{ mL}} = 0.2500\text{ L}$$
3. Divide moles by liters:
   $$M_1 = \frac{0.5000\text{ mol}}{0.2500\text{ L}} = \mathbf{2.000\text{ M NaCl}}$$

**Part (b) — Dilution ($M_1V_1 = M_2V_2$):**
- Known: $M_1 = 2.000\text{ M}$, $M_2 = 0.500\text{ M}$, $V_2 = 500.0\text{ mL}$. Find $V_1$:
$$V_1 = \frac{M_2 V_2}{M_1} = \frac{(0.500\text{ M})(500.0\text{ mL})}{2.000\text{ M}} = \mathbf{125\text{ mL}}$$

**Lab action:** Pour **$125\text{ mL}$** of the $2.000\text{ M}$ stock into a $500.0\text{ mL}$ volumetric flask, then carefully add distilled water until the meniscus hits the $500.0\text{ mL}$ mark (adding about $375\text{ mL}$ of water).

---

### Worked Example 3: Solution Stoichiometry (Acid–Base Neutralization)

**Problem:** How many milliliters of **$0.250\text{ M }\text{HCl}(aq)$** are needed to completely neutralize **$40.0\text{ mL}$ of $0.150\text{ M }\text{Ca(OH)}_2(aq)$**?
$$2\text{HCl}(aq) + \text{Ca(OH)}_2(aq) \rightarrow \text{CaCl}_2(aq) + 2\text{H}_2\text{O}(l)$$

**Notice:** Because the mole ratio is **$2:1$**, do **NOT** use $M_1V_1 = M_2V_2$! Follow the Stoichiometry Roadmap instead:

**Step 1 — Convert volume of $\text{Ca(OH)}_2$ to liters and find moles of $\text{Ca(OH)}_2$:**
$$V_{\text{Ca(OH)}_2} = 40.0\text{ mL} = 0.0400\text{ L}$$
$$n_{\text{Ca(OH)}_2} = M \times V = 0.150\frac{\text{mol}}{\text{L}} \times 0.0400\text{ L} = 0.00600\text{ mol Ca(OH)}_2$$

**Step 2 — Cross the Mole Ratio Bridge ($2\text{ mol HCl}$ per $1\text{ mol Ca(OH)}_2$):**
$$n_{\text{HCl}} = 0.00600\text{ mol Ca(OH)}_2 \times \frac{2\text{ mol HCl}}{1\text{ mol Ca(OH)}_2} = 0.0120\text{ mol HCl}$$

**Step 3 — Convert moles of $\text{HCl}$ to volume using its molarity:**
$$V_{\text{HCl}} = \frac{n_{\text{HCl}}}{M_{\text{HCl}}} = \frac{0.0120\text{ mol}}{0.250\text{ mol/L}} = 0.0480\text{ L} = \mathbf{48.0\text{ mL of } 0.250\text{ M HCl}}$$

---

## 4. Watch Out! Common Traps

1. **Trap: Guessing that whichever reactant has fewer grams is the limiting reactant.**
   - *Reality:* Look back at Worked Example 1! $28.0\text{ g}$ of $\text{N}_2$ ran out *before* $8.00\text{ g}$ of $\text{H}_2$. You MUST convert grams to **moles** and compare using the **mole ratio**!
2. **Trap: Using $M_1V_1 = M_2V_2$ for chemical reactions with unequal coefficients.**
   - *Reality:* $M_1V_1 = M_2V_2$ assumes $n_1 = n_2$ (same substance diluted with water). In Worked Example 3, $\text{HCl}$ and $\text{Ca(OH)}_2$ react in a $2:1$ ratio—using $M_1V_1 = M_2V_2$ would give $24.0\text{ mL}$ (off by half!). Always route reactions through moles!
3. **Trap: Forgetting to convert milliliters to liters in $M = n/V$.**
   - *Reality:* Molarity is moles per **LITER**. Dividing $0.50\text{ mol}$ by $250\text{ mL}$ without converting to $0.250\text{ L}$ leaves your answer $1000\times$ too small!
4. **Trap: Assuming $1\text{ mol}$ of every dissolved substance lowers water's freezing point equally.**
   - *Reality:* Ionic electrolytes split into multiple ions! Because colligative properties count **total dissolved particles**, $1.0\text{ mol}$ of $\text{CaCl}_2$ ($3\text{ mol}$ of ions) lowers the freezing point nearly **three times as much** as $1.0\text{ mol}$ of sugar ($1\text{ mol}$ of molecules).

---

## 5. Quick Summary Cheat Card

| Tool / Concept | Key Formula / Rule | Essential Reminder |
|:---|:---|:---|
| **Stoichiometry Path** | $\text{Grams A} \xrightarrow{\div M_A} \text{Mol A} \xrightarrow{\text{ratio}} \text{Mol B} \xrightarrow{\times M_B} \text{Grams B}$ | Coefficients are **mole** ratios, never gram ratios |
| **Limiting Reactant** | Test each reactant $\rightarrow$ smaller product yield wins | Controls theoretical yield; subtract used from initial for leftover excess |
| **Percent Yield** | $\%\text{ yield} = \frac{\text{actual}}{\text{theoretical}} \times 100\%$ | Real yields are normally $<100\%$ |
| **Solutions** | "Like dissolves like"; polar dissolves polar/ionic | Hotter = more solid dissolves, **less** gas dissolves; higher $P$ = more gas |
| **Molarity ($M$)** | $M = \frac{n_{\text{solute}}}{V_{\text{solution (L)}}}$ and $n = M \times V_{\text{L}}$ | Convert $\text{mL} \rightarrow \text{L}$ ($\div 1000$)! |
| **Dilution** | $M_1V_1 = M_2V_2$ | Same solute only! Match volume units on both sides |
| **Colligative Properties** | $\Delta T_f = i K_f m$, $\Delta T_b = i K_b m$, osmosis | Depends on **particle count** ($i$: sugar $= 1$, $\text{NaCl} = 2$, $\text{CaCl}_2 = 3$) |

---

## 6. Check Yourself

Solve all 6 problems on paper using [Chemistry Cheat Sheets](../reference/chemistry-cheat-sheets.md) before checking the solutions!

1. **Conceptual (Solutions & Solubility):**
   - (a) Why does a warm open can of soda go flat much faster than an ice-cold open can of soda?
   - (b) Why does olive oil (nonpolar) refuse to mix with vinegar (mostly polar water), while table salt ($\text{NaCl}$) dissolves rapidly in water?
2. **4-Step Mass-to-Mass Stoichiometry:** Dropping zinc into hydrochloric acid generates hydrogen gas:
   $$\text{Zn}(s) + 2\text{HCl}(aq) \rightarrow \text{ZnCl}_2(aq) + \text{H}_2(g)$$
   If **$13.08\text{ g}$ of $\text{Zn}$** reacts completely with excess $\text{HCl}$, what mass of $\text{H}_2$ gas (in grams) is produced?
3. **Limiting Reactant, Excess Leftover & Percent Yield:** Aluminum metal reacts with oxygen gas to form aluminum oxide:
   $$4\text{Al}(s) + 3\text{O}_2(g) \rightarrow 2\text{Al}_2\text{O}_3(s)$$
   You combine **$10.8\text{ g}$ of $\text{Al}$** with **$16.0\text{ g}$ of $\text{O}_2$**.
   - (a) Identify the limiting reactant and calculate the theoretical yield of $\text{Al}_2\text{O}_3$ in grams.
   - (b) How many grams of the excess reactant remain left over?
   - (c) If you actually collect **$18.4\text{ g}$ of $\text{Al}_2\text{O}_3$**, calculate the percent yield.
4. **Making a Solution of Known Molarity:** You need to prepare **$500.0\text{ mL}$** of **$0.200\text{ M}$** aqueous glucose ($\text{C}_6\text{H}_{12}\text{O}_6$, molar mass $180.156\text{ g/mol}$). How many grams of solid glucose must you weigh out?
5. **Dilution & Lab Safety:** A stock bottle in the lab holds **$6.00\text{ M }\text{HCl}$**. How many milliliters of this stock acid are needed to make **$300.0\text{ mL}$ of $0.500\text{ M }\text{HCl}$**? In what order should you mix the acid and water?
6. **Stretch (Solution Stoichiometry + Colligative Ranking):**
   - (a) What mass (in grams) of solid $\text{AgCl}(s)$ precipitates when **$50.0\text{ mL}$ of $0.200\text{ M }\text{AgNO}_3(aq)$** is mixed with excess $\text{NaCl}(aq)$?
     $$\text{AgNO}_3(aq) + \text{NaCl}(aq) \rightarrow \text{AgCl}(s) + \text{NaNO}_3(aq)$$
   - (b) You dissolve $1.0\text{ mol}$ of table sugar ($\text{C}_{12}\text{H}_{22}\text{O}_{11}$, nonelectrolyte), $1.0\text{ mol}$ of $\text{NaCl}$, and $1.0\text{ mol}$ of $\text{CaCl}_2$ into three separate $1.0\text{ kg}$ buckets of pure water ($K_f = 1.86^\circ\text{C}\cdot\text{kg/mol}$). Using ideal van't Hoff factors, calculate the freezing point of each solution and rank them from **lowest** to **highest** freezing point.

---

## 7. Step-by-Step Solutions

<details>
<summary>Click to reveal step-by-step solutions</summary>

### Problem 1
- **(a)** Gases become **less soluble** in water as temperature rises! In warm soda, dissolved $\text{CO}_2$ molecules have higher kinetic energy and escape into the air much faster than in cold soda.
- **(b)** **"Like dissolves like."** Water is strongly polar and forms powerful ion–dipole hydration shells around $\text{Na}^+$ and $\text{Cl}^-$ ions, pulling the salt lattice apart easily. Nonpolar oil cannot compete with water's strong hydrogen bonds to other water molecules, so the two separate into layers.

### Problem 2
- Molar masses: $M(\text{Zn}) = 65.38\text{ g/mol}$, $M(\text{H}_2) = 2(1.008) = 2.016\text{ g/mol}$.
- Step 1 (grams $\text{Zn} \rightarrow$ moles $\text{Zn}$):
  $$n_{\text{Zn}} = 13.08\text{ g Zn} \times \frac{1\text{ mol Zn}}{65.38\text{ g Zn}} = 0.20006\text{ mol Zn}$$
- Step 2 (mole ratio $1:1$):
  $$n_{\text{H}_2} = 0.20006\text{ mol Zn} \times \frac{1\text{ mol H}_2}{1\text{ mol Zn}} = 0.20006\text{ mol H}_2$$
- Step 3 (moles $\text{H}_2 \rightarrow$ grams $\text{H}_2$):
  $$m_{\text{H}_2} = 0.20006\text{ mol H}_2 \times \frac{2.016\text{ g H}_2}{1\text{ mol H}_2} = 0.4033\text{ g} \approx \mathbf{0.403\text{ g H}_2}$$

### Problem 3
- Molar masses: $M(\text{Al}) = 26.982\text{ g/mol}$, $M(\text{O}_2) = 2(15.999) = 31.998\text{ g/mol}$, $M(\text{Al}_2\text{O}_3) = 2(26.982) + 3(15.999) = 101.961\text{ g/mol}$.
- **(a) Limiting reactant & theoretical yield:**
  - $n_{\text{Al}} = \frac{10.8\text{ g}}{26.982\text{ g/mol}} = 0.40027\text{ mol Al}$ $\rightarrow$ makes $0.40027 \times \frac{2}{4} = \mathbf{0.20013\text{ mol Al}_2\text{O}_3}$ *(smaller!)*
  - $n_{\text{O}_2} = \frac{16.0\text{ g}}{31.998\text{ g/mol}} = 0.50003\text{ mol O}_2$ $\rightarrow$ makes $0.50003 \times \frac{2}{3} = 0.33335\text{ mol Al}_2\text{O}_3$
  - **Limiting reactant:** **$\text{Al}$**!
  - **Theoretical yield:** $0.20013\text{ mol} \times 101.961\text{ g/mol} = 20.406\text{ g} \approx \mathbf{20.4\text{ g Al}_2\text{O}_3}$.
- **(b) Leftover excess $\text{O}_2$:**
  - $\text{O}_2$ consumed: $0.40027\text{ mol Al} \times \frac{3\text{ mol O}_2}{4\text{ mol Al}} = 0.30020\text{ mol O}_2$
  - Mass $\text{O}_2$ consumed: $0.30020\text{ mol} \times 31.998\text{ g/mol} = 9.606\text{ g O}_2$
  - Leftover $\text{O}_2$: $16.0\text{ g} - 9.606\text{ g} = 6.394\text{ g} \approx \mathbf{6.4\text{ g O}_2\text{ left over}}$ *(check: $20.406 + 6.394 = 26.800\text{ g} = 10.8 + 16.0\text{ g}$!)*.
- **(c) Percent yield:**
  $$\%\text{ yield} = \frac{18.4\text{ g}}{20.406\text{ g}} \times 100\% = 90.17\% \approx \mathbf{90.2\%}$$

### Problem 4
- Convert volume to liters: $V = 500.0\text{ mL} = 0.5000\text{ L}$.
- Find required moles of glucose:
  $$n = M \times V = 0.200\frac{\text{mol}}{\text{L}} \times 0.5000\text{ L} = 0.100\text{ mol C}_6\text{H}_{12}\text{O}_6$$
- Convert moles to grams:
  $$m = 0.100\text{ mol} \times 180.156\text{ g/mol} = 18.016\text{ g} \approx \mathbf{18.0\text{ g glucose}}$$

### Problem 5
- Use $M_1V_1 = M_2V_2$:
  $$V_1 = \frac{M_2 V_2}{M_1} = \frac{(0.500\text{ M})(300.0\text{ mL})}{6.00\text{ M}} = \mathbf{25.0\text{ mL of } 6.00\text{ M HCl}}$$
- **Safety order:** **Always add acid to water!** Pour ~200 mL of distilled water into a $300\text{ mL}$ (or $500\text{ mL}$ graduated) vessel first, slowly add the $25.0\text{ mL}$ of $6.00\text{ M HCl}$ while swirling, then top off with water to a total volume of $300.0\text{ mL}$.

### Problem 6
- **(a) Solution stoichiometry:**
  - $M(\text{AgCl}) = 107.87 + 35.45 = 143.32\text{ g/mol}$.
  - Moles of $\text{AgNO}_3$: $n = 0.200\text{ mol/L} \times 0.0500\text{ L} = 0.0100\text{ mol AgNO}_3$.
  - $1:1$ mole ratio $\rightarrow 0.0100\text{ mol AgCl}$.
  - Mass of $\text{AgCl}$: $0.0100\text{ mol} \times 143.32\text{ g/mol} = 1.4332\text{ g} \approx \mathbf{1.43\text{ g AgCl}(s)}$.
- **(b) Colligative freezing points** ($m = \frac{1.0\text{ mol}}{1.0\text{ kg}} = 1.0\text{ m}$, pure water freezes at $0.00^\circ\text{C}$):
  - **Sugar ($i = 1$):** $\Delta T_f = (1)(1.86)(1.0) = 1.86^\circ\text{C} \rightarrow T_f = \mathbf{-1.86^\circ\text{C}}$
  - **$\text{NaCl}$ ($i = 2$):** $\Delta T_f = (2)(1.86)(1.0) = 3.72^\circ\text{C} \rightarrow T_f = \mathbf{-3.72^\circ\text{C}}$
  - **$\text{CaCl}_2$ ($i = 3$):** $\Delta T_f = (3)(1.86)(1.0) = 5.58^\circ\text{C} \rightarrow T_f = \mathbf{-5.58^\circ\text{C}}$
  - **Ranking (lowest to highest freezing point):** **$\text{CaCl}_2$ ($-5.58^\circ\text{C}$) $<$ $\text{NaCl}$ ($-3.72^\circ\text{C}$) $<$ Sugar ($-1.86^\circ\text{C}$)**!

</details>

---

## Bridge to the Next Chapter

You have conquered **Part 3: Counting Atoms, Reactions, Stoichiometry & Solutions**! You can now count microscopic atoms with moles, balance any chemical equation, predict reaction products, and calculate exact masses and concentrations down to the decimal.

Now you are ready for **Part 4: Physical Chemistry Made Clear**, where we ask the three deepest *"why"* questions about every reaction: **Will it release or absorb heat? How fast will it go? And why do some reactions stop halfway?** Open [Chapter 12: Thermochemistry & Thermodynamics](../part4-physical/ch12-thermochemistry-and-thermodynamics.md) to uncover the invisible energy engine driving every chemical change!
