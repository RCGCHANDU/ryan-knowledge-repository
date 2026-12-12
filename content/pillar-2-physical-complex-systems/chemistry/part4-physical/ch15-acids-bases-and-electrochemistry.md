# Chapter 15: Acids, Bases & Electrochemistry — The Great Particle-Transfer Worlds

> **Big Idea in One Sentence:** Acid-base chemistry and electrochemistry are mirror-image particle-transfer worlds — acids and bases trade **protons ($\text{H}^+$)** to control pH and buffers, while redox reactions trade **electrons ($e^-$)** to power batteries, split water, and rust steel.

> **Prerequisites:** [Chapter 5: Chemical Bonds](../part2-bonding/ch05-chemical-bonds.md), [Chapter 11: Stoichiometry & Solutions](../part3-reactions/ch11-stoichiometry-and-solutions.md) (molarity), [Chapter 12: Thermodynamics](./ch12-thermochemistry-and-thermodynamics.md) ($\Delta G$), [Chapter 14: Chemical Equilibrium](./ch14-chemical-equilibrium.md) ($K$ and Le Chatelier), and the [Math Survival Kit](../reference/math-survival-kit.md) (base-10 logarithms).

---

## 1. The Everyday Hook

Bite into a sour lemon and your face scrunches up. Touch soapy water and it feels slippery. Plug your phone into the wall and its lithium-ion battery quietly fills back up with stored energy. Leave a steel bicycle out in the rain and orange rust blooms on the chain.

At first glance, sour lemons, slippery soap, phone batteries, and rusty chains sound like four totally unrelated topics. Yet underneath the hood, **they belong to just two giant particle-swap families**:

1. **Acid-Base Chemistry (Section A):** Molecules passing a **proton ($\text{H}^+$)** back and forth.
2. **Electrochemistry (Section B):** Atoms passing **electrons ($e^-$)** back and forth.

Even better: you can literally fuse both worlds in your kitchen by poking a zinc-coated nail and a copper penny into a lemon to light up a tiny LED! Let us explore both worlds side by side.

---

## 2. Step-by-Step Story

### Section A: Acids, Bases & Buffers (The Proton-Transfer World)

#### 2.1 Three Ways to Define Acids and Bases

Chemists sharpened the definition of acids and bases over a century, each layer zooming out to explain more reactions:

| Definition | Acid | Base | Classic Example |
| :--- | :--- | :--- | :--- |
| **Arrhenius** (water only) | Produces $\text{H}^+$ in water | Produces $\text{OH}^-$ in water | $\text{HCl} + \text{NaOH} \rightarrow \text{NaCl} + \text{H}_2\text{O}$ |
| **Brønsted-Lowry** (proton swap) | **Proton ($\text{H}^+$) donor** | **Proton ($\text{H}^+$) acceptor** | $\text{NH}_3 + \text{H}_2\text{O} \rightleftharpoons \text{NH}_4^+ + \text{OH}^-$ |
| **Lewis** (broadest — electrons!) | **Electron-pair acceptor** | **Electron-pair donor** | $\text{BF}_3 + :\text{NH}_3 \rightarrow \text{F}_3\text{B}-\text{NH}_3$ |

Why is **Brønsted-Lowry** the everyday favorite? Because bases like ammonia ($\text{NH}_3$) contain *no* $\text{OH}^-$ of their own — yet they act as bases by grabbing a proton ($\text{H}^+$) from water! And notice **Lewis** definitions: an $\text{H}^+$ ion has an empty orbital ready to *accept* a lone pair, so every Brønsted-Lowry acid is automatically a Lewis acid too (a huge bridge to Organic Chemistry in Part 5!).

In any Brønsted-Lowry reaction, species come in **conjugate acid-base pairs** that differ by **exactly one $\text{H}^+$**:

$$\text{CH}_3\text{COOH}(aq) + \text{H}_2\text{O}(l) \rightleftharpoons \text{CH}_3\text{COO}^-(aq) + \text{H}_3\text{O}^+(aq)$$

```text
  CH3COOH    +    H2O      <===>    CH3COO-         +    H3O+
   (Acid)        (Base)           (Conjugate Base)     (Conjugate Acid)
     |                                  ^
     +---- loses 1 H+ ------------------+
```

*(Note: A bare proton $\text{H}^+$ immediately latches onto a water molecule to form the **hydronium ion, $\text{H}_3\text{O}^+$**. Chemists use $\text{H}^+(aq)$ and $\text{H}_3\text{O}^+(aq)$ interchangeably!)*

#### 2.2 Strong vs. Weak Acids and Bases ($K_a$ and $K_b$)

In chemistry, **"strong" does NOT mean concentrated or dangerous!** Strong vs. weak describes *what fraction of molecules break apart (ionize) in water*:

* **Strong acids** ($\text{HCl}, \text{HBr}, \text{HI}, \text{HNO}_3, \text{H}_2\text{SO}_4$ *(first proton)*, $\text{HClO}_4$) and **strong bases** (Group 1 & heavy Group 2 hydroxides like $\text{NaOH}, \text{KOH}, \text{Ca(OH)}_2$) dissociate **$100\%$** — one-way arrow ($\rightarrow$)! Every single molecule splits into ions.
* **Weak acids** (like vinegar's acetic acid, $\text{CH}_3\text{COOH}$, or citric acid) and **weak bases** (like ammonia, $\text{NH}_3$) only ionize **partially** (often less than $5\%$), setting up an equilibrium ($\rightleftharpoons$) described by an **acid dissociation constant ($K_a$)** or **base dissociation constant ($K_b$)**:

$$\text{HA}(aq) \rightleftharpoons \text{H}^+(aq) + \text{A}^-(aq) \qquad K_a = \frac{[\text{H}^+][\text{A}^-]}{[\text{HA}]}$$

From Chapter 14, you already know how to read $K_a$: a **larger $K_a$** means more products ($\text{H}^+$) and a **stronger** acid; a tiny $K_a$ (like acetic acid's $1.8 \times 10^{-5}$) means most molecules stay intact.

#### 2.3 Water Autoionization ($K_w$) and the pH / pOH Scale

Even ultra-pure water quietly swaps protons with itself in a tiny equilibrium called **autoionization**:

$$\text{H}_2\text{O}(l) \rightleftharpoons \text{H}^+(aq) + \text{OH}^-(aq) \qquad K_w = [\text{H}^+][\text{OH}^-] = 1.0 \times 10^{-14} \text{ (at } 25^\circ\text{C)}$$

In pure neutral water, $[\text{H}^+] = [\text{OH}^-] = 1.0 \times 10^{-7}\text{ M}$. Notice the seesaw! Because the product $[\text{H}^+][\text{OH}^-]$ is locked at $1.0 \times 10^{-14}$, whenever $[\text{H}^+]$ goes up, $[\text{OH}^-]$ must go down.

Writing numbers like $0.0000001\text{ M}$ gets tedious fast. So chemists use the **pH scale**, which simply extracts the **negative power of 10** using a base-10 logarithm (from the [Math Survival Kit](../reference/math-survival-kit.md)):

$$\text{pH} = -\log[\text{H}^+] \qquad \text{pOH} = -\log[\text{OH}^-] \qquad \text{pH} + \text{pOH} = 14.00 \text{ (at } 25^\circ\text{C)}$$

Look how easy powers of 10 make pH: if $[\text{H}^+] = 10^{-3}\text{ M}$, then $\text{pH} = 3$! Every **1-unit drop in pH means $10\times$ more $\text{H}^+$ ions** (so $\text{pH } 2$ is $100\times$ more acidic than $\text{pH } 4$, and $1,000\times$ more acidic than $\text{pH } 5$!).

```text
  <-- MORE ACIDIC (higher [H+])       NEUTRAL        MORE BASIC (higher [OH-]) -->
  pH:  0    1    2    3    4    5    6    7    8    9   10   11   12   13   14
       |         |    |                   | \   |              |             |
    Battery    Lemon Vinegar           Pure  | Baking        Ammonia       Drain
     acid      juice  (~3)            water  |  soda         cleaner      cleaner
      (0)       (2)                    (7)   | (~8.3)        (~11.5)       (14)
                                           Blood
                                           (7.4)
```

#### 2.4 Indicators, Titrations, and Buffers

How do chemists measure an unknown acid's concentration? By running an **acid-base titration**: slowly dripping a base of *known* molarity from a precision tube (buret) into a measured volume of acid until the **equivalence point** — the exact moment when **moles of $\text{H}^+$ equal moles of $\text{OH}^-$**. A tiny drop of **indicator** (a weak-acid dye like phenolphthalein that changes color when it loses a proton) signals that endpoint visually!

Now imagine your own bloodstream. Human blood MUST stay locked between **$\text{pH } 7.35$ and $7.45$** — drifting by even $0.5$ units can be fatal, yet eating tomatoes or sprinting up stairs dumps acids straight into your blood! How do you survive?

With a **buffer** — a chemical **"proton sponge"** made by mixing significant amounts of a **weak acid ($\text{HA}$)** and its **conjugate base ($\text{A}^-$)** together!
* Add strong acid ($\text{H}^+$)? The conjugate base ($\text{A}^-$) immediately soaks it up: $\text{H}^+ + \text{A}^- \rightarrow \text{HA}$.
* Add strong base ($\text{OH}^-$)? The weak acid ($\text{HA}$) neutralizes it: $\text{OH}^- + \text{HA} \rightarrow \text{H}_2\text{O} + \text{A}^-$.

Human blood uses the **carbonic acid / bicarbonate buffer** ($\text{H}_2\text{CO}_3 / \text{HCO}_3^-$):
$$\text{CO}_2(g) + \text{H}_2\text{O}(l) \rightleftharpoons \text{H}_2\text{CO}_3(aq) \rightleftharpoons \text{H}^+(aq) + \text{HCO}_3^-(aq)$$

The pH of any buffer follows the intuitive **Henderson-Hasselbalch equation** (where $\text{p}K_a = -\log K_a$):

$$\text{pH} = \text{p}K_a + \log\left(\frac{[\text{A}^-]}{[\text{HA}]}\right)$$

Because the **ratio** $[\text{A}^-]/[\text{HA}]$ sits inside a logarithm, even a modest change in that ratio barely nudges $\text{pH}$ — and when $[\text{A}^-] = [\text{HA}]$, $\log(1) = 0$, so $\text{pH} = \text{p}K_a$!

> **Analogy check:** Calling a buffer a "proton sponge" captures how it absorbs excess $\text{H}^+$ or $\text{OH}^-$. Where does the analogy break down? A real sponge holds water passively, whereas a buffer has **two active partners** ($\text{HA}$ and $\text{A}^-$) that chemically react to neutralize both acids *and* bases — and once either partner runs out, the buffer's capacity breaks!

---

### Section B: Electrochemistry (The Electron-Transfer World)

#### 2.5 Oxidation Numbers and Redox Reactions (OIL RIG!)

In an **oxidation-reduction (redox)** reaction, electrons transfer from one atom to another. To track where electrons go (even inside covalent molecules!), chemists assign each atom an **oxidation number** (a bookkeeping charge pretending all bonds were ionic):

1. **Pure uncombined elements** ($\text{Fe}, \text{O}_2, \text{Cl}_2$): always **$0$**.
2. **Monatomic ions** ($\text{Na}^+, \text{Cl}^-, \text{Fe}^{3+}$): equal to their **ion charge**.
3. **Fluorine ($\text{F}$)** in compounds: always **$-1$**.
4. **Hydrogen ($\text{H}$)** in compounds: **$+1$** with nonmetals (like $\text{H}_2\text{O}, \text{HCl}$), $-1$ with metals ($\text{NaH}$).
5. **Oxygen ($\text{O}$)** in compounds: almost always **$-2$** (except peroxides like $\text{H}_2\text{O}_2$, where it is $-1$).
6. **Sum rule:** All oxidation numbers add up to **$0$** in a neutral compound, or to the **overall charge** in a polyatomic ion!

Memorize the most famous acronym in chemistry — **OIL RIG**:
* **O**xidation **I**s **L**oss of electrons (oxidation number **goes UP**, e.g., $0 \rightarrow +2$).
* **R**eduction **I**s **G**ain of electrons (oxidation number **goes DOWN / is reduced**, e.g., $+2 \rightarrow 0$).

Because electrons never vanish into thin air, oxidation and reduction *always* happen as a pair! Watch the "agent" vocabulary twist:
* The **oxidizing agent** *causes* another species to be oxidized by stealing its electrons — so the oxidizing agent itself gets **reduced**!
* The **reducing agent** *causes* another species to be reduced by handing over electrons — so the reducing agent itself gets **oxidized**!

To balance any redox equation cleanly, use the **Half-Reaction Method**:
1. Split the reaction into an **oxidation half-reaction** and a **reduction half-reaction**.
2. Balance atoms in each half (if $\text{O}$ or $\text{H}$ are present in acidic water, add $\text{H}_2\text{O}$ to balance $\text{O}$ and $\text{H}^+$ to balance $\text{H}$).
3. Balance electric charge in each half by adding electrons ($e^-$) to the more positive side.
4. Multiply the half-reactions so **electrons lost = electrons gained**, then add them together and cancel!

#### 2.6 Galvanic (Voltaic) Cells: Turning Chemistry into Electricity

Drop a strip of zinc metal directly into blue copper(II) sulfate solution, and $\text{Zn}$ hands electrons straight to $\text{Cu}^{2+}$ ($\text{Zn}(s) + \text{Cu}^{2+}(aq) \rightarrow \text{Zn}^{2+}(aq) + \text{Cu}(s)$), releasing energy only as wasted heat.

Now do something brilliant: **separate the two half-reactions into two beakers** connected by a metal wire and a U-shaped tube of saltwater called a **salt bridge**! Now electrons *must* travel through the external wire to reach $\text{Cu}^{2+}$ — and along the way, they power a lightbulb or your smartphone! That spontaneous electricity-producing device is a **galvanic (or voltaic) cell**:

```text
              +----- e- ------> [ Voltmeter: +1.10 V ] ------> e- ---+
              |                                                      |
         +----+----+                Salt Bridge                 +----+----+
         |  Zn(s)  |        +-------------------------+         |  Cu(s)  |
         |  ANODE  |        |    <- NO3-     K+ ->    |         | CATHODE |
         |   (-)   |        |   +-----------------+   |         |   (+)   |
    |    |         |        |   |   |         |   |   |         |         |   |
    |~~~~|         |~~~~~~~~|   |~~~|         |~~~|   |~~~~~~~~~|         |~~~|
    |    |         |        |   |   |         |   |   |         |         |   |
    |    +---------+        +---+   |         |   +---+         +---------+   |
    |           Zn2+(aq)            |         |            Cu2+(aq)           |
    |       Zn -> Zn2+ + 2e-        |         |        Cu2+ + 2e- -> Cu       |
    +-------------------------------+         +-------------------------------+
           OXIDATION ("An Ox")                       REDUCTION ("Red Cat")
```

Lock in this classic memory rhyme — **"An Ox, Red Cat"**:
* **Anode = Oxidation** (electrons leave here and flow through the wire *from anode to cathode*).
* **Cathode = Reduction** (electrons arrive here to reduce $\text{Cu}^{2+}$ onto the copper strip).
* **Why is the salt bridge essential?** Without it, positive $\text{Zn}^{2+}$ charge would pile up in the left beaker and negative $\text{SO}_4^{2-}$ charge would pile up in the right beaker, halting electron flow in milliseconds! The salt bridge lets spectator ions ($\text{NO}_3^-$ toward anode, $\text{K}^+$ toward cathode) flow to keep both beakers electrically neutral.

How strongly does a cell push electrons? Chemists tabulate each half-reaction's **standard reduction potential ($E^\circ$, in Volts)** against the hydrogen reference ($0.00\text{ V}$). A **more positive $E^\circ$** means a stronger hunger for electrons (so it becomes the **cathode**!). Then the cell's standard voltage is:

$$E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}}$$

