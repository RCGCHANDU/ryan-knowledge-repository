# Level 5: Secrets, Lies & Detective Work — Bayesian Games & Signaling

> **Chapter Hero Card**
> - **Level:** 5 of 8 — *Hidden Types, Credible Signals & Persuasion*
> - **Reading Time:** ~25 minutes
> - **What You'll Unlock:** The four information words people mix up all the time, **Bayes' Rule** without fear, **Bayesian Nash Equilibrium**, why bad used bikes drive out good ones (**Market for Lemons**), why peacocks grow giant tails (**Signaling & Perfect Bayesian Equilibrium**), **Screening & Moral Hazard**, and how an *honest* test can double your chances (**Bayesian Persuasion**)!
> - **Prerequisite Check:** You should know Nash Equilibrium ([Level 1](./01-foundations-and-normal-form.md)), expected value ([Level 2](./02-mixed-strategies-and-minimax.md)), and game trees with information sets ([Level 3](./03-dynamic-games-and-trees.md)). Need a quick refresher? Check [Ryan's Math Toolkit](./09-math-toolkit-glossary-and-challenges.md).

---

## 1. The Four Information Words (Never Mix Them Up Again!)

### The Story
Suppose you sit down to play two very different games with a friend: **Rock-Paper-Scissors** and **Texas Hold'em Poker**. In both games, something is hidden from you—yet game theorists treat them as *completely different* kinds of secrecy!

Why? Because there are **two separate questions** to ask about any game:
1. **Do you know every player's payoffs and traits ("types")?** $\implies$ **Complete vs. Incomplete Information**
2. **Do you see every move made before your turn?** $\implies$ **Perfect vs. Imperfect Information**

Here is your cheat-grid so you never tangle these four terms:

| | **Perfect Information** (You see every previous move—turns alternate openly) | **Imperfect Information** (Some moves happen simultaneously or in secret) |
| :--- | :--- | :--- |
| **Complete Information** (Everyone knows all payoffs & rules—no secret player types) | **Chess, Tic-Tac-Toe, 5-Pirate Gold** (Total transparency!) | **Rock-Paper-Scissors, Matching Pennies, Prisoner's Dilemma** (You know what they want, just not what they just picked!) |
| **Incomplete Information** (At least one player has a secret type, skill, or private value) | **Sequential Job Interview** *(you watch every move openly, yet still don't know the applicant's hidden skill!)* | **Poker, eBay Auctions, Used-Bike Shopping** (Hidden cards/values AND hidden or simultaneous moves!) |

> **Common Trap!**
> People often say "imperfect information" when they mean "incomplete information." Keep the memory hook crisp: **Imperfect = hidden MOVES; Incomplete = hidden TYPES (secret payoffs or secret quality)!** *(Fun math twist coming in Section 3: John Harsanyi showed we can treat a hidden type as a hidden move made by "Nature" at the start of the game!)*

---

## 2. Gentle Math Micro-Bridge: Bayes' Rule via Counting Out of 100

Before you can outsmart players who have secrets, you need a detective superpower: **how to update your belief when a new clue arrives**.

### The Story: The Sneaker Authenticity Scanner
Suppose you are buying rare sneakers online. In this marketplace, **20 out of every 100** pairs are **Fake**, and **80 out of every 100** pairs are **Real**.

You download a phone scanner app to inspect a photo. The app is pretty good, though not perfect:
- If a sneaker is **Fake**, the app flashes **RED ALERT** **90%** of the time (and mistakenly says Green 10% of the time).
- If a sneaker is **Real**, the app mistakenly flashes **RED ALERT** **10%** of the time (and correctly says Green 90% of the time).

You scan a pair, and your screen flashes **RED ALERT**! Most people immediately think, *"Whoa, the app is 90% accurate, so there's a 90% chance these sneakers are fake!"*

**Hold on—let's count 100 sneakers instead of guessing!**

| Sneaker Reality | Flashes RED ALERT | Flashes GREEN | Row Total |
| :--- | :---: | :---: | :---: |
| **Fake (20 pairs)** | $90\% \text{ of } 20 = \mathbf{18}$ | $10\% \text{ of } 20 = \mathbf{2}$ | **20** |
| **Real (80 pairs)** | $10\% \text{ of } 80 = \mathbf{8}$ | $90\% \text{ of } 80 = \mathbf{72}$ | **80** |
| **Column Total** | **$18 + 8 = \mathbf{26}$** | **$2 + 72 = \mathbf{74}$** | **100** |

### Step-by-Step Walkthrough
Because your phone flashed **RED ALERT**, you are standing inside the **RED ALERT column**—just **26 sneakers** out of the original 100!

Out of those 26 Red Alerts, how many are actually Fake? Exactly **18**!
$$P(\text{Fake} \mid \text{Red Alert}) = \frac{18}{26} = \frac{9}{13} \approx 69.2\%$$

Whoa—not 90%, only about **69.2%**! Why? Because there were **four times as many Real sneakers** to begin with (80 vs. 20), so even a tiny 10% false-alarm rate on Real sneakers created 8 false alarms!

### Official Term: Bayes' Rule
What you just did with that 100-sneaker table is **Bayes' Rule** (named after 18th-century mathematician Thomas Bayes):

$$P(A \mid B) = \frac{P(B \mid A) \cdot P(A)}{P(B)}$$

Read the vertical bar $\mid$ as **"given"**:
- **$P(A)$** is your **Prior Belief** (before seeing the clue: $20\% = 0.20$ Fake).
- **$P(B \mid A)$** is the **Likelihood** (chance of Red Alert if Fake: $0.90$).
- **$P(B)$** is the total chance of seeing the clue across *all* possibilities: $(0.90 \times 0.20) + (0.10 \times 0.80) = 0.18 + 0.08 = 0.26$.
- **$P(A \mid B)$** is your updated **Posterior Belief**: $\frac{0.18}{0.26} = \frac{9}{13} \approx 69.2\%$.

> **Common Trap!**
> Never confuse **$P(\text{Red Alert} \mid \text{Fake}) = 90\%$** with **$P(\text{Fake} \mid \text{Red Alert}) = 69.2\%$**! Forgetting how common or rare something is at the start is called **Base-Rate Neglect**—and drawing a quick "Out of 100" table protects you from it every single time!

---

### Pause & Try It, Ryan! #1: The School Spam Filter
Out of 100 emails sent to your school inbox, **10** are sneaky **Phishing scams** and **90** are **Safe emails**. Your spam filter catches **90%** of Phishing emails (putting them in Quarantine) and accidentally quarantines **10%** of Safe emails. An email lands in Quarantine—what is the exact probability it is actually a Phishing scam?

<details>
<summary>Tap to reveal step-by-step answer</summary>

Build the **Out of 100** counting table:
- **Phishing (10 emails):** $90\%$ of $10 = \mathbf{9}$ Quarantined; $1$ slips through.
- **Safe (90 emails):** $10\%$ of $90 = \mathbf{9}$ Quarantined; $81$ go to inbox.

Total emails in Quarantine $= 9 + 9 = 18$.
Of those 18 quarantined emails, 9 are Phishing:
$$P(\text{Phishing} \mid \text{Quarantined}) = \frac{9}{18} = \frac{1}{2} = \mathbf{50\%}$$

**Answer:** Exactly **50%**—a literal coin flip! Because Safe emails outnumber Phishing emails 9-to-1, the false alarms match the real catches!
</details>

---

## 3. Bayesian Games & Bayesian Nash Equilibrium (Harsanyi's Trick)

### The Story: The After-School Basketball Court
You walk up to the school's one open basketball hoop at the exact same moment as a transfer student, **Alex**. You both must decide simultaneously whether to **Claim** the hoop for solo drills or **Share** it for a friendly group shootaround.

Here is the catch: **you don't know Alex's personality yet!** From chatting with classmates, you believe:
- There is a **60% chance** Alex is **Chill** (loves sharing, hates arguing).
- There is a **40% chance** Alex is **Tough** (loves owning the whole court, hates backing down).

Alex *knows* whether they are Chill or Tough. You only know the 60/40 odds!

### John Harsanyi's Genius Trick: Meet "Player 0 (Nature)"
For years, game theorists were stuck: how can you draw a payoff matrix when you don't even know which matrix you're playing?

In 1967, Nobel laureate **John Harsanyi** invented a brilliant workaround. Imagine an invisible **Player 0 called Nature** who rolls a secret die before the game starts and deals Alex their **type** (Chill or Tough), whispering it only in Alex's ear:

```mermaid
flowchart TD
    N["Nature (Player 0)"] -->|"60% chance"| C["Alex is Chill (Plays Chill Matrix)"]
    N -->|"40% chance"| T["Alex is Tough (Plays Tough Matrix)"]
```

Now both games are laid out in full view! Here are the payoffs (Ryan, Alex):

**World 1: Alex is Chill (60% probability)**

| Ryan \ Chill Alex | Claim | Share |
| :--- | :---: | :---: |
| **Claim** | $(0, 0)$ | $(5, 2)$ |
| **Share** | $(2, 4)$ | $(4, 5)$ |

**World 2: Alex is Tough (40% probability)**

| Ryan \ Tough Alex | Claim | Share |
| :--- | :---: | :---: |
| **Claim** | $(0, 3)$ | $(5, 0)$ |
| **Share** | $(2, 6)$ | $(4, 2)$ |

### Step-by-Step Walkthrough: Solving for Bayesian Nash Equilibrium (BNE)
Notice what Alex's strategy looks like: it is a **contingent plan** saying *"What I do if I'm Chill, and what I do if I'm Tough."*

**Step 1 — Check Chill Alex's best move (World 1):**
- If Ryan plays Claim: Share gives $2 > 0$ (Claim).
- If Ryan plays Share: Share gives $5 > 4$ (Claim).
So **Share strictly dominates Claim for Chill Alex!**

**Step 2 — Check Tough Alex's best move (World 2):**
- If Ryan plays Claim: Claim gives $3 > 0$ (Share).
- If Ryan plays Share: Claim gives $6 > 2$ (Share).
So **Claim strictly dominates Share for Tough Alex!**

**Step 3 — Find Ryan's Best Response to Alex's plan `(Chill -> Share, Tough -> Claim)`:**
You don't know which Alex is standing across from you, so you compute your **expected payoff** across both worlds!
- If you play **Claim**:
  - 60% of the time (vs. Chill playing Share): you get **$5$**.
  - 40% of the time (vs. Tough playing Claim): you get **$0$** (ugly argument!).
  $$E(\text{Claim}) = 0.6(5) + 0.4(0) = 3.0 + 0 = \mathbf{3.0}$$
- If you play **Share**:
  - 60% of the time (vs. Chill playing Share): you get **$4$**.
  - 40% of the time (vs. Tough playing Claim): you get **$2$**.
  $$E(\text{Share}) = 0.6(4) + 0.4(2) = 2.4 + 0.8 = \mathbf{3.2}$$

Since $3.2 > 3.0$, your unique best move is **Share**!

### Official Term: Bayesian Nash Equilibrium (BNE)
In a **Bayesian Game**, a **Bayesian Nash Equilibrium (BNE)** is a list of strategies—one for every possible *type* of every player—where each player's move maximizes their **expected payoff** given their beliefs about everyone else's hidden types and strategies.

In our basketball game, the unique BNE is:
- **Ryan:** Play **Share**.
- **Alex:** Play **Share if Chill; Claim if Tough**.

*Quick sanity twist:* What if you heard Alex was only **20% likely** to be Tough ($80\%$ Chill)? Let's check!
- $E(\text{Claim}) = 0.8(5) + 0.2(0) = \mathbf{4.0}$
- $E(\text{Share}) = 0.8(4) + 0.2(2) = 3.2 + 0.4 = \mathbf{3.6}$

Now $4.0 > 3.6$, so you switch to **Claim**! Notice how beliefs directly steer strategy—the exact tipping point is when the chance of Tough hits $q = \frac{1}{3}$ (since $5(1 - q) = 4(1 - q) + 2q \implies 5 - 5q = 4 - 2q \implies 1 = 3q \implies q = \frac{1}{3} \approx 33.3\%$).

---

## 4. Adverse Selection: The Market for Lemons

### The Story: The Used Mountain-Bike Disaster
Now let's watch what happens when one side of a trade has a secret. Imagine a town marketplace with **100 used mountain bikes** for sale:
- **50 bikes are Peaches** (smooth gears, spotless frame).
- **50 bikes are Lemons** (secretly bent axle that costs a fortune to repair).

**Asymmetric Information:** Every *seller* knows whether their bike is a Peach or a Lemon. *Buyers* cannot tell from online photos—every bike looks shiny!

Here is what each bike is truly worth to Sellers and Buyers:

| Bike Quality | Seller's Minimum Price | Buyer's Maximum Value | Potential Gain from Trade |
| :--- | :---: | :---: | :---: |
| **Peach (50% of bikes)** | 200 dollars | 240 dollars | **+40 dollars** (huge win-win!) |
| **Lemon (50% of bikes)** | 80 dollars | 100 dollars | **+20 dollars** (still win-win!) |

Notice something awesome first: if everyone were honest, **every single bike could be traded at a profit for both sides** (Peaches at 220 dollars, Lemons at 90 dollars)!

### Step-by-Step Walkthrough: How Secrets Kill the Market
Watch what happens when Buyers have to guess:
1. **Buyers calculate the average value:** If all 100 bikes (50% Peaches, 50% Lemons) are listed for sale, what is a random bike worth to a Buyer?
   $$E(\text{Buyer Value}) = 0.5(240) + 0.5(100) = 120 + 50 = \mathbf{170 \text{ dollars}}$$
   So Buyers refuse to pay a penny more than **170 dollars**.
2. **Peach sellers walk away!** Wait—a Peach is worth **200 dollars** to its own owner! Selling it for 170 dollars means losing 30 dollars. So **every single Peach seller pulls their bike off the website!**
3. **Buyers figure it out:** Wait a second! If no Peach owner would ever accept 170 dollars, then *every bike still listed must be a Lemon!*
4. **The price crashes:** Buyers slash their maximum offer down to **100 dollars**, and **only Lemons get sold!**

### Official Term & Why It Matters
Economist **George Akerlof** won the 2001 Nobel Prize for this paper, *The Market for Lemons* (1970). The collapse is called **Adverse Selection**: when hidden quality makes good types drop out, leaving an "adverse" (worse-than-average) pool of bad types behind!

You just witnessed a market failure where **40 dollars of free win-win value per Peach vanishes into thin air** purely because of hidden information.

> **Common Trap!**
> People sometimes blame "greedy buyers" for refusing to pay 220 dollars. Buyers aren't being stingy—if they blindly offered 220 dollars, Lemon owners would gleefully sell them 100-dollar junk bikes for 220 dollars! The real villain is **asymmetric information**.

---

### Pause & Try It, Ryan! #2: Can the Bike Market Survive?
Keep the exact same valuations (Peach: Seller 200 / Buyer 240; Lemon: Seller 80 / Buyer 100), **except** suppose this town takes amazing care of its bikes: **75% are Peaches** and only **25% are Lemons**. Does the Peach market survive now?

<details>
<summary>Tap to reveal step-by-step answer</summary>

Calculate the Buyer's expected value if all bikes stay on the market:
$$E(\text{Buyer Value}) = 0.75(240) + 0.25(100) = 180 + 25 = \mathbf{205 \text{ dollars}}$$

Compare **205 dollars** to the Peach Seller's minimum price of **200 dollars**:
Since $205 > 200$, Peach sellers *are* willing to sell at a price like 202 dollars! (And Lemon sellers gladly sell at 202 dollars too since $202 > 80$.)

**Answer:** **Yes! Both Peaches and Lemons trade!** Adverse selection doesn't automatically kill *every* market—it only triggers unraveling when the average quality drops below what good sellers need to stay in!
</details>

---

## 5. Signaling Games: Costly Signals vs. Cheap Talk

### The Story: How Does a Peach Prove It's a Peach?
If you own a Peach bike—or if you are a brilliant young programmer applying for a robotics summer camp—how do you prove you are the real deal?

First idea: **Just tell them!** Write *"I PROMISE this bike is a Peach!"* in giant capital letters.
Why doesn't that work? Because **words are free!** A Lemon seller can type those exact same capital letters at zero cost.

Game theorists call costless, unverifiable messages **Cheap Talk** (pioneered by Vincent Crawford and Joel Sobel, 1982).
- When interests **align** (telling a friend *"The pepperoni pizza is fresh right now!"*), cheap talk works great!
- When interests **clash** (a Lemon seller wanting a Peach price), cheap talk gets ignored!

So how DO you make someone believe you? Send a **Costly Signal**—something that is **much cheaper or easier for the High type to do than for the Low type!**

### Nature's Favorite Example: The Peacock's Tail
Why does a male peacock drag around an enormous, glittering tail that slows him down and yells *"EAT ME!"* to every tiger in the jungle?

Biologist **Amotz Zahavi** explained it with the **Handicap Principle**: growing and surviving with a giant glittering tail is *brutally costly* for a weak, sick peacock, while a super-healthy peacock can afford the handicap. The tail isn't cheap talk—it's a credible **costly signal** of awesome genes!

In economics, **Michael Spence** (who shared the 2001 Nobel Prize with Akerlof!) showed the exact same logic explains **extended warranties** (cheap for a reliable bike maker, bankruptcy for a Lemon seller!), **hard degrees/certifications**, and even **big poker bets**.

### Worked Numbers Example: Separating vs. Pooling Equilibrium
Meet **Maya**, who is applying for a paid summer spot at Robotics Camp.
- **Nature** sets Maya's true coding skill: **50% Star Coder (High)**, **50% Beginner (Low)**.
- The **Camp Director** wants to pay a weekly stipend equal to Maya's expected productivity: **100 points** for a Star, **40 points** for a Beginner.
- Before applying, Maya can choose to **Earn a Hard Robotics Certificate** or **Skip It**.
- Suppose the Certificate doesn't teach new skills (it's a pure test/signal), and studying for it costs effort:
  - Effort cost for a **Star Coder**: **35 points** (challenging, totally doable).
  - Effort cost for a **Beginner**: **80 points** (grueling, takes all month!).

