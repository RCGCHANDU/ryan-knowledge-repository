# Chapter 12: Thermochemistry & Thermodynamics — Where Energy Goes and Why Reactions Happen

> **Big Idea in One Sentence:** Every chemical change trades energy between breaking and forming bonds while spreading particles and energy into more possible arrangements, and Gibbs free energy combines both drives to predict whether a reaction will happen on its own.

> **Prerequisites:** [Chapter 5: Chemical Bonds](../part2-bonding/ch05-chemical-bonds.md), [Chapter 8: Intermolecular Forces & Phases](../part2-bonding/ch08-intermolecular-forces-and-phases.md), [Chapter 10: Chemical Equations](../part3-reactions/ch10-chemical-equations-and-reaction-types.md), [Chapter 11: Stoichiometry & Solutions](../part3-reactions/ch11-stoichiometry-and-solutions.md), and the [Math Survival Kit](../reference/math-survival-kit.md) (unit conversions and algebra).

---

## 1. The Everyday Hook

Imagine sitting on a chilly soccer sideline with two sealed plastic pouches in your backpack. Both pouches are at room temperature. Neither has been near a stove or a freezer.

You shake the first pouch — an instant hand warmer — and within minutes it turns toasty hot as iron powder reacts with oxygen in the air. Then your teammate twists an ankle, so you squeeze the second pouch — an instant cold pack — popping an inner water bag onto white crystals of ammonium nitrate ($\text{NH}_4\text{NO}_3$). Instantly, the pouch turns icy cold!

Stop and ask a deep question: **how can a chemical change make things *colder* all by itself?** We are used to balls rolling downhill and campfires releasing heat. Yet the cold pack absorbs heat *uphill* from your teammate's skin — spontaneously, with no battery and no refrigerator.

To crack that mystery, we need **thermochemistry** (tracking heat in chemical reactions) and **thermodynamics** (the universal rules that decide which changes happen on their own). By the end of this chapter, you will know the exact math behind both pouches — and why nature cares about *two* things, not just energy.

---

## 2. Step-by-Step Story

### 2.1 Energy, Heat, and Temperature: Not the Same Thing!

People use the words *energy*, *heat*, and *temperature* interchangeably in daily life. In chemistry, each one measures something distinct.

* **Energy** is the capacity to do work or transfer heat, measured in **joules ($\text{J}$)** or **kilojoules ($1\text{ kJ} = 1000\text{ J}$)**. Particles carry **kinetic energy** (energy of motion: zipping, vibrating, rotating) and **potential energy** (stored energy from position — in chemistry, mainly the electrostatic pull between positive nuclei and negative electrons).
* **Temperature ($T$)** measures the **average kinetic energy** of the particles in a sample. Chemists often use the **Kelvin ($\text{K}$)** scale because $0\text{ K}$ (absolute zero) represents zero thermal motion:
  $$T(\text{K}) = T(^\circ\text{C}) + 273.15$$
  Because one Kelvin step is the exact same size as one Celsius degree, a temperature *change* is identical in both scales: $\Delta T(\text{K}) = \Delta T(^\circ\text{C})$.
* **Heat ($q$)** is **energy in transit** flowing from a warmer object to a cooler object because of a temperature difference. Objects do not "contain heat" like water in a bucket; they contain thermal energy, and heat is what we call that energy *while it is moving*.

Here is a quick way to feel the difference between temperature and total thermal energy. A tiny spark flying off a campfire can be at $1000^\circ\text{C}$, while a full bathtub of warm water is only $40^\circ\text{C}$. The spark has a much higher *temperature* (its few particles move wildly fast), yet it barely stings your skin — whereas the bathtub holds vastly more *total thermal energy* because it contains trillions upon trillions more moving molecules.

### 2.2 System, Surroundings, and the First Law of Thermodynamics

Before tracking energy, draw an imaginary boundary in your head.

* The **system** is the specific part of the universe you are studying — usually the reacting chemicals themselves.
* The **surroundings** are everything else: the water they are dissolved in, the beaker, the air in the room, and your hand holding the pouch.

The **First Law of Thermodynamics** (the Law of Conservation of Energy) says that energy can never be created or destroyed; it only moves or changes form. Whatever energy leaves the system must enter the surroundings, and vice versa:

$$q_{\text{system}} = -q_{\text{surroundings}}$$

Chemists always assign plus ($+$) and minus ($-$) signs from the **system's point of view**, much like a bank account. Energy entering the system is a deposit ($+$), and energy leaving the system is a withdrawal ($-$).

> **Analogy check:** Where does the bank-account analogy break down? Money is just a number moving between accounts, whereas chemical energy shifts forms — turning stored electrostatic potential energy inside bonds into kinetic motion (warmth) in the surroundings, or the reverse.

### 2.3 Exothermic vs. Endothermic — and Crushing the #1 Bond-Energy Myth

Most laboratory and everyday reactions happen open to the atmosphere at constant pressure. The heat exchanged at constant pressure gets a special name: **enthalpy ($H$)**, and the change during a reaction is the **enthalpy change ($\Delta H$)**, usually reported in $\text{kJ}$ or $\text{kJ/mol}$.

