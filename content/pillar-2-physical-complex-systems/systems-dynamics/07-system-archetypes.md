[Course Home](./README.md) | [<- Module 06: Nonlinearity & Tipping Points](./06-nonlinearity-and-tipping-points.md) | [Module 08: Famous Real-World Models ->](./08-famous-real-world-models.md) | [Interactive Lab](./lab.html)

# Module 07: The 9 Classic System Archetypes & Traps

> **Big Idea in One Sentence:** Totally different real-world problems — from laggy game servers and energy-drink habits to traffic jams and ocean overfishing — are secretly built from the same **9 reusable feedback traps**, and once you learn to spot their shapes, you already know how to escape them.

**Estimated read time:** ~18 minutes | **Prerequisite:** [Module 03: Feedback Loops](./03-feedback-loops.md), [Module 04: Time Delays](./04-time-delays.md), and [Module 06: Nonlinearity & Tipping Points](./06-nonlinearity-and-tipping-points.md)

---

## Why Does the Same Drama Keep Happening in Different Disguises?

Ryan, have you ever noticed that a weird kind of déjà vu pops up in everyday life?

- A brand-new indie game explodes across your whole school in a week... and then the servers melt, players quit, and nobody plays it a month later.
- You stay up late playing, drink an energy drink the next afternoon to survive homework, can't fall asleep *that* night either, and somehow end up needing *two* energy drinks the day after.
- Two tables in the school cafeteria keep talking slightly louder to hear each other until the entire lunchroom sounds like a jet engine.

On the surface, those three stories have nothing in common. One is about computer servers, one is about caffeine and sleep, and one is about lunchroom noise.

Yet if you put on your **System Dynamics X-ray glasses**, you discover something wild: complex systems recycle the exact same handful of feedback blueprints over and over again.

In the 1990s, MIT systems thinker **Peter Senge** (in his famous book *The Fifth Discipline*) named these recurring blueprints **System Archetypes** — from the Greek word for "original pattern." Around the same time, legendary environmental scientist and system modeler **Donella Meadows** (in *Thinking in Systems*) called them **System Traps** — because when smart, well-meaning people wander into one, the *structure of the loops* pulls them into making the problem worse, even while everyone is trying their best!

Think of archetypes like **chess traps** or **video game boss patterns**. The first time a boss hits you with a hidden combo, you get wrecked. Once you recognize the attack pattern, you can dodge it in 2 seconds flat.

Below are the **9 classic System Archetypes**. For every single one, you'll get:
1. A **Plain-English Nickname** you'll never forget
2. A **Junior-High Example** + a **Real-World Example**
3. A **Causal Loop Diagram (CLD)** (remember our rule from Module 03: count the `-` signs around a loop — **even = Reinforcing `R`**, **odd = Balancing `B`**!)
4. Its **Signature Graph & Early Warning Signs**
5. **How to Escape the Trap**

Let's unlock all 9.

---

## Archetype 1: Limits to Growth

**Plain-English Nickname:** *"The Invisible Ceiling"*

### How It Works
Something starts growing like crazy thanks to a **Reinforcing loop (`R`)**. Everything looks amazing — until the growing thing bumps into a hidden limit (space, time, money, server capacity, or energy). That limit wakes up a **Balancing loop (`B`)** that slows growth down, freezes it, or even pushes it backward.

### Examples
- **Junior-High Example:** You start a cool coding/gaming YouTube channel. Every fun video brings new subscribers, who share it with friends (`R`). Soon you're growing fast — until homework, sports, and editing time hit a brick wall (`B`). You rush your videos, quality dips, and growth suddenly stalls.
- **Real-World Example:** A surprise hit multiplayer game explodes via streamers and word-of-mouth (`R`), until player numbers smash into the studio's fixed **server capacity**. Game lag skyrockets, frustrated players uninstall, and active players plateau or crash (`B`).

### Causal Loop Diagram

```mermaid
flowchart LR
    A["Active Players"] -->|"+ (same)"| B["Word-of-Mouth Invites"]
    B -->|"+ (same, closes R1)"| A
    A -->|"+ (same)"| C["Server Load"]
    C -->|"+ (same)"| D["Game Lag"]
    D -->|"- (opposite, closes B1)"| A
    E["Server Capacity (Limit)"] -->|"- (opposite)"| D
```

**Loop check:**
- **Loop `R1` (Growth Engine):** `Active Players -> Word-of-Mouth Invites -> Active Players` has **0 minuses (even) -> Reinforcing (`R`)**.
- **Loop `B1` (Limiting Brake):** `Active Players -> Server Load -> Game Lag -> Active Players` has **1 minus (odd) -> Balancing (`B`)**.

### Signature Graph & Early Warning Signs

```text
Active
Players
  ^            ___________  <-- hits invisible ceiling (B1 takes over)
  |          /
  |        /   <-- fast takeoff (R1 dominates)
  |      /
  |____/______________________> Time
```

**Early warning signs:**
- *"Why did what used to work so well suddenly stop working?"*
- You keep working twice as hard on the growth engine (advertising, posting more) and get barely any extra result.

### How to Escape the Trap
**Stop pushing harder on the growth loop (`R1`).** Promoting a lagging game harder just makes the lag worse! Instead, find the **limiting condition** in `B1` (here, `Server Capacity`) and expand or redesign it *before* growth hits the wall.

---

## Archetype 2: Shifting the Burden (and Addiction)

**Plain-English Nickname:** *"The Band-Aid Addiction"*

