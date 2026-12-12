# Chapter 21: Nuclear Chemistry

> **Big Idea in One Sentence:** While ordinary chemical reactions only rearrange outer electrons, nuclear reactions alter the atomic nucleus itself—transforming one element into another and releasing millions of times more energy by converting tiny slices of mass into energy via $E = mc^2$.
>
> **Prerequisites:** Protons, neutrons, atomic number ($Z$), mass number ($A$), and isotopes (Ch 2); balancing equations and conservation of mass (Ch 10); exothermic vs. endothermic reactions (Ch 12); and half-life intuition (Ch 13).

---

## 1. The Everyday Hook

Hold up your hand and look at the iron in your blood, the calcium in your bones, the oxygen in your lungs, and the carbon in your DNA. Not a single one of those atoms existed when the universe began 13.8 billion years ago! The early universe contained almost nothing except hydrogen and helium.

Where did the rest of the periodic table come from? Every carbon, oxygen, calcium, and iron atom inside Ryan was literally **forged inside the nuclear furnaces of ancient stars**—and heavier elements like gold and uranium were blasted into space when dying stars exploded or neutron stars collided.

For twenty chapters, we treated the atomic nucleus as an untouchable vault sitting quietly at the center of the atom while electrons did all the work. Now we unlock that vault and step inside **nuclear chemistry**.

---

## 2. Step-by-Step Story

### Chemical Reactions vs. Nuclear Reactions

Before diving into the nucleus, let's draw a bright line between the chemistry you already know and nuclear chemistry:

| Feature | Chemical Reactions (Ch 1–20) | Nuclear Reactions (Ch 21) |
| :--- | :--- | :--- |
| **What changes?** | Outer valence electrons are shared or transferred | Protons and neutrons inside the **nucleus** rearrange |
| **Do elements change?** | Never! Carbon stays carbon. | **Yes!** One element transmutes into another (e.g., $\text{U} \rightarrow \text{Th}$). |
| **Do isotopes matter?** | Barely (same electrons = nearly identical chemistry) | **Huge difference!** $^{12}\text{C}$ is stable; $^{14}\text{C}$ is radioactive. |
| **Affected by temp / pressure / catalysts?** | Strongly affected (Ch 13) | **Not at all** under ordinary lab conditions |
| **Typical energy released** | $\sim 10^2\text{ to }10^3\text{ kJ/mol}$ | $\sim 10^8\text{ to }10^{10}\text{ kJ/mol}$ (**millions of times larger!**) |

---

### The Tug-of-War Inside the Nucleus: Band of Stability

Pause and ask a puzzling question: an oxygen nucleus jams **8 positively charged protons** into a space 100,000 times smaller than the atom itself. Like charges repel fiercely! Why doesn't every atomic nucleus on Earth instantly blow itself to smithereens?

Because two fundamental forces are locked in a microscopic tug-of-war:
1. **Electrostatic repulsion** (pushing protons *apart*): acts between **all** protons across the entire nucleus.
2. **The Strong Nuclear Force** (pulling protons and neutrons *together*): roughly 100 times stronger than electrostatic repulsion, *but* it is **ultra-short-range**—like Velcro, it only grips immediate neighbors!

This is why **neutrons** exist! Neutrons carry zero charge, so they add extra strong-force "nuclear glue" *without* adding any electrostatic repulsion.

- For **light elements** ($Z \le 20$), an equal 1:1 mix of neutrons to protons ($N/Z \approx 1$) keeps the nucleus stable—like $^{12}_{6}\text{C}$ ($6\text{ p}, 6\text{ n}$) and $^{16}_{8}\text{O}$ ($8\text{ p}, 8\text{ n}$).
- For **heavier elements** ($Z > 20$), the nucleus grows wider than the short reach of the strong force. Every proton still repels every other proton across the whole nucleus, so heavier stable nuclei need **extra neutrons** as glue—climbing toward $N/Z \approx 1.5$ (for example, stable lead-208, $^{208}_{82}\text{Pb}$, has $82$ protons and $126$ neutrons: $126/82 = 1.54$).
- Above **lead ($Z = 82$)**, *no* amount of neutron glue can fully overcome proton repulsion. Every isotope with $Z > 82$ (including bismuth-209, though its half-life is longer than the age of the universe!) is eventually **radioactive**—it spontaneously decays toward a more stable nucleus.