* **Exothermic ($\Delta H < 0$):** Heat *exits* the system into the surroundings. The system loses potential energy, and the surroundings warm up (your hand warmer, burning fuel, freezing water).
* **Endothermic ($\Delta H > 0$):** Heat *enters* the system from the surroundings. The system gains potential energy, and the surroundings cool down (the instant cold pack, melting ice, baking bread).

```text
   EXOTHERMIC (ΔH < 0)                  ENDOTHERMIC (ΔH > 0)
   Heat leaves system                   Heat enters system
   Surroundings feel HOT                Surroundings feel COLD

   Energy                               Energy
     ^                                    ^
     |  [Reactants]                       |                 [Products]
     |       |                            |                    ^
     |       | ΔH < 0 (released)          |                    | ΔH > 0 (absorbed)
     |       v                            |                    |
     |            [Products]              |  [Reactants]-------+
     +------------------------>           +------------------------>
           Reaction Progress                    Reaction Progress
```

Now let us crush the **#1 misconception in all of chemistry and biology**. You may have heard people say, *"Breaking chemical bonds releases energy."* **That is backwards!**

Think of two magnets stuck together — or two atoms bonded by the electrostatic tug between nuclei and shared electrons (from Chapter 5). Pulling stuck magnets apart *requires* you to put energy in. Letting magnets snap together *releases* energy (as motion, sound, and heat).

Atoms obey the exact same physics:
1. **Breaking bonds ALWAYS absorbs energy** (endothermic, $+$). You must pay an energy cost to pull bonded atoms apart.
2. **Forming bonds ALWAYS releases energy** (exothermic, $-$). Atoms drop into a lower, more stable potential-energy state when they bond.

Every chemical reaction does *both*: it breaks old reactant bonds (energy in) and forms new product bonds (energy out). The overall enthalpy change is simply the balance between those two totals:

$$\Delta H_{\text{rxn}} \approx \sum (\text{Bond Energies Broken}) - \sum (\text{Bond Energies Formed})$$

Let us test this on hydrogen gas burning in chlorine gas: $\text{H}_2(g) + \text{Cl}_2(g) \rightarrow 2\,\text{HCl}(g)$.
* **Bonds broken (energy IN):** one $\text{H}-\text{H}$ bond ($436\text{ kJ/mol}$) + one $\text{Cl}-\text{Cl}$ bond ($243\text{ kJ/mol}$) $= +679\text{ kJ/mol}$.
* **Bonds formed (energy OUT):** two $\text{H}-\text{Cl}$ bonds ($2 \times 432\text{ kJ/mol} = 864\text{ kJ/mol}$ released, so $-864\text{ kJ/mol}$).
* **Net $\Delta H_{\text{rxn}}$:** $679 - 864 = -185\text{ kJ/mol}$.

Why is the reaction exothermic? Not because breaking $\text{H}-\text{H}$ released energy — breaking it *cost* $436\text{ kJ}$! It is exothermic because the new $\text{H}-\text{Cl}$ bonds formed are **stronger overall** than the old bonds broken, so more energy is released during bond formation than was spent during bond breaking.

### 2.4 Specific Heat and Calorimetry ($q = mc\Delta T$)

How do chemists measure heat in the lab? By trapping the reaction inside an insulated container of water called a **calorimeter** — often literally two nested Styrofoam coffee cups with a lid and a thermometer!

```text
               |  <-- Thermometer
          _____|_____
         |  [ Lid ]  |
         |  ~ ~ ~ ~  |  <-- Stirred water/solution (Surroundings)
         |   o   o   |      absorbs or supplies heat:
         |  o  *  o  |      q_solution = m * c * ΔT
         |___________|
         \___________/  <-- Nested foam cups (insulation)
```

Different materials heat up at very different rates. **Specific heat capacity ($c$)** is the amount of heat (in joules) required to raise the temperature of $1\text{ g}$ of a substance by $1^\circ\text{C}$ (or $1\text{ K}$).

| Substance | Specific Heat Capacity, $c$ ($\text{J/(g}\cdot^\circ\text{C)}$) | What It Means in Daily Life |
| :--- | :---: | :--- |
| Liquid water ($\text{H}_2\text{O}$) | $4.184$ | Huge! Thanks to hydrogen bonds, water absorbs massive heat before warming up — why oceans moderate coastal climates. |
| Solid ice ($\text{H}_2\text{O}$) | $2.09$ | About half of liquid water. |
| Aluminum ($\text{Al}$) | $0.897$ | Warms and cools quickly — why foil straight from the oven cools fast in air. |
| Iron ($\text{Fe}$) | $0.449$ | Cast-iron skillets heat rapidly on a burner. |
| Copper ($\text{Cu}$) | $0.385$ | Heats super fast — great for cookware bottoms. |

The calorimetry equation links heat, mass, specific heat, and temperature change:

$$q = m c \Delta T \quad \text{where } \Delta T = T_{\text{final}} - T_{\text{initial}}$$

In a coffee-cup calorimeter, the reacting chemicals are the **system** and the water/solution is the **surroundings**. Assuming negligible heat escapes the foam cup:

$$q_{\text{rxn}} = -q_{\text{solution}} = -m c \Delta T$$

If the water warms up ($\Delta T > 0$), then $q_{\text{solution}} > 0$, so $q_{\text{rxn}} < 0$ (exothermic). If the water cools down ($\Delta T < 0$), then $q_{\text{solution}} < 0$, so $q_{\text{rxn}} > 0$ (endothermic).

