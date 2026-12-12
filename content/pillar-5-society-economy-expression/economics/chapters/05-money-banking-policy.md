# Module 5: Macroeconomics II: Money, Banking, Central Banks & Fiscal Policy

> **Big Question:** If you deposit $1,000 in a bank, and the bank lends $900 to your neighbor—who spends it at a bike shop that deposits the $900—how did $1,000 suddenly turn into $1,900 of spendable money?
> **Reading Time:** ~18 minutes (6 bite-sized lessons) | **Prerequisites:** Modules 1–4

## Roadmap: What You'll Unlock

- Discover what **money** really is, why fiat cash holds value, and how economists measure **M1** vs. **M2**.
- See how commercial banks create money through **fractional reserve banking**—and why **deposit insurance** stops bank runs.
- Step inside a **central bank** (Fed, ECB, RBI, BoE) to see how interest rates, **Open Market Operations**, and **Quantitative Easing** steer the economy.
- Explore the **Phillips Curve** short-run trade-off—and what happens when **stagflation** breaks the rules.
- Decode government budgets: **progressive vs. regressive taxes** (busting the tax-bracket myth!), **deficits vs. national debt**, and **fiscal policy**.
- Trace the **Spending Multiplier**, weigh **automatic stabilizers**, **time lags**, and **crowding out**, and see how monetary and fiscal policy interact.

---

## Lesson 5.1: What Money Really Is — From Barter to Digital Balances

Imagine your school bans cash and cards for a week. You have an extra graphing calculator and want a basketball. You find someone with a basketball—except she doesn't want a calculator, she wants headphones! Now you must hunt down a third student who has headphones and wants a calculator.

Trading goods directly for other goods is **barter**. Its fatal flaw is the **double coincidence of wants**: both people must hold *exactly* what the other wants at the exact same moment. Money solves that headache instantly.

### How Money Evolved

```text
  [1. Commodity] -> [2. Representative] -> [3. Fiat] -> [4. Digital]
   Gold, silver,     Paper receipts         Trust &      Electronic
   salt (value       redeemable for         legal        bank ledger
   of its own)       gold in a vault        decree       balances
```

1. **Commodity Money:** Items with intrinsic usefulness (gold coins, silver, salt) accepted in trade.
2. **Representative Money:** Paper receipts backed by gold or silver stored in a vault.
3. **Fiat Money:** Modern dollars, euros, rupees, pounds, and yen—money by government decree, *not* backed by gold. Why does a $20 bill buy tacos? **Social trust** (everyone expects everyone else to accept it, and governments accept it for taxes).
4. **Digital Balances:** Today, over 90% of money isn't paper bills at all—it lives as trusted electronic balances moving across bank computers.

### The 3 Functions of Money

True money performs three jobs:
1. **Medium of Exchange:** Widely accepted to buy goods and services (eliminating barter).
2. **Unit of Account:** A shared price yardstick (much clearer to say "a bike costs $300" than "a bike costs 20 pizzas").
3. **Store of Value:** Preserves purchasing power so you can earn today and spend later—unless high inflation erodes it!

### Measuring the Money Supply: M1 vs. M2

Economists group money by **liquidity**—how fast and easily you can spend it:
- **M1 (Immediate Spending Money):** Physical **currency** (coins and bills held by the public) plus **checking-account deposits** (and today, easily spendable deposit accounts you can swipe instantly).
- **M2 (Broader Money):** Everything in **M1** *plus* "near-money" like **savings accounts**, small **certificates of deposit (CDs)**, and **retail money market funds**—assets you can quickly convert into cash. *(Note: Since 2020, the U.S. Fed includes savings deposits inside M1 too because banking apps made transfers instant, though the liquidity-ladder idea stays the same!)*

*Watch out:* **Credit cards are NOT part of M1 or M2!** Swiping a credit card takes out a short-term loan—it doesn't spend money you already own.

> **Pause & Predict:** During Zimbabwe's hyperinflation from Module 4, citizens stopped saving local cash and started pricing apartments in U.S. dollars instead. Which of the **three functions of money** broke down first, second, and last?

<details>
<summary>Check Your Thinking</summary>

1. **Store of Value** fails first—holding cash even a week destroys its buying power.
2. **Unit of Account** fails next—prices change daily, so shops quote prices in stable foreign dollars.
3. **Medium of Exchange** collapses last once sellers refuse the currency altogether!

</details>

---