```text
Neutrons (N)
  ^
130|                                      . * (Pb-208: N/Z = 1.54)
   |                                  . * *
100|                              . * *       <-- Band of Stability
   |                          . * *               (Stable nuclei live here!)
 70|                      . * *
   |                  . * *             Above band: too many neutrons -> Beta-minus decay
 40|             . * *                  Below band: too many protons  -> Positron / EC
   |        . * *                       Top right (Z > 82): too big   -> Alpha decay
 20|    . * *
   |  * / (N = Z dashed line)
  0+------------------------------------------------> Protons (Z)
   0    20     40     60     80    92
```

---

### The Five Types of Radioactive Decay and Ionizing Radiation

Unstable nuclei (**radioisotopes**) jump back toward the band of stability by emitting high-energy particles or electromagnetic waves—collectively called **ionizing radiation** (because they carry enough energy to knock electrons off atoms they strike).

| Decay Type | Symbol | What Is Emitted? | Nuclear Change | Penetrating Power | Stopped By (Shielding) |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Alpha ($\alpha$) decay** | $^{4}_{2}\text{He}$ or $^{4}_{2}\alpha$ | Helium-4 nucleus ($2\text{ p} + 2\text{ n}$, charge $+2$) | $A$ drops by 4; $Z$ drops by 2 | **Lowest** (heavy, slow, highly ionizing) | Sheet of paper or outer dead layer of skin |
| **Beta-minus ($\beta^-$) decay** | $^{0}_{-1}e$ or $^{0}_{-1}\beta$ | High-speed electron (charge $-1$) | A neutron turns into a proton: $A$ unchanged; $Z$ increases by 1 | **Medium** | Thin aluminum sheet ($\sim 3\text{ mm}$) or thick plastic |
| **Positron ($\beta^+$) emission** | $^{0}_{+1}e$ or $^{0}_{+1}\beta$ | Positron—antimatter twin of an electron (charge $+1$) | A proton turns into a neutron: $A$ unchanged; $Z$ decreases by 1 | **Medium** (annihilates with $e^-$ to emit two $\gamma$ rays!) | Aluminum + lead for annihilation $\gamma$ rays |
| **Electron capture (EC)** | $^{0}_{-1}e$ *(on reactant side!)* | Nucleus grabs an inner-shell electron (emits X-rays) | A proton + electron become a neutron: $A$ unchanged; $Z$ decreases by 1 | Emits X-rays | Thin lead or steel |
| **Gamma ($\gamma$) emission** | $^{0}_{0}\gamma$ | Ultra-high-energy photon (no mass, no charge) | Excited nucleus drops to lower energy state: $A$ and $Z$ unchanged | **Highest** | Thick lead or several feet of concrete |

Notice a fascinating detail about beta decay: **the nucleus does not contain electrons waiting inside it!** Instead, the weak nuclear force converts a neutron into a proton plus a newly created electron (and a nearly massless particle called an antineutrino, $\bar{\nu}_e$, which carries away a share of the energy and spin):

$$^{1}_{0}\text{n} \rightarrow ^{1}_{1}\text{p} + ^{0}_{-1}e$$

Similarly, in positron emission (used every day in hospital **PET scans** to image the brain and detect cancer!), a proton transforms into a neutron plus a positron (and a neutrino):

$$^{1}_{1}\text{p} \rightarrow ^{1}_{0}\text{n} + ^{0}_{+1}e$$

---

### Balancing Nuclear Equations: Two Simple Sums

Balancing nuclear equations is actually **easier** than balancing chemical equations—there are only two golden rules! Every nuclear symbol is written as $^{A}_{Z}\text{X}$, where $A$ (top) is the **mass number** (total nucleons = protons + neutrons) and $Z$ (bottom) is the **atomic number** (nuclear charge).