```mermaid
flowchart LR
    N["Nature (50/50)"] --> H["Star Coder (Value 100, Cert Cost 35)"]
    N --> L["Beginner (Value 40, Cert Cost 80)"]
    H --> HC["Gets Certificate"]
    H --> HS["Skips Certificate"]
    L --> LC["Gets Certificate"]
    L --> LS["Skips Certificate"]
```

To solve dynamic games with hidden types, we upgrade Nash Equilibrium to **Perfect Bayesian Equilibrium (PBE)**. A PBE requires two things to fit together like gears:
1. **Optimal Actions:** Every player picks their best move given their current beliefs.
2. **Consistent Beliefs:** Whenever a move actually happens in equilibrium, the receiver updates their beliefs using **Bayes' Rule**!

Let's check **two** completely different equilibria in Maya's game!

#### Equilibrium Type 1: Separating Equilibrium (The Certificate Sorts Everyone!)
Suppose **Stars get the Certificate** and **Beginners Skip it**.
- **Director's Beliefs (by Bayes' Rule):**
  - Sees Certificate $\implies 100\%$ Star $\implies$ pays **100 points**.
  - Sees No Certificate $\implies 100\%$ Beginner $\implies$ pays **40 points**.
- **Check Star Coder (High):**
  - Get Certificate: $100 - 35 = \mathbf{65}$ points.
  - Skip Certificate: $40 - 0 = \mathbf{40}$ points.
  - Since $65 > 40$, Star happily gets the Certificate!
