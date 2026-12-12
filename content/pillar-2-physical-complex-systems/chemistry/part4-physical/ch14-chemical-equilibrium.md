# Chapter 14: Chemical Equilibrium — The Dynamic Balancing Act

> **Big Idea in One Sentence:** Reversible reactions reach dynamic equilibrium when forward and reverse reaction speeds become equal — locking in a fixed product-to-reactant ratio ($K$) that shifts predictably whenever disturbed, following Le Chatelier's Principle.

> **Prerequisites:** [Chapter 10: Chemical Equations](../part3-reactions/ch10-chemical-equations-and-reaction-types.md), [Chapter 11: Stoichiometry & Solutions](../part3-reactions/ch11-stoichiometry-and-solutions.md) (molarity), [Chapter 12: Thermochemistry & Thermodynamics](./ch12-thermochemistry-and-thermodynamics.md) ($\Delta H$), and [Chapter 13: Chemical Kinetics](./ch13-chemical-kinetics.md) (reaction rates and catalysts).

---

## 1. The Everyday Hook

Open a fresh, chilled bottle of sparkling water and you hear a sharp *pssshh!* Before you twisted the cap, the liquid looked completely calm and still — zero bubbles rising, zero visible change.

Yet at the molecular scale inside that sealed bottle, chaos was nonstop! Millions of dissolved carbon dioxide ($\text{CO}_2$) molecules were escaping into the air gap every second, while the *exact same number* of gaseous $\text{CO}_2$ molecules were plunging back into the water every second:

$$\text{CO}_2(g) \rightleftharpoons \text{CO}_2(aq)$$

The moment you unscrew the cap, gas rushes out into the room. The balance breaks, the reverse plunge slows down, and dissolved $\text{CO}_2$ races out of the liquid as a stream of fizz!

Most real reactions in nature, your bloodstream, and industrial factories work just like that sealed soda bottle. They do not simply run to a dead stop — they settle into **chemical equilibrium**. Understanding how to read and steer equilibrium is how chemists feed billions of people, keep blood oxygenated, and control which solids dissolve or precipitate.

---

## 2. Step-by-Step Story

### 2.1 Irreversible vs. Reversible Reactions and Dynamic Equilibrium

Some reactions are practically **one-way (irreversible)** under everyday conditions — like burning a marshmallow to ash and escaping smoke. Once the gases blow away, they never collide again to rebuild your marshmallow.

Many reactions inside closed containers, however, are **reversible**, written with a double harpoon arrow ($\rightleftharpoons$):

$$\text{Reactants} \rightleftharpoons \text{Products}$$

Suppose we start with pure reactants in a sealed flask. At first, the **forward rate** is high (lots of reactant collisions) and the **reverse rate** is zero (no products yet). As products accumulate, they begin colliding to turn *back* into reactants, speeding up the reverse rate while the forward rate slows down.

Eventually, the two speeds collide and tie:

$$\text{Rate}_{\text{forward}} = \text{Rate}_{\text{reverse}}$$

That state is **dynamic equilibrium**. Why "dynamic"? Because *both* reactions keep running furiously at the molecular level! Macroscopically, however, all concentrations stop changing because every product molecule created is matched by one turning back into reactants.

```text
  Reaction Rate                          Concentration
    ^                                      ^
    |  Forward rate                        |  [Reactants]
    |   \                                  |   \_________________ (constant!)
    |    \_________________  Rate_f =      |
    |    /                   Rate_r        |      _______________ (constant!)
    |   /                                  |     /  [Products]
    |  Reverse rate                        |    /
    +-----------------------> Time         +-----------------------> Time
           ^ Equilibrium begins                   ^ Notice: CONSTANT,
                                                    NOT necessarily EQUAL!
```

Picture a busy escalator going down while someone jogs *up* at the exact same speed, or a mall where 30 shoppers walk in every minute and 30 shoppers walk out every minute. The total number of people inside stays completely constant even though people never stop moving!

> **Analogy check:** Where does the mall analogy break down? The mall could have 500 people inside and 10,000 outside — just like equilibrium does *not* require equal amounts of reactants and products — **however**, shoppers decide when to enter and leave independently, whereas chemical forward and reverse rates depend directly on molecular concentrations and temperature.

