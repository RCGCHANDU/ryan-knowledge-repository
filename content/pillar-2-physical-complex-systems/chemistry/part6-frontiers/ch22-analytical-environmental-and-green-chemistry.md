# Chapter 22: Analytical, Environmental, and Green Chemistry

> **Big Idea in One Sentence:** Analytical chemistry gives us molecular detective tools to identify and measure invisible substances, while environmental and green chemistry apply those same principles to protect Earth's air and water and design waste-free reactions from the start.
>
> **Prerequisites:** Mixtures and separation (Ch 1), atomic emission spectra (Ch 3), polarity and IMFs (Ch 8), precipitation and titration (Ch 10, Ch 15), catalysts (Ch 13), and organic functional groups (Ch 17).

---

## 1. The Everyday Hook

Imagine a mystery straight out of a crime lab or a wildlife rescue: fish start dying in a river downstream from a factory, or a food inspector suspects that a jar of "100% pure honey" was secretly diluted with corn syrup. You cannot see individual molecules with a microscope—they are hundreds of times smaller than a wavelength of visible light.

So how do chemists prove *exactly* which molecules are present, measure them down to parts per billion, figure out why Earth's upper atmosphere protects us from sunburn, and redesign factories so pollution is never created in the first place?

Welcome to the final chapter of Part 6, where we explore two interconnected superpowers: **Analytical Chemistry** (molecular detective work) and **Environmental & Green Chemistry** (protecting Planet Earth).

---

## 2. Step-by-Step Story

### Section A: Chemistry Detective Work (Analytical Chemistry)

Every analytical chemist starts by asking two fundamental questions:
- **Qualitative analysis ("WHAT is in it?"):** Identifying *which* elements, ions, or compounds are present.
- **Quantitative analysis ("HOW MUCH is in it?"):** Measuring the *exact* concentration or mass of each substance.

Whenever you measure anything in a lab, you also judge two separate qualities of your data:
- **Accuracy:** How close your measurement is to the **true value** (hitting the bullseye).
- **Precision:** How closely repeated measurements agree **with each other** (tightly clustered arrows—even if they all miss the bullseye!).

```text
     .-------.            .-------.            .-------.
    /    *    \          / *     * \          / **      \
   |    *X*    |        |     X     |        | **  X     |   X = True Value (Bullseye)
    \    *    /          \  *    * /          \         /    * = Your Measurements
     '-------'            '-------'            '-------'

   High Accuracy         Low Accuracy         Low Accuracy
  & High Precision     & Low Precision      & High Precision
  (Best lab data!)     (Random scatter)    (Systematic error!)
```

#### Classical Lab Tests: Fast Detective Clues

Before plugging in million-dollar machines, chemists still love three fast, reliable benchtop tests you have already met in earlier chapters:
1. **Flame Tests (Ch 3):** Dip a clean wire in a salt solution and hold it in a flame. Metal electrons absorb heat and jump back down, emitting signature colors: sodium glows bright yellow-orange, potassium glows lilac-violet, copper glows blue-green, and strontium glows deep crimson.
2. **Precipitation Tests (Ch 10):** Add a reagent that traps a suspected ion as an insoluble solid. Add silver nitrate ($\text{AgNO}_3$) to water: if a snowy white cloud of $\text{AgCl}(\text{s})$ immediately forms, chloride ions ($\text{Cl}^-$) are present!
3. **Titration (Ch 15):** Drip a solution of precisely known concentration into an unknown sample until an indicator signals the exact equivalence point—measuring vitamin C in orange juice, acetic acid in vinegar, or acidity in rainwater.

#### Chromatography: The Molecular Racetrack

What if your unknown sample is a messy **mixture** of 20 different molecules (like ink, blood, or perfume)? First, you have to separate them! **Chromatography** separates mixtures by running them across a **molecular racetrack** made of two competing parts:
- A **stationary phase** (the "sticky track" that tries to hold molecules back).
- A **mobile phase** (the moving liquid or gas "wind" that carries molecules forward).

Different molecules interact differently with the track and the wind based on their **polarity**, **boiling point**, or **size** (Ch 8). Molecules that cling tightly to the stationary track lag behind; molecules that prefer the mobile phase race ahead and exit first!

