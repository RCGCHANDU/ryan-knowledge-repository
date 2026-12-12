# Module 4: Macroeconomics I: Measuring & Growing an Economy

> **Big Question:** If every single family in a country suddenly decides to be super responsible and cut their spending in half to save more money, why could that actually make the whole country *poorer*?
> **Reading Time:** ~17 minutes (6 bite-sized lessons) | **Prerequisites:** Modules 1–3

## Roadmap: What You'll Unlock

- Zoom out from single markets to the whole economy—and discover the **Circular Flow Model** and the **Paradox of Thrift**.
- Measure a nation's output with **GDP**, adjust for rising prices, and spot the big things GDP leaves out.
- Uncover the engine of long-run wealth—**productivity**—and use the **Rule of 70** to estimate how fast living standards double.
- Decode **unemployment** headlines: who counts in the labor force, why 0% isn't even the goal, and the three types of joblessness.
- Untangle **inflation** and **deflation** using the **CPI** "shopping basket," and see why mild inflation beats falling prices.
- Map booms and recessions with **Business Cycles** and the **AD–AS Model**.

---

## Lesson 4.1: From Microscope to Telescope — How a Whole Economy Flows

Picture Ryan's town with three main businesses: a bakery, a bike shop, and a movie theater. If *one* family stops eating out and buying gear for six months to save extra cash, that family ends up richer. Simple!

Now imagine *every* family in town makes that exact same pledge on Monday morning. Nobody visits the bakery, buys bike parts, or sees movies. Within weeks, the baker cuts shifts, the bike mechanic gets laid off, and theater workers lose their paychecks—leaving everyone with *less* income to spend or save!

In Modules 1–3, we used a microscope (**microeconomics**) to study one buyer, one firm, or one market. Now we switch to a telescope. **Macroeconomics** studies the *entire* economy as one connected system: total production, total jobs, overall prices, and living standards.

### Why a Country Isn't Just a Giant Household

That town-wide surprise shows a core rule of macroeconomics: **what works for one person can backfire when everyone does it at once.** Economists call this the **Paradox of Thrift**—when everyone tries to save more at the same time during a slump, total spending plunges, shrinking incomes so much that society as a whole can end up saving *less*.

Why? Because in a connected economy, **my spending is your income, and your spending is someone else's income.** When you buy a burrito, the dollar doesn't vanish; it pays the cook, who pays her rent, whose landlord buys groceries.

### The Circular Flow Model

Economists map this nonstop loop using the **Circular Flow Model**. Two core groups drive the main loop, connected to three side pipes:

1. **Households:** Own the factors of production (labor, land, capital, entrepreneurship) and buy finished goods and services.
2. **Firms:** Hire resources from households, pay wages and profits, and produce goods and services.
3. **Financial Markets:** Banks and stock/bond markets channel household savings back into loans for businesses and homebuyers.
4. **Government:** Collects taxes and pumps spending back into schools, roads, and transfer payments.
5. **Foreign Sector:** Sends money *in* by buying our **exports** and pulls money *out* when we buy **imports**.

```text
                       +----------------+
              Taxes    |   GOVERNMENT   |  Gov. Spending
             +-------->|                |--------+
             |         +----------------+        |
             |                                   v
  +------------+   Consumer Spending (C)   +------------+
  |            | ========================> |            |
  | HOUSEHOLDS |     Goods & Services      |   FIRMS    |
  |            | <======================== |            |
  +------------+    Wages, Rent, Profits   +------------+
       |                                      ^    |   ^
       | Savings                       Loans/ |    |   | Exports
       v                               Inv.   |    v   |   (+)
  +-------------------+                       |  +----------+
  | FINANCIAL MARKETS |-----------------------+  | FOREIGN  |
  +-------------------+              Imports (-) |  SECTOR  |
                                                 +----------+
```

Money leaving the main household-firm loop (savings, taxes, imports) is a **leakage**. Money entering back in (business investment, government spending, exports) is an **injection**. When leakages jump faster than injections—like everyone stuffing cash under mattresses—the whole loop slows down.