For our zinc-copper Daniell cell: $E^\circ(\text{Cu}^{2+}/\text{Cu}) = +0.34\text{ V}$ and $E^\circ(\text{Zn}^{2+}/\text{Zn}) = -0.76\text{ V}$, giving:

$$E^\circ_{\text{cell}} = (+0.34\text{ V}) - (-0.76\text{ V}) = +1.10\text{ V}$$

A **positive $E^\circ_{\text{cell}}$** always means a **spontaneous** reaction ($\Delta G^\circ < 0$)!

#### 2.7 Batteries, Electrolytic Cells, and Fighting Rust

Everyday devices put electrochemistry to work in three major ways:

1. **Batteries (Portable Galvanic Cells):** An ordinary **AA alkaline battery** packs a zinc anode and a manganese dioxide ($\text{MnO}_2$) cathode into a sealed cylinder delivering $1.5\text{ V}$. **Lithium-ion batteries** in phones and electric cars are rechargeable "rocking chairs": while discharging, $\text{Li}^+$ ions shuttle from a graphite anode to a metal-oxide cathode while electrons power your screen; plugging into a charger pushes electrons backward, forcing $\text{Li}^+$ back into the graphite!
2. **Electrolytic Cells (Running Redox Backwards!):** What if a reaction is **non-spontaneous** ($E^\circ_{\text{cell}} < 0, \Delta G^\circ > 0$)? Hook up an external power supply (a battery or wall outlet) to *force* electrons uphill! In an **electrolytic cell**, electricity drives non-spontaneous reactions — such as **electrolysis of water** ($2\,\text{H}_2\text{O}(l) \rightarrow 2\,\text{H}_2(g) + \text{O}_2(g)$) to generate clean hydrogen fuel, refining pure aluminum metal from ore, and **electroplating** a gleaming layer of silver or chrome onto jewelry or steel tools. *(Notice: "An Ox, Red Cat" STILL holds in electrolytic cells — oxidation is ALWAYS at the anode, reduction ALWAYS at the cathode!)*
3. **Corrosion (Unwanted Galvanic Cells!):** Rusting is simply an accidental miniature battery on wet steel, where iron oxidizes ($\text{Fe} \rightarrow \text{Fe}^{2+} + 2e^-$) and dissolved oxygen reduces, ultimately forming flaky iron(III) oxide rust ($4\,\text{Fe}(s) + 3\,\text{O}_2(g) \rightarrow 2\,\text{Fe}_2\text{O}_3(s)$ in the presence of water). Engineers fight rust in two clever ways: coating steel with **paint or oil** to lock out water and $\text{O}_2$, or attaching a more easily oxidized metal like **zinc** (**galvanizing** or bolting on **sacrificial anodes**). Because zinc has a more negative $E^\circ$ ($-0.76\text{ V}$) than iron ($-0.44\text{ V}$), zinc voluntarily oxidizes *instead* of the iron, sacrificing itself to protect ships, bridges, and underground pipelines!