## Lesson 5.2: How Banks Work — And How They Literally Create Money

When Ryan deposits $1,000 into Horizon Bank, does a teller lock his exact fifty $20 bills in a box labeled "Ryan"? Nope! If banks locked up every dollar, they couldn't pay you interest or make home and business loans.

Commercial banks accept **deposits** (paying, say, **2%** interest) and issue **loans** (charging, say, **6%** interest). That `6% - 2% = 4%` gap is the **interest rate spread**, covering operating costs, loan losses, and profit.

Because depositors rarely withdraw all their cash on the exact same Tuesday, banks keep only a fraction on hand as **reserves** (vault cash + balances at the central bank) and lend out the rest. This **Fractional Reserve Banking** system means **commercial banks literally create checkable money when they lend!**

### Watching $1,000 Multiply Into $10,000

Suppose the **Reserve Ratio (`R`)** is **10% (`0.10`)**, so banks keep 10% and lend 90%. Follow **$1,000** of brand-new reserves deposited into Bank A:

| Round & Bank | New Deposit | Reserves Kept (10%) | New Loan (90%) | Cumulative Deposits |
| --- | --- | --- | --- | --- |
| Round 1 (Bank A) | $1,000.00 | $100.00 | $900.00 | **$1,000.00** |
| Round 2 (Bank B) | $900.00 | $90.00 | $810.00 | **$1,900.00** |
| Round 3 (Bank C) | $810.00 | $81.00 | $729.00 | **$2,710.00** |
| Round 4 (Bank D) | $729.00 | $72.90 | $656.10 | **$3,439.00** |
| **Final Total** | **$10,000.00** | **$1,000.00** | **$9,000.00** | **$10,000.00** |

Stop at Round 2—there's our Big Question answered! Ryan still has **$1,000** in his checking account at Bank A. Meanwhile, Bank A lent **$900** to Maya, who bought an e-bike from Sam, who deposited **$900** in Bank B! Both balances are spendable right now—**$1,900** in deposits backed by the original $1,000 (paired with Maya's $900 debt).

Across all rounds, the **Simple Money Multiplier** sets the theoretical ceiling:

`Simple Money Multiplier = 1 / Reserve Ratio (R)`

With `R = 0.10`: `Multiplier = 1 / 0.10 = 10` -> `$1,000 × 10 = $10,000` maximum total deposits (`$1,000` initial deposit + `$9,000` in newly created loans!). *(Note: if Ryan had deposited $1,000 of existing paper cash from his wallet, M1 starts unchanged as cash converts to checking, and the $9,000 of new loans creates a net +$9,000 increase in M1!)*

### Why the Real Multiplier Is Smaller—and What Stops Bank Runs

Two real-world leaks shrink the actual multiplier:
1. **People hold cash (currency drain):** Any bills kept in wallets don't get re-deposited and re-lent.
2. **Banks hold excess reserves:** During recessions, banks often keep extra cash safely parked instead of making risky loans.

And what if a rumor scares *every* depositor into demanding cash on the same afternoon? Because 90% of deposits are tied up in mortgages and business loans, even a healthy bank runs out of cash—a self-fulfilling **bank run**! After waves of 1930s bank runs, the U.S. created **deposit insurance** via the **FDIC (Federal Deposit Insurance Corporation)**, insuring up to **$250,000 per depositor, per insured bank** (with similar agencies worldwide). Knowing your money is guaranteed stops the panic before it starts.

> **Pause & Predict:** Suppose the Reserve Ratio is **20%** (`0.20`).
> (a) What is the Simple Money Multiplier?
> (b) If **$500** of brand-new reserves enters Bank A as a deposit, what is the maximum total deposits generated?
> (c) Does raising the reserve ratio *expand* or *shrink* money creation?

<details>
<summary>Check Your Thinking</summary>

- **(a)** `1 / 0.20 = 5`.
- **(b)** `$500 × 5 = $2,500` total deposits (`$500` initial + `$2,000` in newly created loans).
- **(c)** Raising the reserve ratio **shrinks** money creation because banks must hold back more reserves and lend less.

</details>

---

## Lesson 5.3: Central Banks & Monetary Policy — Gas Pedal and Brake

Think of a national economy like a train climbing hills: too slow, and workers lose jobs; too fast, and the engine overheats with inflation. Who steers the gas pedal and brake?

