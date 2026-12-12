# Chapter 3: Electrons & the Quantum Hotel

> **Big Idea in One Sentence:** Electrons do not swirl randomly around the nucleus—they occupy **quantized 3D probability clouds (orbitals)** filled by three simple energy rules, and the outermost **valence electrons** decide an element's entire chemical personality.

> **Prerequisites:** [Chapter 2: Inside the Atom](ch02-inside-the-atom.md) (protons, electrons, atomic number $Z$, ions). See the [Math Survival Kit](../reference/math-survival-kit.md) if scientific notation ($10^{-7}$, $10^{-19}$) looks new!

---

## 1. The Everyday Hook

Watch a Fourth of July or New Year's fireworks show against a pitch-black sky. One shell bursts into blazing crimson red. The next erupts in electric blue-green. A third explodes in brilliant gold-yellow.

How do fireworks makers paint the sky with such exact, pure colors? They pack tiny pellets of different chemical elements—**strontium** for red, **copper** for blue-green, **barium** for green, **sodium** for golden yellow—inside the rocket.

When the gunpowder heats those atoms to thousands of degrees, their electrons leap up and then tumble back down, firing out tiny packets of colored light. Even more amazingly, that same invisible electron staircase explains **why atoms don't collapse**, **why iron is magnetic**, and **why every element behaves the way it does**. Welcome to the Quantum Hotel!

---

## 2. Step-by-Step Story

### Why Don't Electrons Crash into the Nucleus?

Wait a second—let's tackle the giant puzzle left over from Chapter 2! Opposite charges attract. Protons in the nucleus are positive ($+$), and electrons are negative ($-$). So why doesn't every electron spiral inward and smash straight into the nucleus in less than a billionth of a second?

Around 1900–1926, physicists discovered something astonishing about tiny objects like electrons: **at the atomic scale, particles also behave like waves, and their energy is quantized.**

**Quantized** simply means "comes in fixed, allowed steps—never in between." Think of the difference between a **ramp** and a **staircase**: on a ramp you can stand at *any* height, but on a staircase you can only stand on Step 1, Step 2, or Step 3—never Step 1.4!

Why are electron energies staircase-like? Picture a plucked guitar string tied down at both ends. It can vibrate in $1$ smooth loop, $2$ loops, or $3$ loops—never $1.3$ loops, because the wave wouldn't fit neatly between the ends. In a similar way, an electron confined around a positive nucleus forms a 3D standing wave. There is a lowest possible wave pattern (**energy level $n = 1$**) below which no valid electron wave can fit—so the electron simply *cannot* collapse into the nucleus!

*(Where the guitar-string analogy breaks down: A guitar string is a real physical 1D cord vibrating up and down. An electron is NOT a vibrating string—its "wave" is a 3D mathematical probability map telling us where the electron is likely to be detected.)*

### Light, Photons, and Atomic Barcodes

To understand how we *know* those energy staircases are real, look at **light**. Light is an electromagnetic wave ranging from long, low-energy radio waves to short, ultra-high-energy gamma rays:

```text
  LONGER wavelength (lambda)                      SHORTER wavelength (lambda)
  LOWER energy per photon                         HIGHER energy per photon
<------------------------------------------------------------------------------>
  Radio  |  Microwave  |  Infrared  |  R O Y G B I V  |  UV  |  X-ray  | Gamma
                                      (Visible Light)
                                     Red ~700 nm   Violet ~400 nm
```

Light travels in tiny, indivisible energy packets called **photons**. The shorter the wave's **wavelength** ($\lambda$, the distance from crest to crest), the higher its **frequency** ($\nu$, waves passing per second) and the **higher the energy** ($E$) of each photon:

$$E = h\nu = \frac{hc}{\lambda}$$

Here $h = 6.626 \times 10^{-34}\text{ J}\cdot\text{s}$ is **Planck's constant**, and $c = 2.998 \times 10^8\text{ m/s}$ is the speed of light. You do not need to memorize those constants—just remember the rule: **shorter wavelength = bigger energy punch** (blue/violet light packs more energy per photon than red light!).

Now watch what happens inside a firework or a glowing neon sign:

1. **Absorption (Jumping Up):** Heat or electricity slams into an atom, kicking an electron from its comfortable low-energy **ground state** up to a higher-energy **excited state** (for example, from floor $n = 2$ up to floor $n = 4$).
2. **Emission (Falling Back Down):** The excited state is unstable. Within nanoseconds, the electron drops back down to a lower allowed floor—and because energy cannot vanish, it releases the **exact** energy gap as a single **photon** of light!

```text
   n = 4  ================  <-- Excited state (temporary)
                  |
                  |  Electron drops down!
                  v  Emits ONE photon with exact energy (E4 - E2) --->  ~~~~>  Colored light!
   n = 2  ================  <-- Lower energy level
```

Because every element has a different number of protons pulling on its electrons, **every element has its own unique set of stair heights**. Pass the glow of heated hydrogen, neon, or sodium through a prism, and you do NOT see a smooth rainbow—you see razor-sharp colored lines called an **atomic emission spectrum**. It is an element's unforgeable light barcode! That is how astronomers can point a telescope at a star 10,000 light-years away and know *exactly* what elements are burning inside it.

### From Bohr's Rings to the Quantum Hotel

In 1913, **Niels Bohr** drew the first map of those energy steps as concentric circular **shells** ($n = 1, 2, 3, 4\dots$). Bohr's shell map works brilliantly as a quick starter sketch—each shell $n$ holds up to **$2n^2$** electrons ($2, 8, 18, 32$).

When scientists looked even closer at multi-electron atoms, however, they found that Bohr's main shells actually split into **subshells** with distinct 3D shapes! To picture the modern quantum mechanical model without advanced math, imagine the atom's electron cloud as the **Quantum Hotel**:

- **Floor ($n = 1, 2, 3, 4\dots$):** The **principal energy level (shell)**. Higher floor = larger average distance from the nucleus and higher energy.
- **Wing ($s, p, d, f$):** The **subshell**, which defines the 3D shape of the electron probability clouds on that floor.
- **Room (Orbital):** A single **orbital**—a 3D region of space where you have roughly a 90% chance of detecting an electron. **Golden Rule of Room Capacity: Every single orbital holds at most 2 electrons!**

Here is what the four subshell wings look like and how many rooms (orbitals) each contains:

| Subshell Wing | Shape Description | Number of Orbitals (Rooms) | Max Electrons ($2 \times \text{rooms}$) | First Appears On |
| :---: | :--- | :---: | :---: | :---: |
| **$s$** | 1 sphere centered on nucleus | $1$ | **$2$** | Floor $n = 1$ ($1s$) |
| **$p$** | 3 dumbbells along $x, y, z$ axes | $3$ | **$6$** | Floor $n = 2$ ($2p$) |
| **$d$** | 5 four-leaf-clover-like shapes (4 clovers + 1 dumbbell-with-donut) | $5$ | **$10$** | Floor $n = 3$ ($3d$) |
| **$f$** | 7 complex multi-lobed 3D clouds | $7$ | **$14$** | Floor $n = 4$ ($4f$) |

```text
   s orbital (sphere)       px (left-right)         py (up-down)          pz (front-back)
         .---.                                            ^ y                    / z
       .'  .  '.                                         ( )                   ( )
      :   (+)   :          <--( )--(+)--( )-->           (+)                   (+)
       '.  '  .'                    x                    ( )                 ( )
         '---'                                            v                 /
```

Notice the ultra-clean pattern across the first four floors of the Quantum Hotel:

| Floor ($n$) | Available Subshells | Total Orbitals ($n^2$) | Max Electrons ($2n^2$) |
| :---: | :--- | :---: | :---: |
| **$1$** | $1s$ | $1$ | **$2$** |
| **$2$** | $2s, 2p$ | $1 + 3 = 4$ | **$8$** |
| **$3$** | $3s, 3p, 3d$ | $1 + 3 + 5 = 9$ | **$18$** |
| **$4$** | $4s, 4p, 4d, 4f$ | $1 + 3 + 5 + 7 = 16$ | **$32$** |