```mermaid
flowchart LR
    A["Redox Reaction"] --> B{"Is E°_cell > 0 (Spontaneous)?"}
    B -- "YES (ΔG < 0)" --> C["Galvanic Cell: Generates electricity (Batteries, Corrosion)"]
    B -- "NO (ΔG > 0)" --> D["Electrolytic Cell: Uses external electricity (Recharging, Electroplating, Splitting H2O)"]
```

---

## 3. Gentle Math & Worked Examples

### Worked Example 1: Powers-of-10 pH & Acid-Base Titration

**Problem:**
**(a)** Find $[\text{H}^+]$, $\text{pH}$, $\text{pOH}$, and $[\text{OH}^-]$ for a $0.0010\text{ M}$ solution of strong acid $\text{HCl}$ at $25^\circ\text{C}$.
**(b)** In a titration, $25.0\text{ mL}$ of an unknown $\text{HCl}$ solution reaches its equivalence point after adding $30.0\text{ mL}$ of $0.200\text{ M}$ $\text{NaOH}$. Find the molarity of the unknown $\text{HCl}$.

**Part (a) — pH & pOH:**
1. Because $\text{HCl}$ is a **strong acid**, it dissociates $100\%$:
   $$[\text{H}^+] = 0.0010\text{ M} = 1.0 \times 10^{-3}\text{ M}$$
2. Take the negative base-10 log (just grab the exponent!):
   $$\text{pH} = -\log(1.0 \times 10^{-3}) = \mathbf{3.00}$$