### 2.2 The Equilibrium Constant ($K_c$ and $K_p$)

No matter what starting concentrations you mix in a flask (at a fixed temperature), once equilibrium arrives, the ratio of products to reactants always lands on the **exact same number**! For any general balanced reaction:

$$a\,A + b\,B \rightleftharpoons c\,C + d\,D$$

the **equilibrium constant in terms of concentration ($K_c$)** is:

$$K_c = \frac{[C]^c\,[D]^d}{[A]^a\,[B]^b}$$

Notice three golden rules for writing $K$:
1. **Products on top, reactants on the bottom.**
2. **Balanced coefficients become exponents!** (Remember: you could *never* do this for overall rate laws in Chapter 13, but for equilibrium constants you *always* do!)
3. **Leave out pure solids $(s)$ and pure liquids $(l)$!** Why? Because a chunk of solid marble or pure liquid water has a fixed density — its internal concentration (moles per liter of pure solid/liquid) does not change as more or less of it sits in the beaker! Chemists fold those constant values right into $K$, so only **gases $(g)$** and **aqueous dissolved species $(aq)$** appear in $K$.

For gas-phase reactions, chemists often measure partial pressures (in $\text{atm}$) instead of molarity, giving **$K_p$**:

$$K_p = \frac{(P_C)^c\,(P_D)^d}{(P_A)^a\,(P_B)^b}$$

Because gas pressure and concentration are linked by the Ideal Gas Law ($P = \frac{n}{V}RT = M \cdot RT$, from Chapter 8), $K_p$ and $K_c$ connect through:

$$K_p = K_c\,(RT)^{\Delta n}$$

where $R = 0.0821\text{ L}\cdot\text{atm/(mol}\cdot\text{K)}$, $T$ is in **Kelvin**, and $\Delta n = (\text{moles of gaseous products}) - (\text{moles of gaseous reactants})$. If $\Delta n = 0$, then $K_p = K_c$!

### 2.3 Reading the Size of $K$ at a Glance

The size of $K$ tells you immediately who "wins" the tug-of-war at equilibrium:

| Value of $K$ | What the Equilibrium Mixture Looks Like | Meaning |
| :--- | :--- | :--- |
| **$K \gg 1$** (e.g., $10^5$) | Mostly **products**, very little reactant left | **Product-favored** (goes nearly to completion!) |
| **$K \approx 1$** (e.g., $0.1$ to $10$) | Significant amounts of **both** reactants and products | True balanced mixture |
| **$K \ll 1$** (e.g., $10^{-8}$) | Mostly **reactants**, barely any product formed | **Reactant-favored** (hardly gets going!) |

Notice: $K$ is **always positive** (concentrations cannot be negative!). A tiny $K$ like $10^{-10}$ means "almost zero products," never a negative number.

### 2.4 Reaction Quotient ($Q$) vs. $K$: Which Way Will It Move?

What if you glance into a flask *right now* and don't know whether it has reached equilibrium yet? Plug the **current** concentrations into the exact same formula as $K$. That snapshot is called the **reaction quotient ($Q$)**!

Comparing $Q$ to $K$ acts like a chemical compass:

```mermaid
flowchart LR
    A["Calculate current Q = [Products]/[Reactants]"] --> B{"Compare Q to K"}
    B -- "Q < K (too few products)" --> C["Shifts RIGHT (->) to make more products"]
    B -- "Q = K (just right!)" --> D["AT EQUILIBRIUM (no net change)"]
    B -- "Q > K (too many products)" --> E["Shifts LEFT (<-) to make more reactants"]
```

Quick alphabetical memory trick — write **$K$ before $Q$**, and the inequality arrow points straight in the direction the reaction shifts!
* **$K > Q$** (same as $Q < K$): The `>` sign points **right ($\rightarrow$)** — there are too few products, so the reaction shifts **right** until $Q$ grows up to $K$.
* **$K < Q$** (same as $Q > K$): The `<` sign points **left ($\leftarrow$)** — there are too many products, so the reaction shifts **left** until $Q$ shrinks down to $K$.

### 2.5 ICE Tables: Organizing Equilibrium Algebra Without Panic