| Technique | Stationary Phase | Mobile Phase | Separates Best By... | Everyday Use |
| :--- | :--- | :--- | :--- | :--- |
| **TLC** (Thin-Layer Chromatography) | Polar silica gel coated on glass/plastic | Organic liquid solvent climbing upward | Polarity (nonpolar climbs faster on polar silica!) | Quick check of organic reaction purity or ink pigments |
| **GC** (Gas Chromatography) | Thin waxy coating inside a long heated coil | Inert carrier gas ($\text{He}$ or $\text{N}_2$) | Boiling point & volatility | Testing breath/blood, sports drug screening, perfume analysis |
| **HPLC** (High-Performance Liquid Chromatography) | Tightly packed tiny nonpolar beads | High-pressure liquid solvent mixture | Polarity & solubility | Checking medicine purity, caffeine in coffee, honey fraud! |

In **TLC**, we measure each separated spot's progress using its **retention factor ($R_f$)**—always a number between $0$ and $1$:

$$R_f = \frac{\text{Distance traveled by the spot}}{\text{Distance traveled by the solvent front}}$$

#### Spectroscopy: Reading Molecules with Light and Magnets

Once a substance is separated, chemists shine energy on it and listen to how it responds. Four powerhouse instruments act like a team of specialists solving one molecular puzzle:

1. **UV-Vis Spectroscopy & the Beer-Lambert Law (Measuring Concentration):**
   Remember from Chapter 20 that colored solutions absorb specific wavelengths of visible (or ultraviolet) light? The more concentrated the solution, the more light it absorbs! A spectrophotometer measures **absorbance ($A$)**, which obeys the crisp linear **Beer-Lambert Law**:
   $$A = \varepsilon \, b \, c$$
   - $A$ = absorbance (unitless; higher $A$ means darker/more light absorbed)
   - $\varepsilon$ = molar absorptivity ($\text{L}\cdot\text{mol}^{-1}\cdot\text{cm}^{-1}$), a constant unique to that molecule at that wavelength
   - $b$ = path length of light through the sample tube (cuvette), usually $1.00\text{ cm}$
   - $c$ = molar concentration ($\text{mol/L}$, or $\text{M}$)

2. **Infrared (IR) Spectroscopy (Identifying Functional Groups):**
   Picture covalent bonds as tiny springs connecting atomic balls. Every bond vibrates—stretching and bending—at a specific natural frequency that matches **infrared (IR) light**! When IR light hits a molecule, each functional group absorbs its signature frequency:
   - An **$\text{O–H}$ alcohol bond** creates a wide, U-shaped absorption trough around $3200\text{–}3600\text{ cm}^{-1}$ (broadened by hydrogen bonding!).
   - A **$\text{C=O}$ carbonyl bond** (ketones, aldehydes, acids, esters) creates a razor-sharp, deep spike near $1700\text{ cm}^{-1}$.
   - The busy region below $1500\text{ cm}^{-1}$ is the **fingerprint region**—unique to each compound, just like a human thumbprint!

3. **Mass Spectrometry (MS — The Molecular Scale + Puzzle Pieces):**
   A mass spectrometer vaporizes a molecule, knocks off an electron to make a positively charged **molecular ion ($M^+$)**, and launches it through an electromagnetic field. Lighter ions bend more sharply than heavier ions, sorting them by mass-to-charge ratio ($m/z$):
   - The **$M^+$ peak** tells you the molecule's exact **molar mass**!
   - High-energy collisions also snap the molecule into smaller **fragments**—like dropping a LEGO model and inspecting the chunks to deduce how the original structure was assembled.