1. **Conserve the top numbers ($A$):** Total mass number on the left = total mass number on the right.
2. **Conserve the bottom numbers ($Z$):** Total charge on the left = total charge on the right.

Once you find the missing $Z$, look it up on the periodic table to identify the new element!

- **Alpha decay of uranium-238:**
  $$^{238}_{92}\text{U} \rightarrow ^{234}_{90}\text{Th} + ^{4}_{2}\text{He}$$
  *Check:* Top: $238 = 234 + 4$. Bottom: $92 = 90 + 2$. Element $90$ is thorium ($\text{Th}$)!

- **Beta-minus decay of carbon-14:**
  $$^{14}_{6}\text{C} \rightarrow ^{14}_{7}\text{N} + ^{0}_{-1}e$$
  *Check:* Top: $14 = 14 + 0$. Bottom: $6 = 7 + (-1)$. Element $7$ is nitrogen ($\text{N}$)!

- **Positron emission of fluorine-18 (PET scan tracer):**
  $$^{18}_{9}\text{F} \rightarrow ^{18}_{8}\text{O} + ^{0}_{+1}e$$
  *Check:* Top: $18 = 18 + 0$. Bottom: $9 = 8 + 1$. Element $8$ is oxygen ($\text{O}$)!

- **Electron capture by potassium-40 (happening in tiny harmless amounts inside bananas!):**
  $$^{40}_{19}\text{K} + ^{0}_{-1}e \rightarrow ^{40}_{18}\text{Ar}$$
  *Check:* Top: $40 + 0 = 40$. Bottom: $19 + (-1) = 18$. Element $18$ is argon ($\text{Ar}$)!

---

### Radioactive Decay and Half-Life: Nature's Unstoppable Clock

Radioactive decay is a quantum game of chance: you can never predict the exact second a *single* carbon-14 nucleus will decay. Yet for trillions of nuclei together, the math is clockwork-precise.

Every radioisotope has a fixed **half-life ($t_{1/2}$)**—the exact time it takes for **half** of any sample to decay. Remember first-order kinetics from Chapter 13? Radioactive decay is always strictly first-order, so the half-life never changes regardless of temperature, pressure, or sample size!

$$N(t) = N_0 \left(\frac{1}{2}\right)^{n} \qquad \text{where } n = \frac{t}{t_{1/2}} = \text{number of half-lives}$$

Here $N_0$ is the starting amount (mass, number of nuclei, or radioactivity) and $N(t)$ is the amount remaining after time $t$.

```text
Amount Remaining
100% | *
     |  \
 50% |   *----------- (After 1 half-life: 1/2 left)
     |    \
 25% |     *--------- (After 2 half-lives: 1/4 left)
     |       \
12.5%|         *----- (After 3 half-lives: 1/8 left)
     |            \
 6.25|              * (After 4 half-lives: 1/16 left)
   0%+----+----+----+----+----> Time (in half-lives)
     0    1    2    3    4
```

This unshakeable clock powers two extraordinary tools:
- **Radiocarbon Dating ($^{14}\text{C}$, $t_{1/2} = 5,730\text{ years}$):** Cosmic rays in the upper atmosphere constantly convert nitrogen-14 into trace amounts of radioactive $^{14}\text{C}$, which enters $\text{CO}_2$, plants, and animals. As long as an organism is alive, it keeps replenishing $^{14}\text{C}$ at a steady ratio. The moment it dies, intake stops and its $^{14}\text{C}$ begins ticking downward—letting archaeologists date ancient wood, bones, and scrolls up to about $50,000\text{ years}$ old! (For billion-year-old rocks and meteorites, geologists use uranium-238 with $t_{1/2} = 4.47\text{ billion years}$.)
- **Medical Isotopes:** Doctors pick isotopes with short half-lives—long enough to run a scan, short enough to clear rapidly from the patient's body. **Technetium-99m** ($t_{1/2} = 6.0\text{ hours}$) emits pure gamma rays to map blood flow and bones, while **iodine-131** ($t_{1/2} = 8.0\text{ days}$) targets overactive thyroid cells.

---

### Mass Defect and Einstein's $E = mc^2$

