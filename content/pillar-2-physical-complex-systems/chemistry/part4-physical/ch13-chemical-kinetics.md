# Chapter 13: Chemical Kinetics — How Fast Reactions Run and How to Control Them

> **Big Idea in One Sentence:** Even when a reaction wants to happen thermodynamically, molecules can only react when they collide hard enough and at the right angle to climb the activation-energy hill — and changing concentration, temperature, surface area, or catalysts lets us speed up or slow down that climb.

> **Prerequisites:** [Chapter 8: Intermolecular Forces & Phases](../part2-bonding/ch08-intermolecular-forces-and-phases.md) (Kinetic Molecular Theory), [Chapter 11: Stoichiometry & Solutions](../part3-reactions/ch11-stoichiometry-and-solutions.md) (molarity), [Chapter 12: Thermochemistry & Thermodynamics](./ch12-thermochemistry-and-thermodynamics.md) ($\Delta H$ and $\Delta G$), and the [Math Survival Kit](../reference/math-survival-kit.md) (exponents and ratios).

---

## 1. The Everyday Hook

Here is one of the coolest ironies in science: **diamonds are not forever.**

If you plug diamond turning into plain pencil graphite ($\text{C}_{\text{diamond}} \rightarrow \text{C}_{\text{graphite}}$) into the Gibbs free energy equation from Chapter 12, you get $\Delta G^\circ = -2.9\text{ kJ/mol}$. Because $\Delta G^\circ < 0$, turning a diamond ring into pencil lead is **thermodynamically spontaneous** at room temperature!

So why aren't jewelers panicking as their diamonds crumble into gray dust? Because **thermodynamics** only answers *"Will this reaction happen on its own?"* — it says *nothing* about speed! Turning diamond into graphite requires snapping massive numbers of rigid carbon-carbon covalent bonds at once, which takes billions of years at room temperature.

Meanwhile, a spark in a firework ignites in a fraction of a second, milk sours in a day on the counter (but lasts a week in the fridge), and enzymes inside your body digest lunch in hours instead of centuries. The study of reaction speeds — and the step-by-step molecular choreography behind them — is **chemical kinetics**.

---

## 2. Step-by-Step Story

### 2.1 Thermodynamics vs. Kinetics: Destination vs. Travel Time

Think of a chemical reaction like hiking from a high valley to a deeper valley with a tall mountain pass sitting in between:

* **Thermodynamics ($\Delta H, \Delta G$)** compares only the **start and end elevations** ("Is the destination lower than where I started?").
* **Kinetics (reaction rate & activation energy)** looks at the **height of the mountain pass in the middle** ("How hard is it to climb over the pass, and how fast can travelers cross it?").

A reaction can be strongly favored ($\Delta G \ll 0$) yet practically frozen if the middle pass is huge — like diamonds turning to graphite, or a wooden desk sitting safely in oxygen-rich air without bursting into flames.

### 2.2 Defining Reaction Rate

**Reaction rate** measures how fast reactants disappear or products appear per unit time, usually in molarity per second ($\text{M/s}$, or $\text{mol/(L}\cdot\text{s)}$):

$$\text{Rate of disappearance of reactant } A = -\frac{\Delta [A]}{\Delta t} \qquad \text{Rate of appearance of product } B = +\frac{\Delta [B]}{\Delta t}$$

Square brackets like $[A]$ always mean **molar concentration** in $\text{mol/L}$. Why the minus sign in front of $\Delta[A]$? Because reactant concentration *drops* ($\Delta[A]$ is negative), and adding a minus sign ensures reaction rates are always reported as positive numbers!

Watch stoichiometry, too. In $2\,\text{N}_2\text{O}_5(g) \rightarrow 4\,\text{NO}_2(g) + \text{O}_2(g)$, every time $1\text{ mol}$ of $\text{O}_2$ appears, $4\text{ mol}$ of $\text{NO}_2$ appear and $2\text{ mol}$ of $\text{N}_2\text{O}_5$ disappear. To report one single **overall reaction rate**, chemists divide each species' rate by its balanced coefficient:

$$\text{Overall Rate} = -\frac{1}{2}\frac{\Delta[\text{N}_2\text{O}_5]}{\Delta t} = +\frac{1}{4}\frac{\Delta[\text{NO}_2]}{\Delta t} = +\frac{\Delta[\text{O}_2]}{\Delta t}$$