That is the job of an independent **Central Bank**—the nation's "bank for banks," such as the **Federal Reserve ("the Fed")** in the U.S., the **European Central Bank (ECB)**, the **Reserve Bank of India (RBI)**, or the **Bank of England (BoE)**. Central banks stay independent from short-term election politics so leaders aren't tempted to print extra money before an election and trigger inflation later.

### The Dual Mandate & The 4 Tools of Monetary Policy

The U.S. Fed operates under a **Dual Mandate**: **price stability** (low, steady inflation around ~2%) and **maximum employment**. (Central banks like the ECB make price stability their primary mandate while supporting broader stability.)

To hit these targets, central banks use **monetary policy** through four tools:
1. **Policy Interest Rates:** Adjusting the benchmark overnight lending rate (such as the Fed's **Federal Funds Rate**, guided by rates paid on bank reserves). Move this master knob up or down, and mortgage, auto, credit card, and business loan rates ripple in the same direction!
2. **Open Market Operations (OMO):** Buying or selling government bonds in the open market.
   - **Buy bonds = Bigger money supply:** Central bank pays sellers with new bank reserves -> rates fall -> more borrowing!
   - **Sell bonds = Smaller money supply:** Buyers hand reserves to the central bank -> rates rise -> less borrowing!
3. **Reserve Requirements:** Raising or lowering the minimum reserve ratio banks must hold. *(Note: Since 2020, the U.S. Fed set required reserves to 0% and relies on policy rates and reserve interest, while central banks like the RBI still actively adjust cash reserve ratios.)*
4. **Quantitative Easing (QE):** When a deep crisis pushes policy rates all the way to **0%** and the economy *still* stalls, the central bank creates digital reserves to buy massive amounts of *long-term* government bonds and mortgage securities directly—pushing down long-term rates (like 30-year mortgages) and unfreezing credit markets.

```text
EXPANSIONARY ("Gas Pedal" — Fight Recession):
  Cut Rate / Buy Bonds / QE -> Cheaper loans -> More C & I
  -> AD shifts RIGHT -> Output UP, Unemployment DOWN

CONTRACTIONARY ("Brake" — Fight High Inflation):
  Raise Rate / Sell Bonds   -> Costlier loans -> Less C & I
  -> AD shifts LEFT  -> Inflation COOLS (slower growth risk)
```

---

## Lesson 5.4: The Phillips Curve & Stagflation — When Goals Collide

Notice the tension in Lesson 5.3? Stepping on the gas cuts unemployment *but* pushes up inflation. Hitting the brake cools inflation *but* risks job losses!

In 1958, economist A.W. Phillips documented this exact inverse short-run pattern in British data—now called the **Phillips Curve**:
- When **AD surges**, firms compete fiercely for scarce workers, raising wages and product prices (**low unemployment + higher inflation**).
- When **AD slumps**, jobs are scarce, wage growth stalls, and prices cool (**high unemployment + lower inflation**).

```text
Inflation (%)
  ^
  | \
  |  * Boom (High AD): Low unemployment, higher inflation
  |   \
  |    \  Short-Run Phillips Curve (SRPC)
  |     \
  |      * Recession (Low AD): High unemployment, low inflation
  +----------------------------------------> Unemployment (%)
```

### Stagflation: When the Trade-Off Breaks

In the 1970s, soaring global oil prices proved the short-run trade-off isn't a permanent menu. Countries got slammed by **stagflation**—**stag**nant growth (high unemployment) AND high in**flation** at the same time!

How? A sharp negative supply shock shifts **SRAS left** (Lesson 4.6), cutting output *and* pushing prices up—shifting the entire Short-Run Phillips Curve outward (worse inflation at every unemployment rate). Even worse, once people *expect* high inflation, they bake raises and price hikes into every contract automatically. That's why economists say the **Long-Run Phillips Curve** is **vertical** at the Natural Rate of Unemployment: you can't permanently buy lower unemployment with higher inflation!

> **Pause & Predict:** A global energy shock hits a nation with **9% inflation** AND **8% unemployment** (stagflation). If the central bank aggressively cuts interest rates to create jobs, what is the big danger?

<details>
<summary>Check Your Thinking</summary>

Cutting interest rates pushes **AD right**, which may briefly help jobs *but* pours fuel on 9% inflation—risking runaway price hikes and locking in high inflation expectations! Conversely, hiking rates cools inflation *but* worsens unemployment in the short run. Supply shocks leave central banks with zero painless choices.

</details>

---

## Lesson 5.5: Government Budgets, Taxes & National Debt

While central banks steer **monetary policy**, elected lawmakers run **fiscal policy**—setting **taxes (`T`)**, **government purchases (`G`)**, and **transfer payments** (pensions, unemployment insurance, food aid).

### Three Tax Structures

- **Progressive Tax:** Higher incomes pay a higher *percentage* of income (e.g., national income taxes).
- **Proportional Tax ("Flat Tax"):** Everyone pays the exact same percentage regardless of income.
- **Regressive Tax:** Takes a *higher percentage* of income from lower-income families than wealthy ones—even at the same sticker rate!
  - *Example (10% sales tax):* A family earning `$25,000` spends `$20,000` on necessities -> pays `$2,000` (`8.0%` of income). A family earning `$250,000` spends `$50,000` on taxable goods -> pays `$5,000` (`2.0%` of income!).

### Marginal vs. Average Tax Rates: Busting the Tax-Bracket Myth!

You've probably heard someone warn: *"Don't take a raise that bumps you into a higher tax bracket, or you'll take home less money!"* Let's prove that myth false with **Econia's** progressive tax buckets:
- **Bucket 1 (`$0–$10,000`):** `10%`
- **Bucket 2 (`$10,001–$50,000`):** `20%`
- **Bucket 3 (`Over $50,000`):** `30%`

```text
  Jordan earns $51,000 (a $1,000 raise into the 30% bracket!)
  +--------------------------------------+
  | Bucket 3 (>$50k):    $1,000 x 30%    | =   $300 (ONLY the raise!)
  +--------------------------------------+
  | Bucket 2 ($10k-50k): $40,000 x 20%   | = $8,000 (unchanged)
  +--------------------------------------+
  | Bucket 1 ($0-10k):   $10,000 x 10%   | = $1,000 (unchanged)
  +--------------------------------------+
  Total Tax = $9,300 | Average Rate = 18.24% | Take-Home = $41,700
```

- **At `$50,000`:** Tax = `$1,000 + $8,000 = $9,000` (`18.0%` average rate; `20%` marginal rate). Take-home pay = **$41,000**.
- **At `$51,000`:** ONLY the extra `$1,000` above `$50,000` is taxed at the **30% marginal tax rate** (`$300`)! Total tax = `$9,300` (`18.24%` **average tax rate**). Take-home pay = **$41,700**—Jordan keeps **$700 MORE**! Always take the raise!

### Budget Deficit vs. Surplus vs. National Debt (Flow vs. Stock!)

Picture a bathtub:
- **Budget Deficit (*flow* — per year):** One year's shortfall when `Spending > Taxes` (water pouring *into* the tub this year, financed by selling **government bonds**).
- **Budget Surplus (*flow* — per year):** When `Taxes > Spending` (water draining *out*).
- **National Debt (*stock* — cumulative total):** The *total water currently in the tub*—all past annual deficits added together, minus any surpluses!

Check the math: if National Debt starts at `$500B` and the government runs a `$40B` deficit this year, debt climbs to `$540B`. Cutting next year's deficit in half to `$20B` *still* pushes debt up to `$560B`—only a **surplus** shrinks total debt! Economists judge sustainability via the **Debt-to-GDP Ratio** (`Debt / GDP`), comparing what a nation owes to what it earns.

> **Pause & Predict:** Using Econia's brackets (`10%` up to `$10k`, `20%` from `$10k–$50k`, `30%` over `$50k`), find Maya's **total tax**, **marginal tax rate**, **average tax rate**, and **take-home pay** if she earns **$60,000**.

<details>
<summary>Check Your Thinking</summary>

- Bucket 1 (`$10,000 × 10%`) = `$1,000`; Bucket 2 (`$40,000 × 20%`) = `$8,000`; Bucket 3 (`$10,000 × 30%`) = `$3,000`.
- **Total Tax** = `$12,000` | **Marginal Rate** = `30%` | **Average Rate** = `$12,000 / $60,000 = 20.0%` | **Take-Home Pay** = `$48,000`.

</details>

---

## Lesson 5.6: Fiscal Policy — Multipliers, Limits & Policy Teamwork

During a recession, lawmakers can deploy **expansionary fiscal policy** (raising `G`, boosting transfers, or cutting `T`) to shift **AD right**. During an overheating inflationary boom, they can use **contractionary fiscal policy** (cutting `G` or raising `T`) to shift **AD left**.

### The Spending Multiplier

Suppose the government spends **$100 million** building new schools during a slump, and households spend **80 cents** of every extra dollar (**Marginal Propensity to Consume, `MPC = 0.80`**; saving `MPS = 0.20`):

| Round | Who Gets Paid? | Extra Income | Spent (`MPC = 0.80`) | Saved (`MPS = 0.20`) |
| --- | --- | --- | --- | --- |
| Round 1 | Construction workers | $100.00M | $80.00M | $20.00M |
| Round 2 | Groceries & shops | $80.00M | $64.00M | $16.00M |
| Round 3 | Restaurants & barbers | $64.00M | $51.20M | $12.80M |
| Round 4 | Mechanics & gyms | $51.20M | $40.96M | $10.24M |
| **Total** | **Whole Economy** | **$500.00M** | **$400.00M** | **$100.00M** |

`Spending Multiplier = 1 / (1 - MPC)` (equivalently `1 / MPS`)

With `MPC = 0.80`: `Multiplier = 1 / (1 - 0.80) = 1 / 0.20 = 5` -> `$100M × 5 = $500 million` theoretical boost! *(Compare a `$100M` tax cut: households save `$20M` right away and spend `$80M` in Round 1, yielding `$80M × 5 = $400M`—slightly smaller first-round punch than direct spending!)* In reality, taxes, imports, and capacity limits shrink the real-world multiplier well below 5 (often `0.5` to `2.0`).

### Built-In Helpers & Real-World Limits

1. **Automatic Stabilizers:** Even without a single new vote, **progressive income taxes** and **unemployment insurance** automatically cushion downturns (lower tax bills + automatic unemployment checks) and gently cool booms (higher tax receipts + fewer payouts).
2. **Time Lags:** New ("discretionary") fiscal laws suffer from **recognition lag** (spotting the slump), **legislative lag** (political debate), and **implementation lag** (pouring concrete)—so stimulus can arrive *after* recovery starts, fueling inflation.
3. **Crowding Out:** Heavy government borrowing can raise interest rates, making private loans pricier and reducing private investment (`I`). Trade-off: minimal during deep slumps with near-zero rates, much bigger near full employment!

### Monetary vs. Fiscal Policy: Teamwork or Tug-of-War

| Feature | Monetary Policy | Fiscal Policy |
| --- | --- | --- |
| **Who Runs It?** | Independent Central Bank | Elected Lawmakers & Executive |
| **Main Tools** | Policy rates, OMO, QE | Spending (`G`), transfers, taxes (`T`) |
| **Speed** | Fast (days) | Slower for new bills (fast via automatic stabilizers) |
| **Strength** | Nimble; insulated from politics | Targeted aid; works even at 0% interest rates |
| **Key Risk** | Weak if banks won't lend at 0% | Gridlock, rising debt, crowding out |

In severe crises (2008, 2020), both **team up** to rescue `AD`. Other times they play **tug-of-war**: big deficit stimulus during a booming economy forces the central bank to hike interest rates even higher to hold inflation down!

> **Pause & Predict:** During a recession, `MPC = 0.75` and the government spends **$20 billion** fixing bridges.
> (a) Find the textbook Spending Multiplier and maximum total boost to GDP.
> (b) Name one real-world reason the actual boost could be smaller.

<details>
<summary>Check Your Thinking</summary>

- **(a)** `Multiplier = 1 / (1 - 0.75) = 1 / 0.25 = 4` -> `$20B × 4 = $80 billion` maximum boost.
- **(b)** Leakages into **imports** or **taxes**, **time lags** delaying spending, or **crowding out** if borrowing pushes up interest rates.

</details>

---

## Common Myths Busted

1. **Myth: "A raise that puts you in a higher tax bracket can shrink your take-home pay."**
   *Reality:* False! Progressive brackets only apply the higher marginal rate to dollars *above* the cutoff—never your entire paycheck.
2. **Myth: "Banks just lock your deposit in a vault until you withdraw it."**
   *Reality:* Under fractional reserve banking, banks lend most deposits out, creating checkable money while **FDIC deposit insurance** prevents bank runs.
3. **Myth: "The budget deficit and national debt are the same thing."**
   *Reality:* Deficit is one year's shortfall (*flow*); debt is the cumulative total of all past deficits minus surpluses (*stock*).
4. **Myth: "Printing more money makes a country richer."**
   *Reality:* Printing cash doesn't build extra farms or factories. Past full capacity, excess money creation just sparks inflation or hyperinflation.

---

## Real-World Spotlight

### 1970s Stagflation & Paul Volcker's Rate Shock (1973–1982)
Two global oil embargoes (1973, 1979) shifted **SRAS left**, hitting the U.S. with over **13% inflation** alongside rising unemployment (**stagflation**). In 1979, Fed Chair **Paul Volcker** slammed the monetary brakes, pushing the federal funds rate briefly above **19%**. It triggered a painful recession (over 10% unemployment), *but* crushed inflation below 4% by 1983 and restored decades of price stability—a textbook lesson in contractionary policy and credibility.

### Teamwork in Crisis: 2008 & 2020–2023
During both the **2008 financial crisis** and **2020 COVID-19 lockdowns**, central banks cut rates near **0%** and launched trillions in **Quantitative Easing**, while governments passed massive **fiscal relief** (unemployment aid, business loans, direct checks), preventing a second Great Depression. In 2021–2022, booming post-lockdown demand collided with supply-chain bottlenecks and an energy shock, igniting 40-year-high inflation—prompting central banks worldwide to hike rates rapidly through 2022–2023 to cool prices.

---

## 1-Minute Cheat Sheet

- **Money & Supply:** Solves barter's *double coincidence of wants* via **Medium of Exchange**, **Unit of Account**, and **Store of Value**. **M1** = cash + checking; **M2** = M1 + near-money (savings, CDs, money market funds). Credit cards are loans, not money.
- **Banks & Multiplier:** Fractional reserve lending creates deposits: `Simple Money Multiplier = 1 / Reserve Ratio` (shrunk in practice by cash holding & excess reserves). **FDIC** stops bank runs.
- **Monetary Policy:** Central banks (Fed, ECB, RBI, BoE) use policy rates, **OMO** (*Buy = Bigger, Sell = Smaller*), reserve requirements, and **QE** to balance price stability & employment.
- **Phillips Curve & Stagflation:** Short-run trade-off from `AD` shifts; negative `SRAS` shocks cause **stagflation** and shift the curve outward.
- **Taxes, Deficits & Fiscal Multiplier:** Know progressive/proportional/regressive taxes and **marginal vs. average** rates! Deficit = flow; Debt = stock. `Spending Multiplier = 1 / (1 - MPC)`. Weigh automatic stabilizers, time lags, and crowding out.

---

## Quick Self-Check (5 Questions)

1. **Money Supply:** Which is **NOT** part of M1 or M2: (a) a $20 bill, (b) $600 in checking, (c) a $3,000 credit card limit, or (d) $1,500 in savings?
2. **Money Multiplier:** With a **25%** (`0.25`) reserve ratio and `$2,000` of brand-new reserves deposited in Bank A, find the **Simple Money Multiplier** and **maximum total deposits**.
3. **Central Banker:** Inflation hits **8%** while unemployment is **3.5%**. Should the central bank use **expansionary** or **contractionary** policy, **buy** or **sell** bonds, and **raise** or **lower** interest rates?
4. **Tax Buckets:** Under brackets of **10%** up to `$20,000` and **25%** above `$20,000`, Alex earns **$30,000**. Find Alex's **total tax**, **marginal tax rate**, and **average tax rate**.
5. **Spending Multiplier:** With `MPC = 0.50` and **$50 billion** in new government spending during a recession, find the **Spending Multiplier** and maximum GDP boost—and define **crowding out** in one sentence.

<details>
<summary>Answers & Explanations</summary>

1. **(c) A $3,000 credit card limit.** A credit card is a short-term loan, not money owned.
2. **Multiplier = 4; Maximum Total Deposits = $8,000.** `1 / 0.25 = 4`; `$2,000 × 4 = $8,000` (`$2,000` initial + `$6,000` newly created loans).
3. **Contractionary; SELL bonds; RAISE policy interest rates.** Selling bonds drains reserves and higher rates cool borrowing, shifting **AD left** to lower inflation.
4. **Total Tax = $4,500; Marginal Rate = 25%; Average Rate = 15.0%.** `($20,000 × 10%) + ($10,000 × 25%) = $2,000 + $2,500 = $4,500`; `$4,500 / $30,000 = 15.0%`.
5. **Multiplier = 2; Maximum Boost = $100 billion.** `1 / (1 - 0.50) = 2`; `$50B × 2 = $100B`. **Crowding out** occurs when heavy government borrowing pushes up interest rates and reduces private business and household investment (`I`).

</details>