Now for the most famous equation in all of science. Suppose you weigh the separate building blocks of a helium-4 atom ($2$ hydrogen-1 atoms + $2$ neutrons) on an ultra-precise atomic scale, and then weigh one assembled helium-4 atom ($^{4}_{2}\text{He}$):
- Separate pieces: $2(1.007825\text{ u}) + 2(1.008665\text{ u}) = 4.032980\text{ u}$
- Assembled $^{4}_{2}\text{He}$ atom: $4.002603\text{ u}$
- **Missing mass (Mass Defect, $\Delta m$):** $4.032980 - 4.002603 = \mathbf{0.030377\text{ u}}$!

Wait—where did $0.030377\text{ u}$ of mass vanish?! Albert Einstein revealed the answer in 1905: **mass and energy are two forms of the exact same thing**, linked by the speed of light squared ($c = 2.998 \times 10^8\text{ m/s}$):

$$\Delta E = \Delta m \, c^2$$

Because $c^2 = 8.988 \times 10^{16}\text{ m}^2/\text{s}^2$ is an **astronomically huge multiplier**, converting even a microscopic sliver of mass releases a colossal blast of energy! That missing mass left as **nuclear binding energy** when the nucleons locked tightly together—and it is why nuclear reactions release **millions of times more energy** than burning coal or gasoline.

*(Bonus truth: even burning coal technically loses a tiny slice of mass via $\Delta E = \Delta m c^2$—about $4.4 \times 10^{-9}\text{ grams}$ ($4.4 \times 10^{-12}\text{ kg}$) per mole! That is far too tiny for any chemical scale to measure, which is why Conservation of Mass works flawlessly in Chapters 1–20.)*

---

### Fission, Fusion, and How Stars Forged Ryan's Atoms

When physicists measure the binding energy per nucleon across the whole periodic table, one nucleus sits right at the summit of maximum stability: **iron-56 ($^{56}_{26}\text{Fe}$)**. That means there are **two** opposite ways to climb uphill toward greater nuclear stability and release huge energy:

1. **Nuclear Fission (Splitting Heavy Nuclei):**
   Hit a heavy, wobbly uranium-235 nucleus with a slow neutron, and it splits into two medium-sized daughter nuclei plus 2 or 3 fresh neutrons and massive energy:
   $$^{235}_{92}\text{U} + ^{1}_{0}\text{n} \rightarrow ^{141}_{56}\text{Ba} + ^{92}_{36}\text{Kr} + 3\,^{1}_{0}\text{n} + \text{Energy}$$
   Because each split releases new neutrons that can split *more* uranium nuclei, it can trigger a **chain reaction**. Inside a **nuclear power reactor**, engineers keep this chain reaction steady and safe (strictly 1 new fission per fission!) using **control rods** (made of boron or cadmium to absorb extra neutrons) and a **moderator** (such as water to slow neutrons down). The heat boils water into steam to spin electricity turbines with zero carbon dioxide emissions—though safely storing long-lived radioactive spent fuel remains a major engineering responsibility.

2. **Nuclear Fusion (Combining Light Nuclei):**
   Smash light nuclei together at extreme temperatures (tens of millions of degrees Celsius—hot enough to overcome proton-proton repulsion!) and they fuse into heavier, tighter nuclei, releasing even MORE energy per kilogram than fission and producing clean helium instead of long-lived fission waste.
   - Inside the **Sun's core** ($\sim 15\text{ million }^\circ\text{C}$), four protons ultimately fuse into one helium-4 nucleus (releasing two positrons, two neutrinos, and sunlight!):
     $$4\,^{1}_{1}\text{H} \rightarrow ^{4}_{2}\text{He} + 2\,^{0}_{+1}e + \text{Energy}$$
   - In experimental Earth fusion reactors (such as ITER), scientists fuse deuterium ($^{2}_{1}\text{H}$) and tritium ($^{3}_{1}\text{H}$):
     $$^{2}_{1}\text{H} + ^{3}_{1}\text{H} \rightarrow ^{4}_{2}\text{He} + ^{1}_{0}\text{n} + \text{Energy}$$