### How It Works
A problem symptom shows up, and you have two choices:
1. A fast **Symptomatic Quick Fix (`B1`)** that hides the pain *right now*.
2. A slower **Fundamental Solution (`B2`)** that fixes the real root cause after a time delay (`||`).

The trap snaps shut when the quick fix triggers a hidden **Reinforcing Side-Effect Loop (`R1`)** that *weakens* your ability to use the fundamental solution. Over time, you become dependent on stronger and stronger doses of the quick fix — which is why Meadows also calls this trap **Addiction**.

### Examples
- **Junior-High Example:** You feel exhausted during 3rd-period science (`Symptom`). Quick fix (`B1`): slam a sugary energy drink after school — instant buzz! Fundamental solution (`B2`): protect a consistent 9-hour sleep schedule. Side effect (`R1`): caffeine wrecks your natural sleep quality that night, so you wake up *even more* tired tomorrow and reach for another energy drink!
- **Real-World Example:** Farms spraying heavy chemical pesticides (`B1`) instead of building healthy soil and supporting natural predator bugs like ladybugs (`B2`). The spray kills the pests fast — *and* wipes out the helpful predator bugs (`R1`). With no natural predators left, surviving pests bounce back stronger, locking the farm into buying ever heavier chemical sprays.

### Causal Loop Diagram

```mermaid
flowchart LR
    P["Daytime Tiredness (Symptom)"] -->|"+ (same)"| Q["Energy Drinks (Quick Fix)"]
    Q -->|"- (opposite, closes B1)"| P
    P -->|"+ (same)"| F["Consistent 9-Hour Sleep (Fundamental Fix)"]
    F -->|"- (opposite, delayed, closes B2)"| P
    Q -->|"- (opposite)"| S["Natural Sleep Quality (Side Effect)"]
    S -->|"+ (same, R1 addiction)"| F
```

**Loop check:**
- **Loop `B1` (Quick Fix):** `Tiredness -> Energy Drinks -> Tiredness` has **1 minus (odd) -> Balancing (`B`)**.
- **Loop `B2` (Fundamental Solution):** `Tiredness -> Consistent 9-Hour Sleep -> Tiredness` has **1 minus (odd) -> Balancing (`B`)**, but slower because of the delay (`||`).
- **Loop `R1` (Addiction Side Effect):** `Tiredness (+) -> Energy Drinks (-) -> Natural Sleep Quality (+) -> Consistent 9-Hour Sleep (-) -> Tiredness` has **2 minuses (even) -> Reinforcing (`R`)**! Every trip around `R1` weakens real sleep and cranks up tiredness.

### Signature Graph & Early Warning Signs

```text
Quick Fix Use (Energy Drinks)
  ^                     ___/
  |               ___/
  |         ___/
  |___/                        <-- creeping higher and higher
  +----------------------------> Time

Natural Ability (Real Sleep Quality)
  ^  ____
  |      \___
  |          \___              <-- quietly eroding downward
  |              \___
  +----------------------------> Time
```

**Early warning signs:**
- You need bigger and bigger "doses" of the quick fix just to feel normal.
- Saying *"Just this once to get through today!"* — every single week.

### How to Escape the Trap
1. **Treat the quick fix as a temporary cast, never a lifestyle.** Use it *only* to buy breathing room while you deliberately rebuild the fundamental solution (`B2`).
2. **Expect a temporary "worse before better" dip.** Because `B2` has a delay, quitting energy drinks makes you feel groggy for 2-3 days *before* your natural sleep rebounds. Don't panic during the dip!

---

## Archetype 3: Fixes That Fail (Unintended Consequences)

**Plain-English Nickname:** *"The Boomerang Fix"*

### How It Works
A problem hurts, so you apply a fast fix (`B1`) that genuinely works in the short run. Everyone celebrates! Then, after a **time delay (`||`)**, that very fix triggers an **unintended consequence (`R1`)** that boomerangs back and makes the *original problem* even worse than before — tempting you to apply the same broken fix *again*.

### Examples
- **Junior-High Example:** You fall behind in math, so you pull an all-nighter cramming for Friday's test (`B1`). You scrape by with a B! *Unintended consequence (`R1`):* You sleepwalk through Monday's brand-new lesson, fall *twice* as far behind, and end up cramming even harder next week.
- **Real-World Example:** Widening a jammed highway to fix traffic! Adding two extra lanes speeds up traffic for a few months (`B1`). *Unintended consequence (`R1`):* Driving suddenly looks faster, so thousands more commuters switch from trains to cars and buy homes farther out (urban planners call this **induced demand**). Two years later, the wider highway is *even more jammed* than before!

### Causal Loop Diagram

```mermaid
flowchart LR
    P["Traffic Congestion (Problem)"] -->|"+ (same)"| F["Add Highway Lanes (Quick Fix)"]
    F -->|"- (opposite, closes B1)"| P
    F -->|"+ (same, delayed)"| U["Extra Drivers Choosing Highway (Unintended Consequence)"]
    U -->|"+ (same, closes R1)"| P
```

**Loop check:**
- **Loop `B1` (Short-Term Relief):** `Traffic Congestion (+) -> Add Highway Lanes (-) -> Traffic Congestion` has **1 minus (odd) -> Balancing (`B`)**.
- **Loop `R1` (Delayed Boomerang):** `Traffic Congestion (+) -> Add Highway Lanes (+) -> Extra Drivers (+) -> Traffic Congestion` has **0 minuses (even) -> Reinforcing (`R`)**!

### Signature Graph & Early Warning Signs