When you know the starting amounts and $K$, how do you find the exact equilibrium concentrations? Chemists use a tiny 3-row organizer called an **ICE Table**:

* **I** = **Initial** concentrations (what you put in the flask at $t = 0$)
* **C** = **Change** in concentrations as the reaction shifts toward equilibrium (using stoichiometry: $-x$, $+2x$, etc.)
* **E** = **Equilibrium** concentrations (simply add **I + C** in each column!)

Then plug the **E** row straight into the $K_c$ formula and solve for $x$! We will walk through one step-by-step in Worked Example 2.

### 2.6 Le Chatelier's Principle: Nature Pushes Back!

What happens if you take a reaction happily sitting at equilibrium and *poke* it — by dumping in extra reactant, squeezing the container, or heating it up?

French chemist Henry Louis Le Chatelier noticed a beautifully simple pattern called **Le Chatelier's Principle**: *When a system at equilibrium experiences a stress (a change in concentration, pressure/volume, or temperature), the equilibrium shifts in the direction that partially counteracts that stress.*

Think of a stretched spring: push it one way, and it pushes back! Let us check all four types of changes (three stresses, plus adding a catalyst):

| Stress Applied | How the Equilibrium Shifts | Does $K$ Change? |
| :--- | :--- | :---: |
| **Add a reactant** (or **remove a product**) | Shifts **right ($\rightarrow$)** to use up the extra reactant (or replace missing product) | **No!** |
| **Add a product** (or **remove a reactant**) | Shifts **left ($\leftarrow$)** to consume the extra product (or replace missing reactant) | **No!** |
| **Decrease volume / Increase pressure** (gases only) | Shifts toward the side with **FEWER total moles of gas** to relieve the crowding! *(No shift if gas moles are equal on both sides.)* | **No!** |
| **Increase temperature** (add heat) | Treat **heat** like a chemical! For exothermic ($\text{R} \rightleftharpoons \text{P} + \text{heat}$), adding heat shifts **left**; for endothermic ($\text{R} + \text{heat} \rightleftharpoons \text{P}$), adding heat shifts **right**! | **YES!** (ONLY temperature changes $K$!) |
| **Add a catalyst** | **NO shift at all!** Speeds up forward and reverse rates *equally*, so you reach the exact same equilibrium faster! | **No!** |

Highlight that fourth row in neon ink: **Temperature is the ONLY factor that changes the numerical value of $K$.** Concentration and pressure stresses merely knock $Q$ away from $K$, so the reaction shifts until $Q$ returns to the *same* $K$.

### 2.7 Real-World Triumph: The Haber-Bosch Process

Every bite of bread, rice, or pasta you eat owes a debt to Le Chatelier's Principle! Plants desperately need nitrogen to build proteins and DNA, and Earth's air is $78\%$ nitrogen gas ($\text{N}_2$) — yet plants cannot break $\text{N}_2$'s super-strong triple bond ($\text{N}\equiv\text{N}$).

In the early 1900s, German chemists Fritz Haber and Carl Bosch figured out how to turn air and hydrogen into ammonia ($\text{NH}_3$) for fertilizer:

$$\text{N}_2(g) + 3\,\text{H}_2(g) \rightleftharpoons 2\,\text{NH}_3(g) \qquad \Delta H = -92.2\text{ kJ}$$

Look at the brilliant engineering puzzle they faced:
1. **Pressure ($4\text{ mol gas} \rightarrow 2\text{ mol gas}$):** Cranking up the pressure to **$200\text{ atm}$** (200 times normal air pressure!) squeezes the reaction strongly **right**, favoring ammonia!
2. **Removing product:** Continuously cooling and liquefying $\text{NH}_3$ pulls product *out* of the reactor, constantly pulling the equilibrium **right**!
3. **The Temperature Dilemma (Thermodynamics vs. Kinetics!):** Because the reaction is **exothermic** ($\Delta H < 0$), Le Chatelier says *cold* temperatures give a much bigger $K$ (more ammonia). **But** Chapter 13 Kinetics says at cold temperatures, the reaction is glacially *slow* because $\text{N}\equiv\text{N}$ has a huge activation energy!
4. **The Genius Compromise:** Haber and Bosch chose a moderate temperature (~$450^\circ\text{C}$) **plus an iron catalyst** (which speeds up reaching equilibrium without hurting $K$). Today, the Haber-Bosch process produces enough fertilizer to feed nearly **half the human population on Earth**.