4. **NMR Spectroscopy (Mapping Hydrogen Neighborhoods):**
   **Nuclear Magnetic Resonance ($^1\text{H}$ NMR)** places a sample inside a super-strong magnet and pings hydrogen nuclei ($^{1}_{1}\text{H}$ protons) with gentle radio waves. Because surrounding electrons shield each proton slightly from the magnetic field, hydrogens in *different chemical neighborhoods* (for example, on a $-\text{CH}_3$ group vs. next to an electronegative oxygen in $-\text{OH}$) sing back at slightly different radio frequencies!
   - Counting the **number of signals** tells you how many distinct types of hydrogen environments exist.
   - Measuring the **area** under each peak tells you the **ratio** of hydrogens in each group (e.g., $3:2:1$).
   - *(Bonus connection: A hospital **MRI** scanner uses the exact same NMR physics to map hydrogen nuclei inside the water molecules of your body—without any ionizing X-rays!)*

---

### Section B: Planet Earth and Green Chemistry

#### Atmospheric Chemistry: Air, Ozone, Greenhouse Gases, and Acid Rain

Earth's atmosphere is a thin chemical shield split into distinct layers:
- The **troposphere** ($0\text{–}12\text{ km}$): where we breathe, live, and experience weather. Down here, **ozone ($\text{O}_3$)** is a toxic lung irritant formed in urban photochemical smog!
- The **stratosphere** ($15\text{–}50\text{ km}$): home to the protective **ozone layer**. Remember the saying: *"Ozone: good up high, bad nearby!"* Up in the stratosphere, $\text{O}_3$ absorbs cancer-causing ultraviolet (UV-B and UV-C) sunlight by breaking apart and continuously reforming:
  $$\text{O}_3 + \text{UV photon} \rightarrow \text{O}_2 + \text{O} \qquad \text{and} \qquad \text{O}_2 + \text{O} \rightarrow \text{O}_3 + \text{heat}$$

**The CFC Ozone Crisis (A Catalysis Story from Ch 13!):** In the mid-1900s, engineers filled refrigerators and spray cans with **chlorofluorocarbons (CFCs)** like $\text{CF}_2\text{Cl}_2$ because they were non-toxic and non-flammable near ground level. Unfortunately, because CFCs were *so* unreactive, they floated untouched all the way up to the stratosphere, where intense UV light snapped off chlorine radicals ($\text{Cl}\cdot$). Each single $\text{Cl}\cdot$ atom launched a devastating **catalytic chain reaction**:

$$\text{Step 1:} \quad \text{Cl}\cdot + \text{O}_3 \rightarrow \text{ClO}\cdot + \text{O}_2$$
$$\text{Step 2:} \quad \text{ClO}\cdot + \text{O} \rightarrow \text{Cl}\cdot + \text{O}_2$$
$$\text{Net Reaction:} \quad \text{O}_3 + \text{O} \rightarrow 2\,\text{O}_2$$

Notice how $\text{Cl}\cdot$ is regenerated at the end of Step 2—a classic **catalyst**! One chlorine atom could destroy up to **100,000 ozone molecules** before being trapped, carving a giant ozone hole over Antarctica. In 1987, every nation on Earth signed the **Montreal Protocol** banning CFCs—and today, atmospheric measurements prove the ozone layer is steadily healing!

**Greenhouse Gases (Connecting Back to IR Spectroscopy!):** Why does Earth stay warm enough for liquid oceans instead of freezing at $-18\,^\circ\text{C}$? Sunlight (mostly visible light) passes right through our atmosphere and warms the ground. Warm ground radiates heat back toward space as **infrared (IR) photons**.
- Nitrogen ($\text{N}_2$, $78\%$ of air) and oxygen ($\text{O}_2$, $21\%$) are perfectly symmetric two-atom molecules: when their single bond stretches, their electrical dipole stays zero, so they **cannot absorb IR light**.
- **Greenhouse gases** ($\text{CO}_2$, $\text{H}_2\text{O}$, $\text{CH}_4$, $\text{N}_2\text{O}$) have 3 or more atoms! When $\text{CO}_2$ bends or stretches asymmetrically, its charge distribution shifts—allowing it to **absorb outgoing IR heat** and re-radiate energy in all directions, including back down to Earth. Natural greenhouse gases keep Earth habitable; burning billions of tons of fossil fuels adds excess $\text{CO}_2$ and $\text{CH}_4$, thickening that thermal blanket and driving global climate change.