3. Use $\text{pH} + \text{pOH} = 14.00$:
   $$\text{pOH} = 14.00 - 3.00 = \mathbf{11.00}$$
4. Find $[\text{OH}^-]$ from $\text{pOH} = 11.00$:
   $$[\text{OH}^-] = 10^{-11.00} = \mathbf{1.0 \times 10^{-11}\text{ M}}$$
   *(Check: $(1.0 \times 10^{-3})(1.0 \times 10^{-11}) = 1.0 \times 10^{-14} = K_w$!)*

**Part (b) — Titration Calculation:**
1. Write the balanced neutralization equation: $\text{HCl}(aq) + \text{NaOH}(aq) \rightarrow \text{NaCl}(aq) + \text{H}_2\text{O}(l)$ (a $1:1$ mole ratio!).
2. Calculate moles of $\text{NaOH}$ added (convert $\text{mL} \rightarrow \text{L}$):
   $$n_{\text{NaOH}} = M \times V = (0.200\text{ mol/L})(0.0300\text{ L}) = 0.00600\text{ mol}$$
3. At the equivalence point, moles of $\text{HCl}$ = moles of $\text{NaOH} = 0.00600\text{ mol}$.
4. Divide by the $\text{HCl}$ volume ($25.0\text{ mL} = 0.0250\text{ L}$):
   $$[\text{HCl}] = \frac{0.00600\text{ mol}}{0.0250\text{ L}} = \mathbf{0.240\text{ M}}$$
   *(Sanity check: it took *more* base ($30\text{ mL}$) than acid ($25\text{ mL}$), so the acid had to be more concentrated than $0.200\text{ M}$ — $0.240\text{ M}$ makes complete sense!)*

---

### Worked Example 2: Watching a Buffer Absorb a Base Attack

**Problem:** You prepare $1.00\text{ L}$ of a vinegar buffer containing $0.20\text{ M}$ acetic acid ($\text{CH}_3\text{COOH}$, $\text{p}K_a = 4.74$) and $0.20\text{ M}$ sodium acetate ($\text{CH}_3\text{COO}^-$).
**(a)** What is the starting $\text{pH}$ of the buffer?
**(b)** Now add $0.020\text{ mol}$ of strong base $\text{NaOH}$ (assume volume stays $1.00\text{ L}$). What is the new $\text{pH}$? Compare that tiny shift to adding the same $0.020\text{ mol}$ of $\text{NaOH}$ to $1.00\text{ L}$ of pure water!

**Step 1 — Starting buffer pH via Henderson-Hasselbalch:**
$$\text{pH} = \text{p}K_a + \log\left(\frac{[\text{A}^-]}{[\text{HA}]}\right) = 4.74 + \log\left(\frac{0.20}{0.20}\right) = 4.74 + \log(1) = \mathbf{4.74}$$

**Step 2 — React the added $\text{OH}^-$ completely with the weak acid partner ($\text{HA}$):**
$$\text{OH}^- + \text{CH}_3\text{COOH} \rightarrow \text{H}_2\text{O} + \text{CH}_3\text{COO}^-$$
* New $[\text{HA}] = 0.20 - 0.020 = 0.18\text{ M}$ (used up $0.020\text{ mol}$!)
* New $[\text{A}^-] = 0.20 + 0.020 = 0.22\text{ M}$ (gained $0.020\text{ mol}$!)

**Step 3 — Plug the new concentrations into Henderson-Hasselbalch:**
$$\text{pH} = 4.74 + \log\left(\frac{0.22}{0.18}\right) = 4.74 + \log(1.222) = 4.74 + 0.09 = \mathbf{4.83}$$

**Step 4 — Compare to pure water!**
In $1.00\text{ L}$ of pure water ($\text{pH } 7.00$), adding $0.020\text{ mol}$ $\text{NaOH}$ gives $[\text{OH}^-] = 0.020\text{ M}$, so $\text{pOH} = -\log(0.020) = 1.70$ and $\text{pH} = 14.00 - 1.70 = \mathbf{12.30}$!
* Pure water jumped by **$+5.30$ pH units**!
* Our buffer barely budged by **$+0.09$ pH units**! That is the superpower of a buffer.

---

### Worked Example 3: Half-Reaction Balancing & Cell Voltage (Zinc–Silver Cell)

**Problem:** A galvanic cell uses zinc ($\text{Zn}^{2+} + 2e^- \rightarrow \text{Zn}$, $E^\circ = -0.76\text{ V}$) and silver ($\text{Ag}^+ + e^- \rightarrow \text{Ag}$, $E^\circ = +0.80\text{ V}$).
**(a)** Identify the anode and cathode, and write the balanced overall redox equation via half-reactions.
**(b)** Calculate $E^\circ_{\text{cell}}$ and state the direction of electron flow.

**Step 1 — Pick the cathode (more positive $E^\circ$!) and anode (more negative $E^\circ$).**
* Silver has the higher $E^\circ$ ($+0.80\text{ V} > -0.76\text{ V}$), so **$\text{Ag}^+/\text{Ag}$ is the cathode** (reduction).
* Zinc has the lower $E^\circ$, so **$\text{Zn}/\text{Zn}^{2+}$ is the anode** (flip it to oxidation!).