### 2.3 Collision Theory and Activation Energy ($E_a$)

Why don't two gases mixed in a flask react the instant they touch? **Collision Theory** gives a brilliantly simple physical picture: *for two molecules to react, they must collide — AND the collision must pass two strict tests:*

1. **Enough Energy:** The molecules must smash together with at least a minimum threshold of kinetic energy called the **activation energy ($E_a$)** to start stretching and breaking existing bonds.
2. **Right Orientation:** The reactive parts of the molecules must hit at the proper geometric angle! A high-speed crash at the wrong angle just bounces off harmlessly, like trying to fit a key into a lock sideways.

```text
  BAD ORIENTATION (bounces off):    C≡O  -->  <--  O-N=O   (O hits O: no reaction!)
  GOOD ORIENTATION (reacts!):       O≡C  -->  <--  O-N=O   (C hits O -> O=C=O + N=O!)
```

At the very peak of the energy hill, old bonds are half-broken and new bonds are half-formed in an ultra-brief, unstable arrangement called the **transition state** (or **activated complex**). You cannot bottle a transition state — it exists for less than a trillionth of a second before either tumbling forward into products or sliding back to reactants.

```text
   Potential
   Energy
     ^
     |             [Transition State]
     |                    *   <-- Uncatalyzed peak (tall hill!)
     |                  /   \
     |         E_a     /  .  \
     |        (uncat) / .   . \   <-- Dotted curve = Catalyzed pathway
     |               / .     . \      (lower E_a, DIFFERENT route!)
     |  [Reactants]--*         \
     |                 |        \
     |                 | ΔH < 0  \
     |                 v          *--[Products]
     +------------------------------------------->
                   Reaction Progress
```

Notice two crucial features of that diagram:
* **$E_a$** is measured from the **reactants up to the peak** (never from zero!).
* **$\Delta H$** is the vertical gap between **reactants and products** — notice that adding a catalyst lowers $E_a$ dramatically while leaving $\Delta H$ completely unchanged!

### 2.4 The 5 Factors That Control Reaction Speed

Collision Theory makes it effortless to predict what speeds up or slows down *any* reaction — just ask: *"Does this increase collision frequency, collision energy, or lower the $E_a$ hill?"*

| Factor | How to Speed Up a Reaction | Particle-Level Reason (Collision Theory) |
| :--- | :--- | :--- |
| **1. Concentration (or Gas Pressure)** | Pack more particles into the same volume | Crowded rooms cause more collisions per second $\rightarrow$ faster rate. |
| **2. Temperature** | Heat the mixture up | Particles move faster (slightly more collisions), AND far more crucially, a **much larger fraction of molecules have kinetic energy $\ge E_a$**! |
| **3. Surface Area** | Crush a solid into fine powder | Reactions with solids only happen on exposed surfaces; powder exposes millions more surface atoms at once. |
| **4. Nature of Reactants** | Simpler ions/weaker bonds react faster | Dissolved ions ($\text{Ag}^+ + \text{Cl}^-$) snap together almost instantly (tiny $E_a$), whereas breaking strong covalent bonds takes more energy. |
| **5. Catalysts** | Add a catalyst (like a metal surface or biological enzyme) | Provides an **alternate reaction pathway with a lower $E_a$**, without being permanently consumed! |

Let us zoom in on **Factor 2 (Temperature)** because it surprises almost everyone. Warming a room-temperature reaction by just $10^\circ\text{C}$ only increases average molecular speed by about $2\%$ — yet it often **doubles** the reaction rate! Why?

Remember the **Maxwell-Boltzmann distribution**: in any sample of matter, molecules do not all move at the same speed. Most cruise near the average, while a tiny fraction zoom around in the high-energy tail. Only molecules past the $E_a$ cutoff can react! Raising the temperature shifts and flattens the speed curve to the right, dramatically multiplying the fraction of molecules past the $E_a$ line:

```text
  Number of
  Molecules
     ^        Cooler T (tall, narrow peak)
     |         /\
     |        /  \      Warmer T (shifts right)
     |       /    \    ___
     |      /      \  /   \       | <-- E_a cutoff line
     |     /        \/     \      |
     |    /         /\      \     |### <-- Much bigger shaded tail
     |   /         /  \      \____|######   of molecules with E >= E_a!
     +----------------------------|----------> Molecular Kinetic Energy
```

