[Course Home](./README.md) | [<- Module 07: The 9 Classic System Archetypes & Traps](./07-system-archetypes.md) | [Module 09: The Math Behind the Curtain ->](./09-the-math-behind-the-curtain.md) | [Interactive Lab](./lab.html)

# Module 08: 6 Famous Real-World System Dynamics Models

> **Big Idea in One Sentence:** Some of the biggest breakthroughs in business, ecology, medicine, technology, climate science, and personal productivity come from surprisingly small **2-to-4-stock models** — and you already know every single building block inside them!

**Estimated read time:** ~20 minutes | **Prerequisite:** [Module 02: Stocks and Flows](./02-stocks-and-flows.md), [Module 04: Time Delays](./04-time-delays.md), and [Module 07: System Archetypes](./07-system-archetypes.md)

---

## Six Tiny Diagrams That Explained the Whole World

Ryan, imagine someone hands you six seemingly unrelated mysteries:
1. Why did stores run completely out of toilet paper and gaming consoles in 2020 — and then drown in way *too much* inventory a year later?
2. Why do snowshoe hares and Canadian lynx populations rise and crash in clockwork 10-year waves even when nobody hunts them?
3. Why does measles require over **93%** of a school to be immune to stop an outbreak, while seasonal flu only needs **50%**?
4. How does a brand-new indie game go from 20 players to taking over your entire school in three weeks — and then suddenly stop growing?
5. If every country on Earth cut carbon emissions **in half** tomorrow morning, why would atmospheric $\text{CO}_2$ *still keep going up*?
6. Why does putting your phone in another room while doing homework somehow give you *both* better grades AND an extra hour of sleep?

Every single one of those mysteries was cracked wide open by one of the **6 most famous System Dynamics models in history**. None of them need a supercomputer to understand — each one is just a handful of **stocks**, **flows**, **delays**, and **feedback loops** you already mastered in Modules 01 through 07.

Let's walk through all six step-by-step, check the real numbers, and try them hands-on in the **[Interactive Lab](./lab.html)**!

---

## Model 1: The MIT Beer Distribution Game (The Supply Chain Bullwhip Effect)

*Note: In the 1960s, Jay Forrester and MIT professor John Sterman invented a famous tabletop simulation called the **MIT Beer Distribution Game** to train MBA students and CEOs. The math works identically for sneakers, game consoles, or soda — so let's play it with **limited-edition Fizzy-Pop Soda**!*

### The Setup: Four Links in a Chain
Imagine a 4-stage supply chain moving cases of Fizzy-Pop from the factory to thirsty kids:

```mermaid
flowchart LR
    FAC["Fizzy-Pop Factory (Stock)"] -->|"Shipments (2-week delay)"| DIST["Regional Distributor (Stock)"]
    DIST -->|"Shipments (2-week delay)"| WH["City Warehouse (Stock)"]
    WH -->|"Shipments (2-week delay)"| SHOP["Corner Shop (Stock)"]
    SHOP -->|"Sales"| CUST["Customers (100 to 110/wk)"]
```

And inside **every single stage**, the manager runs one local Balancing loop trying to keep their inventory safe:

```mermaid
flowchart LR
    INV["Stage Inventory (Stock)"] -->|"- (opposite)"| GAP["Inventory Gap (Target minus Inventory)"]
    GAP -->|"+ (same)"| ORD["Orders Placed Upstream"]
    ORD -->|"+ (same, 2-week delay)"| ARR["Arriving Shipments (Inflow)"]
    ARR -->|"+ (same, closes B1)"| INV
```

**Loop check:**
- **Loop `B1` (Local Inventory Control):** `Stage Inventory (-) -> Inventory Gap (+) -> Orders Placed (+) -> Arriving Shipments (+) -> Stage Inventory` has **1 minus (odd) -> Balancing (`B`)**... **PLUS a 2-week shipping delay (`||`)**! Remember Module 04: `Balancing Loop + Delay = Oscillation`!

Here's the twist: each manager can **only see the orders coming from the stage right in front of them** — they cannot see real customers (classic **Bounded Rationality** from Module 06!).

### The Shocking Math: How a Tiny +10% Bump Becomes a +810% Tidal Wave!

Suppose all 4 stages start calm and steady: customers buy **100 cases/week**, every stage holds **100 cases** in stock, and every truck arriving this week brings **100 cases**.

Every manager uses a totally reasonable-sounding local rule:
1. Keep a **Target Inventory equal to 1 week of incoming orders** (`Target = Incoming Order`).
2. Each week, order enough to replace what just went out **plus** close your inventory gap:
   $$\text{Order Placed} = \text{Incoming Order} + (\text{Target Inventory} - \text{Ending Inventory})$$
   *(Like most real humans in the MIT game, the manager forgets that extra trucks from earlier weeks are still on the highway!)*