> **Pause & Predict:** Suppose nervous families cut $100 million in restaurant spending and hide that cash in jars at home (not even in banks!). Trace two steps of what happens around the Circular Flow.

<details>
<summary>Check Your Thinking</summary>

1. **Firms lose revenue:** Restaurants immediately lose $100 million in sales. Because the cash sits in jars instead of Financial Markets, banks cannot even lend it out to other businesses.
2. **Household incomes drop:** Restaurants cut worker shifts, lay off staff, and buy fewer ingredients from farms. Lower wages force families to cut spending a *second* time—the Paradox of Thrift in action!

</details>

---

## Lesson 4.2: GDP — The Economy's Giant Receipt

Suppose your school holds a Maker Fair and students build 40 clay mugs, 15 wooden ramps, and 120 cups of lemonade. You can't add `40 + 15 + 120` to measure total production—a ramp isn't equal to a cup of lemonade! Instead, you multiply each item by its price and add the dollars.

That is **Gross Domestic Product (GDP)**: the total market value of all *final* goods and services produced *within a country's borders* in a given period (usually one year). Note the word *domestic*: a Japanese-owned car factory operating in Kentucky counts in **U.S.** GDP, while an American-owned factory in Mexico counts in **Mexico's** GDP.

### The Expenditure Formula: `GDP = C + I + G + (X - M)`

Economists usually calculate GDP by adding up spending across four groups:

- **C (Consumption):** Household spending on goods and services—groceries, sneakers, rent, haircuts. Usually the biggest slice (~60%–70% of GDP).
- **I (Investment):** *Watch this vocabulary trap!* Buying stocks or crypto is **NOT** economic investment—it just swaps ownership of existing paper. Economic `I` means spending on *new* physical capital (factories, trucks, machines), *new* housing, and changes in business inventories.
- **G (Government Purchases):** Government spending on actual goods and services (public schools, bridges, firefighters). **Transfer payments** (like pensions or unemployment checks) are *excluded* because nothing new is produced directly for the check—those dollars count in `C` later when spent!
- **X - M (Net Exports):** **Exports (`X`)** made here and sold abroad get *added*; **Imports (`M`)** made abroad and bought here get *subtracted* (removing foreign-made goods already sitting inside `C`, `I`, or `G`).

Quick example for **Mapleland**: `C = $650B`, `I = $180B`, `G = $200B`, `X = $120B`, `M = $150B`.
`Net Exports = $120B - $150B = -$30B`.
`GDP = $650B + $180B + $200B + (-$30B) = $1,000 billion ($1 trillion)`.

### Avoiding Double Counting: Final vs. Intermediate Goods

Track a single $10 loaf of bread: a farmer sells **$2** of wheat -> a miller sells **$4** of flour -> a baker sells a **$10** loaf to Ryan's family. Adding `$2 + $4 + $10 = $16` would count the wheat three times!

So GDP counts only **final goods** ($10 loaf) and skips **intermediate goods** (wheat and flour used up along the way). Notice `$10` equals the exact sum of value added at each step: `$2 + $2 + $6 = $10`. **Used goods** (like buying a 3-year-old bike from a friend) are also skipped—they were counted when built new.

### Nominal vs. Real GDP

Imagine an island that only makes pizzas and bicycles:

| Year | Pizzas | Pizza Price | Bikes | Bike Price | Nominal GDP | Real GDP (Year 1 Prices) |
| --- | --- | --- | --- | --- | --- | --- |
| Year 1 (Base) | 100 | $10 | 20 | $200 | $5,000 | $5,000 |
| Year 2 | 110 | $12 | 22 | $220 | $6,160 | $5,500 |

- **Year 2 Nominal GDP** (current prices): `(110 × $12) + (22 × $220) = $1,320 + $4,840 = $6,160`—a flashy **+23.2%** jump!
- **Year 2 Real GDP** (frozen at Year 1 **base-year** prices): `(110 × $10) + (22 × $200) = $1,100 + $4,400 = $5,500`—an honest **+10.0%** rise in actual stuff!