And look closely at **Factor 5 (Catalysts)**. A common myth is that a catalyst "pushes molecules harder" or "adds energy." No! A catalyst is like carving a **tunnel through a mountain** instead of climbing over the snowy summit. The starting and ending altitudes ($\Delta H$ and $\Delta G$) stay identical, the catalyst itself emerges chemically unchanged at the end (so a tiny pinch can catalyze millions of cycles), and far more molecules have enough energy to pass through the lower-$E_a$ tunnel.

### 2.5 Rate Laws and Reaction Order (Zero Calculus Needed!)

How strongly does concentration affect speed? Chemists capture this in an experimentally measured **rate law**:

$$\text{Rate} = k\,[A]^m\,[B]^n$$

* **$k$** is the **rate constant** — a number that stays fixed at a given temperature (but grows sharply when you heat the reaction or add a catalyst!).
* **$m$ and $n$** are the **reaction orders** with respect to reactants $A$ and $B$ (usually $0, 1,$ or $2$).
* **$m + n$** is the **overall reaction order**.

Here is what each order means when you **double** a reactant's concentration (holding everything else constant):
* **Zero order ($m = 0$):** Doubling $[A]$ multiplies the rate by $2^0 = 1$ (**no effect!** Changing $[A]$ does not speed up the reaction at all).
* **First order ($m = 1$):** Doubling $[A]$ multiplies the rate by $2^1 = 2$ (**doubles** the rate).
* **Second order ($m = 2$):** Doubling $[A]$ multiplies the rate by $2^2 = 4$ (**quadruples** the rate!).

**Golden rule of rate laws:** You **cannot** read the exponents $m$ and $n$ off the overall balanced chemical equation! They must come from **experimental lab data** (like the initial-rates tables in Worked Example 1).

### 2.6 Half-Life Intuition ($t_{1/2}$)

As a reaction runs, reactants get used up, so collisions become rarer and the reaction naturally slows down. A super intuitive way to track how fast a substance disappears is its **half-life ($t_{1/2}$)**: the time it takes for **half** of the remaining reactant to be used up.

For any **first-order** process (including radioactive decay and how your liver clears most medicines and caffeine!), the half-life is **completely constant** — it does *not* depend on how much you started with!

* After $1$ half-life: $\frac{1}{2}$ ($50\%$) remains.
* After $2$ half-lives: $\frac{1}{4}$ ($25\%$) remains.
* After $3$ half-lives: $\frac{1}{8}$ ($12.5\%$) remains.
* After $n$ half-lives: $\left(\frac{1}{2}\right)^n$ of the starting amount remains.

First-order half-life also connects directly to the rate constant $k$ through one simple algebra shortcut (the $0.693$ comes from the natural logarithm of $2$ — no calculus needed!):

$$t_{1/2} = \frac{0.693}{k}$$

A big rate constant $k$ means a *short* half-life (fast disappearance); a tiny $k$ means a *long* half-life (slow disappearance).

### 2.7 Reaction Mechanisms: Behind the Curtain

Why didn't the exponents in a rate law match the overall balanced equation? Because most reactions do **not** happen in one giant multi-molecule crash! Imagine four separate gas molecules trying to collide at the exact same instant at the exact right angles — virtually impossible!

Instead, most reactions unfold as a sequence of simple one- or two-molecule collisions called **elementary steps**. That full step-by-step sequence is the **reaction mechanism**.

Think of an assembly line — or a three-lane highway narrowing down to a **one-lane tollbooth**:

```mermaid
flowchart LR
    A["Reactants enter"] --> B["Step 1: Fast (3-lane highway)"]
    B --> C["Step 2: SLOW (1-lane tollbooth = Rate-Determining Step!)"]
    C --> D["Step 3: Fast (3-lane highway)"]
    D --> E["Products exit"]
```

No matter how wide the road is before or after the tollbooth, **cars can only exit as fast as the slowest bottleneck lets them through!** In chemistry, the slowest elementary step is called the **rate-determining step (RDS)**.

> **Analogy check:** Where does the tollbooth analogy break down? In real chemistry, a fast step *before* the slow step can run backward and build up an equilibrium pool of intermediate molecules, whereas cars at a tollbooth don't magically drive in reverse back into reactants! Still, for any mechanism whose first step is the slow bottleneck, the bottleneck controls the entire rate law directly.