### 2.8 Solubility Product ($K_{sp}$) and the Common Ion Effect

Even "insoluble" ionic solids from Chapter 10 (like chalk, kidney stones, or silver chloride) actually dissolve *a tiny bit* until a dynamic equilibrium forms between solid crystal and dissolved ions:

$$\text{AgCl}(s) \rightleftharpoons \text{Ag}^+(aq) + \text{Cl}^-(aq)$$

Remember Rule 3: **omit the pure solid!** That leaves the **solubility product constant ($K_{sp}$)**:

$$K_{sp} = [\text{Ag}^+][\text{Cl}^-] = 1.8 \times 10^{-10} \text{ (at } 25^\circ\text{C)}$$

The **molar solubility ($s$)** is how many moles of the solid actually dissolve per liter of solution. Now apply Le Chatelier's Principle! What happens if you try to dissolve $\text{AgCl}$ in salty $\text{NaCl}$ water instead of pure water? The water *already* contains plenty of **$\text{Cl}^-$ ions** — a **common ion** shared with $\text{AgCl}$!

Those extra $\text{Cl}^-$ ions push the equilibrium $\text{AgCl}(s) \rightleftharpoons \text{Ag}^+(aq) + \text{Cl}^-(aq)$ hard to the **left**, drastically **reducing** how much $\text{AgCl}$ can dissolve. That dramatic drop in solubility is the **Common Ion Effect** — and doctors even use it when patients swallow barium sulfate ($\text{BaSO}_4$) for digestive X-rays (adding a tiny extra dose of sulfate ion keeps toxic $\text{Ba}^{2+}$ ions safely locked in solid form!).

---

## 3. Gentle Math & Worked Examples

### Worked Example 1: Using $Q$ vs. $K$ as a Reaction Compass

**Problem:** In an ammonia reactor at $472^\circ\text{C}$, the equilibrium constant for
$$\text{N}_2(g) + 3\,\text{H}_2(g) \rightleftharpoons 2\,\text{NH}_3(g)$$
is $K_c = 0.105$. A sensor measures the current concentrations inside the tank as $[\text{N}_2] = 0.50\text{ M}$, $[\text{H}_2] = 0.50\text{ M}$, and $[\text{NH}_3] = 0.20\text{ M}$. Is the tank at equilibrium? If not, which direction will the reaction shift?

**Step 1 — Write the reaction quotient ($Q_c$) expression (products over reactants, coefficients as exponents).**
$$Q_c = \frac{[\text{NH}_3]^2}{[\text{N}_2][\text{H}_2]^3}$$

**Step 2 — Plug in the current measured concentrations carefully.**
$$Q_c = \frac{(0.20)^2}{(0.50)(0.50)^3} = \frac{0.040}{(0.50)(0.125)} = \frac{0.040}{0.0625} = \mathbf{0.64}$$

**Step 3 — Compare $Q_c$ to $K_c$.**
$$Q_c = 0.64 \;>\; K_c = 0.105$$

Since $Q_c$ is **larger** than $K_c$, the numerator (products) is currently too big compared to the denominator (reactants). The reaction is **not** at equilibrium and will shift **left (reverse)** — breaking some $\text{NH}_3$ back into $\text{N}_2$ and $\text{H}_2$ until $Q_c$ drops down to $0.105$.

---

### Worked Example 2: Solving an ICE Table (Clean Square-Root Shortcut!)

**Problem:** Hydrogen gas and iodine vapor react at $375^\circ\text{C}$ with $K_c = 64.0$:
$$\text{H}_2(g) + \text{I}_2(g) \rightleftharpoons 2\,\text{HI}(g)$$
You inject $0.50\text{ M}$ of $\text{H}_2$ and $0.50\text{ M}$ of $\text{I}_2$ into an empty sealed flask (no $\text{HI}$ initially). Find the equilibrium concentration of every gas!

**Step 1 — Set up the ICE table.**
Because we start with zero $\text{HI}$, the reaction *must* shift right: we lose $x$ of $\text{H}_2$, lose $x$ of $\text{I}_2$, and gain $2x$ of $\text{HI}$ (watch that $2$!).