**Acid Rain:** Even completely clean rain is slightly acidic ($\text{pH} \approx 5.6$) because atmospheric $\text{CO}_2$ dissolves in raindrops to form weak carbonic acid ($\text{H}_2\text{CO}_3$). However, burning sulfur-rich coal and running high-temperature engines releases sulfur dioxide ($\text{SO}_2$) and nitrogen oxides ($\text{NO}_x$), which react with oxygen and water in clouds to produce strong **sulfuric acid ($\text{H}_2\text{SO}_4$)** and **nitric acid ($\text{HNO}_3$)**—dropping rain pH down to $4.0\text{–}4.5$, harming forests and lakes, and slowly dissolving marble and limestone ($\text{CaCO}_3$) statues!

#### Water Chemistry: Hardness, Oxygen, and Clean Drinking Water

- **Hard Water:** Rainwater trickling through limestone and dolomite rocks dissolves calcium ($\text{Ca}^{2+}$) and magnesium ($\text{Mg}^{2+}$) ions. Hard water is completely safe to drink, *but* $\text{Ca}^{2+}$ and $\text{Mg}^{2+}$ react with soap to form bathtub "soap scum" and precipitate white $\text{CaCO}_3$ scale inside kettles and pipes. Home **water softeners** run water through an **ion-exchange resin** that trades sticky $\text{Ca}^{2+}$ and $\text{Mg}^{2+}$ ions for harmless $\text{Na}^+$ ions (remembering charge balance: $1\;\text{Ca}^{2+}$ swaps for $2\;\text{Na}^+$!).
- **Dissolved Oxygen (DO):** Fish breathe $\text{O}_2$ dissolved in water. Two chemical threats strip away DO: warming water (gas solubility *decreases* as temperature rises!) and fertilizer runoff ($\text{NO}_3^-$, $\text{PO}_4^{3-}$), which sparks explosive algal blooms; when the algae die, bacteria decompose them and consume almost all the dissolved oxygen, creating aquatic "dead zones."
- **Water Purification:** Municipal treatment plants turn muddy river water into crystal-clear drinking water through a multi-stage chemistry pipeline: **coagulation** (adding $\text{Al}_2(\text{SO}_4)_3$ to clump suspended dirt) $\rightarrow$ **sedimentation** $\rightarrow$ **sand & activated-carbon filtration** (carbon traps organic odors via IMFs!) $\rightarrow$ **disinfection** (chlorine, ozone, or UV light to kill pathogens). In arid coastal cities, **reverse osmosis** forces seawater through semipermeable membranes at high pressure to separate pure $\text{H}_2\text{O}$ from salt!

#### Green Chemistry: Designing Pollution Out from Day One

Instead of cleaning up toxic spills *after* they happen, chemists Paul Anastas and John Warner introduced the **12 Principles of Green Chemistry**—a blueprint for inventing clean, sustainable chemistry from the very first whiteboard sketch. Here are all 12 principles distilled into five Ryan-friendly core pillars:

| Green Pillar | Principles Included | What It Means in Plain English |
| :--- | :--- | :--- |
| **1. Prevent Waste & Maximize Atom Economy** | Waste prevention; Atom economy; Reduce derivatives | Do not clean up trash—design reactions where nearly every reactant atom ends up inside the useful final product! |
| **2. Safer Chemicals & Safer Solvents** | Less hazardous syntheses; Safer products; Safer solvents | Replace toxic, flammable solvents (like benzene or chloroform) with water, ethanol, or supercritical $\text{CO}_2$. |
| **3. Work Smart with Catalysts & Low Energy** | Catalysis; Energy efficiency | Use reusable catalysts (Ch 13, 20) so reactions run fast at room temperature and pressure instead of boiling for days. |
| **4. Use Renewable Feedstocks** | Renewable feedstocks | Build plastics and medicines from renewable plants, algae, or captured $\text{CO}_2$ instead of finite crude oil. |
| **5. Design for Safe End-of-Life** | Design for degradation; Real-time pollution monitoring; Accident prevention | Make plastics and pesticides break down into harmless molecules after use instead of lingering in oceans for centuries. |

One of green chemistry's favorite scorecards is **Atom Economy**—the percentage of total reactant mass that actually makes it into the desired product (ignoring extra byproducts):