Now watch what happens in **Week 1** when customer demand steps up by just **+10%** — from **100** to **110 cases/week** (only 10 extra cases!) — and stays flat at 110 forever:

| Stage in Chain | Start Stock | Truck Arrives | Order Received | Ending Stock | New Target | Inventory Gap | Order Sent Upstream | Jump vs. 100 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Customers** | — | — | — | — | — | — | **110** | **+10%** |
| **1. Corner Shop** | 100 | +100 | -110 | **90** | 110 | $110 - 90 = \mathbf{20}$ | $110 + 20 = \mathbf{130}$ | **+30%** |
| **2. City Warehouse** | 100 | +100 | -130 | **70** | 130 | $130 - 70 = \mathbf{60}$ | $130 + 60 = \mathbf{190}$ | **+90%** |
| **3. Regional Distributor** | 100 | +100 | -190 | **10** | 190 | $190 - 10 = \mathbf{180}$ | $190 + 180 = \mathbf{370}$ | **+270%** |
| **4. Fizzy-Pop Factory** | 100 | +100 | -370 | **-170** *(backlog!)* | 370 | $370 - (-170) = \mathbf{540}$ | $370 + 540 = \mathbf{910}$ | **+810%!** |

**STOP AND STARE AT THAT TABLE!**
Real kids only bought **10 extra cases** (+10%). Yet by the time that tiny ripple climbed 4 links up the supply chain, the factory was frantically building **910 cases** — more than **9 times normal**!

And what happens 2 weeks later when those 910 cases finally roll off the trucks? Shelves overflow to the ceiling, every manager panics and slashes orders to **0**, and the factory sits idle! That wild upstream wave is called the **Bullwhip Effect** — like flicking your wrist a tiny inch and watching the far tip of a whip snap violently through the air.

### Real-World Insight
When MIT researchers ask players afterward *"Why did your orders swing so wildly?"*, almost everyone blames *"crazy, unpredictable customers!"* — and their jaws hit the floor when they see the flat +10% customer line! The chaos was **endogenous** (created inside the system by delays + local ordering). That exact Bullwhip Effect caused the 2020 toilet-paper panic and the 2021–2022 computer-chip shortage followed by a sudden chip glut. **The fix?** Share live checkout-scanner data across the entire chain and count orders already in transit!

> **Try It in `./lab.html`:** Open **[Interactive Lab](./lab.html)** -> **Tab 2: Loops & The Scalding Shower**, switch to **The Hotel Shower** mode, and turn up both **Pipe Delay** and **Reaction Aggressiveness**. Watch how reacting hard while ignoring what's already traveling through the pipe creates the exact same wild overshoot waves!

---

## Model 2: Predator-Prey Cycles (Lotka-Volterra: Rabbits & Foxes)

In the 1920s, mathematicians **Alfred Lotka** and **Vito Volterra** built one of the most famous ecological models ever made to explain why wild animal populations (like Canadian snowshoe hares and lynx, or Adriatic Sea fish and sharks) oscillate in endless waves without anyone changing the weather.

### Stocks, Flows & Loops
There are **2 coupled stocks** — **Rabbits (Prey)** and **Foxes (Predators)** — tied together by 4 flows:

```mermaid
flowchart LR
    RB["Rabbit Births (Inflow)"] -->|"+ (same)"| R["Rabbits (Stock)"]
    R -->|"+ (same, closes R1)"| RB
    R -->|"+ (same)"| RE["Rabbits Eaten (Outflow)"]
    RE -->|"- (opposite, closes B2 & B3)"| R
    R -->|"+ (same)"| FB["Fox Births (Inflow)"]
    FB -->|"+ (same)"| F["Foxes (Stock)"]
    F -->|"+ (same, closes R2)"| FB
    F -->|"+ (same)"| RE
    F -->|"+ (same)"| FD["Fox Deaths (Outflow)"]
    FD -->|"- (opposite, closes B1)"| F
```

**Loop check:**
- **Loop `R1` (Rabbit Multiplication):** `Rabbits (+) -> Rabbit Births (+) -> Rabbits` has **0 minuses (even) -> Reinforcing (`R`)**.
- **Loop `R2` (Fox Multiplication):** `Foxes (+) -> Fox Births (+) -> Foxes` has **0 minuses (even) -> Reinforcing (`R`)** — you need existing parent foxes to have fox pups! (If `Foxes = 0`, `Fox Births = 0`.)
- **Loop `B1` (Natural Fox Mortality):** `Foxes (+) -> Fox Deaths (-) -> Foxes` has **1 minus (odd) -> Balancing (`B`)**.
- **Loop `B2` (The Coupled Predator-Prey Cycle):** `Rabbits (+) -> Fox Births (+) -> Foxes (+) -> Rabbits Eaten (-) -> Rabbits` has **1 minus (odd) -> Balancing (`B`)** — AND because foxes take time to build up as a second stock, `B2` acts like a giant Balancing loop with a built-in **stock delay**, creating smooth repeating waves!
- **Loop `B3` (Prey Encounter Drain):** `Rabbits (+) -> Rabbits Eaten (-) -> Rabbits` has **1 minus (odd) -> Balancing (`B`)**.