```mermaid
flowchart LR
    A["Big Bang: H and He"] --> B["Main-Sequence Stars: Fuse H into He"]
    B --> C["Red Giants & Massive Stars: Fuse He into C, O, Ne, Si up to Fe-56"]
    C --> D["Supernova & Neutron Star Mergers: Forge elements heavier than Fe (Cu, Ag, Au, U)"]
    D --> E["Nebula Clouds -> New Solar System -> Earth & Ryan!"]
```

Look at that cosmic assembly line—**stellar nucleosynthesis**. Stars shine by fusing hydrogen into helium, then helium into carbon and oxygen, all the way up to iron-56. Once a massive star's core fills with iron, fusion can no longer *release* energy (fusing iron actually *absorbs* energy!). The core collapses in less than a second and rebounds in a **supernova explosion**—and those violent explosions, along with **neutron star collisions**, supply the extreme flood of energy and neutrons needed to forge every element heavier than iron, from copper and silver to gold and uranium. You are genuinely made of recycled stardust.

---

## 3. Gentle Math & Worked Examples

### Worked Example 1: Balancing Three Nuclear Decay Equations

**Problem:** Identify the missing particle or nuclide in each nuclear reaction:
(a) $^{222}_{86}\text{Rn} \rightarrow \,? + ^{4}_{2}\text{He}$ (radon gas alpha decay)
(b) $^{90}_{38}\text{Sr} \rightarrow \,? + ^{0}_{-1}e$ (strontium-90 beta-minus decay)
(c) $^{11}_{6}\text{C} \rightarrow ^{11}_{5}\text{B} + \,?$ (carbon-11 medical PET tracer)

**Step-by-Step Solution:**
- **(a)** Conserve top ($A$): $222 = A + 4 \implies A = 218$. Conserve bottom ($Z$): $86 = Z + 2 \implies Z = 84$. Element $84$ on the periodic table is polonium ($\text{Po}$).
  - **Answer:** $^{218}_{84}\text{Po}$
- **(b)** Conserve top ($A$): $90 = A + 0 \implies A = 90$. Conserve bottom ($Z$): $38 = Z + (-1) \implies Z = 39$. Element $39$ is yttrium ($\text{Y}$).
  - **Answer:** $^{90}_{39}\text{Y}$
- **(c)** Conserve top ($A$): $11 = 11 + A \implies A = 0$. Conserve bottom ($Z$): $6 = 5 + Z \implies Z = +1$. A particle with $A = 0$ and charge $+1$ is a **positron**.
  - **Answer:** $^{0}_{+1}e$ (positron emission)

---

### Worked Example 2: Carbon-14 Dating and Medical Half-Lives

**Problem A (Archaeology):** Archaeologists uncover a wooden canoe paddle in a peat bog. Lab tests show it retains only **$12.5\%$** of the carbon-14 ($t_{1/2} = 5,730\text{ years}$) found in living trees. How old is the paddle?

**Step-by-Step Solution A:**
1. **Find the number of half-lives ($n$):**
   $$100\% \xrightarrow{1} 50\% \xrightarrow{2} 25\% \xrightarrow{3} 12.5\%$$
   Since $12.5\% = \frac{1}{8} = \left(\frac{1}{2}\right)^3$, exactly **$3$ half-lives** have passed!
2. **Multiply by the half-life:**
   $$t = 3 \times 5,730\text{ years} = \mathbf{17,190\text{ years old}}$$

**Problem B (Hospital Medicine):** A patient receives a diagnostic scan using **$16.0\text{ ng}$** of technetium-99m ($t_{1/2} = 6.0\text{ hours}$). How much $^{99\text{m}}\text{Tc}$ remains in the patient's body after **$24.0\text{ hours}$**?

**Step-by-Step Solution B:**
1. **Count the half-lives:**
   $$n = \frac{t}{t_{1/2}} = \frac{24.0\text{ hours}}{6.0\text{ hours}} = 4\text{ half-lives}$$
2. **Plug into the half-life formula:**
   $$N(24.0\text{ h}) = 16.0\text{ ng} \times \left(\frac{1}{2}\right)^4 = 16.0\text{ ng} \times \frac{1}{16} = \mathbf{1.00\text{ ng}}$$
   In just one day, over $93\%$ of the tracer has safely decayed away!