### 2.5 Hess's Law and Standard Enthalpies of Formation

What if a reaction is too explosive, too slow, or too messy to put in a coffee cup — like turning graphite directly into diamond, or burning carbon *partially* to carbon monoxide ($\text{CO}$) without accidentally making $\text{CO}_2$?

Enthalpy ($H$) is a **state function**, meaning its change depends *only* on the starting state and the ending state, never on the path taken between them. Think of climbing a mountain from base camp at $1000\text{ m}$ to the summit at $3000\text{ m}$. Whether you scramble straight up a steep cliff or wind gently up a switchback road, your change in altitude ($\Delta \text{altitude}$) is always $+2000\text{ m}$.

> **Analogy check:** Where does the mountain-hike analogy break down? Your legs burn *different* amounts of fuel on the steep cliff versus the long switchback — just like mechanical *work* depends on the path — whereas *enthalpy* ($\Delta H$) behaves strictly like altitude and depends only on start and finish.

This altitude property gives us **Hess's Law**: *If a chemical reaction can be written as the sum of two or more steps, the total $\Delta H$ is simply the sum of the $\Delta H$ values of those steps.* Two simple rules let you assemble any target reaction like puzzle pieces:
1. **Flip a reaction backwards** $\rightarrow$ **flip the sign** of $\Delta H$ (climbing down is the opposite of climbing up).
2. **Multiply a reaction by a number $n$** $\rightarrow$ **multiply $\Delta H$ by $n$** (burning twice as much fuel releases twice as much heat).

Chemists took Hess's Law one step further and built a universal "sea-level" reference table called **Standard Enthalpies of Formation ($\Delta H^\circ_f$)**. The $\Delta H^\circ_f$ of a substance is the enthalpy change when **1 mole** of that compound forms from its pure elements in their most stable **standard states** ($25^\circ\text{C} = 298.15\text{ K}$ and $1\text{ atm}$ pressure).

By definition, any pure element already in its most stable standard form — like $\text{O}_2(g)$, $\text{H}_2(g)$, $\text{Fe}(s)$, or $\text{C}(\text{graphite})$ — is already at "sea level," so its $\Delta H^\circ_f = 0\text{ kJ/mol}$. Using tabulated $\Delta H^\circ_f$ values, you can find the standard enthalpy of *almost any reaction* in one line:

$$\Delta H^\circ_{\text{rxn}} = \sum n\,\Delta H^\circ_f(\text{products}) - \sum m\,\Delta H^\circ_f(\text{reactants})$$

Notice the order! For enthalpies of formation, it is **Products minus Reactants** (final altitude minus starting altitude). For bond energies in Section 2.3, it was **Bonds Broken (reactants) minus Bonds Formed (products)** because bond energies are listed as positive *breaking* costs.

### 2.6 The Second Law and Entropy ($\Delta S$): More Than Just "Messiness"

We still haven't solved our opening mystery! Why did ammonium nitrate in the cold pack dissolve spontaneously even though it goes *uphill* in energy ($\Delta H > 0$)?

Because energy is only half the story. Nature also obeys a second, unstoppable drive called **entropy ($S$)**, usually measured in $\text{J/(mol}\cdot\text{K)}$.

Many textbooks casually call entropy "messiness" or "disorder." **Be careful with that shortcut!** A messy bedroom is just a human opinion about where socks belong. At the molecular level, **entropy is really a measure of how many microscopic ways particles can be arranged and how widely their energy can be spread out**.

Imagine spraying one puff of vanilla perfume in the corner of a room. Technically, all the scent molecules *could* stay clustered in that tiny corner, because no wall holds them back. Why do they always spread across the whole room instead? Simply because there are **astronomic billions of trillions more ways** to arrange molecules spread throughout the room than cramped in one corner!

> **Analogy check:** Think of shaking 100 coins in a box — it is overwhelming probability, not a mysterious "force of messiness," that makes a roughly 50/50 mix appear instead of 100 heads. Where does the coin analogy break down? Molecules don't just spread across *space*; they also spread **packets of thermal energy** among countless speeds and vibrations.

Here are four fast, reliable clues that **entropy increases ($\Delta S > 0$)**:
1. **Phase changes toward freer motion:** Solid $\rightarrow$ Liquid $\rightarrow$ Gas (gases have vastly more entropy than liquids or solids!).
2. **Making more moles of gas:** A reaction that produces more gas molecules than it consumes (e.g., $2\text{ mol gas} \rightarrow 3\text{ mol gas}$) has $\Delta S > 0$.
3. **Dissolving a crystal in water:** Breaking a rigid, locked-in ionic crystal like $\text{NH}_4\text{NO}_3(s)$ into freely swimming ions ($\text{NH}_4^+(aq) + \text{NO}_3^-(aq)$) usually creates a big positive $\Delta S$.
4. **Raising the temperature:** Faster-moving molecules can share energy in many more ways.

This brings us to the **Second Law of Thermodynamics**: *In any spontaneous process, the total entropy of the universe increases:*

$$\Delta S_{\text{universe}} = \Delta S_{\text{system}} + \Delta S_{\text{surroundings}} > 0$$