### Why Do Peak Foxes ALWAYS Lag Behind Peak Rabbits?

Let's check with exact bathtub numbers! Suppose in a valley:
- $\text{Fox Births} = 0.002 \times \text{Rabbits} \times \text{Foxes}$ (more rabbits means well-fed foxes raise more pups!)
- $\text{Fox Deaths} = 0.2 \times \text{Foxes}$ (20% of foxes die naturally each month)

Look at two key moments:
1. **The exact moment Rabbits peak** (say, **200 Rabbits** and **40 Foxes**):
   - $\text{Fox Births} = 0.002 \times 200 \times 40 = \mathbf{16}$ foxes/month.
   - $\text{Fox Deaths} = 0.2 \times 40 = \mathbf{8}$ foxes/month.
   - **Net Fox Flow** $= 16 - 8 = \mathbf{+8}$ foxes/month!
   - Even though Rabbits have *already* peaked and started falling, there are still tons of rabbits around to eat — so **Foxes keep climbing**!
2. **Later, when Rabbits fall to 100** (and Foxes have climbed to **60**):
   - $\text{Fox Births} = 0.002 \times 100 \times 60 = \mathbf{12}$ foxes/month.
   - $\text{Fox Deaths} = 0.2 \times 60 = \mathbf{12}$ foxes/month.
   - **Net Fox Flow** $= 12 - 12 = \mathbf{0}$ foxes/month -> **NOW Foxes finally hit their peak**, a quarter-cycle *after* Rabbits!

That produces the classic **4-Phase Ecosystem Dance**:

| Phase | Rabbits (Prey) | Foxes (Predators) | What's Happening? |
|---|---|---|---|
| **1. Rabbit Boom** | Rising fast | Low, starting to rise | Few predators around; `R1` dominates! |
| **2. Fox Surge** | Peak, then falling | Rising fast (lags behind!) | Plenty of food fuels Fox Births > Fox Deaths. |
| **3. Fox Starvation** | Low, hitting bottom | Peak, then falling | Too few rabbits left; Fox Deaths > Fox Births. |
| **4. Rabbit Recovery** | Starting to climb again | Very low | Survivors multiply freely -> back to Phase 1! |

### What Happens If You Wipe Out the Predators?
It sounds kind to "save the cute rabbits" by removing all foxes — until you trace the loops! Without `B2`, Rabbit multiplication (`R1`) runs wild until rabbits eat every blade of grass in the valley, triggering **Limits to Growth -> Overshoot and Collapse** (Module 05)!

In real life, when wolves were wiped out of **Yellowstone National Park** by 1926, elk populations exploded, chewed riverside willows and aspens down to stubs, drove beavers away, and caused riverbanks to erode. When wolves were reintroduced in 1995, elk numbers balanced out, trees grew back, beavers returned, and even the curves of the rivers stabilized! Ecologists call this chain reaction a **trophic cascade**.

> **Try It in `./lab.html`:** Open **[Interactive Lab](./lab.html)** -> **Tab 3: Ecosystems & Collapse**, switch to **Predator-Prey (Rabbits & Foxes)**! Watch the orange/red fox peak trail behind the rabbit peak, toggle the **Phase Portrait** to see the populations trace a closed oval loop, and try dropping **Predation Rate** near zero to see what happens without predators!

---

### Pause & Predict #1: The Fox Peak Puzzle

Suppose you're looking at a Predator-Prey graph of Rabbits and Foxes, and you put your finger on the exact day where the **Fox population hits its lowest valley (trough)** and is about to start climbing again.

At that exact moment, what is true about the **Rabbit population**, and what is true about **Fox Births vs. Fox Deaths**?

<details>
<summary>Check your prediction</summary>

- **Fox Births = Fox Deaths!** By the Bathtub Rule, a stock turns around (hits a peak OR a trough) at the exact moment `Inflow = Outflow` (Net Flow = 0).
- **Rabbits are already rising** (crossing upward past their middle equilibrium level, 100 in our example)! That's why Foxes stop starving and begin to recover right afterward — the Rabbit valley happened a quarter-cycle *earlier*, just like the Rabbit peak!

</details>

---

## Model 3: The SIR Epidemic Model (Susceptible -> Infected -> Recovered)