```text
Problem
Severity
  ^                          /\
  |                   /\    /  \
  |           /\     /  \  /
  |    /\    /  \___/    \/   <-- dips briefly, then rebounds WORSE
  |___/  \__/
  +-------------------------------> Time
```

**Early warning signs:**
- *"Hey, it worked great at first... why is this exact problem back and even bigger?!"*
- A bumpy sawtooth graph where each brief dip is followed by a higher spike.

### How to Escape the Trap
Before pulling the lever on a quick fix, ask: **"And then what happens 6 weeks or 2 years later?"** Either redesign the solution to fix the root cause (for traffic: fast trains, buses, and bike lanes instead of endless extra car lanes), or pair the fix with a safeguard that blocks the boomerang loop.

---

### Pause & Predict #1: Spot the Difference!

Suppose a school notices students are forgetting their locker combinations, so the principal prints every student's combination on a giant poster in the hallway. Forgotten-combination visits to the office drop to zero on Day 1! Two weeks later, backpack thefts skyrocket because anyone can read anyone's combo, so the principal starts issuing extra padlocks — which students promptly forget the keys to, creating *more* office visits than before.

Which archetype is this, and why?

<details>
<summary>Check your prediction</summary>

This is **Fixes That Fail ("The Boomerang Fix")**!

- **Short-term Balancing loop (`B1`):** Office visits drop right away because the poster solves the immediate symptom.
- **Delayed Reinforcing boomerang (`R1`):** The fix creates a huge unintended consequence (zero lock privacy -> thefts -> extra padlocks with lost keys), which boomerangs right back to create *even more* lock trouble at the office!