Three rules let you decode any reaction mechanism like a pro:
1. **The elementary steps must add up** to the overall balanced chemical equation.
2. **Intermediates vs. Catalysts:**
   * An **intermediate** is *made* in an earlier step and *used up* in a later step (never there at the start or end).
   * A **catalyst** is *used* in an earlier step and *regenerated* in a later step (present at both start and end, unchanged!).
3. **Only for an elementary step** can you use the step's coefficients directly as exponents in its rate law — so if Step 1 is the slow RDS, its reactants and coefficients directly give the overall rate law!

---

## 3. Gentle Math & Worked Examples

### Worked Example 1: Finding a Rate Law from Experimental Data

**Problem:** Nitric oxide reacts with hydrogen gas at $800^\circ\text{C}$:
$$2\,\text{NO}(g) + 2\,\text{H}_2(g) \rightarrow \text{N}_2(g) + 2\,\text{H}_2\text{O}(g)$$
The following initial-rate measurements were collected in three trials:

| Trial | Initial $[\text{NO}]$ ($\text{M}$) | Initial $[\text{H}_2]$ ($\text{M}$) | Initial Rate ($\text{M/s}$) |
| :---: | :---: | :---: | :---: |
| 1 | $0.10$ | $0.10$ | $0.20$ |
| 2 | $0.20$ | $0.10$ | $0.80$ |
| 3 | $0.10$ | $0.30$ | $0.60$ |

**(a)** Find the reaction order for $\text{NO}$ and for $\text{H}_2$, and write the rate law.
**(b)** Calculate the rate constant $k$ (with proper units!).
**(c)** Predict the initial rate when $[\text{NO}] = 0.30\text{ M}$ and $[\text{H}_2] = 0.20\text{ M}$.

**Step 1 — Find the order for $\text{NO}$ ($m$) by picking two trials where $[\text{H}_2]$ stays constant.**
Compare **Trial 2** and **Trial 1** ($[\text{H}_2]$ stays at $0.10\text{ M}$):
* $[\text{NO}]$ changes by $\frac{0.20}{0.10} = 2$ (doubled).
* Rate changes by $\frac{0.80}{0.20} = 4$ (quadrupled).
* Ask: $2^m = 4 \implies \mathbf{m = 2}$ (second order in $\text{NO}$!).

**Step 2 — Find the order for $\text{H}_2$ ($n$) by picking two trials where $[\text{NO}]$ stays constant.**
Compare **Trial 3** and **Trial 1** ($[\text{NO}]$ stays at $0.10\text{ M}$):
* $[\text{H}_2]$ changes by $\frac{0.30}{0.10} = 3$ (tripled).
* Rate changes by $\frac{0.60}{0.20} = 3$ (tripled).
* Ask: $3^n = 3 \implies \mathbf{n = 1}$ (first order in $\text{H}_2$!).

**Rate Law:**
$$\text{Rate} = k\,[\text{NO}]^2\,[\text{H}_2]$$
Notice that even though the balanced equation has $2\,\text{H}_2$, the order for $\text{H}_2$ is **$1$**, NOT $2$! Overall reaction order $= 2 + 1 = 3$ (third order overall).

**Step 3 — Solve for $k$ using any trial (let us use Trial 1).**
$$0.20\text{ M/s} = k\,(0.10\text{ M})^2\,(0.10\text{ M}) = k\,(0.0010\text{ M}^3)$$
$$k = \frac{0.20\text{ M/s}}{0.0010\text{ M}^3} = \mathbf{200\text{ M}^{-2}\text{s}^{-1}}$$

**Step 4 — Predict the new rate at $[\text{NO}] = 0.30\text{ M}$ and $[\text{H}_2] = 0.20\text{ M}$.**
$$\text{Rate} = (200\text{ M}^{-2}\text{s}^{-1})(0.30\text{ M})^2(0.20\text{ M}) = 200 \times 0.09 \times 0.20 = \mathbf{3.6\text{ M/s}}$$

---

### Worked Example 2: Half-Life in Action (Caffeine in Your Bloodstream)

**Problem:** Your body clears caffeine through a roughly first-order process with an average half-life of $t_{1/2} = 5.0\text{ hours}$. Suppose someone drinks a caffeinated beverage containing $160\text{ mg}$ of caffeine at $2:00\text{ PM}$.
**(a)** How many milligrams of caffeine remain in their system $15.0\text{ hours}$ later (at $5:00\text{ AM}$)?
**(b)** How many total hours after $2:00\text{ PM}$ will it take for the amount to drop to $10\text{ mg}$?