In 1927, Scottish scientists **William Kermack** and **Anderson McKendrick** built a tiny 3-stock bathtub chain that doctors and public-health teams still use today to track everything from seasonal flu and measles to COVID-19.

### Stocks, Flows & Loops
Every person in a population of size $N$ stands in one of **3 stocks**, flowing left-to-right through **2 flows**:
1. **Susceptible ($S$):** Healthy people who haven't caught the germ (and aren't vaccinated) yet.
2. **Infected ($I$):** People who are currently sick and can spread the germ.
3. **Recovered ($R$):** People who have recovered and are now immune.

```mermaid
flowchart LR
    S["Susceptible (S)"] -->|"+ (same)"| INF["Infection Rate (Flow)"]
    INF -->|"- (opposite, closes B1)"| S
    INF -->|"+ (same)"| I["Infected (I)"]
    I -->|"+ (same, closes R1)"| INF
    I -->|"+ (same)"| REC["Recovery Rate (Flow)"]
    REC -->|"- (opposite, closes B2)"| I
    REC -->|"+ (same)"| R["Recovered (R)"]
```

**Loop check:**
- **Loop `R1` (Contagion Snowball):** `Infected (+) -> Infection Rate (+) -> Infected` has **0 minuses (even) -> Reinforcing (`R`)**. More sick people means more people spreading the germ!
- **Loop `B1` (Depletion of Susceptibles):** `Susceptible (+) -> Infection Rate (-) -> Susceptible` has **1 minus (odd) -> Balancing (`B`)**. As fewer susceptible people remain, germs keep bumping into already-immune people and stall out!
- **Loop `B2` (Recovery Drain):** `Infected (+) -> Recovery Rate (-) -> Infected` has **1 minus (odd) -> Balancing (`B`)**. Sick people recover and leave the `Infected` bathtub.

### What $R_0$ ("R-Naught") Really Means in Plain English
You've probably heard news anchors say *"R-naught"* — here is all it means:
- **$R_0$ (Basic Reproduction Number)** = the average number of healthy people **1 sick person infects** during their whole illness, assuming *everyone else is still susceptible*.
- In plain-English math:
  $$R_0 = (\text{new infections per sick person per day}) \times (\text{average days sick})$$
- If **$R_0 > 1$**, each sick person creates *more* than 1 replacement -> `R1` beats `B2` -> the outbreak explodes!
- If **$R_0 < 1$**, each sick person creates *fewer* than 1 replacement -> `B2` beats `R1` -> the outbreak shrinks and dies out!

### The Herd Immunity Formula ($1 - 1/R_0$) — Proven by the Bathtub Rule!
As an outbreak (or vaccination campaign) moves people out of $S$, only the fraction $\frac{S}{N}$ is still susceptible. So the **Effective Reproduction Number ($R_e$)** shrinks to:
$$R_e = R_0 \times \frac{S}{N}$$

When does the **Infected bathtub ($I$)** stop rising and hit its peak? The exact instant `Infection Rate = Recovery Rate`, which is when **$R_e = 1$**!
$$R_0 \times \frac{S}{N} = 1 \quad \Longrightarrow \quad \frac{S}{N} = \frac{1}{R_0}$$

That means once the fraction of **immune** people reaches **$1 - \frac{1}{R_0}$**, the germ can no longer grow — even if someone brings it back to school! That critical line is the **Herd Immunity Threshold**:
$$\text{Herd Immunity Threshold} = 1 - \frac{1}{R_0}$$

Let's plug in real-world germs for a **1,000-student school** and check every single number:

| Disease (Typical Range) | Example $R_0$ | Exact Formula $1 - 1/R_0$ | Herd Immunity % | Immune Students Needed (out of 1,000) |
|---|---:|---|---:|---:|
| **Seasonal Flu** | 2 | $1 - 1/2 = 1/2$ | **50.0%** | **500** |
| **Mumps / Early COVID Variant** | 4 | $1 - 1/4 = 3/4$ | **75.0%** | **750** |
| **Polio / Smallpox** | 5 | $1 - 1/5 = 4/5$ | **80.0%** | **800** |
| **Chickenpox** | 10 | $1 - 1/10 = 9/10$ | **90.0%** | **900** |
| **Measles** | 15 | $1 - 1/15 = 14/15$ | **93.3%** | **934** *(so $R_e < 1$)* |

**Quick sanity check for $R_0 = 4$ in our 1,000-student school:**
Suppose each sick student is contagious for **5 days** and infects **0.8 people/day** when everyone is susceptible, so $R_0 = 0.8 \times 5 = \mathbf{4.0}$.
- **Day 0 ($S = 990$, $I = 10$, $R = 0$):**
  - Infection Rate $= 0.8 \times 10 \times \frac{990}{1{,}000} = \mathbf{7.92}$ new cases/day.
  - Recovery Rate $= \frac{10}{5} = \mathbf{2.00}$ recoveries/day.
  - Net Flow into $I = 7.92 - 2.00 = \mathbf{+5.92}$ sick students/day -> rapid growth!