**Nominal GDP** mixes real output with price hikes. **Real GDP** isolates true production growth. Always use Real GDP when comparing years.

### GDP per Capita & What GDP Misses

Total GDP also ignores population size. Compare two nations:
- **Country A:** Real GDP `$100B` ÷ `20M` people = **$5,000 per person**.
- **Country B:** Real GDP `$50B` ÷ `2M` people = **$25,000 per person**.

Dividing Real GDP by population gives **GDP per capita**—a far better gauge of average material living standards. Yet GDP measures *market production*, not *total well-being*. Five big things GDP leaves out:
1. **Unpaid work:** Cooking family dinners, caring for kids, or volunteering adds `$0` to GDP.
2. **Leisure time:** Working 70-hour weeks boosts GDP even if everyone is burned out.
3. **Environment:** Cutting down a forest or cleaning up an oil spill *adds* to GDP without subtracting destroyed nature.
4. **Inequality:** One billionaire in a room of 99 broke people makes the average look great while 99 people struggle.
5. **Health & education:** To capture broader quality of life, the United Nations tracks the **Human Development Index (HDI)**, combining income per person with life expectancy and years of schooling.

> **Pause & Predict:** Which of these count in this year's U.S. GDP (and in which letter: `C`, `I`, `G`, `X`, or `M`)?
> (a) Ryan buys a used game console from a friend for $200.
> (b) A robotics firm builds a new $5 million factory in Ohio.
> (c) A pizzeria buys $800 of cheese to put on customers' pizzas.
> (d) A U.S. family buys a new $30,000 car built in Japan and imported directly.

<details>
<summary>Check Your Thinking</summary>

- **(a) Doesn't count:** Used good—already counted when newly manufactured.
- **(b) Counts in `I`:** Brand-new domestic physical capital.
- **(c) Doesn't count separately:** Intermediate good—already included in the final pizza prices.
- **(d) Net $0 in U.S. GDP:** Adds `+$30,000` to `C`, then subtracts `-$30,000` as an import (`-M`). Net effect = `$0`, since it was built in Japan's GDP!

</details>

---

## Lesson 4.3: Long-Run Economic Growth & The Rule of 70

Jump back 200 years to 1820. Even the richest king alive had no antibiotics, electricity, air conditioning, refrigeration, or rapid transit. Most teenagers worked hard days just for basic calories.

What transformed daily life for billions of people? **Long-run economic growth**—sustained increases in Real GDP per capita over decades.

### Productivity: The Core Engine

Over the long run, a society's living standard comes down to **productivity**: how much output the average worker produces per hour. You can only consume more per person if you produce more per person. Four engines drive productivity:

1. **Physical Capital:** Better tools, machines, factories, roads, and power grids (an excavator vs. a hand shovel).
2. **Human Capital:** Education, training, skills, and health stored inside workers' brains and bodies.
3. **Technology & Ideas:** Smarter recipes—steam engines, microchips, vaccines, software. Better yet, only one person can hold a shovel at once, while a great *idea* can be shared by millions simultaneously!
4. **Institutions & Rule of Law:** Honest courts, secure property rights, enforceable contracts, and low corruption. Nobody builds a factory or invents software if thieves or corrupt officials can seize it tomorrow.

### The Rule of 70

A 2% vs. 4% annual growth gap sounds boring for one year—until **compounding** (growth on top of growth) works its magic over decades! The **Rule of 70** gives you a fast mental shortcut for how long an economy takes to **double**:

`Years to Double ≈ 70 / Annual Growth Rate (%)`

Suppose three countries all start today at **$10,000** Real GDP per capita and grow for **70 years**:

| Annual Growth Rate | Doubling Time (`70 / g`) | Doublings in 70 Yrs | Rule-of-70 Estimate | Exact Compound Math |
| --- | --- | --- | --- | --- |
| 1% per year | ~70 years | 1 doubling | ~$20,000 | $20,068 |
| 2% per year | ~35 years | 2 doublings | ~$40,000 | $39,996 |
| 4% per year | ~17.5 years | 4 doublings | ~$160,000 | $155,716 |