*(Bonus distinction: It would be **Shifting the Burden** if the principal's quick fix specifically eroded students' long-term memory skills while ignoring a healthy fundamental solution like letting students pick memorable 3-word combos. Notice how the two traps are close cousins — we'll compare them side-by-side in our Common Trap box below!)*

</details>

---

## Archetype 4: Tragedy of the Commons

**Plain-English Nickname:** *"The Shared Pond Trap"*

### How It Works
Several people share one **limited common resource** — a lake of fish, clean air, school Wi-Fi bandwidth, or a shared snack bowl. Every individual has a **Reinforcing loop (`R`)**: taking a little bit *more* gives 100% of the extra benefit directly to *you*, while the damage to the shared pool is split across *everyone*. Because every rational player makes that exact same choice, total usage blows past the resource's natural regrowth rate, waking up the shared **Balancing crash loops (`B`)** until the resource collapses and **everyone loses**.

### Examples
- **Junior-High Example:** Your school's shared hallway Wi-Fi. If *you* secretly stream 4K gaming videos during study hall, your entertainment jumps while the Wi-Fi barely slows down (`R1`). Another student does the exact same thing (`R2`). When 200 students stream at once, total bandwidth hits the roof, Wi-Fi crawls to 0.1 Mbps, and *nobody* can even submit their homework (`B1`, `B2`).
- **Real-World Example:** **Ocean Overfishing** (such as the famous 1992 collapse of the Atlantic cod fishery off Newfoundland, Canada). Every fishing boat earns more money by catching extra fish today (`R`), while sharing the hidden cost of fewer fish left to reproduce tomorrow. Eventually the cod stock crashed by over 95%, wiping out tens of thousands of jobs.

### Causal Loop Diagram

```mermaid
flowchart TD
    AA["Boat A Fishing Effort"] -->|"+ (same)"| AG["Boat A Profit"]
    AG -->|"+ (same, closes R1)"| AA
    BA["Boat B Fishing Effort"] -->|"+ (same)"| BG["Boat B Profit"]
    BG -->|"+ (same, closes R2)"| BA
    AA -->|"+ (same)"| TU["Total Fish Caught by Everyone"]
    BA -->|"+ (same)"| TU
    TU -->|"- (opposite, delayed)"| FL["Remaining Fish Population (Commons)"]
    FL -->|"+ (same, closes B1)"| AG
    FL -->|"+ (same, closes B2)"| BG
```

**Loop check:**
- **Loop `R1` (Boat A's Gain):** `Boat A Effort (+) -> Boat A Profit (+) -> Boat A Effort` has **0 minuses (even) -> Reinforcing (`R`)**.
- **Loop `R2` (Boat B's Gain):** `Boat B Effort (+) -> Boat B Profit (+) -> Boat B Effort` has **0 minuses (even) -> Reinforcing (`R`)**.
- **Loop `B1` (Shared Crash on A):** `Boat A Effort (+) -> Total Fish Caught (-) -> Remaining Fish (+) -> Boat A Profit (+) -> Boat A Effort` has **1 minus (odd) -> Balancing (`B`)**.
- **Loop `B2` (Shared Crash on B):** `Boat B Effort (+) -> Total Fish Caught (-) -> Remaining Fish (+) -> Boat B Profit (+) -> Boat B Effort` has **1 minus (odd) -> Balancing (`B`)**.

### Worked Numerical Example: How 4 Rational Fishers Empty a 100-Fish Lake

Let's test this with exact bathtub math! Suppose a shared lake starts with **100 fish** and **4 fishers**:
- As long as the lake has **at least 40 fish**, healthy parent fish produce a steady natural regrowth (inflow) of **12 fish/week**.
- If the lake drops **below 40 fish** (a tipping point from Module 06!), fewer parents are left, so natural regrowth cuts in half to **6 fish/week**.

**Plan 1 (Cooperation):** Every fisher agrees to catch **3 fish/week**.
- Total Outflow = $4 \times 3 = 12$ fish/week. Inflow = $12$ fish/week.
- Net Flow = $12 - 12 = 0$. The lake stays healthy at **100 fish forever!**

**Plan 2 (The Tragedy):** Each fisher thinks, *"I'll grab 5 fish instead of 3 — 2 extra fish is tiny in a 100-fish lake!"* All 4 fishers catch **5 fish/week**, so Total Outflow = $4 \times 5 = 20$ fish/week. Watch what happens:

| Week | Start Stock | Natural Regrowth (Inflow) | Total Catch (Outflow) | Net Flow | End Stock | What's Happening? |
|---:|---:|---:|---:|---:|---:|---|
| 1 | 100 | +12 | -20 | -8 | **92** | Still looks full! Everyone feels richer. |
| 2 | 92 | +12 | -20 | -8 | **84** | Slow drain continues. |
| 3 | 84 | +12 | -20 | -8 | **76** | Still plenty of fish to catch. |
| 4 | 76 | +12 | -20 | -8 | **68** | Nobody notices the danger yet. |
| 5 | 68 | +12 | -20 | -8 | **60** | Halfway toward the cliff. |
| 6 | 60 | +12 | -20 | -8 | **52** | Getting noticeably harder to fish. |
| 7 | 52 | +12 | -20 | -8 | **44** | Almost at the tipping point! |
| 8 | 44 | +12 | -20 | -8 | **36** | **Crossed below 40 fish!** Regrowth will now halve. |
| 9 | 36 | +6 | -20 | -14 | **22** | Collapse accelerates (net drain jumps to -14!). |
| 10 | 22 | +6 | -20 | -14 | **8** | Lake is nearly empty. |
| 11 | 8 | +6 | -14* | -8 | **0** | **Total Collapse!** (*Only 14 fish left to catch.) |

Look at Weeks 1 through 7: every fisher got 5 fish every week and thought *"See? Everything is totally fine!"* Then, just 3 weeks after crossing the 40-fish tipping point, the entire lake went to **zero**. Nobody was evil — the **system structure** rewarded grabbing extra fish and hid the shared damage until it was too late.

### Signature Graph & Early Warning Signs

```text
Individual Catch / Shared Resource
  ^  Resource Stock (Fish)
  |  \_________
  |            \___
  |  Total Effort  \__
  |       _____/\     \  <-- effort peaks right before crash!
  |  ____/       \_____\____
  +----------------------------> Time
```

**Early warning signs:**
- *"If I don't take it, someone else will!"*
- Everyone is working harder and harder to extract smaller and smaller rewards from a shared pool.

### How to Escape the Trap
Donella Meadows and Nobel Prize-winning economist **Elinor Ostrom** showed three real-world ways out:
1. **Make the shared feedback visible:** Put a live dashboard on the wall (or fish counter on the dock) so everyone sees the resource stock dropping in real time.
2. **Mutual rules & fair quotas:** Agree together on a clear limit (like **3 fish/week per boat**) with transparent monitoring and fair consequences for cheating.
3. **Assign clear stewardship:** Where practical, give each person care over their own patch so whoever damages it feels the cost directly.

---

## Archetype 5: Escalation (Arms Race)

**Plain-English Nickname:** *"The One-Up Spiral"*

### How It Works
Two sides measure their safety or success by comparing themselves *against the other side*. Side A uses a **Balancing loop (`B1`)** to avoid falling behind; Side B uses a **Balancing loop (`B2`)** to avoid falling behind. Neither side thinks they are being aggressive — each feels like they're *"just keeping up!"* Yet lock `B1` and `B2` together, and they form a giant figure-8 **Reinforcing Spiral (`R1`)** that rockets both sides into exhaustion or disaster!

### Examples
- **Junior-High Example:** The **Cafeteria Volume War**. Table A talks slightly louder so they can hear each other over Table B (`B1`). That drowns out Table B, so Table B talks even louder (`B2`). Ten minutes later, both tables are yelling at full volume with sore throats — and neither table can hear any better than when everyone was whispering!
- **Real-World Example:** The **Cold War Nuclear Arms Race** (the U.S. and Soviet Union built over 60,000 nuclear weapons combined just trying to stay slightly ahead of each other), or **airline price wars** where two competing airlines slash ticket prices over and over until both go bankrupt.

### Causal Loop Diagram

```mermaid
flowchart LR
    TA["Table A Feels Drowned Out"] -->|"+ (same)"| VA["Table A Volume"]
    VA -->|"- (opposite, closes B1)"| TA
    VA -->|"+ (same)"| TB["Table B Feels Drowned Out"]
    TB -->|"+ (same)"| VB["Table B Volume"]
    VB -->|"- (opposite, closes B2)"| TB
    VB -->|"+ (same, closes R1 spiral)"| TA
```

**Loop check (watch this awesome magic trick!):**
- **Loop `B1` (Table A's self-defense):** `Table A Feels Drowned Out (+) -> Table A Volume (-) -> Table A Feels Drowned Out` has **1 minus (odd) -> Balancing (`B`)**.
- **Loop `B2` (Table B's self-defense):** `Table B Feels Drowned Out (+) -> Table B Volume (-) -> Table B Feels Drowned Out` has **1 minus (odd) -> Balancing (`B`)**.
- **Outer Loop `R1` (The Escalation Spiral):** `Table A Volume (+) -> Table B Feels Drowned Out (+) -> Table B Volume (+) -> Table A Feels Drowned Out (+) -> Table A Volume` has **0 minuses (even) -> Reinforcing (`R`)**! Two "defensive" balancing loops locked together create one runaway reinforcing monster!

### Signature Graph & Early Warning Signs

```text
Volume / Weapons / Spending
  ^                      /  <-- Side A & Side B racing skyward together
  |                   / /
  |               / /
  |           / /
  |       / /
  |___/ /____________________> Time
```

**Early warning signs:**
- *"We wouldn't have to do this if THEY didn't keep pushing first!"*
- Both sides are spending more and more energy just to stay in the exact same relative position.

### How to Escape the Trap
1. **Unilateral de-escalation:** One side courageously refuses to retaliate (or deliberately lowers its volume first) to prove the spiral can run *downward* too.
2. **Negotiated mutual limits:** Both sides agree to a verifiable shared cap (a lunchroom quiet agreement, a sports salary cap, or an international arms treaty).

---

## Archetype 6: Success to the Successful (Matthew Effect / Winner-Take-All)

**Plain-English Nickname:** *"The Snowball Trophy"*

### How It Works
Two players, projects, or teams compete for **one limited pool of resources** (coaching, funding, attention, or screen time). Whoever scores a tiny lucky advantage at the start gets a slightly larger slice of the resource. Extra resources make them succeed even more (`R1`), which earns them an *even bigger* slice — starving the other side (`R2` running in reverse!) until the winner takes almost everything. Sociologists also call this the **Matthew Effect** (*"the rich get richer"*).

### Examples
- **Junior-High Example:** **Middle-School Basketball Playing Time.** Alex and Blake arrive at 7th-grade tryouts with equal skill, except Alex happened to have a growth spurt two months earlier. The coach gives Alex **30 minutes per game** and Blake **10 minutes per game**. Over a 20-game season, Alex gets $30 \times 20 = \mathbf{600}$ **minutes (10 full hours)** of real-game practice, while Blake gets only $10 \times 20 = \mathbf{200}$ **minutes (3.3 hours)**. By 8th grade, Alex is 3 times more experienced — not because Alex started with 3× the talent, but because the **system compounded a tiny early head start**!
- **Real-World Example:** Playing **Monopoly** (one lucky roll lands you on good properties -> rent pours in -> you buy hotels -> everyone else goes bankrupt), OR social media recommendation algorithms sending millions of views to videos that already got a lucky early burst of clicks while equally great small channels get 15 views.

### Causal Loop Diagram

```mermaid
flowchart LR
    AS["Success of A"] -->|"+ (same)"| AL["Share of Fixed Resources Given to A (vs B)"]
    AL -->|"+ (same)"| AR["Resources & Practice for A"]
    AR -->|"+ (same, closes R1)"| AS
    BS["Success of B"] -->|"- (opposite)"| AL
    AL -->|"- (opposite)"| BR["Resources & Practice for B"]
    BR -->|"+ (same, closes R2)"| BS
```

**Loop check:**
- **Loop `R1` (A's Snowball):** `Success of A (+) -> Share to A (+) -> Resources for A (+) -> Success of A` has **0 minuses (even) -> Reinforcing (`R`)**.
- **Loop `R2` (B's Snowball / Starvation Loop):** `Success of B (-) -> Share to A (-) -> Resources for B (+) -> Success of B` has **2 minuses (even) -> Reinforcing (`R`)**! Notice that when A pulls ahead, `Share to A` rises, which pushes `Resources for B` DOWN, which pushes `Success of B` DOWN, which pushes `Share to A` UP even more!

### Signature Graph & Early Warning Signs

```text
Success / Share
  ^                        ____ Side A (snowballs to dominance)
  |                   ____/
  |             _____/
  |  Start ----/  (nearly tied!)
  |            \_____
  |                  \____
  |                       \____ Side B (starved out)
  +-------------------------------> Time
```

**Early warning signs:**
- One winner dominates everything even though competitors started almost identical.
- Hearing *"Well, they're obviously better, so they deserve 90% of the budget/attention!"* without checking whether the system *created* the gap.

### How to Escape the Trap
**Build balancing rules that keep the playing field alive:**
- **Leveling handicaps:** Notice how the NFL and NBA give the **#1 draft pick to the worst team**, not the champion — a deliberate Balancing loop to stop one team from winning every trophy forever!
- **Minimum guaranteed shares & rotation:** Youth coaches rotating playing time, anti-monopoly laws, scholarships, and algorithms that deliberately reserve discovery slots for new creators.

---

### Pause & Predict #2: Identify the Trap!

In a popular online competitive game, top-ranked players earn double in-game gold every match, which lets them buy stronger armor and weapons — which makes them win *even more* matches and earn even more gold, while brand-new players lose 90% of matches, earn almost nothing, and quit the game.

Wait — could this be **Escalation** or **Success to the Successful**? What's the clue that tells you for sure?

<details>
<summary>Check your prediction</summary>

It's **Success to the Successful ("The Snowball Trophy")**!

- **The dead giveaway:** The two sides are **diverging** (winners rocket upward while newcomers get crushed and starve out), driven by Reinforcing loops where victory directly buys more advantage.
- In **Escalation**, *both* sides keep racing upward neck-and-neck (`A` climbs, `B` matches and climbs higher) until both burn out.
- **How game designers escape this trap:** Matchmaking ranks (matching beginners with beginners) and cosmetic-only rewards (cool skins instead of stronger weapons!).

</details>

---

## Archetype 7: Eroding Goals (Drift to Low Performance)

**Plain-English Nickname:** *"The Lowered Bar"*

### How It Works
Whenever your **Actual Performance** falls below your **Goal**, a painful **Performance Gap** opens up. You have two Balancing loops that can close that gap:
- **Loop `B1` (Slow & Hard):** Put in real corrective effort to lift Actual Performance up to the Goal (takes time — delay `||`).
- **Loop `B2` (Fast & Painless):** Quietly *lower the Goal* down to match your current sloppy performance!

Because `B2` erases the uncomfortable gap *instantly*, it wins! Once the goal drops, you stop working as hard — so the next little bump drops performance again, and you lower the goal *again*. Step by tiny step, high standards slide straight into the basement.

### Examples
- **Junior-High Example:** You start the semester aiming for a **90% (A-)** in science. After one tricky lab, your grade dips to **84%**. Instead of staying after school to fix what you missed (`B1`, slow), you shrug: *"Eh, 85% is still pretty good"* (`B2`, instant). Next month it slides to **78%**, and you tell yourself: *"Hey, mid-70s is totally fine!"* By finals, you're just hoping to pass — not because science became impossible, but because every time a gap opened, your goal drifted down to hug your grade.
- **Real-World Example:** A software company promising "zero critical bugs at launch" lets two bugs slide to hit a deadline; next launch, five bugs feel "normal"; soon customers flee because the app crashes constantly. In aviation and spaceflight, engineers call this **normalization of deviance** — tiny safety shortcuts gradually treated as "normal," which contributed to the tragic 1986 Challenger space shuttle disaster.

### Causal Loop Diagram

```mermaid
flowchart LR
    G["Goal / Standard"] -->|"+ (same)"| GAP["Performance Gap (Goal minus Actual)"]
    PERF["Actual Performance"] -->|"- (opposite)"| GAP
    GAP -->|"+ (same)"| ACT["Corrective Effort"]
    ACT -->|"+ (same, delayed, closes B1)"| PERF
    GAP -->|"+ (same)"| PR["Pressure to Lower the Goal"]
    PR -->|"- (opposite, closes B2)"| G
```

**Loop check:**
- **Loop `B1` (Raise Performance):** `Gap (+) -> Corrective Effort (+) -> Actual Performance (-) -> Gap` has **1 minus (odd) -> Balancing (`B`)**, with a delay (`||`).
- **Loop `B2` (Lower the Goal):** `Gap (+) -> Pressure to Lower Goal (-) -> Goal (+) -> Gap` has **1 minus (odd) -> Balancing (`B`)**, with *no* delay — which is why `B2` hijacks the system unless you protect the goal!

### Signature Graph & Early Warning Signs

```text
Score / Standard
  ^  ---- Goal
  |       \____
  |  ~~~~      \____       <-- Goal keeps drifting down to meet Actual
  |      ~~~~       \____
  |          ~~~~        \____ Actual Performance
  +-------------------------------> Time
```

**Early warning signs:**
- *"Well, considering how busy we were, this is actually pretty okay."*
- Measuring yourself only against last week's messy average instead of what you *know* you're capable of.

### How to Escape the Trap
**Anchor your goals to an outside, absolute standard** — never to your own recent slump! Even better (a classic Donella Meadows tip): tie your target to your **best-ever** performance instead of your worst recent performance, and remind yourself that closing a real gap takes patience because `B1` has a time delay.

---

## Archetype 8: Policy Resistance (The Tug-of-War)

**Plain-English Nickname:** *"The Stubborn Tug-of-War"*

### How It Works
Multiple players attach their own **Balancing loops (`B1`, `B2`, ...)** to the **exact same stock**, each trying to pull it to a *different target*. Whenever Player A pulls harder toward Goal A, Player B sees a bigger gap from Goal B and pulls *just as hard* in the opposite direction! Everyone works themselves into a sweat, energy and resources burn away, and the shared stock **barely moves an inch**.

### Examples
- **Junior-High Example:** **The Living-Room Thermostat War!** Ryan loves a cool room (**68 degrees F**). His little sister loves a toasty room (**76 degrees F**). Ryan cracks open a window to cool the room (`B1`). His sister shivers and cranks up a space heater (`B2`). Ryan opens *two* windows (`B1`); she plugs in a *second* heater (`B2`). Now the electric bill is sky-high, the heaters are roaring, cold wind is blasting through the windows — and the room is *still* sitting right at **72 degrees F**!
- **Real-World Example:** Cracking down solely on illegal drug smuggling without reducing demand. Arresting smugglers shrinks supply (`B1`), which makes street prices skyrocket — which pulls *new* smugglers into the business for huge profits (`B2`), pushing supply right back up while billions are spent on the tug-of-war.

### Causal Loop Diagram

```mermaid
flowchart LR
    T["Room Temperature (Shared State)"] -->|"+ (same)"| GA["Ryan's Too-Hot Gap (Temp minus 68)"]
    GA -->|"+ (same)"| WA["Ryan Opens Windows"]
    WA -->|"- (opposite, closes B1)"| T
    T -->|"- (opposite)"| GB["Sister's Too-Cold Gap (76 minus Temp)"]
    GB -->|"+ (same)"| HB["Sister Cranks Heaters"]
    HB -->|"+ (same, closes B2)"| T
```

**Loop check:**
- **Loop `B1` (Ryan's Cooling Loop):** `Room Temp (+) -> Too-Hot Gap (+) -> Open Windows (-) -> Room Temp` has **1 minus (odd) -> Balancing (`B`)**.
- **Loop `B2` (Sister's Heating Loop):** `Room Temp (-) -> Too-Cold Gap (+) -> Crank Heaters (+) -> Room Temp` has **1 minus (odd) -> Balancing (`B`)**.
- **The Tug-of-War:** Whenever `B1` nudges `Room Temp` down, `Too-Cold Gap` spikes and `B2` pushes `Room Temp` straight back up!

### Signature Graph & Early Warning Signs

```text
Effort (Windows + Heaters)
  ^                   ___/  <-- effort & waste keep climbing!
  |              ___/
  |         ___/
  +--------------------------> Time

Room Temperature (Shared State)
  ^
  |  ~~~~~~~~~~~~~~~~~~~~~~  <-- stubbornly stuck in the middle!
  |
  +--------------------------> Time
```

**Early warning signs:**
- *"The harder we crack down, the harder they push back, and nothing actually changes!"*
- Massive effort, money, or arguing spent just to keep a number frozen in place.

### How to Escape the Trap
Meadows' secret weapon for Policy Resistance sounds almost upside-down: **Let go of pulling harder!** Pulling harder only triggers stronger counter-pulling. Instead, bring every actor into the same room and design a **shared overarching goal** where nobody loses (e.g., set the house to 72 degrees F, sister gets a cozy heated blanket, Ryan gets a quiet desk fan — instant peace AND a tiny electric bill!).

---

## Archetype 9: Seeking the Wrong Goal / Rule Beating (Goodhart's Law / Cobra Effect)

**Plain-English Nickname:** *"Careful What You Measure!"* (or *"The Cobra Effect"*)

### How It Works
Systems are super obedient — they do **literally what you reward them for**, not what you *meant* in your heart! When leaders can't easily measure a **True Goal** (like *"love of reading"* or *"safe streets"*), they invent an easy-to-count shortcut called a **Proxy Metric** (like *"pages logged"* or *"dead cobras turned in"*). People quickly discover clever ways to max out the proxy metric without solving — or even while *worsening* — the real problem!

Economist Charles Goodhart summed this up in **Goodhart's Law**:
> *"When a measure becomes a target, it ceases to be a good measure."*

### Examples
- **Junior-High Example:** Your school wants students to love reading (**True Goal**), so they offer a pizza party for the class that logs the most **pages read** (**Proxy Metric**). Within a week, students pick giant-font picture books, skim without understanding a word, and pad their reading logs. Pages logged go through the roof — while actual reading joy and comprehension drop!
- **Real-World Example:** **The Classic Cobra Effect!** During colonial rule in Delhi, India, officials worried about venomous wild cobras (**True Goal:** safer streets), so they offered a cash bounty for every dead cobra brought in (**Proxy Metric:** dead cobras collected). At first, people hunted wild cobras (`B1`). Soon, clever entrepreneurs began **secretly breeding cobras at home** for easy bounty cash! When officials realized the scam and canceled the bounty, the breeders dumped all their now-worthless farmed cobras into the streets — leaving the city with **even more wild cobras** than before (`R1`)!

### Causal Loop Diagram

```mermaid
flowchart LR
    WC["Wild Cobras in City (True Problem)"] -->|"+ (same)"| BP["Cash Bounty for Dead Cobras (Rule)"]
    BP -->|"+ (same)"| HC["Hunting Wild Cobras (Intended Action)"]
    HC -->|"- (opposite, closes B1)"| WC
    BP -->|"+ (same)"| BC["Breeding Cobras for Cash (Rule Beating)"]
    BC -->|"+ (same, delayed, closes R1)"| WC
    HC -->|"+ (same)"| DC["Dead Cobras Turned In (Fake Success Metric)"]
    BC -->|"+ (same)"| DC
```

**Loop check:**
- **Loop `B1` (Intended Policy):** `Wild Cobras (+) -> Cash Bounty (+) -> Hunting Wild Cobras (-) -> Wild Cobras` has **1 minus (odd) -> Balancing (`B`)**.
- **Loop `R1` (The Cobra Backfire):** `Wild Cobras (+) -> Cash Bounty (+) -> Breeding Cobras (+) -> Wild Cobras` (via escapes and mass release when the bounty ends) has **0 minuses (even) -> Reinforcing (`R`)**!
- **The Illusion:** Notice that *both* hunting AND illegal breeding feed `Dead Cobras Turned In` (`+`), so on paper the officials' dashboard looked like a huge victory right up until disaster struck!

### Signature Graph & Early Warning Signs

```text
Measured Metric (Pages Logged / Dead Cobras Turned In)
  ^                     ___/  <-- looks like huge success on paper!
  |               ___/
  |         ___/
  +----------------------------> Time

True Goal (Real Reading Comprehension / Street Safety)
  ^  ____
  |      \___
  |          \___             <-- secretly getting WORSE!
  |              \___
  +----------------------------> Time
```

**Early warning signs:**
- The scoreboard says "A+ record high!", yet everyone in real life can feel things getting worse.
- People spending more creativity figuring out loopholes in the rules than doing the actual work.

### How to Escape the Trap
1. **Measure what actually matters, not just what's easiest to count.** (Want students to enjoy books? Hold lively book clubs and short story chats instead of just tallying page counts!)
2. **Run the "Clever Gremlin Test" before launching any rule:** Ask yourself, *"If a mischievous genius tried to score 100% on this metric while doing ZERO of what we actually want, how would they hack it?"* Then redesign the rule to close that loophole.

---

### Pause & Predict #3: Put on Your Detective Hat!

A tech company wants its customer-support team to make customers happy. So management announces a bonus for whichever support agent finishes the **most phone calls per hour**. Two weeks later, calls-per-hour double — yet customer satisfaction surveys plunge to an all-time low!

1. What are the support agents probably doing to win the bonus?
2. Which of the 9 archetypes is this, and how would you redesign the system to escape it?

<details>
<summary>Check your prediction</summary>

1. **What they're doing:** Rushing callers off the phone in 30 seconds — or even "accidentally" hanging up on tricky problems so the caller has to call back (counting as *two* quick calls instead of one real fix!).
2. **Archetype:** **Seeking the Wrong Goal / Rule Beating (Goodhart's Law / Cobra Effect)!** Management wanted *happy, solved customers* (True Goal), but rewarded *calls per hour* (Proxy Metric).
3. **Escape Move:** Change the goal to measure **First-Call Resolution** (did the customer's problem actually stay solved without needing to call back within 7 days?) paired with genuine customer satisfaction feedback!

</details>

---

## The 10-Second Archetype Field Guide

Print this table in your head — it lets you diagnose almost any recurring problem in 10 seconds flat!

| # | System Archetype | Plain-English Nickname | Loop Recipe | Classic Early Warning Sign | Escape Move |
|---|---|---|---|---|---|
| **1** | **Limits to Growth** | The Invisible Ceiling | `R` + `B` (constraint) | Fast growth suddenly stalls despite working harder | Find & remove the limiting constraint instead of pushing `R` harder |
| **2** | **Shifting the Burden** | The Band-Aid Addiction | `B1` (quick) + `B2` (slow) + `R1` (erodes `B2`) | Need bigger doses of quick fix; natural strength fades | Use quick fix only as a brief bridge; rebuild `B2` through the dip |
| **3** | **Fixes That Fail** | The Boomerang Fix | `B1` (fast) + `R1` (delayed backfire) | Relief at first, then the *same* problem returns worse | Trace 2nd-order delayed consequences; solve root cause |
| **4** | **Tragedy of the Commons** | The Shared Pond Trap | Multiple `R` + shared delayed `B` crash | *"If I don't grab more, someone else will!"* — pool shrinks | Shared visibility, mutual quotas/rules, or clear stewardship |
| **5** | **Escalation** | The One-Up Spiral | Two `B` loops locked into figure-8 `R` | Both sides race upward yelling *"They started it!"* | Unilateral de-escalation or negotiated mutual cap |
| **6** | **Success to the Successful** | The Snowball Trophy | Two `R` loops fighting for 1 fixed pool | Tiny early edge turns into total winner-take-all gap | Leveling rules (draft order, rotation, antitrust, fair access) |
| **7** | **Eroding Goals** | The Lowered Bar | Slow `B1` (improve) vs fast `B2` (lower bar) | Standards quietly drift down to excuse poor results | Anchor goals to outside/best-ever benchmarks; be patient with `B1` |
| **8** | **Policy Resistance** | The Stubborn Tug-of-War | Opposing `B` loops on 1 stock | Huge effort on all sides, yet the number won't budge | Stop pushing harder; bring everyone around a shared goal |
| **9** | **Seeking the Wrong Goal** | Careful What You Measure! | `B1` hits proxy while `R1` harms true goal | Scoreboard looks awesome while real life gets worse | Align metrics with true welfare; run the "Clever Gremlin Test" |

---

> ### Common Trap to Watch Out For: Blaming the Players Instead of the Board!
>
> When Ryan sees a System Trap in real life, human instinct immediately whispers: *"Who is the villain here?! Those fishers are greedy! Those support reps are lazy! My sibling is stubborn!"*
>
> **Stop right there!** In System Dynamics, **structure drives behavior**. Put four *kind, honest* middle-schoolers into a Tragedy of the Commons or an Escalation game without changing the rules, and almost every single time, the loops will drag them into the exact same crash!
>
> **Bonus quick tip — don't mix up #2 and #3:**
> - **Fixes That Fail (#3):** A quick fix boomerangs later and makes the **problem** worse (wider highways -> more drivers -> worse traffic).
> - **Shifting the Burden (#2):** A quick fix weakens a **separate fundamental capability**, creating addiction (energy drinks -> ruined natural sleep -> needing more energy drinks).

---

## Try Your Detective Skills in the Lab!

Ready to test your archetype X-ray vision? Jump into our **[Interactive Lab](./lab.html)** and check out:
- **Tab 6: Archetype & Leverage Detective** — solve 8 realistic junior-high and real-world system mysteries and see how many traps you can spot on your first try!
- **Tab 3: Ecosystems & Collapse (Mode A)** — watch **Limits to Growth** and **Tragedy of the Commons** play out live as a growing population hits carrying capacity or erodes its shared resource!

---

## 3-Bullet Recap

- **Recurring blueprints:** Nine classic **System Archetypes** (from Peter Senge and Donella Meadows) explain why wildly different problems fail in the exact same predictable ways.
- **Structure beats willpower:** You can't defeat a system trap just by shouting louder or pushing harder on the same broken lever — you have to **rewire the loop** (remove the limit, protect the goal, align the metric, or set shared rules).
- **10-second diagnosis:** By looking at the **graph shape** and asking *"Which loops are fighting here?"*, you can spot any of the 9 traps before it swallows you.

**Up next in [Module 08: Famous Real-World Models](./08-famous-real-world-models.md):** Now that you know the 9 traps, let's crack open the **6 most famous System Dynamics models ever built** — from a runaway soda supply chain and wolves-vs-rabbits to viral epidemics, smartphone hype, the Earth's climate bathtub, and your own daily energy system!

---

[Course Home](./README.md) | [<- Module 06: Nonlinearity & Tipping Points](./06-nonlinearity-and-tipping-points.md) | [Module 08: Famous Real-World Models ->](./08-famous-real-world-models.md) | [Interactive Lab](./lab.html)