- **Peak Day (when $S$ drops to $250$, i.e., $75\%$ already infected or immune):**
  - Infection Rate $= 0.8 \times I \times \frac{250}{1{,}000} = 0.20 \times I$.
  - Recovery Rate $= \frac{I}{5} = 0.20 \times I$.
  - **Net Flow $= 0$!** The wave peaks right at $\frac{S}{N} = 25\%$ (75% no longer susceptible)!

### Why "Flattening the Curve" Is Pure Stock-Flow Management
Think of a city's hospitals as a **ceiling drawn across the Infected ($I$) bathtub**. If a huge wave hits all at once (`Infection Rate` super high), the water level of $I$ spikes above the number of hospital beds — even for a germ most people survive! Actions like handwashing, better classroom ventilation, or staying home when sick **turn down the Infection Rate faucet**. Even if the outbreak spreads out over more weeks, keeping the **peak level of $I$** below hospital capacity saves lives!

> **Try It in `./lab.html`:** Open **[Interactive Lab](./lab.html)** -> **Tab 4: Viral Spread & Epidemics**, pick **SIR Epidemic Simulator**! Watch the live **$R_0$** and **Herd Immunity Threshold** readouts update as you move the sliders, and test **Social Distancing / Intervention Day** to push the red Infected curve safely below the dashed **Hospital Capacity** line!

---

### Pause & Predict #2: Measles vs. Flu

Suppose a new virus pops up with **$R_0 = 8$**. Using our bathtub formula, what fraction of a town needs to be immune to reach the **Herd Immunity Threshold**? And if a school starts with **70%** of students vaccinated against this $R_0 = 8$ virus, can an outbreak still grow?

<details>
<summary>Check your prediction</summary>

1. **Herd Immunity Threshold:**
   $$1 - \frac{1}{8} = \frac{7}{8} = \mathbf{87.5\%}$$
2. **Can an outbreak grow at 70% vaccinated?** **Yes!** If 70% are immune, then $30\%$ ($0.30$) are still susceptible. Let's check the Effective Reproduction Number:
   $$R_e = R_0 \times \frac{S}{N} = 8 \times 0.30 = \mathbf{2.4}$$
   Since $2.4 > 1$, every sick student still passes it to more than 2 others on average, so an outbreak can spread among the unvaccinated 30%!

</details>

---

## Model 4: The Bass Diffusion Model (How Trends, Games & Smartphones Spread)

Ever wonder how TikTok, smartphones, *Minecraft*, or a new pair of shoes starts with almost nobody using it, suddenly explodes everywhere, and then smoothly levels off? In 1969, marketing professor **Frank Bass** explained the whole lifecycle with a tiny **2-stock** model!

### Stocks, Flows & Loops
Divide a market of $N$ people into **2 stocks**:
- **Potential Adopters ($P$):** People who don't have the game/phone yet.
- **Current Adopters ($A$):** People who already own/play it!

People flow from $P \to A$ through **two engines added together**:
1. **Innovators (Ads / Trailers / Curiosity):** A small fraction $p$ of Potential Adopters try it on their own each week: $p \times P$. *(Crucial for lighting the spark when $A = 0$!)*
2. **Imitators (Word-of-Mouth):** Current Adopters show off the game to friends who don't have it yet: $q \times A \times \frac{P}{N}$.

```mermaid
flowchart LR
    P["Potential Adopters (P)"] -->|"+ (same)"| AD["Adoption from Ads (Innovators)"]
    P -->|"+ (same)"| WOM["Adoption from Word-of-Mouth (Imitators)"]
    A["Current Adopters (A)"] -->|"+ (same)"| WOM
    AD -->|"+ (same)"| TOT["Total Adoption Rate (Flow)"]
    WOM -->|"+ (same)"| TOT
    TOT -->|"- (opposite, closes B1)"| P
    TOT -->|"+ (same, closes R1)"| A
```

**Loop check:**
- **Loop `R1` (Word-of-Mouth Hype):** `Current Adopters (+) -> Word-of-Mouth (+) -> Total Adoption Rate (+) -> Current Adopters` has **0 minuses (even) -> Reinforcing (`R`)**.
- **Loop `B1` (Market Saturation):** `Potential Adopters (+) -> Ads & Word-of-Mouth (+) -> Total Adoption Rate (-) -> Potential Adopters` has **1 minus (odd) -> Balancing (`B`)**.

### Worked Numerical Example: A Hit Indie Game at Ryan's 1,000-Student School

