# Module 05: The 6 Fundamental Modes of Behavior

[← Prev: Module 04 — Time Delays](./04-time-delays.md) | [Course Roadmap](./README.md) | [Interactive Lab](./lab.html) | [Next: Module 06 — Nonlinearity, Tipping Points & Resilience →](./06-nonlinearity-and-tipping-points.md)

**Estimated Read Time:** ~15 minutes

> **Big Idea in One Sentence:** Almost every complex curve in nature, business, and daily life is built from just 6 basic Behavior-Over-Time shapes — and each shape is a fingerprint pointing straight to the feedback loops hiding underneath.

---

## 1. Hook Story: Becoming a Graph Detective

Walk into a hospital emergency room and glance at the glowing green monitor next to a patient's bed. To most people, it's just squiggly lines. To a trained doctor, every spike, flatline, and dip instantly tells a story about what is happening *inside* the patient's body.

Systems dynamists have that exact same superpower — except they use it on **everything**: viral TikToks, wildlife populations, video-game hype, bank accounts, and your own study energy!

Their secret weapon is the **Behavior-Over-Time Graph (BOTG)**: a simple line graph with **Time** on the horizontal axis and a **Stock** (the thing we care about) on the vertical axis.

Remember the **Iceberg Model** from [Module 01](./01-what-is-a-system.md)?
- A single snapshot is an **Event** (*"Whoa, 500 students joined the game today!"*).
- A **Behavior-Over-Time Graph** reveals the **Pattern** (*"It doubled every week, then leveled off!"*).
- And once you recognize the Pattern, you can deduce the hidden **Structure** (the stocks, flows, loops, and delays) creating it!

Ready to earn your Behavior Detective badge, Ryan? Just like red, yellow, and blue mix to make every color in a painting, almost every graph in Systems Dynamics is built from **3 Basic Modes** and **3 Combined Modes** — the **6 Fundamental Modes of Behavior**.

---

## 2. The Basic 3 Modes (The Primary Colors of Behavior)

Every single one of the Basic 3 comes from one simple feedback structure you already mastered in Modules 03 and 04!

### Mode 1: Exponential Growth

- **Hidden Structure:** One dominant **Reinforcing Loop (`R`)**.
- **Signature Shape:** Starts gently, then curves steeper and steeper upward like a hockey stick! The bigger the stock gets, the *faster* it grows.
- **Everyday Examples:** A viral video where every viewer shares it with 2 friends, compound interest in a savings account, or bacteria doubling in a petri dish every 20 minutes.

```mermaid
xychart-beta
    title "Mode 1: Exponential Growth (Dominant R Loop)"
    x-axis ["t0", "t1", "t2", "t3", "t4", "t5", "t6"]
    y-axis "Stock" 0 --> 70
    line [1, 2, 4, 8, 16, 32, 64]
```

### Mode 2: Goal-Seeking (Exponential Approach & Decay)

- **Hidden Structure:** One dominant **Balancing Loop (`B`)** with little or no delay.
- **Signature Shape:** Moves quickly toward a **Target (Goal)** at first when the gap is big, then slows down more and more as the gap shrinks, gliding smoothly onto the goal.
- **Important Detective Clue:** Notice that **exponential decay** (like hot cocoa cooling down to 20°C room temperature, or a shrinking puddle evaporating toward 0 liters) is ALSO **Goal-Seeking**! Its balancing loop is simply seeking a lower goal (like room temperature or zero).
- **Everyday Examples:** A thermostat warming a chilly room, a smartphone battery topping off from 80% to 100%, or hot soup cooling down to room temperature.

```mermaid
xychart-beta
    title "Mode 2: Goal-Seeking (Dominant B Loop, Target = 100)"
    x-axis ["t0", "t1", "t2", "t3", "t4", "t5", "t6"]
    y-axis "Stock" 0 --> 110
    line [0, 50, 75, 87.5, 93.75, 96.88, 98.44]
```

### Mode 3: Oscillation

- **Hidden Structure:** A **Balancing Loop (`B`) + a Significant Time Delay (`//`)**!
- **Signature Shape:** Waves swinging back and forth past the target (damped, sustained, or expanding — just like our scalding hotel shower in [Module 04](./04-time-delays.md)!).
- **Everyday Examples:** The hotel shower temperature, a store over-ordering and under-ordering popular sneakers, or a nervous student alternating between cramming all night and collapsing in exhaustion.