$$\text{Atom Economy (\%)} = \frac{\text{Molar mass of desired product}}{\text{Total molar mass of all reactants}} \times 100\%$$

*(Real-world triumph: Traditional ibuprofen manufacturing wasted over 60% of its starting atoms in a 6-step process. Green chemists redesigned it into a 3-step catalytic process with **77% atom economy**—or **99%** when recycling the acetic acid byproduct—saving millions of pounds of chemical waste every year!)*

---

## 3. Gentle Math & Worked Examples

### Worked Example 1: Measuring Food Dye with the Beer-Lambert Law

**Problem:** A food chemist tests a blue sports drink using a UV-Vis spectrophotometer set to $\lambda = 630\text{ nm}$ with a standard $b = 1.00\text{ cm}$ cuvette. Brilliant Blue FCF dye has a molar absorptivity of $\varepsilon = 1.30 \times 10^5\text{ L}\cdot\text{mol}^{-1}\cdot\text{cm}^{-1}$. If the drink gives an absorbance of $A = 0.650$, what is the molar concentration ($c$) of the dye?

**Step-by-Step Solution:**
1. **Start with the Beer-Lambert Law and rearrange for $c$:**
   $$A = \varepsilon \, b \, c \implies c = \frac{A}{\varepsilon \, b}$$
2. **Substitute the numbers and check unit cancellation:**
   $$c = \frac{0.650}{(1.30 \times 10^5\text{ L}\cdot\text{mol}^{-1}\cdot\text{cm}^{-1})(1.00\text{ cm})} = \mathbf{5.00 \times 10^{-6}\text{ mol/L}}\; (5.00\;\mu\text{M})$$
   Notice how just five-millionths of a mole per liter is still brightly colored because $\varepsilon$ is huge!

---

### Worked Example 2: Solving a Mystery Liquid with MS, IR, and NMR

**Problem:** You find an unlabeled bottle containing a clear liquid with molecular formula $\text{C}_2\text{H}_6\text{O}$. Two constitutional isomers match that formula: **ethanol** ($\text{CH}_3\text{CH}_2\text{OH}$) and **dimethyl ether** ($\text{CH}_3\text{OCH}_3$). Your lab instruments return three clues:
- **Mass Spec:** Molecular ion peak $M^+$ at $m/z = 46$.
- **IR Spec:** A very strong, broad U-shaped absorption at $3350\text{ cm}^{-1}$.
- **$^1\text{H}$ NMR:** **3 distinct signals** with an area ratio of $3:2:1$.

Which molecule is in the bottle?

**Step-by-Step Solution:**
1. **Check Mass Spec:** Both ethanol and dimethyl ether have formula $\text{C}_2\text{H}_6\text{O}$ and nominal mass $2(12) + 6(1) + 16 = 46$. So MS confirms the formula, *but* cannot separate isomers alone.
2. **Check IR Spec:** The broad trough at $3350\text{ cm}^{-1}$ is the unmistakable signature of a hydrogen-bonded **$\text{O–H}$ alcohol stretch**. Dimethyl ether has only $\text{C–H}$ and $\text{C–O}$ bonds (zero $\text{O–H}$ bonds!).
3. **Confirm with $^1\text{H}$ NMR:** Dimethyl ether ($\text{CH}_3\text{–O–CH}_3$) is completely symmetric—all 6 hydrogens live in identical neighborhoods, so it would show only **1** NMR signal! Ethanol ($\text{CH}_3\text{–CH}_2\text{–OH}$) has **3** different hydrogen neighborhoods ($3$ on $-\text{CH}_3$, $2$ on $-\text{CH}_2-$, and $1$ on $-\text{OH}$), matching the **$3:2:1$** ratio!
4. **Verdict:** The mystery liquid is **ethanol ($\text{CH}_3\text{CH}_2\text{OH}$)**!

---

### Worked Example 3: Green Chemistry Scorecard — Comparing Atom Economy