- **Check Beginner (Low):**
  - Skip Certificate: $40 - 0 = \mathbf{40}$ points.
  - Fake Certificate: $100 - 80 = \mathbf{20}$ points.
  - Since $40 > 20$, Beginner refuses to fake it!

Both sides are completely happy—so **Separating PBE succeeds!** Notice the magic sandwich inequality:
$$\text{High Cost } (35) < \text{Pay Gap } (100 - 40 = 60) < \text{Low Cost } (80)$$

#### Equilibrium Type 2: Pooling Equilibrium (Nobody Gets the Certificate!)
Now suppose **BOTH Stars and Beginners Skip the Certificate** (they "pool" together!).
- **Director's Beliefs (by Bayes' Rule):**
  - Sees No Certificate $\implies$ learns nothing new, so stays at the 50/50 prior!
  - Director pays the average value: $0.5(100) + 0.5(40) = \mathbf{70}$ points!
- **Wait—what if someone unexpectedly shows up WITH a Certificate?**
  - Even under the *most generous* belief possible ("Anyone who shows a Certificate must be a Star $\implies$ pay 100!"):
    - A Star who deviates earns $100 - 35 = \mathbf{65} < \mathbf{70}$!
    - A Beginner who deviates earns $100 - 80 = \mathbf{20} < \mathbf{70}$!