Suppose $N = 1{,}000$ students, YouTube trailers persuade $p = 0.02$ (2%) of non-players each week, and word-of-mouth has strength $q = 0.50$:

| Stage of Hype | Current Players ($A$) | Non-Players Left ($P$) | From Trailers ($0.02 \times P$) | From Word-of-Mouth ($0.50 \times A \times P/1000$) | Total New Players/Week | Dominant Loop |
|---|---:|---:|---:|---:|---:|---|
| **Launch Day** | 0 | 1,000 | **20** | **0** | **20** | Trailers light the match! |
| **Peak Hype (50%)** | 500 | 500 | **10** | **125** | **135** | **`R1` dominates!** (12.5× bigger than ads!) |
| **Near Saturation (90%)** | 900 | 100 | **2** | **45** | **47** | **`B1` takes over!** Running out of non-players |

Look at how **Shifting Loop Dominance** (from Module 03 & 05) draws the classic **S-Shaped Curve**:
- At launch, ads do 100% of the work because word-of-mouth is zero.
- In the middle, word-of-mouth (`R1`) rockets upward — **12.5 times stronger** than trailers!
- Near the top, almost everyone already owns the game, so `B1` (Market Saturation) smoothly flattens total sales!

### Real-World Insight: Look Closely — SIR and Bass Are Mathematical Twins!
Compare **Model 3 (SIR)** and **Model 4 (Bass)**! A viral flu and a viral video game run on the **exact same feedback math** (`Reinforcing contact` colliding with `Balancing remaining pool`) — that's why we literally say a popular video **"went viral"**! Master one System Dynamics structure, and you unlock business, medicine, and sociology all at the same time.

> **Try It in `./lab.html`:** Open **[Interactive Lab](./lab.html)** -> **Tab 4: Viral Spread & Epidemics**, switch to **Viral Trend / New Game Diffusion (Bass Model)**! Slide **Ad/Innovator Rate** low and **Word-of-Mouth Imitation Rate** high to watch a slow launch suddenly explode into a steep S-curve!

---

## Model 5: The Climate Bathtub (Atmospheric $\text{CO}_2$ Stock & Flow)

MIT professor John Sterman ran a famous experiment giving graduate students at MIT a simple question about climate change. Over **80% got it completely wrong** — not because climate science is too complicated, but because they fell for the **Stock-Flow Failure** you learned to beat back in Module 02!

### Stocks, Flows & Loops
Think of Earth's atmosphere as **one giant bathtub** holding carbon dioxide ($\text{CO}_2$):
- **Stock:** **Atmospheric $\text{CO}_2$** (currently around **3,300 billion metric tons** of $\text{CO}_2$).
- **Inflow (Faucet):** **Human $\text{CO}_2$ Emissions** from burning coal, oil, and natural gas plus deforestation (around **40 billion tons/year**).
- **Outflow (Drain):** **Natural Absorption** by oceans, forests, and soils pulling $\text{CO}_2$ back out of the air.

```mermaid
flowchart LR
    EM["Human CO2 Emissions (Inflow)"] -->|"+ (same)"| CO2["Atmospheric CO2 (Stock)"]
    CO2 -->|"+ (same)"| ABS["Natural Absorption by Oceans & Forests (Outflow)"]
    ABS -->|"- (opposite, closes B1)"| CO2
    CO2 -->|"+ (same)"| TEMP["Global Temperature"]
    TEMP -->|"+ (same)"| PF["Thawing Permafrost & Wildfires"]
    PF -->|"+ (same, closes R1)"| CO2
```

**Loop check:**
- **Loop `B1` (Natural Carbon Drain):** `Atmospheric CO2 (+) -> Natural Absorption (-) -> Atmospheric CO2` has **1 minus (odd) -> Balancing (`B`)**.
- **Loop `R1` (Warming Feedback):** `Atmospheric CO2 (+) -> Global Temperature (+) -> Thawing Permafrost & Wildfires (+) -> Atmospheric CO2` has **0 minuses (even) -> Reinforcing (`R`)** — a dangerous tipping-point loop if warming goes too far!

### The Shocking Bathtub Math: Why Cutting Emissions in HALF Still Lets $\text{CO}_2$ Rise!

To see the bathtub principle with crystal-clear arithmetic, suppose Earth's atmosphere starts at **3,300 billion tons of $\text{CO}_2$**, human emissions are **40 billion tons/year**, and our long-term sustainable natural drain is **15 billion tons/year**.

Let's compare **4 climate policies** held steady for **10 years**:

| Policy Choice | Inflow (Emissions / yr) | Outflow (Natural Drain / yr) | Net Flow (In - Out) | Stock After 10 Years | What Happens to Atmospheric $\text{CO}_2$? |
|---|---:|---:|---:|---:|---|
| **A. "Stabilize Emissions!"** (keep flat) | 40 | 15 | **+25 / yr** | $3{,}300 + 250 = \mathbf{3{,}550}$ | **Rises fast!** |
| **B. "Cut Emissions in HALF!"** (-50%) | 20 | 15 | **+5 / yr** | $3{,}300 + 50 = \mathbf{3{,}350}$ | **STILL RISES!** (just more slowly!) |
| **C. "Match the Drain!" (Net Zero)** | 15 | 15 | **0 / yr** | $3{,}300 + 0 = \mathbf{3{,}300}$ | **Finally stops rising!** (Dynamic Equilibrium) |
| **D. "Below the Drain!" (Net-Negative)** | 5 | 15 | **-10 / yr** | $3{,}300 - 100 = \mathbf{3{,}200}$ | **ONLY NOW does $\text{CO}_2$ start dropping!** |

*(Real-world nuance: In Earth's actual carbon cycle, when human emissions fall, natural ocean absorption eases back too — which is why climate scientists emphasize reaching **Net Zero**, where human emissions plus any carbon removal balance the drain so total Net Flow hits zero!)*

### Real-World Insight
That single 4-row table explains one of the most misunderstood headlines in the news! Many people hear *"Emissions stopped growing!"* or *"Emissions dropped by half!"* and assume the air is automatically getting cleaner. Because **$\text{CO}_2$ is a stock**, simply slowing down the faucet does **not** empty the tub — the water level keeps rising until **Inflow equals Outflow**!

> **Try It in `./lab.html`:** Open **[Interactive Lab](./lab.html)** -> **Tab 1: Bathtub Lab (Stocks & Flows)**! Set Drain Mode to **Constant**, hit the **Pulse Test** preset, and watch the faucet curve peak and drop by half — while the **Water Level (Stock)** STILL keeps rising until the faucet line finally crosses *below* the drain line!

---

### Pause & Predict #3: Check the Climate News Headline!

A newspaper headline cheers: **"GREAT NEWS: Global Carbon Emissions Have Finally Stopped Increasing — Emissions Held Perfectly Flat for the Last 5 Years!"**

Using your Bathtub X-ray glasses, what happened to the **total amount of $\text{CO}_2$ in the atmosphere** during those 5 years (assuming emissions are still higher than natural absorption)?

<details>
<summary>Check your prediction</summary>

**Total atmospheric $\text{CO}_2$ climbed higher every single year!**

"Emissions held flat" means the **faucet handle didn't twist open any wider** — it was *still pouring water into the tub faster than the drain could empty it* (`Inflow > Outflow`)! For the water level to stop climbing, the faucet has to drop all the way down until `Inflow = Outflow`.

</details>

---

## Model 6: Personal Life Systems (Your Energy-Sleep-Grades Engine & Compounding Habits)

Here's the best part, Ryan: System Dynamics isn't just for factories, wolves, germs, or planets. **You are a living system right now** — and you can use these exact tools tonight to get better grades, feel sharper, *and* unlock more free time!

### Part A: The Student Energy-Sleep-Grades Flywheel

Think of your **Mental Energy** as a stock (like your phone battery from 0% to 100%): sleep is the charger (**inflow**), and school, homework, and late-night scrolling are the battery **outflows**. Now look at the hidden feedback loop connecting energy, focus, homework time, and sleep:

```mermaid
flowchart LR
    EN["Mental Energy (Stock)"] -->|"+ (same)"| FS["Focus & Homework Speed"]
    PH["Phone Buzzing Next to Desk"] -->|"- (opposite)"| FS
    FS -->|"+ (same)"| GR["Grades & Real Learning"]
    FS -->|"- (opposite)"| HT["Hours Needed for Homework"]
    HT -->|"- (opposite)"| SL["Hours of Sleep Tonight"]
    SL -->|"+ (same, closes R1)"| EN
```

**Loop check — this one is pure gold:**
- **Loop `R1` (The Energy-Sleep Flywheel):**
  `Mental Energy (+) -> Focus & Homework Speed (-) -> Hours Needed for Homework (-) -> Hours of Sleep Tonight (+) -> Mental Energy`
  Count the minuses: **2 minuses (even) -> Reinforcing (`R`)**!!

Because `R1` is a **Reinforcing loop**, it can spin in **TWO opposite directions**:
- **Downward Burnout Spiral:** You wake up tired (`Mental Energy` down) -> foggy brain (`Focus` down) -> a 40-minute math sheet drags on for 2 hours (`Hours for Homework` up) -> you stay up way too late (`Sleep` down) -> you wake up *even more exhausted* tomorrow (`Mental Energy` drops lower)!
- **Upward Energy Flywheel:** You get solid sleep (`Mental Energy` up) -> razor-sharp focus (`Focus` up) -> you crush homework in half the time (`Hours for Homework` down) -> you get extra gaming/hangout time AND a full 9 hours of sleep (`Sleep` up) -> you wake up charged again!

**Look at that tiny high-leverage switch (`Phone Buzzing Next to Desk`):** Putting your phone in another room for 45 minutes removes the minus arrow hurting `Focus`. That single tiny change flips `R1` from a downward burnout trap into an upward flywheel — lifting *both* your grades AND your sleep at the same time!

### Part B: Compounding Daily Habits (The Math of Tiny Consistent Inflows)

Suppose you want to level up at guitar, coding, sketching, or basketball free throws. Most people try heroic 4-hour weekend marathons, burn out, and quit. System Dynamics shows why a **small daily Reinforcing inflow** crushes occasional marathons every time!

1. **The 20-Minute Bathtub Rule (Linear Accumulation):**
   Just **20 minutes a day** feels tiny — barely one YouTube video. Let's add up the stock of practice:
   - **1 day:** $20$ minutes
   - **30 days (1 month):** $20 \times 30 = \mathbf{600}$ minutes $= \mathbf{10\text{ hours}}$
   - **180 days (1 school year):** $20 \times 180 = \mathbf{3{,}600}$ minutes $= \mathbf{60\text{ hours}}$
   - **365 days (1 year):** $20 \times 365 = \mathbf{7{,}300}$ minutes $\approx \mathbf{121.7\text{ hours}}$!
   Over 121 hours of focused practice in a single year — without ever feeling overwhelmed!

2. **The 1% Daily Compounding Rule (Reinforcing Growth):**
   When today's skill helps you learn *slightly* faster tomorrow (a Reinforcing loop!), even a tiny **+1% gain per day** versus a **-1% slip per day** over 365 days produces mind-blowing math:
   - Getting **1% better every day:** $1.01^{365} \approx \mathbf{37.78}$ (nearly **38 times** stronger in one year!)
   - Slipping **1% worse every day:** $0.99^{365} \approx \mathbf{0.0255}$ (down to under **3%** of where you started!)

> **Try It in `./lab.html`:** Open **[Interactive Lab](./lab.html)** -> **Tab 2: Loops & The Scalding Shower**, choose **Reinforcing Snowball** to watch tiny daily compounding explode over time, then jump to **Tab 6: Archetype & Leverage Detective** to test your everyday-system instincts!

---

> ### Common Trap to Watch Out For: Mistaking "Slowing the Faucet" for "Emptying the Tub"
>
> Look across Models 2, 3, 4, and 5 — the **same exact mental blind spot** shows up in all four!
> - In **Predator-Prey**, Foxes keep rising *even while Rabbits are falling* (until `Fox Births = Fox Deaths`).
> - In **SIR Epidemics**, active cases keep rising *even while daily new cases start slowing down* (until `Infection Rate = Recovery Rate`).
> - In **Climate Science**, atmospheric $\text{CO}_2$ keeps rising *even if emissions are cut in half* (until `Emissions = Natural Absorption`).
>
> Whenever you read a graph or news story, pause and ask: **"Am I looking at a FLOW (speed of change) or a STOCK (total piled up)?"** Getting that one question right puts you ahead of 80% of adults!

---

## 3-Bullet Recap

- **Tiny models, massive power:** Six iconic models — the **MIT Beer Game**, **Predator-Prey**, **SIR Epidemics**, **Bass Diffusion**, the **Climate Bathtub**, and **Personal Energy/Habits** — prove that 2 to 4 stocks and a couple of loops explain huge real-world mysteries.
- **Same structure, different costumes:** Viral flu (`SIR`) and viral video games (`Bass`) share the same `R + B` engine; the Beer Game and the Hotel Shower share the same `B + Delay` wobble; ecosystems and climate obey the exact same bathtub math (`Peak happens where Inflow = Outflow`).
- **You can engineer your own loops:** Mapping your own **Energy-Sleep-Focus** flywheel and feeding skills with tiny daily inflows lets you turn Reinforcing loops into your personal superpower.

**Up next in [Module 09: The Math Behind the Curtain](./09-the-math-behind-the-curtain.md):** Ever wondered how the computer inside [lab.html](./lab.html) actually calculates those smooth curves for Rabbits, Foxes, and SIR epidemics? Get ready for the coolest surprise of the whole course: it all runs on **one 5-word arithmetic recipe** — and because you understand bathtubs, you're about to discover that you *already* understand the core secret of college calculus!

---

[Course Home](./README.md) | [<- Module 07: The 9 Classic System Archetypes & Traps](./07-system-archetypes.md) | [Module 09: The Math Behind the Curtain ->](./09-the-math-behind-the-curtain.md) | [Interactive Lab](./lab.html)