**Problem:** Compare the **atom economy** of two ways to synthesize bromoethane ($\text{C}_2\text{H}_5\text{Br}$, $M = 108.97\text{ g/mol}$):
- **Route A (Addition):** $\text{C}_2\text{H}_4 + \text{HBr} \rightarrow \text{C}_2\text{H}_5\text{Br}$
  *(Molar masses: $\text{C}_2\text{H}_4 = 28.05\text{ g/mol}$, $\text{HBr} = 80.91\text{ g/mol}$)*
- **Route B (Substitution):** $\text{C}_2\text{H}_5\text{OH} + \text{NaBr} + \text{H}_2\text{SO}_4 \rightarrow \text{C}_2\text{H}_5\text{Br} + \text{NaHSO}_4 + \text{H}_2\text{O}$
  *(Molar masses: $\text{C}_2\text{H}_5\text{OH} = 46.07\text{ g/mol}$, $\text{NaBr} = 102.89\text{ g/mol}$, $\text{H}_2\text{SO}_4 = 98.08\text{ g/mol}$)*

**Step-by-Step Solution:**
1. **Route A:** Total reactant molar mass $= 28.05 + 80.91 = 108.96\text{ g/mol}$ (matches $108.97\text{ g/mol}$ within rounding—there is zero byproduct!).
   $$\text{Atom Economy (Route A)} = \frac{108.97}{108.97} \times 100\% = \mathbf{100.0\%}$$
2. **Route B:** Total reactant molar mass $= 46.07 + 102.89 + 98.08 = 247.04\text{ g/mol}$.
   $$\text{Atom Economy (Route B)} = \frac{108.97}{247.04} \times 100\% = \mathbf{44.1\%}$$
3. **Green verdict:** Even if Route B achieved a $100\%$ experimental yield (Ch 11), over **$55\%$ of its starting mass** would still end up as chemical waste ($\text{NaHSO}_4$ and $\text{H}_2\text{O}$)! Route A—an addition reaction—wins on atom economy hands down.

---

## 4. Watch Out! Common Traps

- **Trap 1: "Precision and accuracy mean the same thing."**
  - *Reality:* A broken bathroom scale that reads $52.1\text{ kg}$, $52.1\text{ kg}$, and $52.1\text{ kg}$ every single time when your true mass is $58.0\text{ kg}$ is **super precise** (tiny spread) yet **inaccurate** (off by $5.9\text{ kg}$)! Good lab work needs *both* calibration (accuracy) and careful technique (precision).
- **Trap 2: "The greenhouse effect is caused by the hole in the ozone layer."**
  - *Reality:* Two totally separate atmospheric issues! The **ozone hole** (caused by CFCs in the stratosphere) lets in extra **UV radiation** (sunburn/skin cancer). **Global warming** (caused by excess $\text{CO}_2$ and $\text{CH}_4$) traps outgoing **IR heat**!
- **Trap 3: "Greenhouse gases absorb visible sunlight coming from the Sun."**
  - *Reality:* Visible sunlight passes right through $\text{CO}_2$ and $\text{CH}_4$! Greenhouse gases specifically absorb lower-energy **infrared (IR)** heat radiated upward by Earth's warmed surface because IR frequencies match their bond bending and stretching vibrations.
- **Trap 4: "100% percent yield means zero chemical waste."**
  - *Reality:* Percent yield (Ch 11) only measures how close you came to the theoretical maximum of your chosen reaction. If your reaction equation itself has a low **atom economy** (like Route B above at $44.1\%$), even a perfect $100\%$ yield still produces piles of unwanted byproduct!

---

## 5. Quick Summary Cheat Card

- **Qualitative vs. Quantitative:** *What* is present vs. *how much* is present.
- **Accuracy vs. Precision:** Accuracy = closeness to true value; Precision = repeatability among trials.
- **Chromatography (TLC, GC, HPLC):** Separates mixtures between a stationary phase and mobile phase by polarity/volatility. $R_f = d_{\text{spot}} / d_{\text{solvent}}$.
- **The 4 Spectroscopy Superpowers:**
  - **UV-Vis ($A = \varepsilon b c$):** Concentration of light-absorbing solutions.
  - **IR:** Functional groups via bond vibrations (broad $\text{O–H} \sim 3300\text{ cm}^{-1}$, sharp $\text{C=O} \sim 1700\text{ cm}^{-1}$).
  - **Mass Spec (MS):** Exact molar mass ($M^+$) + structural fragments.
  - **$^1\text{H}$ NMR:** Number and ratio of unique hydrogen neighborhoods.