**Step 2 — Write both half-reactions and equalize electrons!**
* Oxidation (Anode): $\text{Zn}(s) \rightarrow \text{Zn}^{2+}(aq) + 2e^-$ *(loses $2e^-$)*
* Reduction (Cathode): $\text{Ag}^+(aq) + e^- \rightarrow \text{Ag}(s)$ *(gains $1e^-$ — multiply by $2$!)*
  $$\rightarrow \quad 2\,\text{Ag}^+(aq) + 2e^- \rightarrow 2\,\text{Ag}(s)$$

**Step 3 — Add the two half-reactions and cancel $2e^-$:**
$$\mathbf{\text{Zn}(s) + 2\,\text{Ag}^+(aq) \rightarrow \text{Zn}^{2+}(aq) + 2\,\text{Ag}(s)}$$
*(Double-check BOTH atoms and charge: $1\text{ Zn}, 2\text{ Ag}$ on each side; total charge $= 0 + 2(+1) = +2$ on left, and $+2 + 0 = +2$ on right — balanced!)*

**Step 4 — Calculate $E^\circ_{\text{cell}}$ (NEVER multiply $E^\circ$ by 2!):**
$$E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}} = (+0.80\text{ V}) - (-0.76\text{ V}) = \mathbf{+1.56\text{ V}}$$

Why didn't we multiply $+0.80\text{ V}$ by $2$? Because voltage is **energy per coulomb of charge** (an intensive property, like temperature or density) — doubling the amount of silver doubles the total energy *and* doubles the total charge, so the ratio (volts) stays identical! Electrons flow through the external wire from the **zinc anode to the silver cathode**.

---

## 4. Watch Out! Common Traps

1. **Trap: Thinking "strong acid" means "concentrated acid."**
   * **Reality:** **Strength** means *percent ionization* ($100\%$ for strong vs. partial for weak); **concentration** means *moles per liter* (molarity). You can have a very dilute strong acid ($0.0001\text{ M}$ $\text{HCl}$) or a super concentrated weak acid ($10\text{ M}$ acetic acid)!
2. **Trap: Thinking a pH drop of 2 units means "twice as acidic."**
   * **Reality:** pH is logarithmic (powers of 10)! A drop of $1$ unit is $10\times$ more $[\text{H}^+]$; a drop of $2$ units is **$10^2 = 100\times$** more $[\text{H}^+]$; a drop of $3$ units is **$1,000\times$** more!
3. **Trap: Mixing up "oxidized" with "oxidizing agent."**
   * **Reality:** Always separate what *happens to* a substance from its *job*! The species that **loses** electrons is **oxidized**, and by giving electrons away it acts as the **reducing agent**. The species that **gains** electrons is **reduced**, acting as the **oxidizing agent**.
4. **Trap: Multiplying $E^\circ$ by stoichiometric coefficients when balancing half-reactions.**
   * **Reality:** **NEVER multiply $E^\circ$!** Voltage is electrical pressure per unit charge — running twice as much reaction delivers twice as many electrons at the *exact same* voltage!

---

## 5. Quick Summary Cheat Card

| World | Key Formula or Mnemonic | Essential Details |
| :--- | :--- | :--- |
| **Acid-Base Definitions** | Brønsted: acid = $\text{H}^+$ donor, base = $\text{H}^+$ acceptor | Lewis: acid = $e^-$-pair acceptor, base = $e^-$-pair donor |
| **Water & pH** | $K_w = [\text{H}^+][\text{OH}^-] = 1.0 \times 10^{-14}$; $\text{pH} + \text{pOH} = 14$ | $\text{pH} = -\log[\text{H}^+]$; $1$ pH unit $= 10\times$ change in $[\text{H}^+]$ |
| **Titration** | At equivalence point: moles $\text{H}^+$ = moles $\text{OH}^-$ | Watch mole ratio ($1:1$ for $\text{HCl}+\text{NaOH}$) |
| **Buffers** | $\text{pH} = \text{p}K_a + \log([\text{A}^-]/[\text{HA}])$ | Weak acid + conjugate base resists pH swings |
| **Redox** | **OIL RIG** (Oxidation Is Loss, Reduction Is Gain) | Oxidized = reducing agent; Reduced = oxidizing agent |
| **Electrochemical Cells** | **An Ox, Red Cat**; $E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}}$ | NEVER multiply $E^\circ$! $E^\circ_{\text{cell}} > 0 \rightarrow$ Galvanic (spontaneous) |
| **Electrolytic & Rust** | External battery drives $E^\circ_{\text{cell}} < 0$ reactions | Sacrificial zinc ($-0.76\text{ V}$) oxidizes instead of iron ($-0.44\text{ V}$) |

---

## 6. Check Yourself