| Stage | $[\text{H}_2]$ ($\text{M}$) | $[\text{I}_2]$ ($\text{M}$) | $[\text{HI}]$ ($\text{M}$) |
| :--- | :---: | :---: | :---: |
| **I** (Initial) | $0.50$ | $0.50$ | $0$ |
| **C** (Change) | $-x$ | $-x$ | $+2x$ |
| **E** (Equilibrium) | $0.50 - x$ | $0.50 - x$ | $2x$ |

**Step 2 — Substitute the E row into the $K_c$ expression.**
$$K_c = \frac{[\text{HI}]^2}{[\text{H}_2][\text{I}_2]} \implies 64.0 = \frac{(2x)^2}{(0.50 - x)(0.50 - x)} = \frac{(2x)^2}{(0.50 - x)^2}$$

**Step 3 — Notice BOTH sides are perfect squares! Take the square root of both sides.**
$$\sqrt{64.0} = \sqrt{\frac{(2x)^2}{(0.50 - x)^2}} \implies 8.0 = \frac{2x}{0.50 - x}$$

Now solve with simple algebra:
$$8.0(0.50 - x) = 2x$$
$$4.0 - 8.0x = 2x$$
$$4.0 = 10.0x \implies x = \mathbf{0.40\text{ M}}$$

**Step 4 — Plug $x = 0.40\text{ M}$ back into the E row and verify!**
* $[\text{H}_2] = 0.50 - 0.40 = \mathbf{0.10\text{ M}}$
* $[\text{I}_2] = 0.50 - 0.40 = \mathbf{0.10\text{ M}}$
* $[\text{HI}] = 2(0.40) = \mathbf{0.80\text{ M}}$

**Sanity check:** Plug back into $K_c$: $\frac{(0.80)^2}{(0.10)(0.10)} = \frac{0.64}{0.01} = 64.0$ — exact match!

---

### Worked Example 3: $K_{sp}$ and the Common Ion Effect in Action

**Problem:** Silver chloride dissolves sparingly in water: $\text{AgCl}(s) \rightleftharpoons \text{Ag}^+(aq) + \text{Cl}^-(aq)$, with $K_{sp} = 1.8 \times 10^{-10}$ at $25^\circ\text{C}$.
**(a)** Calculate the molar solubility $s$ of $\text{AgCl}$ in **pure water**.
**(b)** Calculate its molar solubility $s$ in a **$0.10\text{ M}$ $\text{NaCl}$ solution** (which already contains $0.10\text{ M}$ $\text{Cl}^-$).

**Part (a) — Pure water:**
Every $s$ moles of $\text{AgCl}$ that dissolve per liter create $s$ moles of $\text{Ag}^+$ and $s$ moles of $\text{Cl}^-$:
$$K_{sp} = [\text{Ag}^+][\text{Cl}^-] = (s)(s) = s^2 = 1.8 \times 10^{-10}$$
$$s = \sqrt{1.8 \times 10^{-10}} = \mathbf{1.34 \times 10^{-5}\text{ M}}$$

**Part (b) — In $0.10\text{ M}$ $\text{NaCl}$ (Common Ion Effect):**
Start with $[\text{Ag}^+]_0 = 0$ and $[\text{Cl}^-]_0 = 0.10\text{ M}$. At equilibrium, $[\text{Ag}^+] = s$ and $[\text{Cl}^-] = 0.10 + s$.
Because $K_{sp}$ is tiny ($10^{-10}$), the extra chloride $s$ coming from $\text{AgCl}$ is microscopic compared to $0.10\text{ M}$, so $0.10 + s \approx 0.10\text{ M}$:
$$1.8 \times 10^{-10} = (s)(0.10)$$
$$s = \frac{1.8 \times 10^{-10}}{0.10} = \mathbf{1.8 \times 10^{-9}\text{ M}}$$

*(Quick check on our approximation: $1.8 \times 10^{-9}$ is less than $0.000002\%$ of $0.10$, so $0.10 + s \approx 0.10$ is extraordinarily accurate!)*