- **Atmosphere & Water:** Stratospheric $\text{O}_3$ blocks UV (destroyed catalytically by CFC $\text{Cl}\cdot$); greenhouse gases trap IR via asymmetric bond vibrations; $\text{SO}_2/\text{NO}_x$ create acid rain; hard water contains $\text{Ca}^{2+}/\text{Mg}^{2+}$.
- **Green Chemistry:** Prevent waste at the source—maximize **Atom Economy**, use catalysis, safer solvents, renewable feedstocks, and biodegradable designs.

---

## 6. Check Yourself

1. **Accuracy vs. Precision:** Three students measure the boiling point of pure ethanol (true value: $78.4\,^\circ\text{C}$):
   - Maya gets $72.1\,^\circ\text{C}$, $72.2\,^\circ\text{C}$, $72.0\,^\circ\text{C}$.
   - Leo gets $78.3\,^\circ\text{C}$, $78.5\,^\circ\text{C}$, $78.4\,^\circ\text{C}$.
   - Sam gets $75.0\,^\circ\text{C}$, $81.6\,^\circ\text{C}$, $78.5\,^\circ\text{C}$.
   Classify each student's measurements using accuracy and precision.
2. **TLC Racetrack:** On a polar silica TLC plate, the solvent front travels $8.0\text{ cm}$. Dye A travels $2.4\text{ cm}$ and Dye B travels $6.0\text{ cm}$. (a) Calculate $R_f$ for Dye A and Dye B. (b) Which dye is **more polar**? Explain!
3. **Beer-Lambert Calculation:** A $\text{CuSO}_4$ solution is tested in a $b = 1.00\text{ cm}$ cuvette where $\varepsilon = 12.0\text{ L}\cdot\text{mol}^{-1}\cdot\text{cm}^{-1}$. If the measured absorbance is $A = 0.420$, find the molarity $c$ of the $\text{CuSO}_4$ solution.
4. **Molecular Detective:** An unknown organic liquid has formula $\text{C}_3\text{H}_6\text{O}$ (could be **acetone**, $\text{CH}_3\text{COCH}_3$, or **propanal**, $\text{CH}_3\text{CH}_2\text{CHO}$). Its IR shows a sharp peak at $1715\text{ cm}^{-1}$ (and no broad $\text{O–H}$ peak), and its $^1\text{H}$ NMR shows **only 1 single signal**. Which isomer is it, and why?
5. **Green Metallurgy:** Iron is extracted from iron(III) oxide ore via:
   $$\text{Fe}_2\text{O}_3(\text{s}) + 3\,\text{CO}(\text{g}) \rightarrow 2\,\text{Fe}(\text{l}) + 3\,\text{CO}_2(\text{g})$$
   Given molar masses $\text{Fe}_2\text{O}_3 = 159.69\text{ g/mol}$, $\text{CO} = 28.01\text{ g/mol}$, and $\text{Fe} = 55.85\text{ g/mol}$, calculate the **atom economy** for producing iron ($2\,\text{Fe}$), and explain why steelmakers are researching hydrogen ($\text{H}_2$) as a greener reducing agent!
6. **Stretch (Atmosphere Physics):** Nitrogen ($\text{N}_2$) makes up $78\%$ of Earth's atmosphere, while carbon dioxide ($\text{CO}_2$) makes up only $\sim 0.04\%$. Why is $\text{CO}_2$ a powerful greenhouse gas while $\text{N}_2$ is not?

---

## 7. Step-by-Step Solutions

<details>
<summary>Click to reveal step-by-step solutions</summary>

1. **Classifying accuracy and precision:**
   - **Maya:** **High precision, low accuracy** (her readings cluster tightly within $0.2\,^\circ\text{C}$, but all sit $\sim 6.3\,^\circ\text{C}$ below the true value—likely an uncalibrated thermometer!).
   - **Leo:** **High precision, high accuracy** (tight cluster centered right on $78.4\,^\circ\text{C}$).
   - **Sam:** **Low precision** (wide $6.6\,^\circ\text{C}$ scatter), even though the average happens to fall near $78.4\,^\circ\text{C}$!