---

### Worked Example 3: How Much Energy Does D–T Fusion Release?

**Problem:** Calculate the energy released (in $\text{kJ/mol}$) by fusing 1 mole of deuterium ($^{2}_{1}\text{H}$, $2.014102\text{ g/mol}$) with 1 mole of tritium ($^{3}_{1}\text{H}$, $3.016049\text{ g/mol}$) to form 1 mole of helium-4 ($^{4}_{2}\text{He}$, $4.002603\text{ g/mol}$) and 1 mole of neutrons ($^{1}_{0}\text{n}$, $1.008665\text{ g/mol}$). Compare this to burning 1 mole of coal (carbon, $394\text{ kJ/mol}$).

**Step-by-Step Solution:**
1. **Find the mass lost ($\Delta m$) per mole:**
   $$\text{Mass of reactants} = 2.014102 + 3.016049 = 5.030151\text{ g/mol}$$
   $$\text{Mass of products} = 4.002603 + 1.008665 = 5.011268\text{ g/mol}$$
   $$\Delta m = 5.030151 - 5.011268 = 0.018883\text{ g/mol}$$
2. **Convert grams to kilograms** (essential, because $1\text{ J} = 1\text{ kg}\cdot\text{m}^2/\text{s}^2$!):
   $$\Delta m = 0.018883\text{ g} \times \frac{1\text{ kg}}{1000\text{ g}} = 1.8883 \times 10^{-5}\text{ kg}$$
3. **Apply Einstein's $E = \Delta m c^2$** (using $c = 2.998 \times 10^8\text{ m/s}$):
   $$E = (1.8883 \times 10^{-5}\text{ kg})(2.998 \times 10^8\text{ m/s})^2 = (1.8883 \times 10^{-5})(8.988 \times 10^{16})\text{ J}$$
   $$E = 1.697 \times 10^{12}\text{ J/mol} = \mathbf{1.70 \times 10^9\text{ kJ/mol}}$$
4. **Compare to burning coal:**
   $$\frac{1.697 \times 10^9\text{ kJ/mol}}{394\text{ kJ/mol}} \approx \mathbf{4.31 \times 10^6}$$
   Fusing just 5 grams of hydrogen isotopes releases over **4.3 million times more energy** than burning a mole of coal!

---

## 4. Watch Out! Common Traps

- **Trap 1: "After two half-lives, 100% of a radioactive sample is completely gone!"**
  - *Reality:* Never! Half-life removes half of what is *currently left*. After 1 half-life: $50\%$ remains. After 2 half-lives: $25\%$ remains (half of $50\%$). After 3 half-lives: $12.5\%$ remains.
- **Trap 2: "All radiation is man-made and deadly, and exposure makes objects radioactive."**
  - *Reality:* Natural **background radiation** surrounds us every day—from cosmic rays, granite rocks, soil radon, and potassium-40 inside bananas and our own bodies! Moreover, getting a medical X-ray or eating irradiated fruit does **not** make you or the fruit radioactive (X-rays and gamma rays pass through without changing atomic nuclei).
- **Trap 3: "Alpha particles are completely harmless because paper stops them."**
  - *Reality:* Outside your body, yes—skin blocks alpha particles easily. *Inside* your body (if you inhale radon gas or swallow an alpha emitter), alpha particles are actually the **most damaging** form of radiation because they dump all their heavy kinetic energy into a tiny cluster of living cells, tearing through DNA!
- **Trap 4: "Forgetting to convert grams to kilograms in $E = mc^2$."**
  - *Reality:* A joule is defined using **kilograms**, meters, and seconds ($1\text{ J} = 1\text{ kg}\cdot\text{m}^2/\text{s}^2$). Always divide grams by $1,000$ before multiplying by $c^2$, or your answer will be off by a factor of $1,000$!

---

## 5. Quick Summary Cheat Card