- **Neither type wants to deviate!** So **Pooling PBE ALSO exists!**

**Mind-blowing takeaway:** Compare the two equilibria! Under Separating, Star nets **65** and Beginner nets **40**. Under Pooling, **BOTH earn 70** because nobody wasted effort on a pure-signal certificate! Sometimes signaling creates a costly arms race (like peacocks lugging giant tails or students cramming purely for prestige badges) where everyone would be better off if nobody had to signal!

---

### Pause & Try It, Ryan! #3: When Does a Signal Break?
Keep Maya's Robotics Camp numbers (Star value 100, Beginner value 40, Star cert cost 35), **except** an online tutorial makes the Certificate easier for Beginners, dropping Beginner's effort cost from **80** down to **50**. Can the **Separating Equilibrium** still survive?

<details>
<summary>Tap to reveal step-by-step answer</summary>

Test the Beginner's choice if the Director pays 100 for a Certificate and 40 for No Certificate:
- **Skip Certificate:** $40 - 0 = \mathbf{40}$ points.
- **Fake Certificate:** $100 - 50 = \mathbf{50}$ points!

Since $50 > 40$, **Beginners will copy the Stars and get the Certificate too!** Once Beginners flood in, the Certificate no longer proves you're a Star!

**Answer:** **No—the Separating Equilibrium breaks!** For a costly signal to separate types, the Pay Gap ($60$) must stay strictly *smaller* than the Low type's cost ($60 < 50$ fails!).
</details>