2. **TLC $R_f$ and polarity:**
   - **(a)** $R_f(\text{A}) = \frac{2.4\text{ cm}}{8.0\text{ cm}} = \mathbf{0.30}$; $\quad R_f(\text{B}) = \frac{6.0\text{ cm}}{8.0\text{ cm}} = \mathbf{0.75}$.
   - **(b)** **Dye A is more polar.** Because the silica stationary phase is strongly polar, more polar molecules stick tightly to the silica via polar IMFs and lag behind (lower $R_f$), while less polar Dye B travels farther with the solvent!

3. **Beer-Lambert calculation:**
   $$c = \frac{A}{\varepsilon \, b} = \frac{0.420}{(12.0\text{ L}\cdot\text{mol}^{-1}\cdot\text{cm}^{-1})(1.00\text{ cm})} = \mathbf{0.0350\text{ M}}$$

4. **Solving the $\text{C}_3\text{H}_6\text{O}$ mystery:**
   - The sharp IR peak at $1715\text{ cm}^{-1}$ confirms a **$\text{C=O}$ carbonyl bond** (present in both acetone and propanal).
   - Look at the $^1\text{H}$ NMR clue: **only 1 signal!** In **acetone** ($\text{CH}_3\text{–CO–CH}_3$), the molecule is completely symmetric—all 6 hydrogens live in identical environments, giving exactly **1 signal**! Propanal ($\text{CH}_3\text{–CH}_2\text{–CHO}$) has 3 completely different hydrogen environments (3 signals).
   - **Answer:** **Acetone** ($\text{CH}_3\text{COCH}_3$)!

5. **Atom economy of iron extraction:**
   - Desired product mass ($2\text{ mol Fe}$): $2 \times 55.85 = 111.70\text{ g}$.
   - Total reactant mass ($\text{Fe}_2\text{O}_3 + 3\,\text{CO}$): $159.69 + 3(28.01) = 159.69 + 84.03 = 243.72\text{ g}$.
   - Atom economy:
     $$\text{Atom Economy} = \frac{111.70}{243.72} \times 100\% = \mathbf{45.8\%}$$
   - Over half the starting mass leaves as greenhouse gas $\text{CO}_2$! Using green hydrogen ($\text{Fe}_2\text{O}_3 + 3\,\text{H}_2 \rightarrow 2\,\text{Fe} + 3\,\text{H}_2\text{O}$) replaces $\text{CO}_2$ emissions with clean water vapor (and boosts atom economy to $67.4\%$!).

6. **Why $\text{CO}_2$ traps heat while $\text{N}_2$ does not:**
   - To absorb an infrared (IR) photon, a molecule's vibration must cause a **change in its electrical dipole moment**.
   - $\text{N}_2$ ($\text{N}\equiv\text{N}$) consists of two identical atoms; stretching its bond keeps the electron distribution completely symmetric (dipole moment stays strictly zero), so IR heat passes straight through $\text{N}_2$.
   - $\text{CO}_2$ ($\text{O=C=O}$) is a three-atom molecule: even though its resting linear shape is nonpolar, its **bending** and **asymmetric stretching** vibrations temporarily create oscillating electrical dipoles that readily absorb outgoing IR photons from Earth!

</details>

---

## Bridge to the Next Chapter

You have now crossed every major frontier of chemistry—from atoms, bonds, and reactions to thermodynamics, organic synthesis, biochemistry, transition metals, nuclear physics, and molecular detective instruments!

In **Part 7: Mastery**, we pull off the lab coat, step into the real world, and put your complete chemistry toolkit into action. First up: **Chapter 23: How Chemists Think & 12 Everyday Mysteries Explained**—where you will see how real scientists design foolproof experiments and unlock the hidden chemistry behind crying over onions, sizzling toast, glow sticks, fireworks, autumn leaves, and the green Statue of Liberty!