1. **(Conceptual — Conjugate Pairs & Acid Strength)** In the equilibrium $\text{NH}_3(aq) + \text{H}_2\text{O}(l) \rightleftharpoons \text{NH}_4^+(aq) + \text{OH}^-(aq)$: **(a)** Identify the Brønsted-Lowry acid, base, conjugate acid, and conjugate base. **(b)** Explain why a $0.10\text{ M}$ bottle of $\text{HCl}$ has a much lower pH than a $0.10\text{ M}$ bottle of acetic acid ($\text{CH}_3\text{COOH}$), even though both have the same molarity.
2. **(Calculation — pH, pOH, and Powers of 10)**
   **(a)** Lemon juice has $[\text{H}^+] = 1.0 \times 10^{-2}\text{ M}$, and black coffee has $[\text{H}^+] = 1.0 \times 10^{-5}\text{ M}$. Find the $\text{pH}$ and $\text{pOH}$ of each, and calculate how many times higher $[\text{H}^+]$ is in lemon juice than in black coffee.
   **(b)** Calculate the $\text{pH}$ of a $0.0010\text{ M}$ $\text{NaOH}$ (strong base) solution at $25^\circ\text{C}$.
3. **(Calculation — Titration)** In a chemistry lab, it takes $20.0\text{ mL}$ of $0.150\text{ M}$ $\text{NaOH}$ to completely neutralize $30.0\text{ mL}$ of an unknown nitric acid ($\text{HNO}_3$) solution ($\text{HNO}_3 + \text{NaOH} \rightarrow \text{NaNO}_3 + \text{H}_2\text{O}$). Calculate the molarity of the $\text{HNO}_3$ solution.
4. **(Conceptual + Calculation — Oxidation Numbers & Redox Agents)** Assign oxidation numbers to **every atom** in:
   **(a)** potassium permanganate, $\text{KMnO}_4$,
   **(b)** the sulfate ion, $\text{SO}_4^{2-}$, and
   **(c)** the blast-furnace steelmaking reaction: $\text{Fe}_2\text{O}_3(s) + 3\,\text{CO}(g) \rightarrow 2\,\text{Fe}(s) + 3\,\text{CO}_2(g)$. Identify which element is oxidized, which is reduced, the oxidizing agent, and the reducing agent!
5. **(Calculation — Galvanic Cell Voltage & Half-Reactions)** A galvanic cell combines magnesium ($\text{Mg}^{2+} + 2e^- \rightarrow \text{Mg}$, $E^\circ = -2.37\text{ V}$) with copper ($\text{Cu}^{2+} + 2e^- \rightarrow \text{Cu}$, $E^\circ = +0.34\text{ V}$).
   **(a)** Which electrode is the anode and which is the cathode?
   **(b)** Write the balanced overall cell reaction.
   **(c)** Calculate $E^\circ_{\text{cell}}$ and state which way electrons travel through the external wire.
6. **(Stretch — Human Blood Buffer & Ship-Hull Protection)**
   **(a)** Your blood maintains $\text{pH } 7.40$ using the carbonic acid / bicarbonate buffer ($\text{H}_2\text{CO}_3 / \text{HCO}_3^-$, effective $\text{p}K_a = 6.10$). Use the Henderson-Hasselbalch equation to verify that a $20:1$ ratio of $[\text{HCO}_3^-]$ to $[\text{H}_2\text{CO}_3]$ yields $\text{pH } 7.40$ *(hint: $\log(20) \approx 1.30$)*, and suggest a biological reason why blood stocks $20\times$ more base ($\text{HCO}_3^-$) than acid!
   **(b)** Shipbuilders bolt chunks of **zinc** ($E^\circ = -0.76\text{ V}$) directly onto steel (**iron**, $E^\circ = -0.44\text{ V}$) ship hulls. Explain using reduction potentials why those zinc blocks prevent the iron hull from rusting even where seawater touches bare steel!

---

## 7. Step-by-Step Solutions

<details>
<summary>Click to reveal step-by-step solutions</summary>

1. **Conjugate Pairs & Acid Strength:**
   * **(a)** $\text{H}_2\text{O}$ donates a proton $\rightarrow$ **acid** (becomes $\text{OH}^-$, the **conjugate base**). $\text{NH}_3$ accepts that proton $\rightarrow$ **base** (becomes $\text{NH}_4^+$, the **conjugate acid**).
   * **(b)** $\text{HCl}$ is a **strong acid**, so $100\%$ of it splits into $\text{H}^+$ ($[\text{H}^+] = 0.10\text{ M}$, $\text{pH } = 1.0$). Acetic acid is a **weak acid** that ionizes only slightly (~$1\%$), producing far fewer $\text{H}^+$ ions and therefore a higher pH (~$2.9$).

2. **pH, pOH, and Powers of 10:**
   * **(a)** Lemon juice: $\text{pH} = -\log(1.0 \times 10^{-2}) = \mathbf{2.00}$, $\text{pOH} = 14.00 - 2.00 = \mathbf{12.00}$.
     Black coffee: $\text{pH} = -\log(1.0 \times 10^{-5}) = \mathbf{5.00}$, $\text{pOH} = 14.00 - 5.00 = \mathbf{9.00}$.
     Ratio: $\frac{1.0 \times 10^{-2}}{1.0 \times 10^{-5}} = 10^3 = \mathbf{1,000\text{ times}}$ higher $[\text{H}^+]$ in lemon juice!
   * **(b)** $\text{NaOH}$ is a strong base, so $[\text{OH}^-] = 0.0010\text{ M} = 1.0 \times 10^{-3}\text{ M}$.
     $$\text{pOH} = -\log(1.0 \times 10^{-3}) = 3.00 \implies \text{pH} = 14.00 - 3.00 = \mathbf{11.00}$$