*(Where the "Quantum Hotel" analogy breaks down: Real orbitals do NOT have walls or hallways separating them—all orbitals are overlapping 3D probability clouds centered on the exact same nucleus, and an electron isn't sitting still in a chair; it is spread out like a fuzzy cloud. Also, in a real multi-electron atom, wings on higher floors overlap slightly in energy—so the **$4s$** room is actually slightly *lower* in energy than the **$3d$** wing!)*

### The Three Check-In Rules of the Quantum Hotel

Every neutral atom has $Z$ electrons to check into the hotel. Amazingly, just **three simple rules** predict the ground-state address—called the **electron configuration**—of almost every element in the universe!

#### Rule 1: The Aufbau Principle ("Fill Lowest Energy First")
*Aufbau* is German for "building up." Just as lazy hotel guests grab the lowest floors before climbing extra stairs, electrons always fill the **lowest-energy available orbital first**.

Because $s$ orbitals let electrons peek closer to the positive nucleus than $d$ or $f$ orbitals do, **$4s$ fills right before $3d$**, and **$5s$ fills before $4d$**. You can always trace the exact filling order with the diagonal arrow chart (read diagonally from top-right to bottom-left):

```text
   1s  <-- 1st
   2s   2p  <-- 2nd: 2s, then 2p
   3s   3p   3d
   4s   4p   4d   4f
   5s   5p   5d   5f
   6s   6p   6d
   7s   7p

Filling Order:
1s -> 2s -> 2p -> 3s -> 3p -> 4s -> 3d -> 4p -> 5s -> 4d -> 5p -> 6s -> 4f -> 5d -> 6p -> 7s
```

*(Secret shortcut preview: Do NOT memorize this diagonal list! In Chapter 4, you will discover that the **Periodic Table itself** reads out this exact filling order from left to right!)*

#### Rule 2: The Pauli Exclusion Principle ("Two per Room, Opposite Spins")
Each electron carries a tiny built-in quantum magnetic property called **spin**, which can only point one of two ways: **spin-up ($\uparrow$)** or **spin-down ($\downarrow$)**. The **Pauli exclusion principle** states that **at most 2 electrons can occupy any single orbital, and if two share an orbital, they MUST have opposite spins ($\uparrow\downarrow$)**. Two electrons with the same spin ($\uparrow\uparrow$) are strictly forbidden in the same room.

*(Quick honesty check: "Spin" is a quantum property that gives electrons a tiny magnetic field—don't picture the electron as a literal little marble twirling around an axis!)*

#### Rule 3: Hund's Rule ("The Empty-Bus-Seat Rule")
Suppose you are checking $3$ electrons into the $2p$ wing, which has three equal-energy rooms (`[  ] [  ] [  ]`). Do two electrons crowd into the first room right away, or do they spread out?

Think of strangers boarding an empty city bus: everyone takes their own empty seat before sitting next to a stranger! Negative electrons repel each other electrically, so **Hund's rule** says: **put one electron into each equal-energy orbital (all with parallel spins: $\uparrow$ $\uparrow$ $\uparrow$) before pairing any of them up.**

Watch Hund's rule build carbon ($6 e^-$), nitrogen ($7 e^-$), and oxygen ($8 e^-$):

```text
Carbon   (6 e-):   1s [↑↓]   2s [↑↓]   2p [↑ ][↑ ][  ]   -> 1s2 2s2 2p2  (2 unpaired e-)
Nitrogen (7 e-):   1s [↑↓]   2s [↑↓]   2p [↑ ][↑ ][↑ ]   -> 1s2 2s2 2p3  (3 unpaired e-)
Oxygen   (8 e-):   1s [↑↓]   2s [↑↓]   2p [↑↓][↑ ][↑ ]   -> 1s2 2s2 2p4  (2 unpaired e-)
```

### Writing Configurations & Noble-Gas Shorthand

Chemists summarize an orbital diagram in one compact line—for example, **$2p^4$** simply means: *"Floor $2$, $p$ subshell, holding $4$ electrons."* Add up all the superscripts, and they must equal the total number of electrons!

For larger atoms, writing $1s^2 2s^2 2p^6 3s^2 3p^6 \dots$ gets tedious fast. Since the inner filled shells are identical to the preceding **noble gas** (Column 18 of the periodic table: $\text{He} = 2$, $\text{Ne} = 10$, $\text{Ar} = 18$, $\text{Kr} = 36$, $\text{Xe} = 54$, $\text{Rn} = 86$), chemists use **noble-gas shorthand**:

- **Sodium ($\text{Na}$, $11 e^-$):** Full $= 1s^2 2s^2 2p^6 3s^1$ $\rightarrow$ Shorthand $= [\text{Ne}] 3s^1$
- **Chlorine ($\text{Cl}$, $17 e^-$):** Full $= 1s^2 2s^2 2p^6 3s^2 3p^5$ $\rightarrow$ Shorthand $= [\text{Ne}] 3s^2 3p^5$
- **Potassium ($\text{K}$, $19 e^-$):** Full $= 1s^2 2s^2 2p^6 3s^2 3p^6 4s^1$ $\rightarrow$ Shorthand $= [\text{Ar}] 4s^1$

#### A Famous Twist: Chromium ($\text{Cr}$) and Copper ($\text{Cu}$)
Nature loves symmetry and lower repulsion. Because $4s$ and $3d$ sit *very* close in energy, two transition metals break the simple Aufbau prediction by promoting one $4s$ electron into $3d$ to create an extra-stable **half-filled ($3d^5$)** or **completely filled ($3d^{10}$)** subshell:

- **Chromium ($\text{Cr}$, $Z = 24$):** Expected $[\text{Ar}] 4s^2 3d^4$ $\rightarrow$ **Actual:** $[\text{Ar}] 4s^1 3d^5$ *(every $3d$ room gets 1 unpaired electron!)*
- **Copper ($\text{Cu}$, $Z = 29$):** Expected $[\text{Ar}] 4s^2 3d^9$ $\rightarrow$ **Actual:** $[\text{Ar}] 4s^1 3d^{10}$ *(all five $3d$ rooms completely full!)*

*(Bonus preview for transition-metal ions: Whenever a transition metal like iron or copper loses electrons to form a positive ion, it always loses its outermost **$4s$** electrons first before losing any $3d$ electrons!)*

### Valence Electrons: Chemistry's VIPs

Now look at the noble-gas shorthand for three elements that react explosively with water:
- Lithium ($\text{Li}$, $Z = 3$): $[\text{He}] 2s^1$
- Sodium ($\text{Na}$, $Z = 11$): $[\text{Ne}] 3s^1$
- Potassium ($\text{K}$, $Z = 19$): $[\text{Ar}] 4s^1$

Spot the family secret?! Every single one has **exactly $1$ electron on its highest occupied floor**!

Chemists split an atom's electrons into two teams:
- **Core electrons:** Electrons tucked deep inside filled inner shells (represented by the noble-gas core like $[\text{Ne}]$). They are tightly held by the nucleus and almost never join chemical reactions.
- **Valence electrons:** Electrons in the **outermost principal energy level (highest $n$)** (for main-group elements). Because valence electrons live on the outer boundary of the atom, **they are the ONLY electrons that collide, share, or transfer when atoms meet!**

Everything from why table salt forms $\text{NaCl}$ to why carbon builds DNA boils down to how many valence electrons an atom holds.

---

## 3. Gentle Math & Worked Examples

### Worked Example 1: Full Configuration, Orbital Diagram & Valence Count for Phosphorus ($Z = 15$)

**Problem:** Write the full electron configuration, noble-gas shorthand, valence orbital diagram, and number of valence and unpaired electrons for a neutral **phosphorus ($\text{P}$, $Z = 15$)** atom.

**Step 1 — Count electrons:** Neutral phosphorus has $Z = 15$, so we have **$15$ electrons** to place.

**Step 2 — Fill orbitals in Aufbau order, tracking leftovers:**
- $1s^2$ ($2$ placed, $13$ left)
- $2s^2$ ($4$ placed, $11$ left)
- $2p^6$ ($10$ placed, $5$ left) — notice we just finished Neon ($10 e^-$)!
- $3s^2$ ($12$ placed, $3$ left)
- $3p^3$ ($15$ placed, $0$ left)

**Full configuration:** $1s^2 2s^2 2p^6 3s^2 3p^3$ *(Sum of superscripts: $2 + 2 + 6 + 2 + 3 = 15$. Verified!)*
**Noble-gas shorthand:** $[\text{Ne}] 3s^2 3p^3$

**Step 3 — Draw the valence orbital diagram (applying Hund's rule to $3p^3$):**
```text
3s [↑↓]     3p [↑ ][↑ ][↑ ]
```
All $3$ electrons in $3p$ spread into separate empty rooms with parallel spins $\rightarrow$ **$3$ unpaired electrons**.

**Step 4 — Count valence electrons (highest floor $n = 3$):**
Add the electrons in $3s$ and $3p$: $2 + 3 = 5\text{ valence electrons}$ (and $10$ core electrons).

---

### Worked Example 2: Crossing the $4s/3d$ Bridge — Iron ($Z = 26$) and Bromine ($Z = 35$)

**Problem:** Write the noble-gas configuration for (a) **iron ($\text{Fe}$, $Z = 26$)** and (b) **bromine ($\text{Br}$, $Z = 35$)**, and find bromine's valence electrons.

**Part (a) — Iron ($Z = 26$):**
- Previous noble gas is Argon ($[\text{Ar}] = 18 e^-$, ending at $3p^6$). Leftover electrons: $26 - 18 = 8$.
- After $3p$, the next lowest energy room is **$4s$** (NOT $3d$!): place $2 e^- \rightarrow 4s^2$ ($6$ left).
- Next is $3d$ (holds up to $10$): place all $6$ remaining electrons $\rightarrow 3d^6$.
- **Iron:** $[\text{Ar}] 4s^2 3d^6$.
  *(Look at Iron's $3d^6$ boxes by Hund's rule: `[↑↓][↑ ][↑ ][↑ ][↑ ]` — **$4$ unpaired electrons**! Those four tiny aligned electron magnets are why iron is strongly magnetic!)*

**Part (b) — Bromine ($Z = 35$):**
- Start from $[\text{Ar}]$ ($18 e^-$). Leftover: $35 - 18 = 17$.
- Fill in order: $4s^2$ ($15$ left) $\rightarrow 3d^{10}$ ($5$ left) $\rightarrow 4p^5$ ($0$ left).
- **Bromine:** $[\text{Ar}] 4s^2 3d^{10} 4p^5$ *(check: $18 + 2 + 10 + 5 = 35$)*.
- **Valence electrons (highest floor $n = 4$):** Look ONLY at $n = 4$ ($4s^2$ and $4p^5$): $2 + 5 = 7\text{ valence electrons}$! (The completely filled $3d^{10}$ sits on floor $3$ and behaves like core electrons.)

---

### Worked Example 3: Comparing Red vs. Blue Firework Photons ($E = \frac{hc}{\lambda}$)

**Problem:** A crimson **strontium** firework emits red light at wavelength $\lambda = 650\text{ nm}$ ($6.50 \times 10^{-7}\text{ m}$), while a **copper** firework emits blue light at $\lambda = 450\text{ nm}$ ($4.50 \times 10^{-7}\text{ m}$). Calculate the energy (in joules, $\text{J}$) of one red photon versus one blue photon using $E = \frac{hc}{\lambda}$, where $hc = (6.626 \times 10^{-34}\text{ J}\cdot\text{s})(2.998 \times 10^8\text{ m/s}) = 1.986 \times 10^{-25}\text{ J}\cdot\text{m}$.

**Step 1 — Energy of one red photon ($\lambda = 6.50 \times 10^{-7}\text{ m}$):**
$$E_{\text{red}} = \frac{1.986 \times 10^{-25}\text{ J}\cdot\text{m}}{6.50 \times 10^{-7}\text{ m}} = 3.06 \times 10^{-19}\text{ J}$$
*(Notice meters $\text{m}$ cancel cleanly, leaving joules $\text{J}$!)*

**Step 2 — Energy of one blue photon ($\lambda = 450\text{ nm} = 4.50 \times 10^{-7}\text{ m}$):**
$$E_{\text{blue}} = \frac{1.986 \times 10^{-25}\text{ J}\cdot\text{m}}{4.50 \times 10^{-7}\text{ m}} = 4.41 \times 10^{-19}\text{ J}$$

**Step 3 — Check the physical meaning:**
Even though $450\text{ nm}$ is a *smaller* number than $650\text{ nm}$, dividing by a smaller wavelength yields a **larger** energy! One blue photon carries about $44\%$ more energy than one red photon, meaning the electron inside the copper atom made a bigger energy drop than the electron inside strontium.

---

## 4. Watch Out! Common Traps

1. **Trap: "Orbitals are flat circular rings like planets orbiting the Sun."**
   **Truth:** That is Bohr's early 1913 cartoon—great for counting total electrons per shell ($2, 8, 8\dots$), but NOT the actual shape of an electron! Real **orbitals** are 3D fuzzy probability clouds (spheres, dumbbells, cloverleafs) where electrons exist as wave-like clouds rather than tiny marbles zooming on circular tracks.

2. **Trap: "Confusing an *orbital* with a *subshell*."**
   **Truth:** A **$p$ subshell** holds up to **$6$ electrons** ONLY because it contains **$3$ separate $p$ orbitals** ($p_x, p_y, p_z$). **ANY single orbital**—whether $1s$, $2p_x$, $3d$, or $4f$—holds at most **$2$ electrons**!

3. **Trap: "Filling $3d$ before $4s$ just because $3$ is smaller than $4$."**
   **Truth:** Always check energy order, not just floor number! Because $4s$ electrons penetrate closer to the nucleus than $3d$ electrons, **$4s$ has lower energy and fills BEFORE $3d$**. Potassium ($Z=19$) is $[\text{Ar}] 4s^1$, never $[\text{Ar}] 3d^1$.

4. **Trap: "Counting filled $3d^{10}$ electrons as valence electrons for main-group elements like bromine."**
   **Truth:** For main-group elements (elements ending in $s$ or $p$), valence electrons are ONLY the electrons in the **highest principal floor ($n$)**! For bromine ($[\text{Ar}] 4s^2 3d^{10} 4p^5$), the highest floor is $n = 4$, giving $2 + 5 = 7$ valence electrons—matching chlorine ($[\text{Ne}] 3s^2 3p^5$) and fluorine ($[\text{He}] 2s^2 2p^5$), which also have $7$!

---

## 5. Quick Summary Cheat Card

- **Quantized Energy:** Electrons occupy discrete energy levels (staircase, not ramp). Absorbing energy kicks an electron UP (excited state); dropping DOWN emits a **photon** with exact energy $E = h\nu = \frac{hc}{\lambda}$. Shorter $\lambda$ = higher energy!
- **Atomic Emission Spectrum:** Every element's unique colored-line barcode (powers fireworks and star astronomy).
- **Subshell Capacities:**
  - $s$: $1$ orbital $\rightarrow 2 e^-$ (sphere)
  - $p$: $3$ orbitals $\rightarrow 6 e^-$ (dumbbells)
  - $d$: $5$ orbitals $\rightarrow 10 e^-$ (cloverleafs)
  - $f$: $7$ orbitals $\rightarrow 14 e^-$ (complex lobes)
  - Total per floor $n$: **$2n^2$** electrons ($2, 8, 18, 32$).
- **Three Check-In Rules:**
  1. **Aufbau:** Fill lowest energy first ($1s \rightarrow 2s \rightarrow 2p \rightarrow 3s \rightarrow 3p \rightarrow 4s \rightarrow 3d \rightarrow 4p\dots$).
  2. **Pauli Exclusion:** Max **$2$ electrons per orbital**, opposite spins ($\uparrow\downarrow$).
  3. **Hund's Rule:** One electron per empty equal-energy orbital (parallel spins) before pairing.
- **Key Exceptions:** $\text{Cr} = [\text{Ar}] 4s^1 3d^5$ (half-filled $3d$) and $\text{Cu} = [\text{Ar}] 4s^1 3d^{10}$ (full $3d$).
- **Valence Electrons:** Outermost-shell electrons (highest $n$)—they control how an atom bonds and reacts!

---

## 6. Check Yourself

Grab scratch paper and test your Quantum Hotel skills before peeking!

1. *(Conceptual)* Why does heating strontium chloride in a firework emit sharp crimson-red light instead of a continuous white rainbow? Describe what the electrons inside strontium are doing.
2. *(Conceptual — Rule Detective)* Each orbital diagram below for a neutral **carbon** atom ($Z = 6$) breaks **one** of the three Quantum Hotel rules (Aufbau, Pauli, or Hund). Identify which rule each violates, then draw the correct ground-state diagram:
   - **Diagram A:** `1s [↑↓]   2s [↑ ]   2p [↑ ][↑ ][↑ ]`
   - **Diagram B:** `1s [↑↑]   2s [↑↓]   2p [↑ ][↑ ][  ]`
   - **Diagram C:** `1s [↑↓]   2s [↑↓]   2p [↑↓][  ][  ]`
3. *(Conceptual)* What is the **maximum** number of electrons that can fit in:
   - (a) a single $3p_x$ orbital?
   - (b) the entire $3p$ subshell?
   - (c) the entire $n = 3$ energy level (Floor 3)?
4. *(Practice)* Write the **full** electron configuration, **noble-gas shorthand**, and **number of valence electrons** for each neutral atom:
   - (a) Aluminum ($\text{Al}$, $Z = 13$)
   - (b) Sulfur ($\text{S}$, $Z = 16$)
   - (c) Calcium ($\text{Ca}$, $Z = 20$)
5. *(Application — Ions)* Write the full electron configurations for the oxide ion $\text{O}^{2-}$ ($Z = 8$) and the sodium ion $\text{Na}^+$ ($Z = 11$). Compare both to neutral neon ($\text{Ne}$, $Z = 10$). What remarkable pattern jumps out?
6. *(Stretch)*
   - (a) Write the simple Aufbau prediction for **copper ($\text{Cu}$, $Z = 29$)**, then write its **actual** ground-state noble-gas configuration and explain *why* nature chooses it.
   - (b) A bright green barium firework emits light at wavelength $\lambda = 520\text{ nm}$ ($5.20 \times 10^{-7}\text{ m}$). Calculate the energy of one green photon using $E = \frac{hc}{\lambda}$ (with $hc = 1.986 \times 10^{-25}\text{ J}\cdot\text{m}$), and check that it lies between the red ($3.06 \times 10^{-19}\text{ J}$) and blue ($4.41 \times 10^{-19}\text{ J}$) photons from Worked Example 3!

---

## 7. Step-by-Step Solutions

<details>
<summary>Click to reveal step-by-step solutions</summary>

1. **Why Strontium Glows Crimson-Red:**
   - Heat from the firework explosion boosts strontium's electrons from lower-energy ground states up into higher-energy excited states.
   - When those electrons fall back down to lower allowed levels, they emit photons whose energy equals the **exact energy gap** between those quantized levels. Because only specific energy steps exist in strontium—and a major transition matches red light's wavelength—you see sharp crimson-red emission lines rather than a continuous rainbow.

2. **Spotting Broken Rules in Carbon ($6 e^-$):**
   - **Diagram A** violates the **Aufbau principle**: it placed an electron up in $2p$ before finishing the lower-energy $2s$ orbital! *(Note: this represents a temporary excited state, not the ground state.)*
   - **Diagram B** violates the **Pauli exclusion principle**: two electrons sharing the $1s$ orbital have the **same spin** (`[↑↑]`) instead of opposite spins (`[↑↓]`).
   - **Diagram C** violates **Hund's rule**: it paired two electrons inside one $2p$ orbital while two empty equal-energy $2p$ orbitals sat vacant.
   - **Correct ground-state Carbon:** `1s [↑↓]   2s [↑↓]   2p [↑ ][↑ ][  ]` ($1s^2 2s^2 2p^2$).

3. **Maximum Electron Capacities:**
   - (a) A single $3p_x$ orbital holds at most **$2$ electrons** (every single orbital holds max $2$!).
   - (b) The entire $3p$ subshell has $3$ orbitals $\rightarrow 3 \times 2 = 6\text{ electrons}$.
   - (c) Floor $n = 3$ contains $3s$ ($2$), $3p$ ($6$), and $3d$ ($10$) $\rightarrow 2 + 6 + 10 = 18\text{ electrons}$ (which matches $2n^2 = 2(3)^2 = 18$).

4. **Configurations & Valence Electrons:**
   - (a) **Aluminum ($\text{Al}$, $13 e^-$):**
     - Full: $1s^2 2s^2 2p^6 3s^2 3p^1$
     - Shorthand: $[\text{Ne}] 3s^2 3p^1$
     - Valence (highest floor $n = 3$): $2 + 1 = 3\text{ valence electrons}$.
   - (b) **Sulfur ($\text{S}$, $16 e^-$):**
     - Full: $1s^2 2s^2 2p^6 3s^2 3p^4$
     - Shorthand: $[\text{Ne}] 3s^2 3p^4$
     - Valence (highest floor $n = 3$): $2 + 4 = 6\text{ valence electrons}$.
   - (c) **Calcium ($\text{Ca}$, $20 e^-$):**
     - Full: $1s^2 2s^2 2p^6 3s^2 3p^6 4s^2$
     - Shorthand: $[\text{Ar}] 4s^2$
     - Valence (highest floor $n = 4$): $2\text{ valence electrons}$.

5. **Comparing $\text{O}^{2-}$, $\text{Na}^+$, and $\text{Ne}$:**
   - $\text{O}^{2-}$ has $8 + 2 = 10$ electrons $\rightarrow 1s^2 2s^2 2p^6$.
   - $\text{Na}^+$ has $11 - 1 = 10$ electrons $\rightarrow 1s^2 2s^2 2p^6$.
   - $\text{Ne}$ has $10$ electrons $\rightarrow 1s^2 2s^2 2p^6$.
   - **Pattern:** All three have the **exact same electron configuration** (chemists call them **isoelectronic**)! Oxygen *gained* $2$ electrons and sodium *lost* $1$ electron so that both reached the ultra-stable, completely filled outer shell of the noble gas neon—a preview of how chemical bonds work in Part 2!

6. **Copper Exception & Green Barium Photon:**
   - (a) Simple Aufbau prediction for $\text{Cu}$ ($Z = 29$): $[\text{Ar}] 4s^2 3d^9$.
     **Actual configuration:** $[\text{Ar}] 4s^1 3d^{10}$.
     **Why:** Because $4s$ and $3d$ are very close in energy, shifting one electron from $4s$ into $3d$ creates a **completely filled $3d^{10}$ subshell**, which lowers overall energy through extra symmetry and reduced electron-electron repulsion.
   - (b) Green photon energy ($\lambda = 5.20 \times 10^{-7}\text{ m}$):
     $$E_{\text{green}} = \frac{1.986 \times 10^{-25}\text{ J}\cdot\text{m}}{5.20 \times 10^{-7}\text{ m}} = 3.82 \times 10^{-19}\text{ J}$$
     Check: $3.06 \times 10^{-19}\text{ J}$ (red) $< 3.82 \times 10^{-19}\text{ J}$ (green) $< 4.41 \times 10^{-19}\text{ J}$ (blue) — right in the middle of the visible spectrum, exactly where green belongs!

</details>

---

## Bridge to the Next Chapter

Look back at that giant messy diagonal chart of orbital filling orders ($1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p\dots$). What if I told you that **the weird castle-shaped silhouette of the Periodic Table**—2 columns tall on the left, 10 columns wide in the middle, 6 columns tall on the right, and 14 columns tucked underneath—is literally just the **$s, d, p,$ and $f$ wings of the Quantum Hotel drawn side by side**?!

In [Chapter 4: The Periodic Table's Secret Code](ch04-periodic-table-secret-code.md), we decode that masterpiece—and discover how just **two competing electrical forces** predict the size, reactivity, and bonding behavior of all 118 elements!