**Step 1 — Count how many half-lives fit into $15.0\text{ hours}$.**
$$\text{Number of half-lives } (n) = \frac{15.0\text{ hours}}{5.0\text{ hours/half-life}} = 3\text{ half-lives}$$

**Step 2 — Halve the starting amount 3 times (or multiply by $(\frac{1}{2})^3$).**
* Start ($0\text{ h}$): $160\text{ mg}$
* After $1$ half-life ($5.0\text{ h}$): $160 \div 2 = 80\text{ mg}$
* After $2$ half-lives ($10.0\text{ h}$): $80 \div 2 = 40\text{ mg}$
* After $3$ half-lives ($15.0\text{ h}$): $40 \div 2 = \mathbf{20\text{ mg}}$

Formula check: $160 \times \left(\frac{1}{2}\right)^3 = 160 \times \frac{1}{8} = 20\text{ mg}$.

**Step 3 — Find the time to reach $10\text{ mg}$.**
Going from $20\text{ mg}$ to $10\text{ mg}$ is exactly **1 more half-life**, making $4$ half-lives total:
$$\text{Total time} = 4 \times 5.0\text{ hours} = \mathbf{20.0\text{ hours}}$$
*(That's why drinking strong caffeine late in the afternoon can still affect sleep at midnight!)*

---

### Worked Example 3: Dissecting the "Elephant Toothpaste" Mechanism

**Problem:** Hydrogen peroxide ($\text{H}_2\text{O}_2$) slowly breaks down into water and oxygen gas on its own, but adding potassium iodide ($\text{I}^-$ ions) makes foam shoot out of a graduated cylinder in seconds! Chemists proposed this two-step mechanism:
* **Step 1 (slow):** $\text{H}_2\text{O}_2(aq) + \text{I}^-(aq) \rightarrow \text{H}_2\text{O}(l) + \text{IO}^-(aq)$
* **Step 2 (fast):** $\text{H}_2\text{O}_2(aq) + \text{IO}^-(aq) \rightarrow \text{H}_2\text{O}(l) + \text{O}_2(g) + \text{I}^-(aq)$

**(a)** Find the overall balanced reaction.
**(b)** Identify the catalyst and the reaction intermediate.
**(c)** Write the rate law predicted by this mechanism.

**Step 1 — Add the two steps together and cancel species appearing on both sides.**
* Left side total: $2\,\text{H}_2\text{O}_2(aq) + \text{I}^-(aq) + \text{IO}^-(aq)$
* Right side total: $2\,\text{H}_2\text{O}(l) + \text{O}_2(g) + \text{IO}^-(aq) + \text{I}^-(aq)$
* Both $\text{I}^-(aq)$ and $\text{IO}^-(aq)$ cancel cleanly!
* **Overall reaction:**
  $$2\,\text{H}_2\text{O}_2(aq) \rightarrow 2\,\text{H}_2\text{O}(l) + \text{O}_2(g)$$
  *(Atom check: $4\text{ H}, 4\text{ O}$ on both sides; charge check: $0$ on both sides!)*

**Step 2 — Tell the catalyst apart from the intermediate.**
* **Catalyst = $\text{I}^-(aq)$:** It enters as a reactant in Step 1 and comes right back out unchanged as a product in Step 2.
* **Intermediate = $\text{IO}^-(aq)$:** It is *produced* in Step 1 and immediately *consumed* in Step 2 — it was never added at the start and none remains at the end.

**Step 3 — Write the predicted rate law from the slow step (RDS).**
Step 1 is the slow bottleneck, and it involves one molecule of $\text{H}_2\text{O}_2$ colliding with one ion of $\text{I}^-$:
$$\text{Rate} = k\,[\text{H}_2\text{O}_2][\text{I}^-]$$
Notice how the catalyst $\text{I}^-$ *does* appear in the rate law — adding more $\text{I}^-$ directly speeds up the bottleneck!

---

## 4. Watch Out! Common Traps

1. **Trap: Reading reaction orders directly off the overall balanced equation.**
   * **Reality:** For $2\,\text{NO} + 2\,\text{H}_2 \rightarrow \text{N}_2 + 2\,\text{H}_2\text{O}$, you might guess $\text{Rate} = k[\text{NO}]^2[\text{H}_2]^2$. Wrong! Experiment shows it is first order in $\text{H}_2$. You can ONLY use coefficients as exponents for a single **elementary step**, never for an overall reaction.
2. **Trap: Thinking a catalyst "gives molecules extra energy" or changes $\Delta H$.**
   * **Reality:** A catalyst never changes the starting or ending energy of the molecules ($\Delta H$ and $\Delta G$ stay identical). It simply creates a **new, lower-energy pathway** (lower $E_a$), like digging a tunnel through a mountain.
3. **Trap: Confusing intermediates with catalysts in a mechanism.**
   * **Reality:** Both cancel out when you sum the steps! Tell them apart by asking **which came first**: a **catalyst** goes IN first and comes OUT later (start $\rightarrow$ end); an **intermediate** is MADE first and USED UP later (middle only).
4. **Trap: Thinking faster reactions release more heat (or vice versa).**
   * **Reality:** Speed ($E_a$) and total energy released ($\Delta H$) are independent! A tiny-$\Delta H$ reaction with a low $E_a$ can finish in a millisecond, while a huge-$\Delta H$ reaction with a tall $E_a$ (like gasoline sitting calmly in a car tank until a spark hits) waits indefinitely.

---

## 5. Quick Summary Cheat Card

| Concept | Key Idea or Formula | Quick Check |
| :--- | :--- | :--- |
| **Reaction Rate** | $\text{Rate} = -\frac{1}{a}\frac{\Delta[A]}{\Delta t} = +\frac{1}{b}\frac{\Delta[B]}{\Delta t}$ | Always positive; units usually $\text{M/s}$ |
| **Collision Theory** | Effective collision = Energy $\ge E_a$ **AND** proper orientation | Both tests must pass! |
| **5 Rate Factors** | Concentration, Temperature, Surface Area, Nature of Reactants, Catalyst | Heating expands the Maxwell-Boltzmann tail past $E_a$ |
| **Catalyst** | Lowers $E_a$ via an alternate mechanism; NOT consumed | Never changes $\Delta H$ or $\Delta G$ |
| **Rate Law** | $\text{Rate} = k[A]^m[B]^n$ (orders from experiment only!) | $0\text{th}$: no change; $1\text{st}$: $\times 2 \rightarrow \times 2$; $2\text{nd}$: $\times 2 \rightarrow \times 4$ |
| **First-Order Half-Life** | $N_{\text{left}} = N_0\left(\frac{1}{2}\right)^n$, and $t_{1/2} = \frac{0.693}{k}$ | Constant $t_{1/2}$ regardless of starting amount |
| **Mechanisms** | Elementary steps sum to overall reaction; slow step = RDS | Catalyst: in then out; Intermediate: made then used |

---

## 6. Check Yourself

1. **(Conceptual — Thermodynamics vs. Kinetics)** **(a)** A dry wooden log sits surrounded by oxygen gas, and burning wood has a huge negative $\Delta G$. Why doesn't the log burst into flames on its own at room temperature? **(b)** Name the **two** conditions colliding molecules must satisfy for a collision to actually produce a reaction.
2. **(Conceptual — Surface Area & Catalysts)** **(a)** Why can fine sugar dust floating in the air of a candy factory explode violently if sparked, while a solid sugar cube barely chars when you hold a match to it? **(b)** Does adding a catalyst change $E_a$, $\Delta H$, or both? Explain briefly.
3. **(Calculation — Stoichiometric Reaction Rates)** Consider the decomposition of dinitrogen pentoxide:
   $$2\,\text{N}_2\text{O}_5(g) \rightarrow 4\,\text{NO}_2(g) + \text{O}_2(g)$$
   Over a $30.0\text{ s}$ interval, the concentration of $\text{N}_2\text{O}_5$ drops from $0.80\text{ M}$ to $0.50\text{ M}$. Calculate **(a)** the average rate of disappearance of $\text{N}_2\text{O}_5$, and **(b)** the average rates of appearance of $\text{NO}_2$ and $\text{O}_2$ during that same $30.0\text{ s}$ interval.
4. **(Calculation — Experimental Rate Law with a Twist!)** For the reaction $A + 2B \rightarrow C$, lab experiments gave:

   | Trial | $[A]$ ($\text{M}$) | $[B]$ ($\text{M}$) | Initial Rate ($\text{M/s}$) |
   | :---: | :---: | :---: | :---: |
   | 1 | $0.10$ | $0.20$ | $0.0040$ |
   | 2 | $0.20$ | $0.20$ | $0.0080$ |
   | 3 | $0.10$ | $0.40$ | $0.0040$ |

   **(a)** Determine the reaction order with respect to $A$ and with respect to $B$, and write the rate law.
   **(b)** Find the rate constant $k$ (including its units).
   **(c)** Predict the initial rate when $[A] = 0.50\text{ M}$ and $[B] = 1.00\text{ M}$.
5. **(Calculation — Half-Life in Medicine)** Hospitals use a medical tracer called technetium-99m to image bones and organs. It undergoes first-order decay with a half-life of $6.0\text{ hours}$.
   **(a)** If a patient receives a $24.0\text{ mg}$ dose at $8:00\text{ AM}$, how many milligrams remain $24.0\text{ hours}$ later?
   **(b)** Calculate the first-order rate constant $k$ (in $\text{hr}^{-1}$).
6. **(Stretch — Decoding a Reaction Mechanism)** Scientists studied the reaction $\text{NO}_2(g) + \text{CO}(g) \rightarrow \text{NO}(g) + \text{CO}_2(g)$ at moderate temperatures and proposed this two-step mechanism:
   * **Step 1 (slow):** $\text{NO}_2(g) + \text{NO}_2(g) \rightarrow \text{NO}_3(g) + \text{NO}(g)$
   * **Step 2 (fast):** $\text{NO}_3(g) + \text{CO}(g) \rightarrow \text{NO}_2(g) + \text{CO}_2(g)$

   **(a)** Show that the two steps add up to the overall reaction.
   **(b)** Identify any reaction intermediate. Is $\text{NO}_2$ a catalyst here? Explain carefully!
   **(c)** Write the rate law predicted by this mechanism, and explain in plain English why doubling $[\text{CO}]$ has zero effect on the reaction speed.
   **(d)** On a reaction energy diagram for this two-step reaction, which step has the taller activation-energy hump?

---

## 7. Step-by-Step Solutions

<details>
<summary>Click to reveal step-by-step solutions</summary>

1. **Thermodynamics vs. Kinetics & Collision Theory:**
   * **(a)** Although wood combustion is thermodynamically favored ($\Delta G \ll 0$), it has a high **activation energy ($E_a$)**. At room temperature, almost no oxygen and wood molecules collide with enough kinetic energy to climb that hill — until a match supplies the starting push!
   * **(b)** Colliding molecules must have **(1) kinetic energy $\ge E_a$** AND **(2) the correct geometric orientation**.

2. **Surface Area & Catalysts:**
   * **(a)** Grinding sugar into fine airborne dust multiplies its **surface area** by thousands of times, allowing oxygen molecules to collide simultaneously with enormous numbers of exposed sugar molecules instead of only the outer skin of a cube.
   * **(b)** A catalyst lowers **$E_a$ only** by offering an alternate mechanism; it **never** changes $\Delta H$ (the energy difference between reactants and products stays fixed).

3. **Stoichiometric Reaction Rates for $2\,\text{N}_2\text{O}_5 \rightarrow 4\,\text{NO}_2 + \text{O}_2$:**
   * **(a)** Rate of disappearance of $\text{N}_2\text{O}_5$:
     $$-\frac{\Delta[\text{N}_2\text{O}_5]}{\Delta t} = -\frac{0.50\text{ M} - 0.80\text{ M}}{30.0\text{ s}} = -\frac{-0.30\text{ M}}{30.0\text{ s}} = \mathbf{0.010\text{ M/s}}$$
   * **(b)** Use the balanced mole ratios ($2\text{ N}_2\text{O}_5 : 4\text{ NO}_2 : 1\text{ O}_2$):
     * Overall reaction rate $= \frac{1}{2}(0.010\text{ M/s}) = 0.0050\text{ M/s}$.
     * Rate of appearance of $\text{O}_2$ ($1\times$ overall rate) $= \mathbf{0.0050\text{ M/s}}$.
     * Rate of appearance of $\text{NO}_2$ ($4\times$ overall rate, or $2\times$ rate of $\text{N}_2\text{O}_5$) $= 4(0.0050) = \mathbf{0.020\text{ M/s}}$.

4. **Experimental Rate Law (with a Zero-Order Reactant!):**
   * **(a)** Compare Trial 2 to Trial 1 ($[B]$ fixed at $0.20\text{ M}$): $[A]$ doubles ($0.10 \rightarrow 0.20$), and Rate doubles ($0.0040 \rightarrow 0.0080$). So $2^m = 2 \implies \mathbf{m = 1}$ (first order in $A$).
     Compare Trial 3 to Trial 1 ($[A]$ fixed at $0.10\text{ M}$): $[B]$ doubles ($0.20 \rightarrow 0.40$), yet Rate stays **completely unchanged** at $0.0040\text{ M/s}$! So $2^n = 1 \implies \mathbf{n = 0}$ (zero order in $B$).
     Since $[B]^0 = 1$, the rate law simplifies to:
     $$\mathbf{\text{Rate} = k\,[A]}$$
   * **(b)** Plug in Trial 1:
     $$k = \frac{\text{Rate}}{[A]} = \frac{0.0040\text{ M/s}}{0.10\text{ M}} = \mathbf{0.040\text{ s}^{-1}}$$
   * **(c)** Because $B$ is zero order, changing $[B]$ to $1.00\text{ M}$ has no effect:
     $$\text{Rate} = (0.040\text{ s}^{-1})(0.50\text{ M}) = \mathbf{0.020\text{ M/s}}$$

5. **Medical Tracer Half-Life (Technetium-99m):**
   * **(a)** Number of half-lives in $24.0\text{ hours}$: $n = \frac{24.0\text{ h}}{6.0\text{ h}} = 4\text{ half-lives}$.
     Step-by-step halving: $24.0 \rightarrow 12.0 \rightarrow 6.0 \rightarrow 3.0 \rightarrow \mathbf{1.5\text{ mg}}$.
     Formula check: $24.0 \times \left(\frac{1}{2}\right)^4 = \frac{24.0}{16} = \mathbf{1.5\text{ mg}}$.
   * **(b)** Rearrange $t_{1/2} = \frac{0.693}{k}$ to solve for $k$:
     $$k = \frac{0.693}{t_{1/2}} = \frac{0.693}{6.0\text{ hr}} = 0.1155\text{ hr}^{-1} \approx \mathbf{0.12\text{ hr}^{-1}}$$

6. **Two-Step Mechanism for $\text{NO}_2 + \text{CO} \rightarrow \text{NO} + \text{CO}_2$:**
   * **(a)** Add left and right sides:
     $$2\,\text{NO}_2 + \text{NO}_3 + \text{CO} \rightarrow \text{NO}_3 + \text{NO} + \text{NO}_2 + \text{CO}_2$$
     Cancel $\text{NO}_3$ on both sides, and cancel **one** $\text{NO}_2$ from each side, leaving:
     $$\text{NO}_2(g) + \text{CO}(g) \rightarrow \text{NO}(g) + \text{CO}_2(g)$$
   * **(b)** **Intermediate:** $\text{NO}_3(g)$ (made in Step 1, consumed in Step 2). **Is $\text{NO}_2$ a catalyst? NO!** Two molecules of $\text{NO}_2$ are consumed in Step 1 and only one is returned in Step 2, so there is a *net consumption* of one $\text{NO}_2$ — that makes $\text{NO}_2$ a normal reactant, not a catalyst!
   * **(c)** Step 1 is the slow bottleneck and requires two $\text{NO}_2$ molecules to collide, so:
     $$\mathbf{\text{Rate} = k\,[\text{NO}_2]^2}$$
     $\text{CO}$ does not enter until the fast Step 2 *after* the bottleneck! Adding extra $\text{CO}$ just makes $\text{CO}$ molecules wait around for Step 1 to produce $\text{NO}_3$, so doubling $[\text{CO}]$ cannot speed up the overall reaction.
   * **(d)** **Step 1** (the slow rate-determining step) has the **taller activation-energy hump** on the energy diagram — that higher hill is exactly why Step 1 is the bottleneck!

</details>

---

## Bridge to the Next Chapter

So far, we have treated every reaction like a one-way street: reactants cross the activation-energy hill and turn into products, and the story ends.

Wait — what happens when products *themselves* collide hard enough to climb back over the hill in the reverse direction? When the forward speed and the reverse speed finally tie, the reaction doesn't stop — it enters a breathtaking balancing act called **dynamic equilibrium**. Let us watch both directions battle to a draw in [Chapter 14: Chemical Equilibrium](./ch14-chemical-equilibrium.md).
