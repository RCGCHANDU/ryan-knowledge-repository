# Chapter 18: Organic Reactions & Polymers — One Rule to Explain Them All

> **Big Idea in One Sentence:** Hundreds of seemingly different organic reactions — from making soap and margarine to building plastic water bottles and nylon — all run on ONE simple rule: electron-rich **nucleophiles** donate electrons to electron-poor **electrophiles**!
>
> **Prerequisites:** Chapter 8 (Intermolecular Forces), Chapter 13 (Chemical Kinetics — rate laws & activation energy), Chapter 14 (Equilibrium & Le Chatelier's Principle), Chapter 15 (Acids, Bases & Redox), and Chapters 16–17 (Hydrocarbons & Functional Groups).

---

## 1. The Everyday Hook

Think about three everyday objects sitting in your house right now: a **bar of soap** next to the sink, a **tub of soft margarine** in the fridge, and a **clear plastic water bottle** on your desk.

They could not look or feel more different. Yet every single one of them is the result of a classic organic reaction:
- Your bar of soap started as greasy **plant or animal fat** boiled with a harsh drain-cleaner base (**lye**, $\text{NaOH}$)!
- Spreadable margarine started as **liquid vegetable oil** pumped with hydrogen gas over a metal catalyst!
- Your water bottle started as millions of tiny liquid molecules zipped together end-to-end into giant invisible chains called **polymers**!

Students often panic when they open an organic chemistry textbook and see hundreds of reaction arrows. Here is the secret most people miss: **organic chemistry is NOT a pile of random recipes.** Almost every organic reaction is simply opposite electrical charges finding each other — electron-rich spots attacking electron-poor spots! Once you learn to spot who has extra electrons and who wants electrons, you can predict reactions you have never even seen before.

---

## 2. Step-by-Step Story

### 2.1 The One Unifying Principle & Curved-Arrow Notation

Meet the two main characters of EVERY organic reaction:

1. **Nucleophile ("Nucleus Lover"):** An **electron-rich** species that has a lone pair of electrons, a negative charge, or an exposed $\pi$ bond ready to **donate** a pair of electrons to form a new covalent bond.
   - *Classic nucleophiles:* $\text{OH}^-$, $\text{Br}^-$, $\text{CN}^-$, water ($H_2O$), alcohols ($\text{R}-\text{OH}$), amines ($\text{R}-\text{NH}_2$), and the electron cloud of a $\text{C}=\text{C}$ double bond!
2. **Electrophile ("Electron Lover"):** An **electron-poor** species that carries a positive charge ($+$) or a partial positive charge ($\delta^+$) and is hungry to **accept** a pair of electrons.
   - *Classic electrophiles:* $H^+$, a positively charged carbon (**carbocation**, $\text{R}_3\text{C}^+$), the $\delta^+$ carbon bonded to a halogen ($\text{C}^{\delta+}-\text{Br}^{\delta-}$), and the $\delta^+$ carbon of a carbonyl ($\text{C}^{\delta+}=\text{O}^{\delta-}$)!

To map how bonds break and form during a reaction (called a **reaction mechanism**), chemists use **curved arrows**. There is ONE unbreakable rule:

> **The Golden Rule of Curved Arrows:** Curved arrows **ALWAYS** show where **ELECTRONS** move — NEVER where atoms move! The tail of the arrow starts at an electron source (a lone pair or a covalent bond), and the arrowhead points to the electron-poor atom (or bond) receiving those electrons.

```text
  Nucleophile (electron-rich)           Electrophile (electron-poor)

           ..                                 d+    d-
       HO:  )-------->                       CH3 - Br  ----)---> :Br:-
           -        electrons form                          old C-Br bond
                    new O-C bond                            electrons leave
                                                            with bromine!
```

Now watch how this **single rule** explains all **5 major organic reaction families**!

---

### 2.2 Reaction Family 1: Substitution ($S_N2$ vs. $S_N1$)

In a **nucleophilic substitution** reaction, one nucleophile swaps places with a **leaving group** (usually a halogen like $\text{Cl}^-$, $\text{Br}^-$, or $\text{I}^-$) on an $sp^3$ carbon. Amazingly, molecules pull off this swap in **two distinct ways** depending on how crowded the carbon is!

#### Pathway A: $S_N2$ — The "Backside Umbrella Flip"
- **Name decoded:** **S**ubstitution, **N**ucleophilic, **2** = **bimolecular** (TWO molecules collide in the single step!).
- **How it happens:** In **one single synchronized step**, the nucleophile sneaks up from the **exact opposite side** (180° backside) of the leaving group. As the new bond forms on the left, the old bond breaks on the right — flipping the other three groups on carbon inside-out like an umbrella caught in a gust of wind!

```text
   Backside attack (1 concerted step — watch the 3 H's flip like an umbrella!):

                H                           H                           H
                 \                          |                          /
   HO:-  --->  H--C - Br    --->    [ HO--- C ---Br ]-   --->    HO - C--H   +  Br:-
                 /                         / \                         \
                H                         H   H                         H

        (3 H's point LEFT)         (transition state:             (3 H's flipped RIGHT!)
                                    3 H's flat in middle!)
```

- **Kinetics connection (Ch 13!):** Because both molecules must collide at the same instant, the rate law depends on BOTH concentrations:
  $$\text{Rate} = k[\text{R}-\text{X}][\text{Nu}^-]$$
- **Balanced example:**
  $$\text{HO}^- + \text{CH}_3\text{Br} \rightarrow \text{CH}_3\text{OH} + \text{Br}^-$$
- **Favorite target:** Uncrowded **methyl** ($\text{CH}_3\text{X}$) and **primary ($1^\circ$)** alkyl halides! If three bulky carbon arms guard the backside (a $3^\circ$ halide), the nucleophile literally cannot squeeze in (called **steric hindrance**), so $S_N2$ is completely blocked!

#### Pathway B: $S_N1$ — "Leave First, Carbocation, Then Attack"
- **Name decoded:** **S**ubstitution, **N**ucleophilic, **1** = **unimolecular** (only ONE molecule is involved in the slow, rate-determining step!).
- **How it happens (2 steps!):**
  - **Step 1 (Slow):** On a bulky **tertiary ($3^\circ$)** alkyl halide, the leaving group doesn't wait to be pushed — it leaves **by itself**, creating a flat $sp^2$ positively charged carbon called a **carbocation**!
  - **Step 2 (Fast):** Now the flat carbocation is wide open! The nucleophile attacks quickly from **either the top or bottom face** (scrambling any chirality into a 50:50 mixture of mirror images!).
- **Why only $3^\circ$ (and sometimes $2^\circ$) halides?** Carbon groups gently push electron density toward a neighboring positive charge, stabilizing it. That creates the most important stability ladder in organic chemistry:

$$\text{Carbocation Stability: } \quad 3^\circ \;>\; 2^\circ \;>\; 1^\circ \;>\; \text{methyl } (\text{CH}_3^+)$$

- **Kinetics connection (Ch 13!):** Because Step 1 is the slow bottleneck, the nucleophile's concentration does NOT even appear in the rate law:
  $$\text{Rate} = k[\text{R}-\text{X}]$$
- **Balanced example (with water as nucleophile):**
  $$(\text{CH}_3)_3\text{C}-\text{Br} + H_2O \rightarrow (\text{CH}_3)_3\text{C}-\text{OH} + H^+ + \text{Br}^-$$

| Feature | $S_N2$ ("Umbrella Flip") | $S_N1$ ("Leave First, Then Attack") |
| :--- | :--- | :--- |
| **Number of steps** | **1 step** (concerted) | **2 steps** (via flat carbocation intermediate) |
| **Rate law** | $\text{Rate} = k[\text{R}-\text{X}][\text{Nu}^-]$ | $\text{Rate} = k[\text{R}-\text{X}]$ |
| **Best alkyl halide** | Methyl & $1^\circ$ (least crowded!) | $3^\circ$ (most stable carbocation!) |
| **Nucleophile needed** | Strong nucleophile (e.g., $\text{OH}^-$, $\text{CN}^-$) | Weak nucleophile works fine (e.g., $H_2O$, $\text{CH}_3\text{OH}$) |
| **3D Stereochemistry** | Clean inversion ("umbrella flip") | Scrambled (attack from top or bottom) |

---

### 2.3 Reaction Family 2: Elimination (Building $\text{C}=\text{C}$ Double Bonds)

What if the attacking base doesn't hit the carbon — what if it grabs a **hydrogen** off the **next-door carbon** instead?

Then those $\text{C}-\text{H}$ bonding electrons swing inward to form a **$\text{C}=\text{C}$ double bond**, kicking out the leaving group at the same time! That is an **elimination reaction** — removing two small atoms ($\text{H}$ and $\text{X}$, or $\text{H}$ and $\text{OH}$) from adjacent carbons to create an alkene!

- **Dehydrohalogenation** (removing $\text{HBr}$ with strong base + heat):
  $$\text{CH}_3\text{CH}_2\text{Br} + \text{OH}^- \rightarrow \text{CH}_2=\text{CH}_2 + H_2O + \text{Br}^-$$
- **Dehydration of an alcohol** (removing $H_2O$ with strong acid catalyst + heat):
  $$\text{CH}_3\text{CH}_2\text{OH} \rightarrow \text{CH}_2=\text{CH}_2 + H_2O \quad (\text{with } H_2SO_4 \text{ catalyst \& heat})$$

Notice the clean competition: **strong, bulky bases and higher heat** push alkyl halides toward **elimination** instead of substitution!

---

### 2.4 Reaction Family 3: Addition to Alkenes & Alkynes

**Addition** is the exact reverse of elimination! Remember that a $\text{C}=\text{C}$ double bond consists of one strong $\sigma$ bond and one weaker, exposed $\pi$ bond. Because $\pi$ electrons stick out above and below the molecule, an alkene acts as a **nucleophile** — popping open its $\pi$ bond to snap two new atoms onto the two carbons!

#### 1. Catalytic Hydrogenation (Turning Liquid Oils Into Margarine!)
Bubble hydrogen gas ($H_2$) over an alkene in the presence of a metal catalyst (like palladium $\text{Pd}$, platinum $\text{Pt}$, or nickel $\text{Ni}$), and two hydrogens snap cleanly across the double bond:

$$\text{CH}_2=\text{CH}_2 + H_2 \rightarrow \text{CH}_3-\text{CH}_3 \quad (\text{Pd, Pt, or Ni catalyst})$$

Food chemists use this exact reaction to turn liquid unsaturated vegetable oils (full of bent *cis* double bonds that cannot pack neatly) into straight, saturated chains that stack into solid **margarine** and shortening! *(Historical warning: **partial** hydrogenation accidentally flipped some leftover *cis* double bonds into unnatural **trans** fats, which clog human arteries — which is why modern food makers eliminated artificial trans fats!)*

#### 2. Hydrohalogenation ($\text{H}-\text{X}$) & Markovnikov's "Rich Get Richer" Rule — EXPLAINED!
Now add $\text{HBr}$ across an **unsymmetrical** alkene like **propene** ($\text{CH}_3-\text{CH}=\text{CH}_2$). Two different products look possible: does H attach to Carbon 1 (`CH2`) or Carbon 2 (`CH`)?

In 1869, Russian chemist Vladimir Markovnikov noticed a reliable pattern — nicknamed **"the rich get richer"**: **hydrogen attaches to the double-bond carbon that ALREADY has more hydrogens!**

$$\text{CH}_3-\text{CH}=\text{CH}_2 + \text{HBr} \rightarrow \text{CH}_3-\text{CH}(\text{Br})-\text{CH}_3 \quad (\text{2-bromopropane, major product})$$

**Why does this happen? Zero memorization needed — just check carbocation stability!**
- **Step 1:** The alkene's electron-rich $\pi$ bond attacks the electron-poor $H^{\delta+}$ of $\text{HBr}$, forming a carbocation intermediate:
  - **Pathway A (H goes to $\text{CH}_2$):** Leaves the $+$ charge on the middle carbon $\rightarrow$ $\text{CH}_3-\text{CH}^+-\text{CH}_3$ (a **secondary, $2^\circ$, carbocation** — **more stable!**).
  - **Pathway B (H goes to $\text{CH}$):** Leaves the $+$ charge on the end carbon $\rightarrow$ $\text{CH}_3-\text{CH}_2-\text{CH}_2^+$ (a **primary, $1^\circ$, carbocation** — **much less stable!**).
- **Step 2:** Because the $2^\circ$ carbocation is lower in energy, its pathway has a much lower activation energy ($E_a$, Ch 13!) and runs vastly faster. Finally, the nucleophilic $\text{Br}^-$ ion snaps onto that middle carbon to give **2-bromopropane**! *(Acid-catalyzed addition of water — **hydration** — obeys the exact same rule, placing $-\text{OH}$ on the more substituted carbon!)*

---

### 2.5 Reaction Family 4: Organic Redox, Esterification & Making Soap!

#### Organic Oxidation & Reduction — The Easy Visual Shortcut
Remember from Chapter 15 that oxidation means **losing electrons** and reduction means **gaining electrons**? In organic chemistry, oxygen pulls electrons away from carbon while hydrogen shares more generously with carbon, giving you a super-fast visual test:
- **Oxidation (`[O]`):** Increases the number of **$\text{C}-\text{O}$ bonds** (or decreases $\text{C}-\text{H}$ bonds).
- **Reduction (`[H]`):** Increases the number of **$\text{C}-\text{H}$ bonds** (or decreases $\text{C}-\text{O}$ bonds).

Watch the **Alcohol Oxidation Ladder** — notice how the number of hydrogens sitting on the $\text{C}-\text{OH}$ carbon controls how far oxidation can climb!

```text
  Primary (1 deg) Alcohol            Aldehyde                     Carboxylic Acid
  (2 H's on the C-OH carbon)      (1 H on C=O)                   (0 H's on C=O)

            H                          O                               O
            |         mild [O]         ||          strong [O]          ||
       R - C - OH    --------->    R - C - H      ----------->     R - C - OH
            |        <---------                   <-----------
            H         reduce [H]                   reduce [H]

  Example: Ethanol (in wine) ---> Ethanal ---> Acetic acid (sour vinegar!)

  Secondary (2 deg) Alcohol          Ketone
  (1 H on the C-OH carbon)        (0 H's on C=O — STOPS HERE!)
            H                          O
            |           [O]            ||
       R - C - OH    --------->    R - C - R'
            |        <---------
            R'       reduce [H]

  Tertiary (3 deg) Alcohol (R3C-OH): 0 H's on the C-OH carbon ---> NO easy oxidation!
```

That is why an opened bottle of wine left in the air slowly turns sour into **vinegar**: oxygen (helped by acetic acid bacteria) oxidizes ethanol ($1^\circ$ alcohol) all the way up the ladder to acetic acid! Going backwards down the ladder with a mild reducing agent (like sodium borohydride, $\text{NaBH}_4$) smoothly turns aldehydes back into $1^\circ$ alcohols and ketones into $2^\circ$ alcohols!

#### Fischer Esterification (Making Fruity Aromas!)
Heat a **carboxylic acid** and an **alcohol** together with a drop of acid catalyst ($H^+$), and the alcohol's oxygen attacks the $\delta^+$ carbonyl carbon, snapping them together into an **ester** plus **water**:

$$\text{CH}_3\text{COOH} + \text{CH}_3\text{CH}_2\text{OH} \rightleftharpoons \text{CH}_3\text{COOCH}_2\text{CH}_3 + H_2O \quad (H^+ \text{ catalyst})$$

Notice the equilibrium arrow ($\rightleftharpoons$)! By **Le Chatelier's Principle** (Chapter 14), if chemists continuously remove the $H_2O$ byproduct as it forms, the reaction shifts right to produce high yields of sweet-smelling **ethyl ethanoate**!

#### Saponification (Making Soap From Fat + Lye!)
Now run ester breakdown in **strong base** ($\text{NaOH}$, lye) instead of acid! The strong nucleophile $\text{OH}^-$ attacks the ester's carbonyl carbon and permanently splits it into an **alcohol** and a **carboxylate salt** (because the basic solution immediately strips the proton off the carboxylic acid, making the reaction **irreversible**!):

$$\text{CH}_3\text{COOCH}_2\text{CH}_3 + \text{NaOH} \rightarrow \text{CH}_3\text{COO}^-\text{Na}^+ + \text{CH}_3\text{CH}_2\text{OH}$$

When you do this exact reaction with a natural **triglyceride** (a fat or vegetable oil containing **three** long-chain ester groups attached to one glycerol backbone), you get **soap** (**saponification** literally means "soap-making" in Latin!):

$$\text{Triglyceride (fat/oil)} + 3\,\text{NaOH} \rightarrow \text{Glycerol} + 3\,\text{RCOO}^-\text{Na}^+ \text{ (soap!)}$$

**Why does soap wash away greasy pizza oil when plain water fails?** Every soap ion ($\text{RCOO}^-$) is a double agent! Its long nonpolar hydrocarbon tail (`R-`, 12–18 carbons) is **hydrophobic** and buries itself inside greasy oil droplets, while its negatively charged $-\text{COO}^-$ head is **hydrophilic** and faces outward to hydrogen-bond with water. Dozens of soap molecules wrap each tiny oil drop inside a water-friendly sphere called a **micelle** — and the water carries the trapped grease straight down the drain!

---

### 2.6 Reaction Family 5: Polymers & Plastics — Giant Molecular Chains

Look around the room right now: your shoes, chair, phone case, fleece hoodie, water bottle, and even the protein in your hair are **polymers** (Greek *poly* = many, *meros* = parts) — colossal molecules built by linking thousands or millions of tiny repeating building blocks called **monomers** into chains!

Polymers are built by **two main reaction strategies**:

#### 1. Addition Polymerization (Zip-Up Double Bonds — Zero Leftovers!)
Here, alkene monomers open their $\text{C}=\text{C}$ double bonds and snap together head-to-tail in a rapid chain reaction. **Every single atom of the monomer ends up in the final polymer** (zero byproduct molecules!):

$$n\,\text{CH}_2=\text{CH}_2 \rightarrow -(\text{CH}_2-\text{CH}_2)_n-$$

| Polymer | Monomer | Repeating Unit | Everyday Uses & Why It Works |
| :--- | :--- | :---: | :--- |
| **Polyethylene (PE)** | Ethene ($\text{CH}_2=\text{CH}_2$) | $-(\text{CH}_2-\text{CH}_2)_n-$ | Milk jugs (HDPE, straight chains pack tightly); grocery bags (LDPE, branched chains stay flexible) |
| **PVC** (Polyvinyl chloride) | Chloroethene ($\text{CH}_2=\text{CHCl}$) | $-(\text{CH}_2-\text{CHCl})_n-$ | Tough plumbing pipes, raincoats, vinyl siding (polar $\text{C}-\text{Cl}$ dipoles stiffen chains!) |
| **Teflon (PTFE)** | Tetrafluoroethene ($\text{CF}_2=\text{CF}_2$) | $-(\text{CF}_2-\text{CF}_2)_n-$ | Non-stick frying pans (ultra-strong $\text{C}-\text{F}$ bonds + tiny dispersion forces = nothing sticks!) |
| **Polystyrene (PS)** | Styrene ($\text{CH}_2=\text{CH}-\text{C}_6\text{H}_5$) | $-(\text{CH}_2-\text{CH}(\text{C}_6\text{H}_5))_n-$ | Rigid clear cups & packaging foam (bulky benzene rings stiffen the chain) |

#### 2. Condensation Polymerization (Snap Two Functional Groups + Release $H_2O$!)
Here, monomers carry reactive functional groups on **both ends** (like a double-ended LEGO brick!). Every time two ends snap together to form an **amide** or **ester** link, a small molecule — usually **$H_2O$** — pops out ("condenses"):
- **Nylon (Polyamide):** Built from a **diamine** ($\text{H}_2\text{N}-\text{R}-\text{NH}_2$) + a **dicarboxylic acid** ($\text{HOOC}-\text{R}'-\text{COOH}$). Every link is an **amide bond** releasing $H_2O$! Neighboring nylon chains form thousands of strong hydrogen bonds with each other, giving nylon amazing strength for ropes, parachutes, and guitar strings!
- **PET Polyester** (recycle code `#1`): Built from a **dicarboxylic acid** (terephthalic acid) + a **diol** (ethylene glycol, $\text{HOCH}_2\text{CH}_2\text{OH}$). Every link is an **ester bond** releasing $H_2O$! Used in clear soda bottles and cozy fleece jackets!

#### Thermoplastics vs. Thermosets — Why Some Plastics Melt and Others Don't
```text
  THERMOPLASTIC (Spaghetti Strands)         THERMOSET (3D Cross-Linked Net)

  ~~~~~~~~~~~~~~~~~~~~~~~~~~                ~~~~~|~~~~~~~~~~~|~~~~~~
  ~~~~~~~~~~~~~~~~~~~~~~~~~~                ~~~~~|~~~~~~~~~~~|~~~~~~
  ~~~~~~~~~~~~~~~~~~~~~~~~~~                     |           |
                                            ~~~~~|~~~~~~~~~~~|~~~~~~
  Held only by IMFs -> HEAT melts           Permanent COVALENT cross-links ->
  chains so they slide & RECYCLE!           stays rigid when heated; CANNOT melt!
```
- **Thermoplastics** (PE, PET, PS, nylon): separate long chains held together only by intermolecular forces. Warm them up and the chains slide past one another so the plastic melts and can be **molded or recycled**.
- **Thermosets** (epoxy glue, Bakelite pan handles, vulcanized car tires): permanent **covalent cross-links** bridge neighboring chains into ONE giant 3D molecule! Heating them cannot melt them — if you overheat them, the covalent bonds finally char and burn.

#### Biodegradable Plastics — Chemistry Solving Plastic Waste
Why does a polyethylene grocery bag sit in a landfill for centuries? Because its pure $\text{C}-\text{C}$ single-bond backbone has **no reactive polar badges** that water or soil bacteria's enzymes can easily grab and snip!

Green chemists are solving this by designing **biodegradable condensation polymers** such as **PLA (polylactic acid)**, made from fermented corn or sugarcane starch. Because PLA's backbone is built from repeating **ester** links, water and composting microbes can snip those ester bonds apart via hydrolysis, returning PLA safely to lactic acid, $CO_2$, and $H_2O$!

---

## 3. Guided Practice & Worked Examples

### Worked Example 1: Predicting $S_N2$ vs. $S_N1$ Reactions

**Problem:** For each substitution reaction below, decide whether it runs via **$S_N2$** or **$S_N1$**, write the balanced equation, and state its kinetic rate law:
- **(a)** 1-bromoethane ($\text{CH}_3\text{CH}_2\text{Br}$) + cyanide ion ($\text{CN}^-$, a strong nucleophile)
- **(b)** 2-chloro-2-methylpropane ($(\text{CH}_3)_3\text{C}-\text{Cl}$) + methanol ($\text{CH}_3\text{OH}$, a weak nucleophile)

**Step-by-Step Solution:**
- **(a) $\text{CH}_3\text{CH}_2\text{Br} + \text{CN}^-$:**
  1. Classify the alkyl halide: The carbon attached to Br is bonded to only 1 other carbon $\rightarrow$ **primary ($1^\circ$)** (wide-open backside; a $1^\circ$ carbocation would be terribly unstable!).
  2. Classify the nucleophile: $\text{CN}^-$ has a full negative charge $\rightarrow$ **strong nucleophile**.
  3. Verdict: **$S_N2$** (1-step backside attack)!
  4. Balanced equation:
     $$\text{CH}_3\text{CH}_2\text{Br} + \text{CN}^- \rightarrow \text{CH}_3\text{CH}_2\text{CN} + \text{Br}^-$$
  5. Rate law: $\text{Rate} = k[\text{CH}_3\text{CH}_2\text{Br}][\text{CN}^-]$.
- **(b) $(\text{CH}_3)_3\text{C}-\text{Cl} + \text{CH}_3\text{OH}$:**
  1. Classify the alkyl halide: The carbon attached to Cl is bonded to 3 other carbons $\rightarrow$ **tertiary ($3^\circ$)** (too crowded for backside $S_N2$, yet forms a super-stable **$3^\circ$ carbocation**!).
  2. Classify the nucleophile: Neutral $\text{CH}_3\text{OH}$ $\rightarrow$ **weak nucleophile**.
  3. Verdict: **$S_N1$** (2 steps: $\text{Cl}^-$ leaves first to form $(\text{CH}_3)_3\text{C}^+$, then $\text{CH}_3\text{OH}$ attacks and loses $H^+$)!
  4. Balanced equation:
     $$(\text{CH}_3)_3\text{C}-\text{Cl} + \text{CH}_3\text{OH} \rightarrow (\text{CH}_3)_3\text{C}-\text{OCH}_3 + \text{HCl}$$
     *(Atom check: 5 C, 13 H, 1 O, 1 Cl on both sides!)*
  5. Rate law: $\text{Rate} = k[(\text{CH}_3)_3\text{CCl}]$ (depends ONLY on the alkyl halide!).

---

### Worked Example 2: Mastering Alkene Additions (Markovnikov's Rule in Action!)

**Problem:** Predict the **major organic product** and write the balanced equation when **2-methylpropene**, $(\text{CH}_3)_2\text{C}=\text{CH}_2$, reacts with:
- **(a)** $H_2$ gas over a Pd metal catalyst
- **(b)** $\text{HCl}$ gas

**Step-by-Step Solution:**
- **(a) Hydrogenation ($+ H_2 / \text{Pd}$):**
  Both double-bond carbons gain one hydrogen atom, turning the alkene into a saturated alkane:
  $$(\text{CH}_3)_2\text{C}=\text{CH}_2 + H_2 \rightarrow (\text{CH}_3)_2\text{CH}-\text{CH}_3 \quad (\text{2-methylpropane})$$
  *(Atom check: $C_4H_8 + H_2 \rightarrow C_4H_{10}$. Exact!)*
- **(b) Hydrohalogenation ($+ \text{HCl}$):**
  Compare the two carbons of the double bond: the right carbon ($\text{CH}_2$) has **2 H's**, while the left carbon ($(\text{CH}_3)_2\text{C}=$) has **0 H's**.
  - If $H^+$ adds to the right ($\text{CH}_2$) carbon, the positive charge lands on the left carbon $\rightarrow$ $(\text{CH}_3)_3\text{C}^+$ (**tertiary, $3^\circ$, carbocation** — super stable!).
  - If $H^+$ added to the left carbon, the positive charge would land on the end $\rightarrow$ $(\text{CH}_3)_2\text{CH}-\text{CH}_2^+$ (**primary, $1^\circ$, carbocation** — very unstable!).
  - The $3^\circ$ pathway wins by a landslide! Next, $\text{Cl}^-$ attacks the $3^\circ$ carbocation:
  $$(\text{CH}_3)_2\text{C}=\text{CH}_2 + \text{HCl} \rightarrow (\text{CH}_3)_3\text{C}-\text{Cl} \quad (\text{2-chloro-2-methylpropane})$$
  *(Atom check: 4 C, 9 H, 1 Cl on both sides!)*

---

### Worked Example 3: Designing Pineapple Scent & Decoding a Polymer

**Problem:**
- **(a)** You want to synthesize **ethyl butanoate** ($\text{CH}_3\text{CH}_2\text{CH}_2\text{COOCH}_2\text{CH}_3$, the signature aroma of pineapple!) using Fischer esterification. Which carboxylic acid and which alcohol should you mix? Write the balanced reaction!
- **(b)** Look at the repeating chain of **polypropylene** (used in yogurt tubs and reusable food containers): $-(\text{CH}_2-\text{CH}(\text{CH}_3))_n-$. Identify its monomer and classify it as an addition or condensation polymer.

**Step-by-Step Solution:**
- **(a) Designing ethyl butanoate:**
  1. Snip the ester mentally right between the carbonyl carbon and the single-bonded oxygen: `CH3CH2CH2-C(=O)  |  O-CH2CH3`.
  2. Give $-\text{OH}$ back to the carbonyl half $\rightarrow$ $\text{CH}_3\text{CH}_2\text{CH}_2\text{COOH}$ (**butanoic acid**).
  3. Give $-\text{H}$ back to the oxygen half $\rightarrow$ $\text{CH}_3\text{CH}_2\text{OH}$ (**ethanol**).
  4. Write the balanced equilibrium equation (with $H^+$ catalyst):
     $$\text{CH}_3\text{CH}_2\text{CH}_2\text{COOH} + \text{CH}_3\text{CH}_2\text{OH} \rightleftharpoons \text{CH}_3\text{CH}_2\text{CH}_2\text{COOCH}_2\text{CH}_3 + H_2O$$
     *(Atom check: 6 C, 14 H, 3 O on both sides! Funny bonus fact: butanoic acid alone smells like rancid butter, yet snapping it onto ethanol turns it into delicious pineapple!)*
- **(b) Decoding polypropylene:**
  1. Notice the backbone contains **only carbon–carbon single bonds** (no ester or amide links!) $\rightarrow$ **addition polymer**.
  2. Put the $\text{C}=\text{C}$ double bond back between the two backbone carbons of the repeating unit: $\text{CH}_2=\text{CH}-\text{CH}_3$ (**propene**!).

---

## 4. Watch Out! Common Traps

1. **Trap #1: Drawing Curved Arrows From Positive to Negative (or Moving Atoms!)**
   Students sometimes draw an arrow from $\text{C}^{\delta+}$ pointing toward $\text{OH}^-$ thinking *"hey, carbon grabs hydroxide!"* **Never!** Electrons are the movers — protons sit heavy inside nuclei. A curved arrow **always** starts at an **electron pair** (lone pair or bond) on the nucleophile and points **toward** the electron-poor electrophile!
2. **Trap #2: Thinking "$S_N1$ = 1 Step" and "$S_N2$ = 2 Steps"**
   This catches almost everyone the first time! The numbers **1** and **2** count how many molecules participate in the **slow rate-determining step** (unimolecular vs. bimolecular) — NOT the total number of steps! Remember the flip-flop:
   - **$S_N2$ = 1 step** (2 molecules collide together at once).
   - **$S_N1$ = 2 steps** (1 molecule breaks apart first, then the second attacks).
3. **Trap #3: Treating Markovnikov's Rule as Random Memorization**
   Never think *"H just magically likes H."* The real physics is **carbocation stability** ($3^\circ > 2^\circ > 1^\circ$): whichever carbon gives the more stable carbocation when $\text{H}^+$ attaches to the other carbon wins because its transition state requires less activation energy!
4. **Trap #4: Thinking All Plastics Can Be Melted & Recycled Equally**
   Only **thermoplastics** (independent chains held by IMFs, like PE and PET) melt cleanly for remolding. **Thermosets** (like epoxy or vulcanized tires) are locked together by permanent covalent cross-links, so heating cannot melt them into a reusable liquid.

---

## 5. Quick Summary Cheat Card

- **One Master Rule:** Electron-rich **nucleophile** ($\text{Nu}^-$, lone pair, or $\pi$ bond) $\rightarrow$ electron-poor **electrophile** ($\delta^+$ or $+$) — curved arrows ALWAYS trace electron flow!
- **Carbocation Stability:** $3^\circ > 2^\circ > 1^\circ > \text{methyl}$.
- **5 Major Organic Reaction Families:**
  1. **Substitution:** $S_N2$ (1 step, backside flip, methyl/$1^\circ$, strong $\text{Nu}^-$) vs. $S_N1$ (2 steps via carbocation, $3^\circ$, weak $\text{Nu}$).
  2. **Elimination:** Removes $\text{H}-\text{X}$ or $H_2O$ from adjacent carbons to create a $\text{C}=\text{C}$ double bond.
  3. **Addition:** Opens $\text{C}=\text{C}$ $\pi$ bond! Hydrogenation ($+H_2/\text{Pd}$) makes alkanes; $\text{H}-\text{X}$ obeys **Markovnikov's rule** (via more stable carbocation).
  4. **Redox, Esters & Soap:**
     - Oxidation (`[O]`): $1^\circ$ alcohol $\rightarrow$ aldehyde $\rightarrow$ carboxylic acid; $2^\circ$ alcohol $\rightarrow$ ketone; $3^\circ$ alcohol $\rightarrow$ no reaction.
     - Esterification: $\text{Acid} + \text{Alcohol} \rightleftharpoons \text{Ester} + H_2O$ ($H^+$).
     - Saponification: $\text{Triglyceride} + 3\,\text{NaOH} \rightarrow \text{Glycerol} + 3\,\text{Soap } (\text{RCOO}^-\text{Na}^+)$.
  5. **Polymers:**
     - **Addition** (PE, PVC, Teflon, PS): alkene $\text{C}=\text{C}$ zips up, zero byproducts.
     - **Condensation** (Nylon, PET, PLA): bifunctional monomers link + release $H_2O$.
     - **Thermoplastics** melt & recycle; **Thermosets** are covalently cross-linked & rigid; **PLA** has hydrolyzable ester links so it biodegrades!

---

## 6. Check Yourself

1. **Nucleophile vs. Electrophile:** Classify each of the following as a **nucleophile** or an **electrophile**, and explain why: (a) $\text{OH}^-$, (b) $\text{NH}_3$, (c) $(\text{CH}_3)_3\text{C}^+$, (d) the carbonyl carbon of acetone ($\text{CH}_3\text{COCH}_3$). If $\text{NH}_3$ reacts with acetone's carbonyl carbon, which direction does the curved arrow point?
2. **$S_N2$ vs. $S_N1$ Matchup:** Compare **iodomethane** ($\text{CH}_3\text{I}$) and **2-iodo-2-methylpropane** ($(\text{CH}_3)_3\text{C}-\text{I}$).
   - (a) Which reacts dramatically faster via $S_N2$ with $\text{OH}^-$? Why?
   - (b) Which reacts dramatically faster via $S_N1$ in water? Why?
3. **Alkene Addition & Markovnikov:** Write balanced equations and name the **major** organic product when **but-1-ene** ($\text{CH}_3\text{CH}_2\text{CH}=\text{CH}_2$) reacts with:
   - (a) $H_2$ gas with a Ni catalyst
   - (b) $\text{HBr}$ (explain why your product beats the minor isomer using carbocation stability!)
4. **Alcohol Oxidation Ladder:** Predict the organic product (or write "no reaction") when each alcohol is treated with a strong oxidizing agent:
   - (a) Propan-1-ol ($\text{CH}_3\text{CH}_2\text{CH}_2\text{OH}$)
   - (b) Propan-2-ol ($\text{CH}_3\text{CH}(\text{OH})\text{CH}_3$)
   - (c) 2-Methylpropan-2-ol ($(\text{CH}_3)_3\text{C}-\text{OH}$)
5. **Esterification & Soap Chemistry:**
   - (a) Write the balanced equation for preparing **methyl ethanoate** ($\text{CH}_3\text{COOCH}_3$) from a carboxylic acid and an alcohol.
   - (b) Write the balanced equation for saponifying methyl ethanoate with $\text{NaOH}$.
   - (c) Explain briefly how long-chain soap ions ($\text{RCOO}^-$) remove greasy oil from your hands in water.
6. **Stretch — Polymer Engineer's Challenge:** Compare **Teflon (PTFE)**, **Nylon-6,6**, **epoxy resin (a thermoset)**, and **PLA (polylactic acid)**:
   - (a) Classify Teflon and Nylon-6,6 as **addition** or **condensation** polymers, and name the small byproduct molecule released during Nylon-6,6 polymerization.
   - (b) Explain why a polyethylene milk jug can be melted and recycled, whereas hardened epoxy glue cannot — AND why PLA breaks down far faster in commercial compost than polyethylene!

---

## 7. Step-by-Step Solutions

<details>
<summary>Click to reveal step-by-step solutions</summary>

1. **Nucleophiles, Electrophiles & Curved Arrow:**
   - **(a) $\text{OH}^-$:** **Nucleophile** (full negative charge and 3 lone pairs on oxygen — very electron-rich!).
   - **(b) $\text{NH}_3$:** **Nucleophile** (neutral, yet nitrogen has a readily available lone pair of electrons!).
   - **(c) $(\text{CH}_3)_3\text{C}^+$:** **Electrophile** (positively charged carbocation with an empty $p$ orbital — desperate for electrons!).
   - **(d) Carbonyl carbon of acetone:** **Electrophile** (electronegative oxygen pulls electron density away, leaving carbon with a $\delta^+$ charge).
   - **Curved arrow direction:** Starts at the **lone pair on $\text{NH}_3$'s nitrogen** and points **toward the $\delta^+$ carbonyl carbon** (electrons always flow from nucleophile $\rightarrow$ electrophile!).

2. **$\text{CH}_3\text{I}$ vs. $(\text{CH}_3)_3\text{C}-\text{I}$:**
   - **(a) Faster via $S_N2$: $\text{CH}_3\text{I}$ (iodomethane).** Its carbon carries only three tiny hydrogen atoms, leaving the backside wide open for $\text{OH}^-$ to attack in a single concerted step. In $(\text{CH}_3)_3\text{C}-\text{I}$, three bulky methyl groups completely block backside attack (steric hindrance).
   - **(b) Faster via $S_N1$: $(\text{CH}_3)_3\text{C}-\text{I}$.** When $\text{I}^-$ departs on its own, it leaves behind a stable **tertiary ($3^\circ$) carbocation**, $(\text{CH}_3)_3\text{C}^+$. If $\text{CH}_3\text{I}$ tried $S_N1$, it would have to form a terribly unstable methyl carbocation ($\text{CH}_3^+$), which has a huge activation barrier.

3. **Reactions of But-1-ene ($\text{CH}_3\text{CH}_2\text{CH}=\text{CH}_2$):**
   - **(a) Hydrogenation:**
     $$\text{CH}_3\text{CH}_2\text{CH}=\text{CH}_2 + H_2 \rightarrow \text{CH}_3\text{CH}_2\text{CH}_2\text{CH}_3 \quad (\text{butane})$$
     *(Check: $C_4H_8 + H_2 \rightarrow C_4H_{10}$.)*
   - **(b) Hydrohalogenation with $\text{HBr}$:**
     $$\text{CH}_3\text{CH}_2\text{CH}=\text{CH}_2 + \text{HBr} \rightarrow \text{CH}_3\text{CH}_2\text{CH}(\text{Br})\text{CH}_3 \quad (\text{2-bromobutane, major})$$
     *(Check: 4 C, 9 H, 1 Br on both sides.)*
     **Why 2-bromobutane wins:** Adding $H^+$ to Carbon 1 ($\text{CH}_2$, the H-rich carbon) produces a **secondary ($2^\circ$) carbocation** ($\text{CH}_3\text{CH}_2\text{CH}^+\text{CH}_3$), which is much more stable (lower activation energy) than the **primary ($1^\circ$) carbocation** ($\text{CH}_3\text{CH}_2\text{CH}_2\text{CH}_2^+$) that would form if $H^+$ added to Carbon 2. Then $\text{Br}^-$ attacks C2!

4. **Alcohol Oxidation Products (strong oxidizer):**
   - **(a) Propan-1-ol ($1^\circ$ alcohol):** Oxidizes first to propanal ($\text{CH}_3\text{CH}_2\text{CHO}$) and then all the way to **propanoic acid** ($\text{CH}_3\text{CH}_2\text{COOH}$)!
   - **(b) Propan-2-ol ($2^\circ$ alcohol):** Oxidizes to **propanone (acetone)** ($\text{CH}_3\text{COCH}_3$) and stops there.
   - **(c) 2-Methylpropan-2-ol ($3^\circ$ alcohol):** **No reaction** under standard oxidation conditions — there is no hydrogen bonded directly to the $\text{C}-\text{OH}$ carbon!

5. **Esterification, Saponification & Soap:**
   - **(a) Esterification (ethanoic acid + methanol):**
     $$\text{CH}_3\text{COOH} + \text{CH}_3\text{OH} \rightleftharpoons \text{CH}_3\text{COOCH}_3 + H_2O \quad (H^+ \text{ catalyst})$$
     *(Check: 3 C, 8 H, 3 O on both sides.)*
   - **(b) Saponification with $\text{NaOH}$:**
     $$\text{CH}_3\text{COOCH}_3 + \text{NaOH} \rightarrow \text{CH}_3\text{COO}^-\text{Na}^+ + \text{CH}_3\text{OH}$$
     *(Check: 3 C, 7 H, 3 O, 1 Na on both sides.)*
   - **(c) How soap cleans grease:** Each long-chain soap ion ($\text{RCOO}^-$) has a nonpolar **hydrophobic** hydrocarbon tail that dissolves into grease droplets and a charged **hydrophilic** $-\text{COO}^-$ head that attracts polar water molecules. Soap molecules wrap around tiny grease drops to form water-soluble spheres called **micelles**, lifting the grease off your skin so water rinses it away!

6. **Polymer Engineering:**
   - **(a) Classification:**
     - **Teflon (PTFE)** is an **addition polymer** (tetrafluoroethene $\text{CF}_2=\text{CF}_2$ monomers open their double bonds with zero byproducts).
     - **Nylon-6,6** is a **condensation polymer** (a diamine + a dicarboxylic acid link via amide bonds, releasing **water, $H_2O$**, at every link!).
   - **(b) Recyclability & Biodegradability:**
     - A polyethylene milk jug is a **thermoplastic**: its chains are held together only by London dispersion forces, so heating lets the chains slide apart and melt into new shapes. Hardened epoxy is a **thermoset**: strong **covalent cross-links** lock all chains into one rigid 3D network that cannot melt without charring.
     - Polyethylene's pure $\text{C}-\text{C}$ single-bond backbone has no reactive polar groups for microbes to attack. **PLA**, by contrast, contains repeating **ester** links in its backbone that water and microbial enzymes can cut apart (hydrolyze) in warm composting facilities!

</details>

---

## Bridge to the Next Chapter

Congratulations — you have just conquered **Part 5: Organic Chemistry**! You can read carbon backbones, predict properties from 10 functional-group badges, trace nucleophiles attacking electrophiles, and see how small monomers snap into giant polymers.

Now prepare for the ultimate payoff of everything you have learned since Chapter 1. What happens when nature takes **ester links** (fats), **amide links** (proteins), **carbohydrate rings** (sugars), **hydrogen-bonded base pairs** (DNA), and **catalysts** (enzymes) and puts them all inside a microscopic bag of water? **It comes alive!** Welcome to Part 6 and **Chapter 19: Biochemistry — The Chemistry of Living Cells**!