An exothermic reaction dumps heat into the surroundings, speeding up surrounding air or water molecules and *increasing* $\Delta S_{\text{surroundings}}$. An endothermic cold pack cools the surroundings (lowering $\Delta S_{\text{surroundings}}$), **but** freeing trillions of $\text{NH}_4^+$ and $\text{NO}_3^-$ ions from a rigid crystal increases $\Delta S_{\text{system}}$ by *even more*! The universe's total entropy still goes up, so the cold pack runs all by itself.

### 2.7 Gibbs Free Energy ($\Delta G = \Delta H - T\Delta S$): The Spontaneity Scorecard

Calculating $\Delta S_{\text{surroundings}}$ every time would be tedious. In the 1870s, American physicist J. Willard Gibbs combined the First and Second Laws into one master equation that uses **only system properties** (at constant temperature and pressure):

$$\Delta G = \Delta H - T\Delta S$$

Here, **Gibbs free energy ($\Delta G$)** tells you whether a reaction is **spontaneous** (thermodynamically favored to proceed forward without continuous outside work):

* **$\Delta G < 0$ (negative):** **Spontaneous** (exergonic — favored to happen on its own!).
* **$\Delta G > 0$ (positive):** **Non-spontaneous** (endergonic — will not go forward on its own; the *reverse* reaction is spontaneous).
* **$\Delta G = 0$:** **At equilibrium** (forward and reverse tendencies are perfectly balanced — our bridge to Chapter 14!).

Notice the tug-of-war inside $\Delta G = \Delta H - T\Delta S$. Nature loves negative $\Delta H$ (releasing energy) AND positive $\Delta S$ (spreading particles/energy out, which makes $-T\Delta S$ negative). And notice the role of **Kelvin temperature $T$**: temperature acts as a megaphone that amplifies the entropy term!

```mermaid
flowchart TD
    A["Check signs of ΔH and ΔS"] --> B{"ΔH < 0 and ΔS > 0?"}
    B -- Yes --> C["ΔG < 0 ALWAYS (Spontaneous at all T)"]
    B -- No --> D{"ΔH > 0 and ΔS < 0?"}
    D -- Yes --> E["ΔG > 0 ALWAYS (Never spontaneous)"]
    D -- No --> F{"ΔH < 0 and ΔS < 0?"}
    F -- Yes --> G["Enthalpy helps, Entropy opposes -> Spontaneous at LOW T"]
    F -- No --> H["ΔH > 0 and ΔS > 0: Entropy helps, Enthalpy opposes -> Spontaneous at HIGH T"]
```

Memorize — or better yet, *reason out* — this **4-Quadrant Spontaneity Table**:

| $\Delta H$ (Enthalpy) | $\Delta S$ (Entropy) | Sign of $\Delta G = \Delta H - T\Delta S$ | When Is It Spontaneous? | Everyday Example |
| :---: | :---: | :---: | :--- | :--- |
| **$-$** (Exothermic) | **$+$** (More spread out) | Always **$-$** | **All temperatures** (both drives agree!) | Burning propane; exploding fireworks |
| **$+$** (Endothermic) | **$-$** (More ordered) | Always **$+$** | **Never spontaneous** (both drives oppose!) | Turning $\text{CO}_2 + \text{H}_2\text{O}$ back into wood without sunlight |
| **$-$** (Exothermic) | **$-$** (More ordered) | **$-$** at low $T$; **$+$** at high $T$ | **Low temperatures** (enthalpy wins) | Water freezing into ice (below $0^\circ\text{C}$) |
| **$+$** (Endothermic) | **$+$** (More spread out) | **$+$** at low $T$; **$-$** at high $T$ | **High temperatures** (entropy wins) | Ice melting (above $0^\circ\text{C}$); cold pack dissolving at room temp! |

One critical reminder: **spontaneous does NOT mean fast!** Thermodynamics only tells you whether a reaction *wants* to go downhill in free energy, never *how quickly* it gets there. Turning diamond into graphite has $\Delta G^\circ < 0$, yet diamonds last billions of years — a puzzle we will solve in Chapter 13.

---

## 3. Gentle Math & Worked Examples

### Worked Example 1: Coffee-Cup Calorimetry (Finding Molar Enthalpy)

**Problem:** A student dissolves $4.00\text{ g}$ of solid sodium hydroxide ($\text{NaOH}$, molar mass $= 40.00\text{ g/mol}$) in water inside a coffee-cup calorimeter. The total mass of the resulting solution is $100.0\text{ g}$, and its temperature rises from $22.0^\circ\text{C}$ to $32.6^\circ\text{C}$. Assume the solution has the same specific heat as pure water, $c = 4.184\text{ J/(g}\cdot^\circ\text{C)}$. Calculate the molar enthalpy of dissolution ($\Delta H_{\text{soln}}$) of $\text{NaOH}$ in $\text{kJ/mol}$.

**Step 1 — Find the temperature change ($\Delta T$) of the solution.**
$$\Delta T = T_{\text{final}} - T_{\text{initial}} = 32.6^\circ\text{C} - 22.0^\circ\text{C} = +10.6^\circ\text{C}$$

**Step 2 — Calculate the heat absorbed by the solution ($q_{\text{solution}}$).**
$$q_{\text{solution}} = m c \Delta T = (100.0\text{ g})(4.184\text{ J/(g}\cdot^\circ\text{C)})(10.6^\circ\text{C}) = 4435.04\text{ J} \approx 4.435\text{ kJ}$$