---

## 6. Screening & Moral Hazard (Hidden Types vs. Hidden Effort)

### Screening: Flipping Who Moves First
In **Signaling**, the *informed* person moves first (the peacock grows the tail; Maya takes the exam).
What if the *uninformed* person moves first instead? That is called **Screening** (studied by Joseph Stiglitz, who shared the 2001 Nobel Prize with Akerlof and Spence!).

In Screening, you design a **menu of options** so players voluntarily reveal their own secrets by what they pick:
- **Car Insurance Deductibles:** Offer Plan A (cheap monthly price, high 1,000-dollar deductible if you crash) and Plan B (pricier monthly price, zero deductible). Safe drivers rarely crash, so they pick Plan A; reckless drivers know they might crash, so they pick Plan B—sorting themselves automatically!
- **Airline & Concert Tiers:** Business travelers who urgently need flexibility pay top dollar for refundable VIP tickets; vacation travelers who plan months ahead pick non-refundable economy seats.

### Moral Hazard: The Principal-Agent Problem
So far, all secrets happened **before** the deal (**Hidden Type $\implies$ Adverse Selection**).
Now meet its sneaky cousin—secrets **after** the deal (**Hidden Action $\implies$ Moral Hazard**)!

Suppose your neighbor (the **Principal**) hires you (the **Agent**) to run their weekend lemonade stand while they are out of town.
- If you **Work Hard** (effort costs you **15 points** of sweat), there is an **80%** chance of a **Big Sales Day** (and 20% chance of a Slow Day).
- If you **Scroll Your Phone** (effort cost = **0**), there is only a **20%** chance of a Big Sales Day (and 80% chance of a Slow Day).