Look at those last two rows: growing at 4% instead of 2% makes a country **four times** richer after 70 years (`$160k` vs. `$40k`), not twice! And at **7% annual growth** (`70 / 7 = 10 years` to double), income per person leaps through three doublings in just 30 years: `$10,000 -> $20,000 -> $40,000 -> ~$80,000` (exact: `$76,123`).

---

## Lesson 4.4: Unemployment — Who Counts, and Why Zero Isn't the Goal

Meet four people in Ryan's neighborhood without a paycheck today: Ryan's happily retired grandpa, Ryan himself (an 8th grader), his cousin Chloe (a new college graduate sending out resumes), and his uncle Marcus (laid off during a slowdown and interviewing this week). Only **Chloe** and **Marcus** count as officially unemployed!

### The Labor Force & Unemployment Formula

Statisticians split the **working-age population** (civilians age 16+) into three buckets:
- **Employed:** Has a paid job (even part-time).
- **Unemployed:** Has no job, is available to work, AND **actively searched** recently (e.g., past 4 weeks).
- **Not in the Labor Force:** Retirees, full-time students, stay-at-home caregivers, or anyone not actively looking.

```text
  Working-Age Population (16+)
    |-- In the Labor Force = Employed + Unemployed
    \-- Not in the Labor Force (retirees, students, etc.)
```

`Unemployment Rate = (Unemployed / Labor Force) × 100%`
*(Divide by the **Labor Force**, never the entire population!)*

Let's calculate for **Econia** (population 200,000; working-age 150,000):
- Employed = `95,000`; Unemployed = `5,000`; Not in Labor Force = `50,000`.
- `Labor Force = 95,000 + 5,000 = 100,000`.
- `Unemployment Rate = (5,000 / 100,000) × 100% = 5.0%`.
- *(Bonus: Labor Force Participation Rate = `100,000 / 150,000 = 66.7%`.)*

### Three Types of Unemployment

| Type | Cause | Everyday Example |
| --- | --- | --- |
| **Frictional** | Short-term job search & matching | Chloe graduates and interviews for 3 weeks to find the right role |
| **Structural** | Skills or location mismatch as industries shift | A VHS repair technician whose job disappears with streaming |
| **Cyclical** | Economy-wide recession cuts total spending | Marcus is laid off when car sales slump nationwide |

### The Natural Rate & Hidden Blind Spots

Even in a booming economy with **0% cyclical unemployment**, graduates still search (**frictional**) and tech still reshapes industries (**structural**). That healthy baseline (`Frictional + Structural`, often ~4%–5%) is the **Natural Rate of Unemployment**. Literally **0% unemployment** isn't possible—or even desirable—because nobody could take two weeks to match their skills to the right job!

Watch for two big blind spots in the headline rate:
- **Discouraged Workers:** Jobless people who want work, lose hope, and stop applying. They drop *out* of the labor force, making the official rate look *lower*!
- **Underemployment:** Part-time workers wanting full-time hours, or overqualified workers (an engineer driving delivery part-time)—all counted as 100% "employed."

> **Pause & Predict:** In Econia (`95,000` employed, `5,000` unemployed -> `5.0%`), suppose 1,000 unemployed workers get discouraged and stop looking for work. Calculate the new official unemployment rate—did the economy improve?

<details>
<summary>Check Your Thinking</summary>

- New Unemployed = `4,000`; New Labor Force = `95,000 + 4,000 = 99,000`.
- New Unemployment Rate = `(4,000 / 99,000) × 100% ≈ 4.04%`.
- **The twist:** The rate dropped nearly a full point even though **zero** jobs were created! That is why economists also watch labor force participation and underemployment.

</details>

---

## Lesson 4.5: Inflation & Deflation — When the Measuring Tape Shrinks

Your grandparents remember $2 movie tickets; today they cost $14. Theaters didn't get seven times fancier—each dollar's purchasing power shrank.

**Inflation** is a sustained rise in the *overall* price level across the economy (not just one product like avocados after a drought). **Deflation** is a sustained *fall* in overall prices. *(Careful: **disinflation** just means inflation is slowing down—say from 8% to 3%—prices are still rising!)*