```mermaid
xychart-beta
    title "Mode 3: Oscillation (B Loop + Delay, Target = 40)"
    x-axis ["t0", "t1", "t2", "t3", "t4", "t5", "t6", "t7", "t8"]
    y-axis "Stock" 0 --> 70
    line [20, 32, 56, 52, 28, 30, 48, 46, 34]
```

### Pause & Predict #1

Put on your detective hat! Which of the **Basic 3 Modes** (Exponential Growth, Goal-Seeking, or Oscillation) matches each story below?
1. You leave a cup of 80°C hot chocolate on your desk in a 20°C room; it cools fast at first, then slower and slower until it matches the room.
2. Every student who discovers a funny meme sends it to 3 friends the next day, and those friends each send it to 3 more (assuming millions of people haven't seen it yet).
3. A city takes 4 years to build new apartments whenever rent gets high — so builders finish tons of apartments *after* prices drop, stop building completely, cause a shortage 4 years later, and repeat the wave over and over.

<details>
<summary>Check your prediction</summary>

1. **Goal-Seeking (Mode 2):** A balancing loop pulling the cocoa temperature toward the goal of 20°C (room temperature). Bigger gap = faster cooling; tiny gap = tiny cooling!
2. **Exponential Growth (Mode 1):** A reinforcing loop (`R`) where more meme-knowers create even more meme-sharers.
3. **Oscillation (Mode 3):** A balancing loop (`B`: high rent -> build apartments -> lower rent) paired with a huge **4-year construction delay (`//`)**!

</details>

---

## 3. The Combined 3 Modes (When Loops Team Up — and Fight!)

In real life, nothing grows exponentially forever. Eventually, **something pushes back** — space runs out, customers get saturated, or food gets eaten.

That brings back **Shifting Loop Dominance** from [Module 03](./03-feedback-loops.md): a Reinforcing loop (`R`) drives early growth, and then a Balancing loop (`B`) wakes up and takes over! Depending on **delays** and **whether the limit gets damaged**, that handoff creates the **Combined 3 Modes**.

### Mode 4: S-Shaped Growth (Logistic Growth)

- **Hidden Structure:** **Reinforcing Loop (`R`)** smoothly hands off to a **Balancing Loop (`B`)** via a **fixed Carrying Capacity** (the maximum size the environment can support) — with **no major delay** and **no damage** to the carrying capacity.
- **Signature Shape:** Looks like the letter **S**! Starts with exponential growth (R dominates), passes through an **inflection point** (halfway up, where growth is *fastest*!), then smoothly bends into goal-seeking (B dominates) and levels off right at the carrying capacity.
- **Everyday Examples:** A fun new game spreading across a 100-student grade (eventually everyone already owns it!), yeast growing in a sugar jar until space fills up, or learning a new sport from beginner to your natural skill plateau.

```mermaid
flowchart LR
    Pop["Club Members (Stock)"] -->|"+ (members invite friends)"| New["New Recruits Per Week"]
    New -->|"+ (adds to club)"| Pop
    Pop -->|"- (fewer students left uninvited)"| Free["Remaining Potential Students"]
    Cap["School Carrying Capacity (100)"] -->|"+ (sets maximum pool)"| Free
    Free -->|"+ (easier to find new recruits)"| New
```

Let's verify both loops!
- **Loop R (Word of Mouth):** `Pop -> (+) New -> (+) Pop` -> **0 minuses (even) = Reinforcing (`R`)**.
- **Loop B (Saturation Limit):** `Pop -> (-) Free -> (+) New -> (+) Pop` -> **1 minus (odd) = Balancing (`B`)**.

#### Worked Example A: S-Shaped Growth in the School Minecraft Club

Suppose Ryan starts a Minecraft Club at a school where **Carrying Capacity `K = 100` students** could ever join. You start in Week 0 with **10 members**.

Each week, existing members recruit friends — *except* recruitment slows down as fewer uninvited students remain:
`New Recruits = round(Current Members * Remaining Fraction)`, where `Remaining Fraction = (100 - Current Members) / 100`.

Check every single week's arithmetic:

| Week | Current Members (`N`) | Remaining Fraction `(100 - N)/100` | Exact Product `N * Fraction` | New Recruits (Whole Students) | Next Week's Members | Dominant Loop |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Week 0** | 10 | 0.90 | 9.00 | **+9** | **19** | `R` (accelerating!) |
| **Week 1** | 19 | 0.81 | 15.39 | **+15** | **34** | `R` (faster!) |
| **Week 2** | 34 | 0.66 | 22.44 | **+22** | **56** | `R -> B` handoff |
| **Week 3** | 56 | 0.44 | 24.64 | **+25** | **81** | **Peak growth!** `B` wakes up |
| **Week 4** | 81 | 0.19 | 15.39 | **+15** | **96** | `B` (braking hard!) |
| **Week 5** | 96 | 0.04 | 3.84 | **+4** | **100** | `B` (gliding in) |
| **Week 6** | 100 | 0.00 | 0.00 | **+0** | **100** | Equilibrium at `K = 100` |

Look at the `New Recruits` column: `+9 -> +15 -> +22 -> +25` (accelerating!) ... and right around halfway (`N = 50`), the baton passes smoothly from `R` to `B`, so growth slows `+25 -> +15 -> +4 -> 0` and parks cleanly at `100`!

```mermaid
xychart-beta
    title "Mode 4: S-Shaped Growth (School Minecraft Club, K = 100)"
    x-axis ["W0", "W1", "W2", "W3", "W4", "W5", "W6"]
    y-axis "Club Members" 0 --> 110
    line [10, 19, 34, 56, 81, 96, 100]
```

---

### Mode 5: S-Shaped Growth with Overshoot (and Oscillation)

- **Hidden Structure:** **R loop + B loop + a Time Delay (`//`)** in the balancing loop — **AND the carrying capacity stays healthy (it does NOT get destroyed)**.
- **Signature Shape:** Zooms up like an S-curve, **shoots right past the carrying capacity** because the braking signal arrives late, then wobbles up and down around the limit before settling!
- **Everyday Examples:** A wildly hyped summer camp hires extra counselors *after* registration surges, ends up with too many staff when hype cools, trims back too far, and wobbles around steady attendance; or a deer herd in a hardy forest where food regrows quickly every spring even after one crowded winter.

```mermaid
xychart-beta
    title "Mode 5: S-Shaped Growth with Overshoot (Carrying Capacity = 100)"
    x-axis ["t0", "t1", "t2", "t3", "t4", "t5", "t6", "t7", "t8", "t9"]
    y-axis "Stock" 0 --> 150
    line [10, 24, 58, 112, 138, 118, 86, 94, 104, 100]
```

---

### Mode 6: Overshoot and Collapse

Now brace yourself for the most dramatic — and most dangerous — curve in all of Systems Dynamics.

What happens when a growing stock shoots past its carrying capacity **AND destroys the carrying capacity itself**?

- **Hidden Structure:** **R loop + B loop + an Eroding Carrying Capacity** (a resource stock that shrinks faster than it can regrow, often paired with a delay!).
- **Signature Shape:** Looks like amazing exponential growth at first... climbs WAY past the safe limit... silently drains the foundation underneath it... and then **crashes off a cliff** to near zero (or a permanently tiny fraction of its peak)!

#### Classic Real-World Examples
1. **The Reindeer of St. Matthew Island (1944–1966):** In 1944, 29 reindeer were placed on a remote Alaskan island blanketed in thick **lichen** (a super-slow-growing tundra moss) with zero wolves or hunters. With unlimited food, the herd exploded to **6,000 reindeer by 1963**! But those 6,000 reindeer ate the slow-growing lichen down to bare dirt. When a harsh winter hit in 1963–64, the carrying capacity was *gone* — and the herd collapsed from **6,000 down to 42**!
2. **Overfishing:** Catching cod or tuna faster than baby fish can grow shrinks the *breeding stock*, eventually collapsing the entire fishery.
3. **Academic Burnout:** Pulling 2:00 AM all-nighters lets you cram more homework for a week or two, but quietly drains your **Sleep & Health Stock** until you catch a nasty cold and crash right before final exams!

```mermaid
flowchart LR
    Herd["Reindeer Herd (Stock)"] -->|"+ (more parents)"| Births["Births Per Year"]
    Births -->|"+ (adds to herd)"| Herd
    Herd -->|"+ (more mouths)"| Grazing["Lichen Eaten Per Year"]
    Grazing -->|"- (drains food stock)"| Food["Lichen Food Supply (Eroding Stock)"]
    Food -->|"- (less food, more starvation)"| Deaths["Starvation Deaths Per Year"]
    Deaths -->|"- (drains herd)"| Herd
```

Verify both loops like a pro!
- **Loop R (Population Boom):** `Herd -> (+) Births -> (+) Herd` -> **0 minuses (even) = Reinforcing (`R`)**.
- **Loop B (Food Crash):** `Herd -> (+) Grazing -> (-) Food -> (-) Deaths -> (-) Herd` -> **3 minuses (odd) = Balancing (`B`)**. Because `Food` is an *eroding stock* that takes years to regrow, `B` doesn't gently brake the herd — it slams into zero food and collapses the herd!

#### Worked Example B: Reindeer & Lichen Island (Exact Arithmetic!)

Let's simulate a mini St. Matthew Island!
- **Starting Lichen Stock:** `1,000` units. Lichen regrows slowly at **`+20` units/year**.
- **Starting Reindeer Herd:** `50` reindeer. Each reindeer tries to eat **`1` unit of lichen per year**.
- **End-of-Year Lichen Formula:** `End Lichen = max(0, Start Lichen + 20 - Reindeer)`.
- **Herd Survival Rule (going into winter):**
  - **Plenty of food** (`End Lichen >= 200`): Herd **doubles** (`End Reindeer = 2 * Start Reindeer`).
  - **Scarce food** (`1 to 199`): Herd **halves** (`End Reindeer = Start Reindeer / 2`).
  - **Starvation** (`End Lichen = 0`): **90% starve** (`End Reindeer = Start Reindeer / 10`).

Watch the disaster unfold year by year!

| Year | Start Reindeer | Start Lichen | Lichen Demanded | Regrowth | End Lichen | Food Status | End Reindeer |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| **Year 0** | 50 | 1,000 | 50 | +20 | **970** | Plenty (`>= 200`): doubles | **100** |
| **Year 1** | 100 | 970 | 100 | +20 | **890** | Plenty (`>= 200`): doubles | **200** |
| **Year 2** | 200 | 890 | 200 | +20 | **710** | Plenty (`>= 200`): doubles | **400** |
| **Year 3** | 400 | 710 | 400 | +20 | **330** | Plenty (`>= 200`): doubles | **800** |
| **Year 4** | **800** | 330 | 800 | +20 | **0** | Starvation (`0`): 90% starve! | **80** |
| **Year 5** | 80 | 0 | 80 | +20 | **0** | Starvation (`0`): 90% starve! | **8** |
| **Year 6** | 8 | 0 | 8 | +20 | **12** | Scarce (`1-199`): halves | **4** |

```mermaid
xychart-beta
    title "Mode 6: Overshoot and Collapse (Reindeer Herd Over Time)"
    x-axis ["Y0", "Y1", "Y2", "Y3", "Y4", "Y5", "Y6", "Y7"]
    y-axis "Reindeer Herd" 0 --> 850
    line [50, 100, 200, 400, 800, 80, 8, 4]
```

*(Note: Plot shows the herd size entering each year, with Y7 showing the End-of-Year-6 herd of 4 reindeer!)*

### Pause & Predict #2

Look closely at **Year 3** in the Reindeer table above (`Start Reindeer = 400`, `End Lichen = 330`).

1. At the end of Year 3, the herd hits its highest point EVER (**800 reindeer**). If someone only looked at the Reindeer graph from Year 0 to Year 3, would they realize disaster is 12 months away?
2. Why did the herd crash **twice** (800 -> 80 in Year 4, and 80 -> 8 in Year 5)?

<details>
<summary>Check your prediction</summary>

1. **No!** From Year 0 to Year 3, the Reindeer graph looks like pure, glorious **Exponential Growth** (`50 -> 100 -> 200 -> 400 -> 800`). The danger was completely invisible unless you also watched the **hidden Eroding Stock** (Lichen dropping `1,000 -> 970 -> 890 -> 710 -> 330`)!
2. **Why the double crash happened:** Even after 90% starved down to `80` reindeer in Year 4, those remaining `80` reindeer STILL needed `80` units of lichen — which was **four times higher** than the island's `+20` yearly regrowth! Lichen stayed pinned at `0` for another whole winter until the herd dropped below `20`!

</details>

---

## 4. Bonus Modes: Equilibrium, Limit Cycles & Deterministic Chaos!

Besides the 6 Fundamental Modes, three bonus patterns show up in awesome real-world systems — and they are way cooler (and easier to understand!) than their fancy names sound:

### 1. Stagnation / Dynamic Equilibrium (The Flat Line)
A completely flat horizontal line! Remember [Module 02](./02-stocks-and-flows.md): flat does **not** mean "frozen" or "dead." It means **Inflow = Outflow**, so the stock stays steady even while stuff is constantly flowing through it.

### 2. Limit Cycles (The Forever Orbit)
Some systems lock into a smooth, repeating wave that **neither dies out nor explodes** — like your beating heart, the changing seasons, or **Predator-Prey cycles** (more rabbits -> more foxes -> fewer rabbits -> fewer foxes -> more rabbits again!). We'll explore Rabbits & Foxes in depth in [Module 08](./08-famous-real-world-models.md) — and you can play with them right now in [the Interactive Lab](./lab.html) Tab 3!

### 3. Deterministic Chaos (The Butterfly Effect!)
When people hear the word **"chaos,"** they picture random dice rolls or total lawlessness.

In Systems Dynamics, **Deterministic Chaos** is the exact opposite of random!
- **Deterministic** means 100% controlled by a tiny, strict, exact rule — zero randomness, zero dice!
- Yet if you run the *exact same rule* from two starting points that are almost identical, tiny differences get stretched apart every step until the two futures look completely unrelated!

Meteorologist Edward Lorenz discovered this in 1961 while simulating weather — scientists call it **Sensitivity to Initial Conditions**, and everyone else calls it the **Butterfly Effect** (the playful idea that a butterfly flapping its wings in Brazil could nudge air currents just enough to shift where a storm forms weeks later).

Want to see Chaos born out of our very own **S-curve rule**? Look at the famous **Logistic Map** — it's literally the S-curve formula turned up way too aggressively (`r = 4.0`):

`Next = 4.0 * Current * (1 - Current)`

Watch **World A** (starting at `0.4000`) and **World B** (starting at `0.4010` — only **one-thousandth** higher!) follow the **exact same formula**:

| Step | World A (starts `0.4000`) | World B (starts `0.4010`) | Gap Between Worlds |
| :---: | :---: | :---: | :---: |
| **Step 0** | 0.4000 | 0.4010 | `0.0010` *(almost twins!)* |
| **Step 1** | 0.9600 | 0.9608 | `0.0008` |
| **Step 2** | 0.1536 | 0.1507 | `0.0029` |
| **Step 3** | 0.5200 | 0.5119 | `0.0082` |
| **Step 8** | 0.3577 | 0.1375 | `0.2202` *(drifting apart!)* |
| **Step 10** | **0.2979** | **0.9974** | **`0.6995`** *(opposite worlds!)* |
| **Step 11** | **0.8366** | **0.0105** | **`0.8260`** *(total divergence!)* |

*(Values are computed with exact arithmetic and displayed rounded to 4 decimal places.)*

Isn't that mind-blowing?! No coin flips, no mystery monsters — just a 1-line equation where a `0.001` nudge turns `0.2979` into `0.9974` ten steps later! That is why weather forecasters can predict rain tomorrow very accurately, yet nobody can tell you if it will rain at 3:00 PM on your birthday next year.

### Pause & Predict #3

True or False: *"A chaotic system (like Earth's weather) is impossible to predict far into the future because the laws of physics randomly change from day to day."*

<details>
<summary>Check your prediction</summary>

**False!** In **Deterministic Chaos**, the rules never change and nothing is random. Long-term prediction fails because of **Sensitivity to Initial Conditions**: we can never measure today's temperature, wind, and humidity down to the 100th decimal place — and tiny measurement errors magnify wildly over time!

</details>

---

## 5. The Behavior Detective Table

Bookmark this table, Ryan! Whenever you spot a graph in science class, the news, or a video game, match its shape here to unmask the hidden system underneath:

| Mode | Graph Shape (BOTG) | Hidden Feedback Structure | Classic Real-World Clues |
| :--- | :--- | :--- | :--- |
| **1. Exponential Growth** | Hockey stick curving steeper and steeper up | Dominant **Reinforcing Loop (`R`)** | Viral videos, compound interest, bacteria doubling |
| **2. Goal-Seeking** | Fast start, smoothly flattens onto a target (up *or* down) | Dominant **Balancing Loop (`B`)** (no big delay) | Thermostat warming a room, cocoa cooling, battery topping off |
| **3. Oscillation** | Waves swinging above and below a target | **Balancing Loop (`B`) + Time Delay (`//`)** | Hotel shower, supply chain swings, construction booms & busts |
| **4. S-Shaped Growth** | Curves up fast, hits halfway inflection, smoothly flattens at limit | **`R` hands off to `B`** via a **fixed, undamaged carrying capacity** | New game spreading at school, yeast in a jar, learning curves |
| **5. S-Shaped Growth with Overshoot** | Shoots *past* limit, then wobbles down to settle at limit | **`R` + `B` + Time Delay (`//`)** (carrying capacity stays intact) | Overbuilt housing market, resilient wildlife herd with birth lag |
| **6. Overshoot and Collapse** | Rockets past limit, then plunges off a cliff | **`R` + `B` + Eroding Carrying Capacity** (often + delay) | St. Matthew Island reindeer, overfishing, student burnout |
| **Bonus: Equilibrium** | Flat horizontal line | `Inflow = Outflow` (balanced flows) | Steady water level in a sink with open faucet & open drain |
| **Bonus: Limit Cycle** | Endless smooth repeating waves | Coupled feedback loops (e.g., two interacting stocks) | Heartbeat, Predator-Prey (Rabbits & Foxes) |
| **Bonus: Deterministic Chaos** | Wild jagged swings that never repeat exactly | Nonlinear feedback with extreme sensitivity to starting point | Weather patterns, Logistic Map at high growth rate (`r = 4`) |

---

## 6. Try It Yourself in the Interactive Lab!

Now let's generate all 6 modes live with your own hands!

Open [the Interactive Lab](./lab.html):
1. Visit **Tab 2: Loops & The Scalding Shower** to compare **Mode 1 (Reinforcing Snowball)**, **Mode 2 (Thermostat Goal-Seeking)**, and **Mode 3 (Hotel Shower Oscillation)** back-to-back.
2. Visit **Tab 3: Ecosystems & Collapse** and explore **Carrying Capacity & Overshoot-Collapse**:
   - Start with fast resource regeneration and zero delay -> watch a textbook **Mode 4 (S-Curve)**!
   - Add a **Delay** while keeping regeneration high -> watch **Mode 5 (Overshoot & Wobble)**!
   - Lower the **Resource Regeneration Rate** (just like St. Matthew Island's slow-growing lichen!) -> watch **Mode 6 (Overshoot & Collapse)** happen right before your eyes!
3. Switch Tab 3 to **Predator-Prey (Rabbits & Foxes)** to watch a real **Limit Cycle** — and toggle the Phase-Portrait view to see the repeating oval loop!

---

> ### Common Trap to Watch Out For
> **"It's been shooting straight up for 5 years — it'll keep shooting up forever!"**
>
> Here is the sneakiest optical illusion in Systems Dynamics: the **first half** of Mode 1 (Exponential Growth), Mode 4 (S-Curve), Mode 5 (Overshoot), and Mode 6 (Overshoot & Collapse) ALL look **identical**!
>
> Looking *only* at the rising stock cannot tell you whether you are heading for a soft S-curve landing or a St. Matthew Island cliff. A real Systems Detective always asks: **"What hidden carrying capacity is supporting this growth — and is that stock staying healthy or silently draining?"**

---

## 7. 3-Bullet Recap & What's Next

- **The Basic 3 Modes are the building blocks:** Exponential Growth comes from `R`, Goal-Seeking (including smooth decay toward a target) comes from `B`, and Oscillation comes from `B + Delay`.
- **The Combined 3 Modes reveal what happens when growth meets a limit:** Smooth handoff gives **S-Shaped Growth**; adding a delay gives **Overshoot & Oscillation**; letting growth *erode* the carrying capacity causes **Overshoot & Collapse**.
- **Simple rules can create wild beauty:** Even tiny, 100% deterministic equations can produce repeating **Limit Cycles** or **Deterministic Chaos** (the Butterfly Effect) without a single drop of randomness.

**Coming up next:** Wait a second — how does a balancing loop stay asleep while a stock is small, and then *suddenly* wake up and grab the steering wheel near a limit? And why can one tiny extra push sometimes flip an entire lake or climate system past a point of no return? Jump into [Module 06: Nonlinearity, Tipping Points & Resilience](./06-nonlinearity-and-tipping-points.md) to find out!