**Amazing takeaway:** Adding ordinary table salt slashed the solubility of $\text{AgCl}$ by more than **7,400 times** ($\frac{1.34 \times 10^{-5}}{1.8 \times 10^{-9}} \approx 7,450$)!

---

## 4. Watch Out! Common Traps

1. **Trap: "At equilibrium, the concentrations of reactants and products are equal!"**
   * **Reality:** **NO!** At equilibrium, the forward and reverse **rates** are equal, and the concentrations stay **constant** — they almost *never* equal each other! In Worked Example 2, $[\text{HI}] = 0.80\text{ M}$ while $[\text{H}_2] = 0.10\text{ M}$ — eight times bigger, yet completely at equilibrium!
2. **Trap: Including pure solids $(s)$ or pure liquids $(l)$ in $K_c$, $Q_c$, or $K_{sp}$.**
   * **Reality:** Pure solids and liquids have constant internal density and are **always omitted** from equilibrium expressions. Adding another pile of solid $\text{AgCl}(s)$ to an already saturated beaker does *not* shift equilibrium!
3. **Trap: Thinking adding reactant or raising pressure changes the equilibrium constant $K$.**
   * **Reality:** Concentration and pressure changes shift the **position** of equilibrium (changing individual amounts so $Q$ climbs back to $K$), but **ONLY changing temperature changes the value of $K$**!
4. **Trap: Thinking a catalyst increases the equilibrium yield of product.**
   * **Reality:** A catalyst lowers the activation hill by the exact same amount from *both* sides, speeding up forward and reverse reactions equally. You reach equilibrium faster (saving factory time and money!), but the final equilibrium ratio $K$ is untouched.

---

## 5. Quick Summary Cheat Card

| Tool / Principle | Key Formula or Rule | Remember! |
| :--- | :--- | :--- |
| **Dynamic Equilibrium** | $\text{Rate}_{\text{forward}} = \text{Rate}_{\text{reverse}}$ | Constant concentrations, NOT equal! |
| **Equilibrium Constant** | $K_c = \frac{[C]^c[D]^d}{[A]^a[B]^b}$; $K_p = K_c(RT)^{\Delta n}$ | Omit pure $(s)$ and $(l)$; $T$ in Kelvin |
| **Size of $K$** | $K \gg 1$: products win; $K \ll 1$: reactants win | $K$ is always $> 0$; only $T$ changes $K$ |
| **Compass ($Q$ vs. $K$)** | $Q < K \rightarrow$ shift right; $Q > K \rightarrow$ shift left; $Q = K \rightarrow$ balanced | Use *current* amounts for $Q$ |
| **Le Chatelier** | System shifts to oppose concentration, volume/pressure, or heat stress | Catalysts cause **zero shift**! |
| **Solubility Product** | For $M_aX_b(s) \rightleftharpoons aM + bX$: $K_{sp} = [M]^a[X]^b$ | Common ion pushes left $\rightarrow$ lowers solubility $s$ |

---

## 6. Check Yourself

1. **(Conceptual — Equilibrium & Solids)** **(a)** A student says, *"Once a reaction reaches equilibrium, all molecular collisions stop and reactant concentration equals product concentration."* Spot **two** errors in that statement and correct both. **(b)** Write the $K_c$ expression for heating limestone: $\text{CaCO}_3(s) \rightleftharpoons \text{CaO}(s) + \text{CO}_2(g)$.
2. **(Conceptual — Interpreting $K$)** Match these three equilibrium constants to their best description:
   * $K_1 = 2.5 \times 10^{12}$
   * $K_2 = 1.2$
   * $K_3 = 4.0 \times 10^{-9}$
   Descriptions: **(i)** Almost entirely reactants at equilibrium; **(ii)** Almost completely converted into products; **(iii)** Comparable amounts of both reactants and products.
3. **(Calculation — $K_c$ and $K_p$)** Colorless $\text{N}_2\text{O}_4$ gas breaks into reddish-brown $\text{NO}_2$ smog gas:
   $$\text{N}_2\text{O}_4(g) \rightleftharpoons 2\,\text{NO}_2(g)$$
   At $100^\circ\text{C}$ ($373\text{ K}$), an equilibrium flask holds $[\text{N}_2\text{O}_4] = 0.25\text{ M}$ and $[\text{NO}_2] = 0.30\text{ M}$.
   **(a)** Calculate $K_c$.
   **(b)** Using $K_p = K_c(RT)^{\Delta n}$ with $R = 0.0821\text{ L}\cdot\text{atm/(mol}\cdot\text{K)}$, calculate $K_p$.