### CPI & The Shopping Basket

To measure overall prices, statisticians price a giant imaginary shopping cart of typical household goods—housing, food, fuel, clothes, healthcare—every month. That index is the **Consumer Price Index (CPI)**:

`CPI = (Basket Cost This Year / Basket Cost in Base Year) × 100`
`Inflation Rate = ((CPI_New - CPI_Old) / CPI_Old) × 100%`

Track **Ryan's Mini Basket** (40 lunches, 10 movie tickets, 2 pairs of sneakers):

| Year | 40 Lunches | 10 Tickets | 2 Sneakers | Basket Cost | CPI | Inflation Rate |
| --- | --- | --- | --- | --- | --- | --- |
| Year 1 (Base) | $200 ($5.00) | $100 ($10.00) | $100 ($50.00) | **$400** | **100.0** | — |
| Year 2 | $220 ($5.50) | $110 ($11.00) | $110 ($55.00) | **$440** | **110.0** | **10.0%** |
| Year 3 | $230 ($5.75) | $116 ($11.60) | $116 ($58.00) | **$462** | **115.5** | **5.0%** |

Watch the Year 3 math trap! CPI rose `5.5` points (from `110.0` to `115.5`), *not* `5.5%`:
`((115.5 - 110.0) / 110.0) × 100% = (5.5 / 110.0) × 100% = 5.0%`. Always divide by the *starting* CPI!

### Causes of Inflation—and Why Mild (~2%) Beats Deflation

- **Demand-Pull Inflation:** Total spending surges faster than factories can produce ("too many dollars chasing too few goods").
- **Cost-Push Inflation:** Rising input costs (oil, electricity, shipping) push firms to raise prices even while output slows.
- **Hyperinflation:** Runaway inflation (over **50% per month**!), usually triggered when governments print huge amounts of cash to cover bills.

Wait: wouldn't *falling* prices (**deflation**) be great? Not economy-wide! If families expect laptops and cars to be 10% cheaper in six months, millions *delay* buying. Sales plunge, stores slash prices and lay off workers, and families cut spending even more—a **deflationary spiral**. Worse, fixed-dollar loans get heavier to repay when paychecks shrink. That is why central banks target gentle **~2% inflation** as a cushion against deflation.

### Nominal vs. Real Wages & The Fisher Relationship

Always separate sticker-price (**nominal**) numbers from buying-power (**real**) numbers:
- **Real Wages:** A **4%** nominal raise during **6%** inflation means your **real wage** *fell* by ~**2%**.
- **Fisher Relationship (Real Interest Rate):**

`Real Interest Rate ≈ Nominal Interest Rate - Inflation Rate`

If your savings account pays **5%** nominal interest while inflation is **3%**, your real gain is `5% - 3% = 2%`. If inflation suddenly spikes to **8%**, your real return drops to `5% - 8% = -3%`! Meanwhile, borrowers with fixed 5% loans repay using cheaper dollars—so **unexpected inflation transfers wealth from lenders/savers to borrowers.**

---

## Lesson 4.6: Business Cycles & The AD–AS Model

Over a century, Real GDP climbs steadily upward. Over any 10-year stretch, though, it rides a rollercoaster called the **Business Cycle**:
1. **Expansion:** Output grows, hiring rises, unemployment falls.
2. **Peak:** Temporary high point before turning down.
3. **Recession:** Broad, sustained drop in output, income, and jobs (often approximated as two straight quarters of falling Real GDP, though official panels like the U.S. NBER weigh jobs, income, and output together).
4. **Trough:** Bottom of the slump before recovery begins.
*(An unusually deep, prolonged collapse—like the 1930s Great Depression, ~25% U.S. unemployment—is a **Depression**.)*

```text
Real
GDP                                 Peak
  ^                                .----.       ... Trend
  |               Peak            / Rec. \  ...
  |              .----.          /        '--'
  |             / Rec. \    ... /        Trough
  |  Expansion /        \...   /  Expansion
  |           /          '--' /
  |      ..../          Trough
  +------------------------------------------------> Time
```