- **Nuclear vs. Chemical:** Nuclear reactions change protons/neutrons (creating new elements), ignore temperature/catalysts, and release $\sim 10^6\times$ more energy.
- **Band of Stability:** Strong nuclear force (short-range glue) vs. proton-proton electrostatic repulsion. Stable light nuclei have $N/Z \approx 1$; heavy nuclei up to $^{208}_{82}\text{Pb}$ need $N/Z \approx 1.5$.
- **Ionizing Radiation:** Alpha ($^{4}_{2}\text{He}$, stopped by paper), Beta-minus ($^{0}_{-1}e$, stopped by aluminum), Positron ($^{0}_{+1}e$), Electron Capture (absorbs $^{0}_{-1}e$), Gamma ($^{0}_{0}\gamma$, stopped by thick lead/concrete).
- **Balancing Rule:** Sum of top numbers ($A$) and sum of bottom numbers ($Z$) must match on both sides!
- **Half-Life Formula:** $N(t) = N_0 \left(\frac{1}{2}\right)^{t / t_{1/2}}$.
- **Mass-Energy:** $\Delta E = \Delta m c^2$ (with $\Delta m$ in **kg** and $c = 2.998 \times 10^8\text{ m/s}$).
- **Fission vs. Fusion:** Fission splits heavy nuclei ($^{235}\text{U}$); Fusion merges light nuclei ($^{1}\text{H}, ^{2}\text{H}, ^{3}\text{H}$). Both move toward the stability peak at $^{56}\text{Fe}$!

---

## 6. Check Yourself

1. **Conceptual:** Why does stable oxygen-16 ($Z=8$) have an equal number of protons and neutrons ($N/Z = 1.0$), whereas stable gold-197 ($Z=79$) needs 118 neutrons ($N/Z = 1.49$)?
2. **Radiation Safety:** Rank $\alpha$, $\beta^-$, and $\gamma$ radiation from **lowest** to **highest** penetrating power outside the body, and explain why inhaling an alpha-emitting gas like radon-222 is much more dangerous than standing next to a sealed alpha source.
3. **Equation Balancing:** Balance each nuclear equation by identifying the missing nuclide:
   - (a) $^{226}_{88}\text{Ra} \rightarrow \,? + ^{4}_{2}\text{He}$
   - (b) $^{131}_{53}\text{I} \rightarrow \,? + ^{0}_{-1}e$
   - (c) $^{235}_{92}\text{U} + ^{1}_{0}\text{n} \rightarrow ^{141}_{56}\text{Ba} + \,? + 3\,^{1}_{0}\text{n}$
4. **Medical Half-Life:** Iodine-131 ($t_{1/2} = 8.0\text{ days}$) is used to treat thyroid cancer. If a hospital prepares a dose with an initial radioactivity of $240\text{ MBq}$, what radioactivity remains after $32.0\text{ days}$?
5. **Einstein's Equation:** Suppose a nuclear power plant converts exactly $\Delta m = 1.00\text{ g}$ of mass completely into energy. (a) Calculate the energy released in joules and kilojoules. (b) Burning 1 gram of coal releases $30\text{ kJ}$. How many **metric tons** ($1\text{ metric ton} = 10^6\text{ g}$) of coal would you have to burn to match that single gram of converted mass?
6. **Stretch (Cosmic Origin):** Stars generate energy by fusing light elements step-by-step up to iron-56 ($^{56}\text{Fe}$), yet fusion **stops** producing net energy once a star's core turns to iron. Using nuclear binding energy, explain why gold ($Z=79$) and uranium ($Z=92$) could not be forged by ordinary gentle stellar fusion.

---

## 7. Step-by-Step Solutions

<details>
<summary>Click to reveal step-by-step solutions</summary>

1. **Why heavy nuclei need extra neutrons:**
   - The strong nuclear force pulls nucleons together only over **very short distances** (immediate neighbors), while electrostatic repulsion pushes **every** proton away from every other proton across the entire nucleus.
   - In a small $^{16}\text{O}$ nucleus, every nucleon is close to its neighbors, so a 1:1 ratio ($8\text{ p}, 8\text{ n}$) easily holds it together. In a huge $^{197}\text{Au}$ nucleus, 79 protons repel across a much wider diameter, so far more uncharged neutrons ($118$) are needed to supply extra strong-force attraction without adding extra repulsion.