Your neighbor cannot watch you from out of town—they only see whether sales were Big or Slow at the end of the day!
- **Flat Pay (say 40 points no matter what):** Working hard costs you 15 points and earns you 0 extra dollars. Purely self-interested players scroll their phone!
- **Performance Bonus (say 25 base + 30-point bonus on a Big Sales Day):**
  - Expected pay if you **Work Hard**: $25 + 0.8(30) - 15 = 25 + 24 - 15 = \mathbf{34}$ points.
  - Expected pay if you **Scroll**: $25 + 0.2(30) - 0 = 25 + 6 = \mathbf{31}$ points.
  - Notice why it works: Working hard raises the chance of winning the 30-point bonus by $80\% - 20\% = 60\%$, adding $0.6 \times 30 = \mathbf{18}$ extra expected points—which easily beats your **15-point** effort cost!

That is why real life uses **deductibles** (so insured bike owners still lock their bikes!), **commissions and profit-sharing**, and **surprise teacher pop quizzes** (occasional monitoring keeps effort high even when the teacher isn't watching every minute!).

---

## 7. Information Design & Bayesian Persuasion (Honesty Can Be a Superpower!)

### The Story: The Honest Captain & The Varsity Tryout
Ready for one of the coolest breakthroughs in modern game theory? In 2011, economists **Emir Kamenica and Matthew Gentzkow** asked: *Can you persuade a super-smart, totally rational person to say YES more often—WITHOUT EVER LYING?*

Here is the setup. You are the junior-high chess captain, and you want your teammate **Sam** to get invited to the Varsity Tournament.
- Based on past games, both you and the strict **Head Coach** agree there is a **30% prior chance** Sam is **Varsity-Ready**, and a **70% chance** Sam **Needs More Practice**.
- The Head Coach's rule: *"I will invite Sam **if and only if** my updated belief that Sam is Ready is **at least 50%**."*
- **Your Rule:** You MUST be 100% honest! You cannot fake scores or hide results. Your ONLY power is **designing the tryout test beforehand** and publicly committing to its rules!

Let's test two obvious ideas first:
1. **No Tryout at All:** The Coach sticks with the 30% prior ($30\% < 50\%$) $\implies$ Sam gets invited **0% of the time**.
2. **A Super-Strict, Perfect Tryout** (Pass if and only if Ready): Sam passes whenever Ready (30% of the time) and fails whenever Not Ready (70%) $\implies$ Sam gets invited **30% of the time**.

Can an honest test possibly beat 30%? **YES—you can literally DOUBLE it to 60%!**

### Step-by-Step Walkthrough: Designing the Optimal Honest Test
Think with our **100-kid counting table**! Out of 100 versions of Sam, **30 are Ready** and **70 Need Practice**.

Notice what happens in the Perfect Test: when Sam passes, the Coach is **100% sure** Sam is Ready! Wait—the Coach didn't ask for 100% certainty; the Coach only asked for **50% certainty**! Having 100% certainty wastes huge "persuasion fuel"!

So you design an **honest, publicly announced scrimmage** with slightly gentler passing rules:
- If Sam is **Varsity-Ready**: Sam **ALWAYS Passes (100%)**.
- If Sam **Needs Practice**: the test is calibrated so Sam still Passes **$\frac{3}{7}$ of the time** (about 42.9%) and Fails **$\frac{4}{7}$ of the time**!

Look at the 100-kid table for this honest test:

| Sam's True Skill | Passes Scrimmage | Fails Scrimmage | Row Total |
| :--- | :---: | :---: | :---: |
| **Varsity-Ready (30)** | $100\% \text{ of } 30 = \mathbf{30}$ | **0** | **30** |
| **Needs Practice (70)** | $\frac{3}{7} \text{ of } 70 = \mathbf{30}$ | $\frac{4}{7} \text{ of } 70 = \mathbf{40}$ | **70** |
| **Column Total** | **$30 + 30 = \mathbf{60}$** | **$0 + 40 = \mathbf{40}$** | **100** |

Now watch what Bayes' Rule tells the Coach!
- **Whenever Sam FAILS (40% of the time):** $P(\text{Ready} \mid \text{Fail}) = \frac{0}{40} = 0\%$. Coach says No.
- **Whenever Sam PASSES (60% of the time):**
  $$P(\text{Ready} \mid \text{Pass}) = \frac{30}{60} = \mathbf{50\%}$$
  Since 50% meets the Coach's exact bar ("at least 50%"), the rational, completely informed Coach says **YES on EVERY single Pass!**

**Result:** Without telling a single lie—and with the Coach knowing the *exact* rules of the scrimmage—Sam's chance of making Varsity jumps from **30%** all the way to **60%**! *(And if the Coach demanded strictly more than 50%, you could pass 29 of the 70 Practice kids instead, giving $30/59 \approx 50.8\%$ certainty and a 59% acceptance rate!)*

### Official Term: Information Design & Bayesian Persuasion
Choosing *how informative* an honest signal or test is—neither totally vague nor unnecessarily harsh—is called **Bayesian Persuasion** (part of the booming modern field of **Information Design**). It explains why schools often use broad letter grades (A/B/C) instead of exact 0.01% scores, why movie studios choose carefully which reviews to highlight, and how platforms design recommender alerts!

---

### Pause & Try It, Ryan! #4: Your Turn as Information Designer
Suppose Sam practices all summer, raising the prior chance Sam is Varsity-Ready from 30% up to **40%** (40 Ready, 60 Need Practice out of 100). The Head Coach still invites Sam whenever $P(\text{Ready} \mid \text{Pass}) \ge 50\%$.
1. How many of the 60 "Needs Practice" kids can your honest scrimmage allow to Pass while keeping $P(\text{Ready} \mid \text{Pass}) = 50\%$?
2. What is Sam's new total probability of getting invited?

<details>
<summary>Tap to reveal step-by-step answer</summary>

1. Pass **100%** of the 40 Ready kids $\implies$ **40 Ready Passes**.
   To keep $P(\text{Ready} \mid \text{Pass}) = 50\%$, you can pool up to **40 Needs-Practice Passes** with them! (That is $\frac{40}{60} = \frac{2}{3}$ of the 60 Practice kids!)
   Check Bayes' Rule:
   $$P(\text{Ready} \mid \text{Pass}) = \frac{40}{40 + 40} = \frac{40}{80} = 50\%$$

2. Total Passes out of 100 $= 40 + 40 = \mathbf{80}$!
   **Answer:** Sam's acceptance probability doubles from 40% all the way to **80%**—completely honestly!
</details>

---

## 8. Real-World Sightings

- **Carfax Reports & Certified Pre-Owned Cars:** Used-car dealerships beat Akerlof's *Market for Lemons* by paying for third-party vehicle history inspections and offering multi-year warranties—a classic costly signal that Lemon sellers can't imitate cheaply!
- **Health Insurance & Risk Pools:** If insurance companies charge one flat price to everyone, super-healthy people drop out (*adverse selection*), leaving mostly high-cost patients—which is why insurance markets use employer groups, mandates, or tiered deductible plans (*screening*).
- **Poker Bluffs & Value Bets:** A huge bet on the river works as a Bayesian game of incomplete information—opponents update their posterior beliefs about your hidden cards using Bayes' Rule!
- **Grading Policies & Credit Ratings:** Whether a school reports exact GPA percentages or just Pass/Fail (or Honor Roll tiers) is a real-life *Bayesian Persuasion* design problem!

---

## 9. Chapter Cheat-Card Summary

| Concept | Plain-English Meaning | Key Formula / Rule |
| :--- | :--- | :--- |
| **Incomplete vs. Imperfect Info** | Incomplete = secret *types/payoffs*; Imperfect = secret/simultaneous *moves*. | Harsanyi turns secret types into a secret first move by **Nature**. |
| **Bayes' Rule** | Update prior beliefs with new evidence without forgetting base rates. | $P(A \mid B) = \dfrac{P(B \mid A)P(A)}{P(B)}$ (or build an "Out of 100" table!) |
| **Bayesian Nash Equilibrium (BNE)** | Strategy for each secret *type* maximizing expected payoff given beliefs. | Weight payoffs by type probabilities! |
| **Adverse Selection (Lemons)** | Hidden quality drives good sellers out, leaving only low quality. | Happens when average buyer value drops below Peach seller's value. |
| **Costly Signal vs. Cheap Talk** | Believable signal must be cheaper for High types than Low types. | Separating needs: $\text{Cost}_{\text{High}} < \text{Pay Gap} < \text{Cost}_{\text{Low}}$. |
| **Separating vs. Pooling PBE** | Separating sorts types via signal; Pooling hides types together. | Beliefs on-path must obey Bayes' Rule! |
| **Screening & Moral Hazard** | Screening = menu for hidden *type*; Moral Hazard = hidden *effort* after deal. | Fix Moral Hazard with bonuses, deductibles, or monitoring. |
| **Bayesian Persuasion** | Designing how informative an *honest* test is to sway a rational receiver. | Pool just enough non-passing types to hit the receiver's exact decision bar! |

---

**Next Up:** Now that you can read people's hidden moves and secrets, it's time to flip the whole table around and become the **Architect of the Rules**! Head over to **[Level 6: Designing the Rules of the Game](./06-mechanism-design-auctions-voting.md)**—where you'll master auctions, fair matchmaking, voting paradoxes, and envy-free cake cutting!