### The AD–AS Model: Supply & Demand for the Whole Nation

Scale Module 2's Supply & Demand up to the whole economy! The vertical axis is the **Overall Price Level** and the horizontal axis is **Real GDP**:

- **Aggregate Demand (`AD`) — Downward-Sloping:** Total planned spending `C + I + G + (X - M)` at each price level. Lower overall prices stretch household cash further, support lower interest rates, and boost exports. Confidence booms or stimulus shift `AD` **right**; panics shift `AD` **left**.
- **Short-Run Aggregate Supply (`SRAS`) — Upward-Sloping:** Because many costs (annual salaries, store leases) are **sticky**, higher product prices briefly widen profits and encourage more production. Rising oil or shipping costs shift `SRAS` **left**.
- **Long-Run Aggregate Supply (`LRAS`) — Vertical:** Full-employment capacity (**Potential GDP, `Y*`**), set by real capital, skills, tech, and institutions—*not* the price level! Doubling every price and wage overnight wouldn't build twice as many factories. True economic growth shifts `LRAS` **right**.

```text
Price
Level         LRAS (Full Capacity Y*)
  ^             |      SRAS
  |        AD   |     /
  |         \   |    /
  |          \  |   /
  |           \ |  /
  |            \| /
  |             *  <-- Long-Run Equilibrium (P*, Y*)
  |            /|\
  |           / | \
  |          /  |  \ AD
  +-------------+---------------------------> Real GDP
                Y*
```

| Shock to the Economy | Curve Shift | Short-Run Real GDP | Short-Run Price Level |
| --- | --- | --- | --- |
| Consumer & business boom | `AD` -> **Right** | Rises above `Y*` (boom) | Rises (demand-pull inflation) |
| Panic & spending cuts | `AD` -> **Left** | Falls below `Y*` (recession) | Slows or falls |
| Spike in oil/shipping costs | `SRAS` -> **Left** | Falls below `Y*` (job losses) | **Rises** (cost-push / stagflation!) |
| Major tech breakthrough | `LRAS` & `SRAS` -> **Right** | Capacity `Y*` grows! | Downward pressure on prices |

> **Pause & Predict:** A major hurricane knocks out oil refineries and ports nationwide, doubling fuel and delivery costs for businesses. In the AD–AS model, which curve shifts, which way, and what happens to Real GDP and the Price Level?

<details>
<summary>Check Your Thinking</summary>

- **SRAS shifts LEFT** because production costs jumped across the economy.
- Real GDP **falls** (rising unemployment) *at the same time* the Overall Price Level **rises**. That double hit is **stagflation**, which we'll tackle head-on in Module 5!

</details>

---

## Common Myths Busted

1. **Myth: "Higher GDP automatically means everyone is happier."**
   *Reality:* Nominal GDP can be inflated by prices; total GDP ignores population (*GDP per capita*); and even Real GDP per capita misses unpaid caregiving, leisure, environmental harm, and inequality.
2. **Myth: "'Investment' (`I` in GDP) means buying stocks or crypto."**
   *Reality:* Trading stocks just swaps ownership of existing paper. Economic investment builds *new* physical capital—factories, machines, tools, inventories, and new homes.
3. **Myth: "The ideal unemployment rate is 0%."**
   *Reality:* Dynamic economies always have healthy job-matching (**frictional**) and tech-driven (**structural**) turnover. Economists aim for the **Natural Rate** (~4%–5%), not 0%.
4. **Myth: "Broad falling prices (deflation) are great for the economy."**
   *Reality:* Economy-wide deflation encourages families to delay buying, shrinks revenues, triggers layoffs, and makes fixed debts harder to repay.

---

## Real-World Spotlight

### South Korea's Rule-of-70 Miracle (1960–2020)
In 1960, South Korea was war-torn and among the poorest nations on Earth. Over the next decades, it invested heavily in universal education (**human capital**), ports and factories (**physical capital**), export-oriented innovation (**technology**), and pro-growth **institutions**. By averaging roughly **6%–7% annual per-capita growth**—doubling living standards every 10–12 years—South Korea vaulted within a single lifetime into a high-tech global leader.