**Step 3 — Flip the sign to get the heat of the dissolving process ($q_{\text{rxn}}$).**
Since the water warmed up, the dissolving $\text{NaOH}$ *released* heat into the water:
$$q_{\text{rxn}} = -q_{\text{solution}} = -4.435\text{ kJ}$$

**Step 4 — Convert grams of $\text{NaOH}$ to moles, then divide to get $\text{kJ/mol}$.**
$$n_{\text{NaOH}} = \frac{4.00\text{ g}}{40.00\text{ g/mol}} = 0.100\text{ mol}$$

$$\Delta H_{\text{soln}} = \frac{q_{\text{rxn}}}{n_{\text{NaOH}}} = \frac{-4.435\text{ kJ}}{0.100\text{ mol}} = -44.35\text{ kJ/mol} \approx -44.4\text{ kJ/mol}$$

**Sanity check:** The negative sign matches the temperature rising (exothermic), and the textbook experimental value for dissolving $\text{NaOH}$ is $-44.5\text{ kJ/mol}$ — right on target!

---

### Worked Example 2: Hess's Law (The Carbon Monoxide Puzzle)

**Problem:** Trying to burn graphite directly to pure carbon monoxide ($\text{CO}$) without forming carbon dioxide ($\text{CO}_2$) is nearly impossible in a calorimeter. Use Hess's Law and the two measurable reactions below to find $\Delta H$ for:
$$\text{Target: } \text{C}(s) + \frac{1}{2}\text{O}_2(g) \rightarrow \text{CO}(g)$$

Given:
* **Step A:** $\text{C}(s) + \text{O}_2(g) \rightarrow \text{CO}_2(g) \qquad \Delta H_A = -393.5\text{ kJ}$
* **Step B:** $\text{CO}(g) + \frac{1}{2}\text{O}_2(g) \rightarrow \text{CO}_2(g) \qquad \Delta H_B = -283.0\text{ kJ}$

**Step 1 — Match each target species to the given equations.**
* Target needs $1\text{ C}(s)$ on the **left**. Step A already has $1\text{ C}(s)$ on the left $\rightarrow$ **keep Step A as is.**
* Target needs $1\text{ CO}(g)$ on the **right**. Step B has $1\text{ CO}(g)$ on the left $\rightarrow$ **reverse Step B** and **flip its sign**!

**Step 2 — Write the adjusted steps and cancel identical species on opposite sides.**
* Keep Step A: $\text{C}(s) + \text{O}_2(g) \rightarrow \text{CO}_2(g) \qquad \Delta H_A = -393.5\text{ kJ}$
* Reverse Step B: $\text{CO}_2(g) \rightarrow \text{CO}(g) + \frac{1}{2}\text{O}_2(g) \qquad -\Delta H_B = +283.0\text{ kJ}$

Now add the left sides and right sides:
* $\text{CO}_2(g)$ appears once on the right and once on the left $\rightarrow$ cancels completely!
* $\text{O}_2(g)$ has $1$ on the left and $\frac{1}{2}$ on the right $\rightarrow$ leaves $\frac{1}{2}\text{O}_2(g)$ on the left!
* Result: $\text{C}(s) + \frac{1}{2}\text{O}_2(g) \rightarrow \text{CO}(g)$ (exact match to target!).

**Step 3 — Add the adjusted $\Delta H$ values.**
$$\Delta H_{\text{target}} = (-393.5\text{ kJ}) + (+283.0\text{ kJ}) = -110.5\text{ kJ}$$

**Sanity check:** Forming $1\text{ mol}$ of $\text{CO}(g)$ from $\text{C}(s)$ and $\text{O}_2(g)$ releases $110.5\text{ kJ}$, which matches the official standard enthalpy of formation $\Delta H^\circ_f(\text{CO}) = -110.5\text{ kJ/mol}$!

---

### Worked Example 3: Solving the Cold Pack Mystery with Gibbs Free Energy

**Problem:** For dissolving ammonium nitrate in an instant cold pack,
$$\text{NH}_4\text{NO}_3(s) \rightarrow \text{NH}_4^+(aq) + \text{NO}_3^-(aq)$$
standard thermodynamic tables give $\Delta H^\circ = +25.7\text{ kJ/mol}$ and $\Delta S^\circ = +108.7\text{ J/(mol}\cdot\text{K)}$.
**(a)** Calculate $\Delta G^\circ$ at room temperature ($25^\circ\text{C} = 298\text{ K}$) and determine if it is spontaneous.
**(b)** Above what theoretical crossover temperature does this process become spontaneous?

**Step 1 — Match the units! (Most important step in Gibbs problems!)**
$\Delta H^\circ$ is in **kilojoules**, while $\Delta S^\circ$ is in **joules**. Convert $\Delta S^\circ$ to $\text{kJ/(mol}\cdot\text{K)}$ by dividing by $1000$:
$$\Delta S^\circ = \frac{+108.7\text{ J/(mol}\cdot\text{K)}}{1000\text{ J/kJ}} = +0.1087\text{ kJ/(mol}\cdot\text{K)}$$

**Step 2 — Plug into $\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ$ at $T = 298\text{ K}$.**
$$\Delta G^\circ = (+25.7\text{ kJ/mol}) - (298\text{ K})(0.1087\text{ kJ/(mol}\cdot\text{K)})$$
$$\Delta G^\circ = 25.7 - 32.39 = -6.69\text{ kJ/mol} \approx -6.7\text{ kJ/mol}$$