3. **Titration of $\text{HNO}_3$ with $\text{NaOH}$:**
   * Moles of $\text{NaOH}$ added: $(0.150\text{ mol/L})(0.0200\text{ L}) = 0.00300\text{ mol}$.
   * Because the mole ratio in $\text{HNO}_3 + \text{NaOH} \rightarrow \text{NaNO}_3 + \text{H}_2\text{O}$ is $1:1$, moles of $\text{HNO}_3 = 0.00300\text{ mol}$.
   * Divide by the acid volume ($30.0\text{ mL} = 0.0300\text{ L}$):
     $$[\text{HNO}_3] = \frac{0.00300\text{ mol}}{0.0300\text{ L}} = \mathbf{0.100\text{ M}}$$

4. **Oxidation Numbers & Redox Agents:**
   * **(a) $\text{KMnO}_4$:** $\text{K} = +1$, $\text{O} = -2$ (four oxygens $= -8$). Total $= 0 \implies +1 + \text{Mn} - 8 = 0 \implies \mathbf{\text{Mn} = +7}$.
   * **(b) $\text{SO}_4^{2-}$:** $\text{O} = -2$ (four oxygens $= -8$). Total $= -2 \implies \text{S} - 8 = -2 \implies \mathbf{\text{S} = +6}$.
   * **(c) $\text{Fe}_2\text{O}_3 + 3\,\text{CO} \rightarrow 2\,\text{Fe} + 3\,\text{CO}_2$:**
     * Reactants: in $\text{Fe}_2\text{O}_3$, $\text{O} = -2$ so $\text{Fe} = +3$; in $\text{CO}$, $\text{O} = -2$ so $\text{C} = +2$.
     * Products: in $\text{Fe}(s)$, $\text{Fe} = 0$; in $\text{CO}_2$, $\text{O} = -2$ so $\text{C} = +4$.
     * **$\text{C}$** goes from $+2 \rightarrow +4$ (loses $e^-$) $\implies$ **oxidized**! So **$\text{CO}$** is the **reducing agent**.
     * **$\text{Fe}$** goes from $+3 \rightarrow 0$ (gains $e^-$) $\implies$ **reduced**! So **$\text{Fe}_2\text{O}_3$** is the **oxidizing agent**.

5. **Magnesium–Copper Galvanic Cell:**
   * **(a)** Copper has the more positive $E^\circ$ ($+0.34\text{ V} > -2.37\text{ V}$), so **$\text{Cu}$ is the cathode** (reduction) and **$\text{Mg}$ is the anode** (oxidation).
   * **(b)** Half-reactions: $\text{Mg}(s) \rightarrow \text{Mg}^{2+}(aq) + 2e^-$ and $\text{Cu}^{2+}(aq) + 2e^- \rightarrow \text{Cu}(s)$. Both involve $2e^-$, so add directly:
     $$\mathbf{\text{Mg}(s) + \text{Cu}^{2+}(aq) \rightarrow \text{Mg}^{2+}(aq) + \text{Cu}(s)}$$
   * **(c)** Voltage:
     $$E^\circ_{\text{cell}} = E^\circ_{\text{cathode}} - E^\circ_{\text{anode}} = (+0.34\text{ V}) - (-2.37\text{ V}) = \mathbf{+2.71\text{ V}}$$
     Electrons travel through the external wire from the **magnesium anode to the copper cathode**.

6. **Human Blood Buffer & Sacrificial Zinc Anodes:**
   * **(a)** Plug into Henderson-Hasselbalch:
     $$\text{pH} = 6.10 + \log(20) = 6.10 + 1.30 = \mathbf{7.40}$$
     **Why $20\times$ more base?** Normal cell metabolism and exercise constantly produce *acids* (lactic acid, metabolic acids, and $\text{CO}_2$), far more often than bases — so your body keeps a huge alkaline reserve of $\text{HCO}_3^-$ on standby to instantly neutralize acid surges!
   * **(b)** Because zinc has a **more negative reduction potential** ($-0.76\text{ V}$) than iron ($-0.44\text{ V}$), zinc gives up electrons much more readily than iron does. Electrically connected in seawater, the zinc blocks become the **sacrificial anode** ($\text{Zn} \rightarrow \text{Zn}^{2+} + 2e^-$), pumping electrons onto the steel hull and forcing the iron to act as the protected cathode — so the cheap replaceable zinc dissolves while the ship's hull stays intact!

</details>

---

## Bridge to the Next Chapter

Congratulations — you just conquered **all of Physical Chemistry**! You now know why reactions want to happen (Ch 12), how fast they move (Ch 13), where they balance (Ch 14), and how protons and electrons power acid-base buffers and batteries (Ch 15).

Next, we turn all of those tools toward the most versatile element on the entire Periodic Table: **carbon**. Get ready to discover how one tiny atom builds everything from gasoline and banana scent to plastics and DNA in Part 5, starting with [Chapter 16: Carbon & Hydrocarbons](../part5-organic/ch16-carbon-and-hydrocarbons.md)!