### Zimbabwe's 100-Trillion-Dollar Banknote (2008)
After severe economic disruptions and collapsing tax revenue, Zimbabwe's government printed vast sums of cash to pay its bills. Inflation exploded into textbook **hyperinflation**: by late 2008, prices doubled roughly every day, and the central bank printed a **100-trillion-dollar banknote** that couldn't even buy a bus ticket! Stability returned only in 2009 when Zimbabwe abandoned its currency and switched to foreign currencies like the U.S. dollar.

---

## 1-Minute Cheat Sheet

- **Paradox of Thrift & Circular Flow:** My spending is your income; if everyone hoards cash at once, total income shrinks. Watch leakages (saving, taxes, imports) vs. injections (investment, `G`, exports).
- **GDP:** `GDP = C + I + G + (X - M)` (final, new, domestic output only; skip intermediate goods, used goods, stocks, transfers). Use **Real GDP per capita** + **HDI** for living standards.
- **Growth & Rule of 70:** Productivity (physical capital, human capital, tech, institutions) drives wealth. `Years to Double ≈ 70 / growth rate (%)`.
- **Unemployment:** `(Unemployed / Labor Force) × 100%`; `Natural Rate = Frictional + Structural`. Watch discouraged workers & underemployment.
- **Inflation & Fisher Rule:** `CPI = (Current / Base Basket) × 100`; `Real Rate ≈ Nominal Rate - Inflation`. Mild ~2% inflation beats deflationary spirals.
- **AD–AS:** `AD` (spending) slopes down; `SRAS` (sticky short-run costs) slopes up; `LRAS` (full capacity `Y*`) is vertical.

---

## Quick Self-Check (5 Questions)

1. **GDP Detective:** Riverland records `C = $400B`, `I = $100B`, `G = $120B`, `X = $50B`, and `M = $70B`, plus `$30B` in used-car resales and `$40B` in government pension transfers. What is GDP?
2. **Nominal vs. Real:** A mini-economy makes only laptops: Year 1 (Base) = 50 laptops @ $1,000; Year 2 = 60 laptops @ $1,200. Find Year 2 **Nominal GDP**, Year 2 **Real GDP**, and **real growth (%)**.
3. **Rule of 70:** Starting at `$15,000` Real GDP per capita with `3.5%` annual growth, about how many years to reach `$30,000`? Roughly what will it reach in **40 years**?
4. **Unemployment:** Among 20,000 working-age adults, 11,400 are employed, 600 are actively job-hunting, and 8,000 are retired or students. (a) Find the unemployment rate. (b) A bank teller loses her job permanently because banking moved to mobile apps—which type of unemployment?
5. **CPI & Fisher:** CPI rises from `120` to `126` in one year. (a) What is the inflation rate? (b) If Maya earned `4%` nominal interest on her savings bond, what was her approximate **real interest rate**?

<details>
<summary>Answers & Explanations</summary>

1. **$600 billion.** `GDP = $400B + $100B + $120B + ($50B - $70B) = $600B`. Used cars and pension transfers are excluded.
2. **Nominal = $72,000; Real = $60,000; Real growth = +20%.** Year 1 = `$50,000`; Year 2 Nominal = `60 × $1,200 = $72,000` (+44%); Year 2 Real = `60 × $1,000 = $60,000` (`$10,000 / $50,000 = +20%`).
3. **~20 years; ~$60,000 in 40 years.** `70 / 3.5 = 20 years` to double; 40 years = 2 doublings (`$15,000 -> $30,000 -> ~$60,000`; exact compound = `$59,389`).
4. **(a) 5.0%; (b) Structural unemployment.** `Labor Force = 11,400 + 600 = 12,000`; `600 / 12,000 = 5.0%`. Technology replacing a role permanently is structural unemployment.
5. **(a) 5.0%; (b) -1% approximate real rate.** `((126 - 120) / 120) × 100% = 5.0%`; `Real ≈ 4% - 5% = -1%` (her savings lost ~1% in real buying power).

</details>