Because **$\Delta G^\circ < 0$**, the cold pack dissolves **spontaneously** at room temperature! Even though breaking up the crystal costs $+25.7\text{ kJ/mol}$ of enthalpy, the entropy boost ($-T\Delta S^\circ = -32.4\text{ kJ/mol}$) overpowers it.

**Step 3 — Find the crossover temperature where $\Delta G^\circ = 0$.**
Set $\Delta H^\circ - T\Delta S^\circ = 0$ and solve for $T$:
$$T = \frac{\Delta H^\circ}{\Delta S^\circ} = \frac{25.7\text{ kJ/mol}}{0.1087\text{ kJ/(mol}\cdot\text{K)}} = 236.43\text{ K} \approx 236.4\text{ K}$$
Converting to Celsius: $236.43 - 273.15 = -36.7^\circ\text{C}$.

Since $\Delta H > 0$ and $\Delta S > 0$, this process is spontaneous at any temperature *above* $236.4\text{ K}$ (assuming liquid water is available — in real life, pure water freezes at $0^\circ\text{C}$, so you can't actually use a water cold pack at $-30^\circ\text{C}$, though salt lowers freezing point!). Room temperature ($298\text{ K}$) is comfortably above the crossover point, so the entropy drive wins decisively.

---

## 4. Watch Out! Common Traps

1. **Trap: "Breaking bonds releases energy."**
   * **Reality:** Breaking a chemical bond *always* requires putting energy **in** (endothermic). Forming a chemical bond *always* releases energy **out** (exothermic). Even in biology when people talk about "high-energy ATP bonds," the energy payoff comes from forming *stronger, more stable* bonds in the products than the weaker bonds broken in ATP!
2. **Trap: "The reaction felt hot, so $\Delta H$ must be positive!"**
   * **Reality:** Backwards! Your hand is part of the **surroundings**, not the system. If your hand feels warm, heat *left* the chemical system and flowed into you — so the system *lost* energy and $\Delta H < 0$ (exothermic).
3. **Trap: Mixing joules with kilojoules (or Celsius with Kelvin) in $\Delta G = \Delta H - T\Delta S$.**
   * **Reality:** Tables almost always report $\Delta H$ in **$\text{kJ}$** and $\Delta S$ in **$\text{J/K}$**. Forgetting to divide $\Delta S$ by $1000$ makes the $T\Delta S$ term off by a factor of **one thousand**! And $T$ in $\Delta G = \Delta H - T\Delta S$ must *always* be in **Kelvin** (never Celsius).
4. **Trap: "Spontaneous means it happens instantaneously!"**
   * **Reality:** In chemistry, *spontaneous* only means thermodynamically favored ($\Delta G < 0$) — no continuous outside energy push is needed. It says **nothing about speed**. Iron rusting is spontaneous, yet it takes months; diamond turning into graphite is spontaneous, yet it takes millions of years.

---

## 5. Quick Summary Cheat Card

| Concept / Formula | Key Equation or Rule | Units & Watch-Outs |
| :--- | :--- | :--- |
| **First Law & Calorimetry** | $q = m c \Delta T$, and $q_{\text{rxn}} = -q_{\text{solution}}$ | $q$ in $\text{J}$; $c_{\text{water}} = 4.184\text{ J/(g}\cdot^\circ\text{C)}$; $\Delta T = T_f - T_i$ |
| **Bond Energies** | $\Delta H_{\text{rxn}} \approx \sum \text{BE(broken)} - \sum \text{BE(formed)}$ | Breaking $= +$ (absorbs); Forming $= -$ (releases) |
| **Hess's Law** | Add step $\Delta H$'s; reverse $\rightarrow$ flip sign; $\times n \rightarrow \times n$ | Enthalpy is a state function (altitude analogy) |
| **Enthalpies of Formation** | $\Delta H^\circ_{\text{rxn}} = \sum n\Delta H^\circ_f(\text{prod}) - \sum m\Delta H^\circ_f(\text{react})$ | $\Delta H^\circ_f = 0$ for elements in standard state |
| **Entropy ($\Delta S$)** | Ways to arrange particles & spread energy | $\Delta S > 0$: solid $\rightarrow$ liquid $\rightarrow$ gas, more gas moles, dissolving |
| **Gibbs Free Energy** | $\Delta G = \Delta H - T\Delta S$ | **$T$ in Kelvin!** Convert $\Delta S$ to $\text{kJ/K}$! $\Delta G < 0 \rightarrow$ spontaneous |
| **4-Quadrant Rule** | $(-,+)$ always; $(+,-)$ never; $(-,-)$ low $T$; $(+,+)$ high $T$ | Crossover temperature: $T = \Delta H / \Delta S$ |

---

## 6. Check Yourself

Try every problem on paper before opening the solutions!

1. **(Conceptual — Signs of $\Delta H$ and $\Delta S$)** Predict the signs ($+$ or $-$) of both $\Delta H$ and $\Delta S$ for **(a)** liquid water boiling into steam, and **(b)** liquid water freezing into ice. Explain each sign in one sentence.
2. **(Conceptual + Calculation — Bond Energies)** Hydrogen fuel reacts cleanly with oxygen:
   $$2\,\text{H}_2(g) + \text{O}_2(g) \rightarrow 2\,\text{H}_2\text{O}(g)$$
   Using average bond energies ($\text{H}-\text{H} = 436\text{ kJ/mol}$, $\text{O}=\text{O} = 498\text{ kJ/mol}$, $\text{O}-\text{H} = 463\text{ kJ/mol}$), estimate $\Delta H_{\text{rxn}}$ and explain *in terms of bond strength* why the reaction is exothermic. *(Hint: Each $\text{H}_2\text{O}$ molecule has TWO $\text{O}-\text{H}$ bonds!)*
3. **(Calculation — Calorimetry)** How many kilojoules ($\text{kJ}$) of heat are needed to warm a mug holding $250.0\text{ g}$ of water ($c = 4.184\text{ J/(g}\cdot^\circ\text{C)}$) from $20.0^\circ\text{C}$ to $80.0^\circ\text{C}$?
4. **(Calculation — Standard Enthalpies of Formation)** Natural gas stoves burn methane:
   $$\text{CH}_4(g) + 2\,\text{O}_2(g) \rightarrow \text{CO}_2(g) + 2\,\text{H}_2\text{O}(l)$$
   Given $\Delta H^\circ_f$ values in $\text{kJ/mol}$: $\text{CH}_4(g) = -74.8$, $\text{CO}_2(g) = -393.5$, $\text{H}_2\text{O}(l) = -285.8$, and $\text{O}_2(g) = 0$. Calculate $\Delta H^\circ_{\text{rxn}}$.
5. **(Calculation — Gibbs Free Energy & Kiln Temperature)** Cement factories decompose limestone ($\text{CaCO}_3$) into quicklime ($\text{CaO}$) and carbon dioxide:
   $$\text{CaCO}_3(s) \rightarrow \text{CaO}(s) + \text{CO}_2(g)$$
   For this reaction, $\Delta H^\circ = +178.3\text{ kJ/mol}$ and $\Delta S^\circ = +160.5\text{ J/(mol}\cdot\text{K)}$.
   **(a)** Calculate $\Delta G^\circ$ at $298\text{ K}$ ($25^\circ\text{C}$). Is limestone decomposition spontaneous at room temperature?
   **(b)** Above what minimum temperature (in Kelvin and $^\circ\text{C}$) does the reaction become spontaneous?
6. **(Stretch — Hess's Law + Spontaneity Prediction)** Ethene gas reacts with hydrogen to make ethane gas:
   $$\text{C}_2\text{H}_4(g) + \text{H}_2(g) \rightarrow \text{C}_2\text{H}_6(g)$$
   **(a)** Use Hess's Law and the three combustion equations below to find $\Delta H$ for this reaction:
   * (1) $\text{C}_2\text{H}_4(g) + 3\,\text{O}_2(g) \rightarrow 2\,\text{CO}_2(g) + 2\,\text{H}_2\text{O}(l) \qquad \Delta H = -1411.0\text{ kJ}$
   * (2) $\text{C}_2\text{H}_6(g) + \frac{7}{2}\text{O}_2(g) \rightarrow 2\,\text{CO}_2(g) + 3\,\text{H}_2\text{O}(l) \qquad \Delta H = -1560.0\text{ kJ}$
   * (3) $\text{H}_2(g) + \frac{1}{2}\text{O}_2(g) \rightarrow \text{H}_2\text{O}(l) \qquad \Delta H = -285.8\text{ kJ}$
   **(b)** Looking at the moles of gas on each side, predict the sign of $\Delta S$, and use the 4-quadrant rule to state whether this reaction is favored at **low** or **high** temperatures.

---

## 7. Step-by-Step Solutions

<details>
<summary>Click to reveal step-by-step solutions</summary>

1. **Signs of $\Delta H$ and $\Delta S$:**
   * **(a) Boiling water ($\text{H}_2\text{O}(l) \rightarrow \text{H}_2\text{O}(g)$):** $\Delta H > 0$ (endothermic — you must put heat in to break hydrogen bonds between water molecules) and $\Delta S > 0$ (gas molecules spread across huge space with far more possible arrangements than liquid molecules).
   * **(b) Freezing water ($\text{H}_2\text{O}(l) \rightarrow \text{H}_2\text{O}(s)$):** $\Delta H < 0$ (exothermic — forming rigid hydrogen-bond connections in ice releases heat) and $\Delta S < 0$ (molecules lock into a fixed crystal pattern with fewer microstates).

2. **Bond Energies for $2\,\text{H}_2(g) + \text{O}_2(g) \rightarrow 2\,\text{H}_2\text{O}(g)$:**
   * **Bonds broken (reactants):** $2\text{ mol}$ of $\text{H}-\text{H}$ plus $1\text{ mol}$ of $\text{O}=\text{O}$:
     $$\text{Broken} = 2(436) + 498 = 872 + 498 = 1370\text{ kJ}$$
   * **Bonds formed (products):** $2$ molecules of $\text{H}_2\text{O}$ contain $2 \times 2 = 4\text{ mol}$ of $\text{O}-\text{H}$ bonds:
     $$\text{Formed} = 4(463) = 1852\text{ kJ}$$
   * **Net $\Delta H_{\text{rxn}}$:**
     $$\Delta H_{\text{rxn}} \approx 1370 - 1852 = -482\text{ kJ}$$
   * **Why exothermic?** Forming the four strong $\text{O}-\text{H}$ bonds in water releases $1852\text{ kJ}$, which is $482\text{ kJ}$ *more* than the $1370\text{ kJ}$ required to break the original $\text{H}-\text{H}$ and $\text{O}=\text{O}$ bonds.

3. **Heating Water in a Mug:**
   * $\Delta T = 80.0^\circ\text{C} - 20.0^\circ\text{C} = +60.0^\circ\text{C}$.
   * $q = m c \Delta T = (250.0\text{ g})(4.184\text{ J/(g}\cdot^\circ\text{C)})(60.0^\circ\text{C}) = 62,760\text{ J}$.
   * Convert to kilojoules: $62,760\text{ J} \div 1000 = \mathbf{62.76\text{ kJ}}$ (or $62.8\text{ kJ}$ to 3 sig figs).

4. **Combustion of Methane via $\Delta H^\circ_f$:**
   * Products sum: $1\,\Delta H^\circ_f(\text{CO}_2) + 2\,\Delta H^\circ_f(\text{H}_2\text{O}(l)) = (-393.5) + 2(-285.8) = -393.5 - 571.6 = -965.1\text{ kJ}$.
   * Reactants sum: $1\,\Delta H^\circ_f(\text{CH}_4) + 2\,\Delta H^\circ_f(\text{O}_2) = (-74.8) + 2(0) = -74.8\text{ kJ}$.
   * Subtract Products minus Reactants:
     $$\Delta H^\circ_{\text{rxn}} = (-965.1) - (-74.8) = -965.1 + 74.8 = \mathbf{-890.3\text{ kJ/mol}}$$
   * Strongly exothermic — which is why natural gas heats homes and stoves so effectively!

5. **Limestone Decomposition ($\text{CaCO}_3 \rightarrow \text{CaO} + \text{CO}_2$):**
   * **(a)** Convert $\Delta S^\circ$ to $\text{kJ/(mol}\cdot\text{K)}$: $+160.5 \div 1000 = +0.1605\text{ kJ/(mol}\cdot\text{K)}$.
     $$\Delta G^\circ = 178.3 - (298)(0.1605) = 178.3 - 47.83 = \mathbf{+130.5\text{ kJ/mol}}$$
     Since $\Delta G^\circ > 0$, it is **non-spontaneous** at room temperature — thank goodness, or marble statues and limestone cliffs would crumble into powder!
   * **(b)** Set $\Delta G^\circ = 0$:
     $$T = \frac{\Delta H^\circ}{\Delta S^\circ} = \frac{178.3\text{ kJ/mol}}{0.1605\text{ kJ/(mol}\cdot\text{K)}} = \mathbf{1111\text{ K}}$$
     In Celsius: $1111 - 273.15 \approx \mathbf{838^\circ\text{C}}$. Above $838^\circ\text{C}$ (inside an industrial cement kiln), $\Delta G$ turns negative and limestone decomposes spontaneously.

6. **Hess's Law for Ethene Hydrogenation:**
   * **(a)** Match reactants and products:
     * Keep (1) to get $\text{C}_2\text{H}_4(g)$ on the left: $\Delta H_1 = -1411.0\text{ kJ}$.
     * Keep (3) to get $\text{H}_2(g)$ on the left: $\Delta H_3 = -285.8\text{ kJ}$.
     * **Reverse** (2) to put $\text{C}_2\text{H}_6(g)$ on the right: $-\Delta H_2 = +1560.0\text{ kJ}$.
   * Verify cancellations when summing (1) + (3) + reverse(2):
     * $\text{O}_2(g)$: $3 + \frac{1}{2} = \frac{7}{2}$ on the left cancels $\frac{7}{2}$ on the right.
     * $\text{CO}_2(g)$: $2$ on the right cancels $2$ on the left.
     * $\text{H}_2\text{O}(l)$: $2 + 1 = 3$ on the right cancels $3$ on the left.
     * Remaining equation: $\text{C}_2\text{H}_4(g) + \text{H}_2(g) \rightarrow \text{C}_2\text{H}_6(g)$ (exact match!).
   * Sum enthalpies:
     $$\Delta H = (-1411.0) + (-285.8) + 1560.0 = \mathbf{-136.8\text{ kJ}}$$
   * **(b)** Two moles of gas combine into just one mole of gas, so entropy decreases (**$\Delta S < 0$**). Since $\Delta H < 0$ and $\Delta S < 0$, this reaction sits in the $(-,-)$ quadrant and is thermodynamically favored at **low temperatures** (where the favorable enthalpy term outweighs the opposing $-T\Delta S$ term).

</details>

---

## Bridge to the Next Chapter

Thermodynamics just gave you a crystal ball for whether a reaction *wants* to happen ($\Delta G < 0$). Yet something feels incomplete! A diamond sitting on a table has $\Delta G < 0$ to turn into humble pencil graphite, and a log of wood surrounded by oxygen has a huge negative $\Delta G$ to burn — yet neither happens right now while you stare at them.

Why do some thermodynamically favored reactions explode in a microsecond while others take a billion years? To find out, we need to zoom in on colliding molecules and climb the energy hill between reactants and products in [Chapter 13: Chemical Kinetics](./ch13-chemical-kinetics.md).