4. **(Calculation — $Q$ vs. $K$)** For $\text{PCl}_5(g) \rightleftharpoons \text{PCl}_3(g) + \text{Cl}_2(g)$ at $250^\circ\text{C}$, $K_c = 0.042$. A flask currently holds $[\text{PCl}_5] = 0.50\text{ M}$, $[\text{PCl}_3] = 0.10\text{ M}$, and $[\text{Cl}_2] = 0.10\text{ M}$. Calculate $Q_c$ and predict which way the reaction shifts!
5. **(Calculation — ICE Table)** The water-gas shift reaction produces clean hydrogen fuel:
   $$\text{CO}(g) + \text{H}_2\text{O}(g) \rightleftharpoons \text{CO}_2(g) + \text{H}_2(g)$$
   At $450^\circ\text{C}$, $K_c = 9.0$. You begin with $[\text{CO}]_0 = 0.40\text{ M}$ and $[\text{H}_2\text{O}]_0 = 0.40\text{ M}$ (and zero products). Build an ICE table and calculate all four equilibrium concentrations!
6. **(Stretch — Le Chatelier & $K_{sp}$ Stoichiometry)**
   **(a)** For the exothermic Haber-Bosch reaction $\text{N}_2(g) + 3\,\text{H}_2(g) \rightleftharpoons 2\,\text{NH}_3(g) + \text{heat}$, state whether the equilibrium shifts **left, right, or not at all**, AND whether $K$ changes when you:
   * (i) compress the container to half its volume,
   * (ii) raise the temperature,
   * (iii) add an iron catalyst.
   **(b)** Bright-yellow lead(II) iodide dissolves slightly: $\text{PbI}_2(s) \rightleftharpoons \text{Pb}^{2+}(aq) + 2\,\text{I}^-(aq)$, with $K_{sp} = 1.4 \times 10^{-8}$. Calculate the molar solubility $s$ of $\text{PbI}_2$ in pure water! *(Hint: If $s$ mol/L of $\text{PbI}_2$ dissolves, $[\text{Pb}^{2+}] = s$ and $[\text{I}^-] = 2s$!)*

---

## 7. Step-by-Step Solutions

<details>
<summary>Click to reveal step-by-step solutions</summary>

1. **Dynamic Equilibrium & Solids:**
   * **(a)** Error 1: Molecular reactions do **not** stop — both forward and reverse reactions continue at **equal rates** (dynamic equilibrium). Error 2: Concentrations do **not** have to be equal — they simply remain **constant** over time.
   * **(b)** Both $\text{CaCO}_3(s)$ and $\text{CaO}(s)$ are pure solids and are omitted, leaving simply:
     $$\mathbf{K_c = [\text{CO}_2]}$$

2. **Interpreting $K$:**
   * $K_1 = 2.5 \times 10^{12} \gg 1 \rightarrow$ **(ii)** Almost completely converted into products.
   * $K_2 = 1.2 \approx 1 \rightarrow$ **(iii)** Comparable amounts of both reactants and products.
   * $K_3 = 4.0 \times 10^{-9} \ll 1 \rightarrow$ **(i)** Almost entirely reactants at equilibrium.

3. **$K_c$ and $K_p$ for $\text{N}_2\text{O}_4(g) \rightleftharpoons 2\,\text{NO}_2(g)$:**
   * **(a)**
     $$K_c = \frac{[\text{NO}_2]^2}{[\text{N}_2\text{O}_4]} = \frac{(0.30)^2}{0.25} = \frac{0.090}{0.25} = \mathbf{0.36}$$
   * **(b)** Find $\Delta n = (\text{gas product moles}) - (\text{gas reactant moles}) = 2 - 1 = +1$.
     $$K_p = K_c(RT)^1 = (0.36)(0.0821 \times 373) = (0.36)(30.62) = 11.02 \approx \mathbf{11}$$
     *(Using $373.15\text{ K}$ gives $11.03$, also $11$ to two significant figures.)*