2. **Penetrating power and internal alpha hazard:**
   - Penetrating power (lowest to highest): **$\alpha < \beta^- < \gamma$**.
   - Outside the body, heavy alpha particles lose energy so quickly that dead outer skin cells completely stop them. Once inhaled (like radon-222 in lungs), alpha particles sit directly against unprotected living cells and dump all their energy in a microscopic path, causing severe localized DNA damage.

3. **Balancing nuclear equations:**
   - **(a)** Top: $226 - 4 = 222$. Bottom: $88 - 2 = 86$ (Radon, $\text{Rn}$). Missing nuclide: **$^{222}_{86}\text{Rn}$**.
   - **(b)** Top: $131 - 0 = 131$. Bottom: $53 - (-1) = 54$ (Xenon, $\text{Xe}$). Missing nuclide: **$^{131}_{54}\text{Xe}$**.
   - **(c)** Left totals: Top $= 235 + 1 = 236$; Bottom $= 92 + 0 = 92$. Known right totals: Top $= 141 + 3(1) = 144$; Bottom $= 56 + 3(0) = 56$. Missing: Top $= 236 - 144 = 92$; Bottom $= 92 - 56 = 36$ (Krypton, $\text{Kr}$). Missing nuclide: **$^{92}_{36}\text{Kr}$**.

4. **Iodine-131 decay after $32.0\text{ days}$:**
   - Number of half-lives:
     $$n = \frac{32.0\text{ days}}{8.0\text{ days}} = 4\text{ half-lives}$$
   - Remaining radioactivity:
     $$N(32.0\text{ d}) = 240\text{ MBq} \times \left(\frac{1}{2}\right)^4 = \frac{240}{16}\text{ MBq} = \mathbf{15.0\text{ MBq}}$$

5. **Energy from $1.00\text{ g}$ of mass:**
   - **(a)** Convert mass to kilograms: $\Delta m = 1.00\text{ g} = 0.00100\text{ kg} = 1.00 \times 10^{-3}\text{ kg}$.
     $$E = \Delta m c^2 = (1.00 \times 10^{-3}\text{ kg})(2.998 \times 10^8\text{ m/s})^2 = \mathbf{8.99 \times 10^{13}\text{ J}} = \mathbf{8.99 \times 10^{10}\text{ kJ}}$$
   - **(b)** Mass of coal needed:
     $$\text{Grams of coal} = \frac{8.988 \times 10^{10}\text{ kJ}}{30\text{ kJ/g}} = 3.00 \times 10^9\text{ g}$$
     $$\text{Metric tons} = \frac{3.00 \times 10^9\text{ g}}{10^6\text{ g/metric ton}} = \mathbf{3,000\text{ metric tons of coal!}}$$

6. **Why elements heavier than iron need cosmic explosions:**
   - $^{56}\text{Fe}$ sits near the peak of nuclear binding energy per nucleon—it is already one of the most tightly bound, stable nuclei in nature.
   - Fusing nuclei lighter than iron releases energy (climbing *up* to the peak). Fusing iron into heavier nuclei moves *down* off the peak, meaning it **absorbs** energy instead of releasing it! Only cataclysmic events with colossal excess energy and dense bursts of neutrons—such as core-collapse supernovae and colliding neutron stars—can force nuclei to absorb neutrons and build heavy elements like gold and uranium.

</details>

---

## Bridge to the Next Chapter

Now you have explored chemistry all the way from atomic nuclei to living cells and quantum dots. Yet one massive practical question remains: **How do chemists actually KNOW what is inside an unknown sample?** When a forensic scientist tests a mysterious white powder, or an environmental chemist measures trace lead in tap water, or a pharmaceutical team checks if a medicine is $99.9\%$ pure, how do they "see" invisible molecules?

In **Chapter 22: Analytical, Environmental, and Green Chemistry**, you put on your chemistry detective hat—learning the instruments that weigh, separate, and photograph molecules—and discover how modern chemistry protects Earth's atmosphere, water, and future!