4. **$Q_c$ vs. $K_c$ for $\text{PCl}_5 \rightleftharpoons \text{PCl}_3 + \text{Cl}_2$:**
   * Calculate $Q_c$:
     $$Q_c = \frac{[\text{PCl}_3][\text{Cl}_2]}{[\text{PCl}_5]} = \frac{(0.10)(0.10)}{0.50} = \frac{0.010}{0.50} = \mathbf{0.020}$$
   * Compare: $Q_c = 0.020 < K_c = 0.042$. Because $Q_c$ is too small, the reaction shifts **right (forward)** to make more $\text{PCl}_3$ and $\text{Cl}_2$ until $Q_c = 0.042$.

5. **ICE Table for Water-Gas Shift ($\text{CO} + \text{H}_2\text{O} \rightleftharpoons \text{CO}_2 + \text{H}_2$):**
   * ICE table:
     * **I:** $[\text{CO}]=0.40$, $[\text{H}_2\text{O}]=0.40$, $[\text{CO}_2]=0$, $[\text{H}_2]=0$
     * **C:** $-x$, $-x$, $+x$, $+x$
     * **E:** $0.40 - x$, $0.40 - x$, $x$, $x$
   * Plug into $K_c = 9.0$:
     $$9.0 = \frac{x \cdot x}{(0.40 - x)(0.40 - x)} = \frac{x^2}{(0.40 - x)^2}$$
   * Take the square root of both sides:
     $$3.0 = \frac{x}{0.40 - x} \implies 1.20 - 3.0x = x \implies 4.0x = 1.20 \implies x = 0.30\text{ M}$$
   * Equilibrium concentrations:
     * $[\text{CO}] = 0.40 - 0.30 = \mathbf{0.10\text{ M}}$
     * $[\text{H}_2\text{O}] = 0.40 - 0.30 = \mathbf{0.10\text{ M}}$
     * $[\text{CO}_2] = \mathbf{0.30\text{ M}}$
     * $[\text{H}_2] = \mathbf{0.30\text{ M}}$
   * Check: $\frac{(0.30)(0.30)}{(0.10)(0.10)} = \frac{0.09}{0.01} = 9.0$ — exact!

6. **Le Chatelier & $\text{PbI}_2$ Solubility:**
   * **(a)**
     * (i) Compressing volume increases pressure $\rightarrow$ shifts toward **fewer moles of gas** ($4\text{ mol} \rightarrow 2\text{ mol}$), so shifts **right**. **$K$ does NOT change.**
     * (ii) Raising temperature adds heat (a product here!) $\rightarrow$ shifts **left** to consume added heat. **$K$ DECREASES** (only temperature changes $K$!).
     * (iii) Adding an iron catalyst $\rightarrow$ **no shift** (reaches equilibrium faster), and **$K$ does NOT change**.
   * **(b)** Write $K_{sp}$ carefully with the exponent $2$ on $[\text{I}^-]$:
     $$K_{sp} = [\text{Pb}^{2+}][\text{I}^-]^2 = (s)(2s)^2 = 4s^3$$
     $$4s^3 = 1.4 \times 10^{-8} \implies s^3 = \frac{1.4 \times 10^{-8}}{4} = 3.5 \times 10^{-9}$$
     Take the cube root (notice $(10^{-9})^{1/3} = 10^{-3}$!):
     $$s = (3.5)^{1/3} \times 10^{-3} = 1.518 \times 10^{-3}\text{ M} \approx \mathbf{1.5 \times 10^{-3}\text{ M}}$$

</details>

---

## Bridge to the Next Chapter

Now you have the three grand pillars of physical chemistry under your belt: **energy & spontaneity** (Ch 12), **speed** (Ch 13), and **equilibrium** (Ch 14).

Ready to watch all three pillars spring to life inside two of the most famous chemical worlds on Earth? In [Chapter 15: Acids, Bases & Electrochemistry](./ch15-acids-bases-and-electrochemistry.md), you will discover that acids/bases and batteries are really mirror-image cousins — one is all about **trading protons ($\text{H}^+$)**, and the other is all about **trading electrons ($e^-$)**!
