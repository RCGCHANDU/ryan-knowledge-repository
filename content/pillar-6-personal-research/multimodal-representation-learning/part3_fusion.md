# Part 3: Fusion — How Senses Combine and Reason Together

*Modules 5 & 6 of the Multimodal Representation Learning Guide*

In Part 2, you learned how to **align** senses. CLIP, SigLIP, and ImageBind taught the image of Buddy and the words "a golden retriever" to land near each other on the same map. Alignment answers the question: *"Do these two things match?"*

But matching is not the same as **thinking**. To catch sarcasm, answer "What color is Buddy's ball?", or steer a robot through a dark room, an AI has to **combine** its senses into one understanding. That combining step is called **fusion**, and it's what Part 3 is all about.

Quick notation reminder (same as Parts 1 and 2):

| Symbol | Meaning |
|---|---|
| $x_{\text{img}}, x_{\text{txt}}, x_{\text{aud}}$ | Raw inputs (pixels, words, sound waves) |
| $E_{\text{img}}, E_{\text{txt}}, E_{\text{aud}}$ | Encoders ("sense translators") |
| $v_{\text{img}}, v_{\text{txt}}, v_{\text{aud}}$ | Embeddings (the vectors the encoders produce) |
| $z$ | The **fused** vector — the combined understanding |
| $Q, K, V$ | Query, Key, Value (new in Module 6) |
| $g$ | A gate, a "trust knob" between 0 and 1 (new in Module 5) |

---

## Module 5: Multimodal Fusion — Early, Late, Intermediate, Multiplicative & Gated

Fusion has two big design questions:

1. **WHEN** do we mix the senses? (At the very start, at the very end, or in the middle?)
2. **HOW** do we mix the vectors? (Stack them, add them, multiply them, or let one control the other?)

We'll take them one at a time.

### 5.1 WHEN to Mix: Cooking Soup vs. Separate Judges

**Everyday analogy.** Imagine two ways to run a cooking contest.

- **The Soup Pot:** You throw every ingredient into one pot right away and let the flavors blend from the start. Flavors can mix in subtle ways — but if one ingredient is spoiled, the whole soup is ruined.
- **The Separate Judges:** Each judge tastes only one dish (one judges the sauce, another judges the bread) and they vote at the end. If one judge gets sick, the others can still vote — but no judge ever tastes how the sauce and bread work *together*.

These two are **Early Fusion** and **Late Fusion**. The clever compromise in between is **Intermediate Fusion**.

```mermaid
flowchart LR
    subgraph EARLY["Early Fusion (Soup Pot)"]
        EA["x_img (raw pixels)"] --> EC["Glue together at the start"]
        EB["x_aud (raw sound)"] --> EC
        EC --> EM["One big model"] --> EO["Answer"]
    end
    subgraph LATE["Late Fusion (Separate Judges)"]
        LA["x_img"] --> LM1["Image model"] --> LV1["Vote: obstacle 0.2"]
        LB["x_aud"] --> LM2["Audio model"] --> LV2["Vote: obstacle 0.9"]
        LV1 --> LAVG["Average the votes"]
        LV2 --> LAVG
        LAVG --> LO["Answer"]
    end
    subgraph MID["Intermediate Fusion (Talk in the Middle)"]
        MA["x_img"] --> ME1["E_img"] --> MF1["v_img"]
        MB["x_aud"] --> ME2["E_aud"] --> MF2["v_aud"]
        MF1 --> MX["Deep fusion layers (senses talk back and forth)"]
        MF2 --> MX
        MX --> MZ["z"] --> MO["Answer"]
    end
```

#### Early Fusion (Input-Level / Feature-Level)

**Analogy:** The Soup Pot. Everything gets mixed right at the start.

**Worked example.** Suppose Buddy's robot companion gets one video frame and one second of audio.

- One 224 × 224 color image has $224 \times 224 \times 3 = 150{,}528$ numbers.
- One second of audio recorded 16,000 times per second has $16{,}000$ numbers.

Early fusion glues them into one long list of $150{,}528 + 16{,}000 = 166{,}528$ numbers and feeds it to one model. Because the model sees the raw signals side by side, it *can* discover tiny low-level clues — like Buddy's mouth opening at the exact instant a bark begins.

But look at the trouble:

- **Mismatched timing and shapes.** Video arrives at about 30 frames per second; audio arrives at 16,000 samples per second. Which audio samples belong with which frame? Early fusion forces you to line them up perfectly by hand.
- **Missing senses.** If the microphone dies, 16,000 slots in the input are suddenly empty. The model was trained to expect them, so its answers can fall apart.

**Official name:** **Early fusion** (also called input-level or feature-level fusion). It's great for tightly synchronized signals, but brittle.

#### Late Fusion (Decision-Level)

**Analogy:** The Separate Judges. Each sense gets its own complete model, and they only combine their final *votes*.

**Worked example 1 — the Dark-Room Robot (late fusion shines).** A robot rolls into a pitch-black room. Its camera model is basically guessing, but its microphone model hears Buddy barking right ahead.

| Model | "Obstacle ahead?" probability |
|---|---|
| Camera model (pitch-black) | 0.20 (guessing) |
| Microphone model | 0.90 |
| **Average** | $(0.20 + 0.90) / 2 = 0.55$ |

Even better: because the judges are separate, the robot can detect "my camera image is all black" and simply **drop** the camera's vote. Then the answer is just the microphone's 0.90. Late fusion is **modular** (you can swap or retrain one judge without touching the other) and **resilient** when one sensor breaks.

**Worked example 2 — the Sarcastic Friend (late fusion fails).** Your friend says, *"Oh great, another pop quiz..."* in a flat voice. Let's score emotion on a line from $-1$ (annoyed) to $+1$ (happy).

| Model | What it sees | Vote |
|---|---|---|
| Text model | "great" is a positive word | $+0.8$ (Happy) |
| Audio model | flat, tired voice | $-0.8$ (Annoyed) |
| **Average** | | $(+0.8 + (-0.8)) / 2 = 0.0$ → **"Neutral"** |

The true answer is **Sarcastic**, and the average says **Neutral** — the worst of both worlds. The problem is deeper than bad arithmetic. Sarcasm only exists in the *combination* of positive words + flat voice, and a simple averaging or voting rule just splits the difference.

Remember from Part 1 that this is called **Synergy**: combining senses creates brand-new meaning. **Fixed-rule late fusion (averaging or voting) is blind to synergy.**

Could a smarter judge at the end learn a rule like "happy words + annoyed voice = sarcastic" from the two votes? In this tiny example, yes. But in general, each judge hands over only one compressed score. The rich details — *which* word was said at the *same moment* as the eye-roll — were thrown away before the votes were ever compared.

**Official name:** **Late fusion** (decision-level fusion, or "ensemble" fusion).

#### Intermediate / Hybrid Fusion

**Analogy:** Instead of one soup pot or totally separate judges, picture two expert chefs. Each first preps their own ingredients properly (chopping, seasoning), then they cook *together* at the same stove, tasting and adjusting each other's work.

**Worked example.** Let's go back to the Sarcastic Friend. Each sense first goes through its own encoder to become a clean, compact vector:

- $E_{\text{img}}(x_{\text{img}}) \to v_{\text{img}}$: 150,528 pixel numbers (the eye-roll frame) become a 512-number embedding.
- $E_{\text{aud}}(x_{\text{aud}}) \to v_{\text{aud}}$: 16,000 audio numbers (the flat voice) become a 512-number embedding.
- $E_{\text{txt}}(x_{\text{txt}}) \to v_{\text{txt}}$: the words "Oh great, another pop quiz..." become a 512-number embedding.

Now the shapes match (512, 512, and 512), and the timing mess is handled inside each encoder. The deep fusion layers can let the senses talk back and forth to produce $z$. Because they see all three vectors together, the middle layers can learn the pattern "positive words + flat voice + eye-roll = sarcasm."

**Official name:** **Intermediate fusion** (also called **hybrid** or **mid-level** fusion). Almost every modern multimodal model — including the Transformers in Module 6 — uses some form of it.

### 5.2 HOW to Mix: The Math of Combining Vectors

Now that we know *when*, let's look at *how*. Suppose our encoders give us:

$$v_{\text{img}} = [0.9,\ 0.2] \qquad v_{\text{txt}} = [0.7,\ 0.4]$$

#### Concatenation and Addition (Additive Fusion)

**Analogy:** Concatenation is like placing ingredients **side by side** on a tray. Addition is like **adding up two scores** into one total.

**Worked example.**

- **Concatenation** (stack them into one longer list): $z = [0.9,\ 0.2,\ 0.7,\ 0.4]$ — 4 numbers, nothing lost.
- **Addition**: $z = [0.9 + 0.7,\ 0.2 + 0.4] = [1.6,\ 0.6]$ — still 2 numbers.
- **Averaging**: $z = [0.8,\ 0.3]$.

These are fast, simple, and work surprisingly well. But they have a hidden weakness: each clue adds its own fixed amount, **no matter what the other clue says**. That makes "IF this AND that" rules hard.

**The Sarcasm Test.** Remember the $+1 / -1$ sarcasm table from Part 1? Part 1 promised you'd see why simple averaging breaks on it. Here it is again, with the same two clues:

- $w$ = words: $+1$ for positive words, $-1$ for negative words.
- $t$ = voice & face: $+1$ for cheerful, $-1$ for flat/annoyed.

Our model's job: decide whether the speaker is **sincere** (words and tone match) or **sneaky** (sarcasm or teasing, where they mismatch).

| Example | Words $w$ | Voice & Face $t$ | Correct answer |
|---|---|---|---|
| "Awesome, pizza day!" + big smile | $+1$ | $+1$ | Sincere |
| "Ugh, I hate rain" + gloomy frown | $-1$ | $-1$ | Sincere |
| "Oh great, another pop quiz..." + flat eye-roll | $+1$ | $-1$ | **Sneaky** (sarcasm) |
| "You're the worst!" + laughing grin | $-1$ | $+1$ | **Sneaky** (teasing) |

Let's say a positive score means "sincere" and a negative score means "sneaky." First, try an additive score $s = w + t$:

| $w$ | $t$ | $s = w + t$ | Should be | Correct? |
|---|---|---|---|---|
| $+1$ | $+1$ | $2$ | sincere (positive) | Yes |
| $-1$ | $-1$ | $-2$ | sincere (positive) | No (wrong sign) |
| $+1$ | $-1$ | $0$ | sneaky (negative) | No (stuck at zero) |
| $-1$ | $+1$ | $0$ | sneaky (negative) | No (stuck at zero) |

It's not just bad luck with these weights. **No** weighted sum $a \cdot w + b \cdot t + c$ can get all four rows right (proof in the box below). Now try **multiplying** instead: $s = w \times t$.

| $w$ | $t$ | $s = w \times t$ | Should be | Correct? |
|---|---|---|---|---|
| $+1$ | $+1$ | $+1$ | sincere (positive) | Yes |
| $-1$ | $-1$ | $+1$ | sincere (positive) | Yes |
| $+1$ | $-1$ | $-1$ | sneaky (negative) | Yes |
| $-1$ | $+1$ | $-1$ | sneaky (negative) | Yes |

One multiplication captured the whole "do the words and the tone match?" rule. That's the key idea behind **multiplicative fusion**.

**Official name:** **Concatenation** and **additive (element-wise sum) fusion**.

> [!NOTE]
> To be fair to concatenation: if you feed $[v_{\text{img}}; v_{\text{txt}}]$ into a deep neural network with several **nonlinear** layers (layers that can bend and fold their inputs, not just add them up), the network *can* eventually learn "AND"-style rules on its own. It just has to work harder and needs more data to discover them. Multiplicative fusion builds those interactions in from the start.

<details>
<summary>Level-Up Math: Why no weighted sum can pass the Sarcasm Test</summary>

We're using Part 1's sarcasm table. Suppose some additive score $s = a \cdot w + b \cdot t + c$ worked, where $a$, $b$, $c$ are any numbers you like ($a$ = how much words matter, $b$ = how much tone matters, $c$ = a starting offset).

- The two **sincere** rows need $s > 0$:
  - $(w, t) = (+1, +1)$: $a + b + c > 0$
  - $(w, t) = (-1, -1)$: $-a - b + c > 0$
- Add those two inequalities: the $a$'s and $b$'s cancel, leaving $2c > 0$, so $c > 0$.
- The two **sneaky** rows need $s < 0$:
  - $(w, t) = (+1, -1)$: $a - b + c < 0$
  - $(w, t) = (-1, +1)$: $-a + b + c < 0$
- Add those two: again $a$ and $b$ cancel, leaving $2c < 0$, so $c < 0$.

But $c$ can't be both positive and negative. That's a contradiction, so **no** additive rule works. Mathematicians call this pattern **XOR** ("exclusive or"), and it is the classic example of a problem that is **not linearly separable**.

</details>

#### Multiplicative / Bilinear & Tensor Fusion

**Analogy:** Imagine a **multiplication table** where the rows are visual features and the columns are text features. Every cell asks, "How strongly are *this* visual feature and *this* word feature both present at the same time?"

**Worked example — Buddy's red ball.** Let the image features be $v_{\text{img}} = [\text{red} = 0.9,\ \text{round} = 0.8]$ and the text features be $v_{\text{txt}} = [\text{"red"} = 1.0,\ \text{"ball"} = 0.5]$.

The **outer product** $v_{\text{img}} \otimes v_{\text{txt}}$ multiplies every visual feature by every text feature:

| | "red" (1.0) | "ball" (0.5) |
|---|---|---|
| **red (0.9)** | $0.9 \times 1.0 = 0.90$ | $0.9 \times 0.5 = 0.45$ |
| **round (0.8)** | $0.8 \times 1.0 = 0.80$ | $0.8 \times 0.5 = 0.40$ |

The cell "red pixels × the word 'red'" = 0.90 lights up strongly: the picture and the words agree on red. Each cell is a **pairwise interaction**, exactly the kind of "this AND that" signal additive fusion struggles with. For the Sarcastic Friend, one cell would be "happy words × angry voice," and that cell is basically a built-in sarcasm detector.

**The size explosion problem.** Our tiny example had $2 \times 2 = 4$ cells. Real embeddings are much bigger:

- Two 1,000-number embeddings: $1{,}000 \times 1{,}000 = 1{,}000{,}000$ cells.
- Add a third sense (audio): $1{,}000 \times 1{,}000 \times 1{,}000 = 1{,}000{,}000{,}000$ cells.
- Then a layer mapping 1,000,000 cells to just 100 outputs needs $1{,}000{,}000 \times 100 = 100{,}000{,}000$ weights.

That's way too slow and memory-hungry. Researchers found two clever shortcuts.

**Shortcut 1: Low-Rank Multimodal Fusion (LMF).** Instead of building the giant table, LMF first squeezes each embedding through a few small projections, then multiplies the results **element by element** (position 1 × position 1, position 2 × position 2, …). You get almost all the interaction power without ever writing the million-cell table down.

With rank $r = 4$ (four small "mini-tables" added together), embeddings of size 1,000 and 100 outputs, LMF needs about $4 \times (1{,}000 + 1{,}000) \times 100 = 800{,}000$ weights instead of $100{,}000{,}000$. That's **125 times smaller**!

**Shortcut 2: FiLM (Feature-wise Linear Modulation).** Here one sense controls the other with **knobs**.

**Analogy:** Think of a music mixing board. The question (text) reaches over and turns the **volume knob** ($\gamma$, "gamma") and the **brightness/offset knob** ($\beta$, "beta") on each image feature. Useful features get turned up; useless ones get muted.

**Worked example.** Ryan asks, "What color is the ball?" The image features are:

$$F = [\text{red} = 0.9,\ \text{round} = 0.8,\ \text{grass} = 0.7]$$

A small network reads the question and outputs knob settings $\gamma = [2.0,\ 1.0,\ 0.0]$ and $\beta = [0.1,\ 0.0,\ 0.0]$. FiLM computes $\gamma \times F + \beta$ for each feature:

| Feature | Calculation | Result |
|---|---|---|
| red | $2.0 \times 0.9 + 0.1$ | $1.9$ (turned way up) |
| round | $1.0 \times 0.8 + 0.0$ | $0.8$ (unchanged) |
| grass | $0.0 \times 0.7 + 0.0$ | $0.0$ (muted) |

The question about *color* boosted the color feature and silenced the grass, which doesn't matter here. A different question ("Where is Buddy standing?") would produce different knob settings and might turn grass *up*.

**Official names:** **Bilinear fusion** and **Tensor Fusion Network (TFN)** use the full outer product. **LMF** (Low-rank Multimodal Fusion) factorizes it. **FiLM** applies a per-feature scale $\gamma$ and shift $\beta$ computed from another modality.

<details>
<summary>Level-Up Math: Tensor fusion, LMF, and FiLM in symbols</summary>

**Tensor Fusion (TFN).** Before multiplying, TFN sticks an extra "1" on the end of each vector:

$$z = \begin{bmatrix} v_{\text{img}} \\ 1 \end{bmatrix} \otimes \begin{bmatrix} v_{\text{txt}} \\ 1 \end{bmatrix}$$

- $\otimes$ = outer product (every entry times every entry).
- The extra 1 is a clever trick: "feature × 1" keeps the original single-sense features in the table too, so $z$ contains the image-only terms, the text-only terms, *and* all the pairwise interactions. Our $2 \times 2$ example would grow to $3 \times 3 = 9$ cells.

**LMF.** Instead of a giant weight tensor, LMF uses $r$ pairs of small matrices:

$$z = \sum_{i=1}^{r} \left( W^{(i)}_{\text{img}}\, v_{\text{img}} \right) \odot \left( W^{(i)}_{\text{txt}}\, v_{\text{txt}} \right)$$

- $W^{(i)}_{\text{img}}$, $W^{(i)}_{\text{txt}}$ = small learned projection matrices (the $i$-th "mini-table").
- $\odot$ = element-wise product (multiply matching positions).
- $\sum_{i=1}^{r}$ = add up the $r$ results. Small $r$ (like 4) is usually enough.

**FiLM.**

$$\gamma = f(v_{\text{txt}}), \qquad \beta = h(v_{\text{txt}}), \qquad \text{FiLM}(F) = \gamma \odot F + \beta$$

- $f$ and $h$ = small learned networks that read the conditioning sense (here, the question).
- $\gamma$ = per-feature scale ("volume"); $\beta$ = per-feature shift ("offset").
- $F$ = the features of the other sense (here, image feature maps). FiLM was famously used for visual question answering on the CLEVR dataset.

</details>

#### Gated Fusion: Dynamic Trust Knobs

**Analogy:** You're playing a video game with two teammates giving you directions. One has great eyesight; the other has great hearing.

In a bright level, you trust your sharp-eyed teammate. In a pitch-black cave level, you'd smartly switch to trusting your sharp-eared teammate. A **gate** is a learned trust knob that makes this switch automatically.

**Worked example — the Dark-Room Robot.** Our robot's vectors use two features: $[\text{obstacle ahead},\ \text{path clear}]$. Buddy is standing right in front of the robot, barking.

- Camera (pitch-black, confused): $v_{\text{img}} = [0.2,\ 0.6]$ — it wrongly thinks the path looks clear.
- Microphone (hears Buddy): $v_{\text{aud}} = [0.9,\ 0.1]$ — obstacle ahead.

**Step 1: Compute the gate.** The gate $g$ is a number between 0 and 1 that says how much to trust the camera. A tiny learned rule looks at room brightness (0 = pitch black, 1 = full daylight):

$$\text{score} = 5 \times \text{brightness} - 2.25$$

In the dark room, brightness $= 0.05$, so the score $= 5 \times 0.05 - 2.25 = 0.25 - 2.25 = -2.0$.

The **sigmoid** function squashes any score into the range 0 to 1:

$$g = \sigma(-2.0) = \frac{1}{1 + e^{2.0}} = \frac{1}{1 + 7.389} \approx 0.12$$

(Here $e \approx 2.718$ is a special math constant, the same $e$ used in softmax. $e^{2.0}$ just means $2.718 \times 2.718 \approx 7.389$.)

**Step 2: Mix with the gate.**

$$z = g \cdot v_{\text{img}} + (1 - g) \cdot v_{\text{aud}}$$

$$z = 0.12 \times [0.2,\ 0.6] + 0.88 \times [0.9,\ 0.1]$$

$$z = [0.024 + 0.792,\ \ 0.072 + 0.088] = [0.816,\ 0.160]$$

**Obstacle ahead (0.816)** easily beats **path clear (0.160)**. The robot stops before bumping into Buddy.

Compare with a plain 50/50 average: $0.5 \times [0.2, 0.6] + 0.5 \times [0.9, 0.1] = [0.55,\ 0.35]$. That still leans the right way, but much less confidently, because the confused camera drags it toward "path clear."

When the lights come on (brightness $= 0.85$), the score is $5 \times 0.85 - 2.25 = 2.0$, and $g = \sigma(2.0) \approx 0.88$. Now the robot trusts its camera 88% of the time. **Same model, same weights — the trust shifts automatically.**

**Official name:** **Gated fusion**. A well-known version is the **Gated Multimodal Unit (GMU)**. In real systems, the gate is usually computed from the features themselves (not a hand-picked "brightness" number), and it's often a whole *vector* of gates, one per feature.

<details>
<summary>Level-Up Math: The Gated Multimodal Unit</summary>

$$h_{\text{img}} = \tanh(W_{\text{img}}\, v_{\text{img}}), \qquad h_{\text{aud}} = \tanh(W_{\text{aud}}\, v_{\text{aud}})$$

$$g = \sigma\left(W_g\, [v_{\text{img}};\ v_{\text{aud}}]\right)$$

$$z = g \odot h_{\text{img}} + (1 - g) \odot h_{\text{aud}}$$

- $W_{\text{img}}, W_{\text{aud}}, W_g$ = learned weight matrices.
- $\tanh$ = a squashing function that keeps values between $-1$ and $+1$.
- $[v_{\text{img}};\ v_{\text{aud}}]$ = concatenation. The gate looks at **both** senses before deciding whom to trust.
- $\sigma$ = sigmoid, which keeps every gate value between 0 and 1.
- $\odot$ = element-wise multiply, so each feature gets its own trust level.
- $1 - g$ = whatever trust the camera doesn't get goes to the microphone, so the two always add up to 100%.

</details>

### 5.3 Fusion Strategy Comparison Table

| Strategy | Analogy | Captures Synergy? | Handles Missing Senses? | Cost | Best For |
|---|---|---|---|---|---|
| **Early fusion** | Soup pot | Yes, even low-level clues | Poorly (brittle) | Medium | Tightly synced signals (e.g., lip movement + speech) |
| **Late fusion** | Separate judges voting | Mostly no (averaging fails the Sarcastic Friend; raw-feature clues are lost) | Very well (drop a judge) | Low | Modular systems, unreliable sensors |
| **Intermediate fusion** | Chefs prep separately, then cook together | Yes | Moderately | Medium to high | Most modern models |
| **Concatenation / addition** | Ingredients side by side / summed scores | Weakly (needs deep layers to learn it) | Moderately | Very low | Fast, simple baselines |
| **Tensor / bilinear fusion** | Full multiplication table | Strongly (explicit pairwise products) | Poorly | Very high (size explosion) | Small embeddings, research |
| **LMF** | Several small mini-tables | Strongly | Poorly | Low to medium | Tensor-style power on a budget |
| **FiLM** | One sense turns the other's knobs | Strongly (conditioning) | Needs the controlling sense | Low | Question-guided vision |
| **Gated fusion** | Dynamic trust knob | Partly (re-weights senses) | Well (gate dials down a bad sense) | Low | Noisy or failing sensors (Dark-Room Robot) |

### Wait — Try It Yourself! (Module 5)

**Puzzle 5.1: The Size Bill.** A model has a 512-number image embedding and a 256-number text embedding.
(a) How many cells are in the full outer product $v_{\text{img}} \otimes v_{\text{txt}}$?
(b) Which fusion method from this module would you use to get those pairwise interactions without building the full table?

<details>
<summary>Reveal Answer</summary>

(a) $512 \times 256 = 131{,}072$ cells. (If you add TFN's extra "1" to each vector, it becomes $513 \times 257 = 131{,}841$.)

(b) **Low-Rank Multimodal Fusion (LMF)**. It projects each vector down with a few small matrices and multiplies element by element, so it never writes out all 131,072 cells. FiLM is also a reasonable answer if one sense should *control* the other.

</details>

**Puzzle 5.2: The Foggy Self-Driving Car.** A car drives into thick fog. Features are $[\text{obstacle},\ \text{clear}]$.
Camera: $v_{\text{img}} = [0.2,\ 0.8]$ (fog fools it). LiDAR: $v_{\text{lid}} = [0.9,\ 0.1]$. The learned gate gives the camera $g = 0.25$.
Compute $z = g \cdot v_{\text{img}} + (1 - g) \cdot v_{\text{lid}}$. Should the car brake?

<details>
<summary>Reveal Answer</summary>

$z = 0.25 \times [0.2,\ 0.8] + 0.75 \times [0.9,\ 0.1]$

$z = [0.05 + 0.675,\ \ 0.20 + 0.075] = [0.725,\ 0.275]$

Obstacle (0.725) beats clear (0.275), so **yes, brake!** The gate correctly dialed down the fog-blinded camera and trusted the LiDAR.

</details>

### Checkpoint Recap (Module 5)

- **When to fuse:** Early fusion mixes raw inputs (catches subtle clues, but brittle). Late fusion averages separate votes (robust, but a simple vote is blind to synergy — the Sarcastic Friend becomes "Neutral"). Intermediate fusion encodes first, then lets senses interact.
- **How to fuse:** Addition and concatenation are cheap but struggle with "IF-AND" rules like sarcasm. Multiplicative fusion (tensor, LMF, FiLM) builds those interactions in directly.
- **Gated fusion** learns a trust knob $g$ so a model can dial down a broken sense, like the Dark-Room Robot ignoring its pitch-black camera.

**Bridge:** Gates decide *how much* to trust each whole sense — but what if the model could decide *which specific pieces* of each sense to pay attention to? That's **attention**, and it's next.

---

## Module 6: Attention-Based Fusion, Bottlenecks & Disentangled Representations

### 6.1 The 60-Second Attention Refresher

**Everyday analogy.** Picture a school hallway full of lockers.

- **Query ($Q$)** = what you're searching for ("I need my science notebook").
- **Key ($K$)** = the label on each locker door.
- **Value ($V$)** = what's actually inside each locker.

You compare your Query with every Key. The better a label matches, the more of that locker's contents you take. That's attention: **a smart, weighted lookup.**

**Worked example — "What color is the ball?"** The picture of Buddy is split into three patches. Each patch has a Key (its "label") and a Value (its "contents"; here, a color code of $[\text{red},\ \text{green},\ \text{gold}]$).

| Patch | Key $K$ | Value $V$ (red, green, gold) |
|---|---|---|
| Grass | $[0,\ 1]$ | $[0,\ 1,\ 0]$ |
| Red ball | $[2,\ 0]$ | $[1,\ 0,\ 0]$ |
| Buddy's fur | $[1,\ 1]$ | $[0,\ 0,\ 1]$ |

The question becomes a Query: $Q = [1,\ 0]$ (roughly "I'm looking for the ball-like thing").

**Step 1: Match scores** (dot product of $Q$ with each Key):

- Grass: $1 \times 0 + 0 \times 1 = 0$
- Red ball: $1 \times 2 + 0 \times 0 = 2$
- Buddy's fur: $1 \times 1 + 0 \times 1 = 1$

**Step 2: Turn scores into attention weights with softmax** (raise $e$ to each score, then divide by the total so the weights add up to 1):

- $e^0 = 1$, $e^2 \approx 7.389$, $e^1 \approx 2.718$ (the same constant $e \approx 2.718$ from the gate in Module 5). Total $\approx 11.107$.
- Weights: grass $\approx 1 / 11.107 = 0.090$, ball $\approx 7.389 / 11.107 = 0.665$, fur $\approx 2.718 / 11.107 = 0.245$.

**Step 3: Blend the Values using those weights:**

$$0.090 \times [0, 1, 0] + 0.665 \times [1, 0, 0] + 0.245 \times [0, 0, 1] = [0.665,\ 0.090,\ 0.245]$$

The biggest number is in the **red** slot. The model answers: **"Red."** The question "looked into" the image and pulled out exactly the patch it needed.

**Official name:** **Scaled dot-product attention**, the heart of every Transformer.

<details>
<summary>Level-Up Math: The attention formula</summary>

$$\text{Attention}(Q, K, V) = \text{softmax}\left( \frac{Q K^{\top}}{\sqrt{d_k}} \right) V$$

- $Q K^{\top}$ = every query dotted with every key (all the match scores at once).
- $\sqrt{d_k}$ = square root of the key length. Dividing by it keeps scores from getting too large in big models. In our example $d_k = 2$, so real Transformers would divide our scores $[0, 2, 1]$ by $\sqrt{2} \approx 1.414$, giving $[0,\ 1.414,\ 0.707]$ and weights of about $[0.14,\ 0.58,\ 0.28]$. Red still wins.
- softmax = turns scores into positive weights that add up to 1.
- Multiplying by $V$ = blending the lockers' contents using those weights.
- In real models, $Q$, $K$, $V$ are each made by multiplying the input vectors by learned matrices $W_Q$, $W_K$, $W_V$.

</details>

### 6.2 Two Ways to Fuse with Transformers

Attention becomes a fusion tool once queries from one sense can look at keys and values from another. There are two main designs.

**Analogy.**

- **Single-Stream (Merged Self-Attention):** Everyone goes into **one big conference room**. Text people and image people all sit together, and everyone can listen to everyone.
- **Two-Stream (Cross-Attention / Co-Attention):** There are **two expert teams in separate rooms**, connected by a bridge. Each team works on its own sense, then sends *targeted questions* across the bridge to the other team.

```mermaid
flowchart TB
    subgraph SINGLE["Single-Stream (one conference room)"]
        ST["Text tokens: what, color, ball"] --> SM["One shared Transformer (self-attention over ALL tokens)"]
        SI["Image patch tokens: p1 ... p256"] --> SM
        SM --> SO["Fused output z"]
    end
    subgraph TWO["Two-Stream (two teams and a bridge)"]
        TT["Text tokens"] --> TS["Text Transformer"]
        TI["Image patch tokens"] --> IS["Image Transformer"]
        TS -->|"Text Queries ask image Keys and Values"| IS
        IS -->|"Image Queries ask text Keys and Values"| TS
        TS --> TO["Fused output z"]
        IS --> TO
    end
```

**Worked example — counting the conversations.** Suppose the question has 4 text tokens and the image has 256 patch tokens.

- **Single-stream:** all $4 + 256 = 260$ tokens attend to each other: $260 \times 260 = 67{,}600$ attention scores per layer. Text-to-text, image-to-image, and text-to-image are all mixed in one room.
- **Two-stream cross-attention (text asking image):** each of the 4 text queries looks at 256 image keys: $4 \times 256 = 1{,}024$ scores. Much more targeted, though each stream also runs its own self-attention.

In the cross-attention step, **text provides the Queries** ("What color is the ball?") and **the image provides the Keys and Values** (the patches and their contents). That's exactly the locker lookup from 6.1, with the question in one sense and the lockers in another.

**Official names:**

- **Single-stream / merged fusion:** **ViLT**, VisualBERT, UNITER. ViLT is especially lightweight: it chops the image into patches and feeds them straight into the shared Transformer alongside the words.
- **Two-stream / co-attention fusion:** **ViLBERT** (two streams with "co-attention" layers where each stream's queries look at the other stream's keys and values), **LXMERT** (separate language and object encoders, then a cross-modality encoder).
- **Cross-attention into a language model:** **Flamingo** inserts cross-attention layers into a **frozen** language model (its knowledge is locked, so training doesn't change it) so text tokens can look at visual tokens. Its cross-attention layers even use a **tanh gate** that starts at zero, so the model learns gradually how much to trust the visual information, just like gated fusion from Module 5.

<details>
<summary>Level-Up Math: Self-attention vs. cross-attention</summary>

**Single-stream self-attention:** stack the tokens $X = [X_{\text{txt}};\ X_{\text{img}}]$ and compute

$$Q = X W_Q, \quad K = X W_K, \quad V = X W_V$$

Everyone makes queries, keys, and values from the **same** combined pool.

**Cross-attention (text asks image):**

$$Q = X_{\text{txt}} W_Q, \quad K = X_{\text{img}} W_K, \quad V = X_{\text{img}} W_V$$

Queries come from **one** sense; keys and values come from the **other**. ViLBERT's co-attention runs this in both directions (and swaps the roles for image-asks-text).

</details>

### 6.3 The Token Explosion Problem

**Analogy.** Imagine a class party where every student must shake hands with every other student. With 10 students that's manageable. With 1,000 students, it would take all day. Doubling the crowd doesn't double the handshakes — it roughly **quadruples** them.

Self-attention works the same way: every token "shakes hands" with every other token. For $N$ tokens, that's about $N \times N = N^2$ attention scores. This is called **quadratic cost**.

**Worked example — 10 seconds of Buddy video.**

- Sample 30 frames, and split each frame into 256 patches: $30 \times 256 = 7{,}680$ visual tokens.
- Self-attention over all of them: $7{,}680 \times 7{,}680 = 58{,}982{,}400$ scores **for every single layer** of the model.

Remember the 3,136 video tubelet tokens from Part 1, the ones you were told to hang onto? This is why that number was scary. Even 3,136 tokens means $3{,}136^2 = 9{,}834{,}496$ scores per layer, and our 10-second clip is much bigger.
- Make it a 20-second clip (15,360 tokens): $15{,}360^2 = 235{,}929{,}600$ scores. Twice the video, **four times** the cost.

Feeding thousands of visual tokens straight into a big language model gets very expensive very fast. We need a smarter way.

### 6.4 Smart Bottlenecks: The Team of 32 Reporters

**Analogy.** A giant crowd of 7,680 people (the video patches) has witnessed an event. The brain (the language model) is too busy to interview every single person, so it sends a **team of 32 smart reporters**.

Each reporter has learned to ask a particular kind of question: "Who's in the scene?" "What color is the ball?" "Is anything moving?" The reporters interview the crowd and hand the brain a compact **32-item briefing sheet**.

**Worked example — the savings.**

- Each of 32 reporters (queries) looks at all 7,680 patches (keys and values): $32 \times 7{,}680 = 245{,}760$ scores.
- Compare with full self-attention over all patches: $58{,}982{,}400 \div 245{,}760 = 240$ times fewer.
- The biggest win: the language model now reads just **32 visual tokens** instead of 7,680, so every one of its many layers stays cheap.

One honest footnote: the image encoder still has to look at each frame on its own first. A ViT running self-attention inside each of the 30 frames costs about $30 \times 256^2 = 1{,}966{,}080$ scores per layer. That's far less than 58,982,400, but it isn't free. The reporters save the most where it matters: in the huge language model.

```mermaid
flowchart LR
    V["Video: 30 frames x 256 patches = 7,680 tokens"] --> E["Frozen image encoder E_img"]
    E --> C["Cross-attention: reporters ask, patches answer"]
    R["32 learned query vectors (the reporters)"] --> C
    C --> B["32-token briefing sheet"]
    B --> P["Small projection layer"]
    P --> L["Language model (the brain)"]
    T["Text question: What is Buddy chasing?"] --> L
    L --> A["Answer: a red ball"]
```

The "reporters" aren't people — they're **learned query vectors**: lists of numbers that start random and get trained until they ask the most useful questions. Since they're the Queries and the patches supply the Keys and Values, this is cross-attention again.

**Official names — three famous bottleneck designs:**

- **Perceiver / Perceiver Resampler:** A small set of learned "latent" vectors cross-attends to a huge input. **Flamingo** uses a Perceiver Resampler to turn any number of image or video features into a fixed **64** visual tokens.
- **BLIP-2's Q-Former (Querying Transformer):** Exactly our reporter team — **32 learned queries** that interact with each other (self-attention) and interview the frozen image encoder's patches (cross-attention). Their 32 output vectors are projected into the language model's input space. Both the image encoder and the language model stay **frozen** (locked, not changed by training), so only the small Q-Former (and projection) needs training. BLIP-2 itself works on single images (about 257 patch features each); using a Q-Former on video, as in our 7,680-token example, is an extension used by later models such as Video-LLaMA.
- **Multimodal Bottleneck Tokens (MBT, "Attention Bottlenecks"):** Audio tokens and video tokens each mostly talk among themselves, but any cross-modal information must squeeze through a handful of shared **bottleneck tokens** (just a few, like 4). It's like two teams who can only communicate by passing notes through a tiny window. This forces each sense to share only its most important information, and it saves compute.

<details>
<summary>Level-Up Math: Why bottlenecks cost less</summary>

- $N$ = number of input tokens (e.g., 7,680 patches).
- $M$ = number of learned queries/latents (e.g., 32), with $M \ll N$ ("much smaller than").

| Operation | Cost | Our numbers |
|---|---|---|
| Full self-attention over the input | $N^2$ | $7{,}680^2 = 58{,}982{,}400$ |
| Queries cross-attend to input | $M \times N$ | $32 \times 7{,}680 = 245{,}760$ |
| Queries self-attend to each other | $M^2$ | $32^2 = 1{,}024$ |

The cost now grows **linearly** with the input size $N$ instead of quadratically. Double the video, and the reporters' work only doubles.

</details>

### 6.5 Disentangled Representations: Shared Meaning vs. Private Style

**Analogy.** Imagine you and a friend in another country both describe the same soccer goal. You write it in English with your own handwriting; your friend records a voice message in Spanish with a scratchy phone microphone. The **event** ("a last-second winning goal") is the same. The **style** (language, handwriting, microphone noise) is different.

A smart AI should keep these two kinds of information in **separate drawers**:

- **Modality-Invariant (Shared Core):** the universal meaning, like *"a dog barking happily."* It's the same whether you saw it or heard it.
- **Modality-Specific (Private Style):** details only one sense has, like camera lighting, microphone echo, or someone's choice of words and font.

**Worked example — Buddy barking, seen and heard.** Each encoder splits its output into a shared part $s$ and a private part $p$:

| | Shared part $s$ (meaning) | Private part $p$ (style) |
|---|---|---|
| Image | $s_{\text{img}} = [0.90,\ 0.40]$ | $p_{\text{img}} = [-0.4,\ 0.9]$ (dim lighting) |
| Audio | $s_{\text{aud}} = [0.85,\ 0.45]$ | (room echo, kept in its own drawer) |

**Check 1: Shared parts should agree.** The squared distance between $s_{\text{img}}$ and $s_{\text{aud}}$:

$$(0.90 - 0.85)^2 + (0.40 - 0.45)^2 = 0.0025 + 0.0025 = 0.005$$

So the actual distance is $\sqrt{0.005} \approx 0.071$. That's tiny: seeing Buddy bark and hearing Buddy bark land in almost the same place on the "meaning map."

**Check 2: Shared and private should not overlap.** Their dot product should be 0 (meaning they point in perpendicular, or **orthogonal**, directions):

$$s_{\text{img}} \cdot p_{\text{img}} = 0.90 \times (-0.4) + 0.40 \times 0.9 = -0.36 + 0.36 = 0$$

Perfect. The lighting information isn't leaking into the meaning drawer, and the meaning isn't leaking into the lighting drawer.

**Why this makes fusion smarter.** When the fusion layers combine the senses, they get clean ingredients: a shared core that all senses agree on, plus each sense's unique extras. A dim photo won't confuse the model about *what* is happening, and the unique extras (like a sarcastic tone of voice) aren't washed away either.

**Official name:** **Disentangled** or **factorized multimodal representations**. A well-known model is **MISA** (Modality-Invariant and -Specific Representations), built for sentiment analysis, which is exactly the Sarcastic Friend's world. A related earlier idea is the **Multimodal Factorization Model (MFM)**.

```mermaid
flowchart LR
    XI["x_img"] --> EI["E_img"]
    XA["x_aud"] --> EA["E_aud"]
    EI --> SI["s_img (shared meaning)"]
    EI --> PI["p_img (private style)"]
    EA --> SA["s_aud (shared meaning)"]
    EA --> PA["p_aud (private style)"]
    SI -.->|"Similarity loss: pull together"| SA
    SI -.->|"Orthogonality loss: keep apart"| PI
    SA -.->|"Orthogonality loss: keep apart"| PA
    SI --> F["Fusion layers"]
    SA --> F
    PI --> F
    PA --> F
    F --> Z["z"] --> O["Prediction: Sarcastic?"]
```

<details>
<summary>Level-Up Math: How MISA trains the two drawers</summary>

MISA combines several losses (penalties the model tries to make small):

$$\mathcal{L} = \mathcal{L}_{\text{task}} + \alpha\, \mathcal{L}_{\text{sim}} + \beta\, \mathcal{L}_{\text{diff}} + \gamma\, \mathcal{L}_{\text{recon}}$$

- $\mathcal{L}_{\text{task}}$ = "Did you get the answer right?" (e.g., the sentiment score).
- $\mathcal{L}_{\text{sim}}$ (**similarity loss**) = pulls the shared parts $s_{\text{img}}, s_{\text{txt}}, s_{\text{aud}}$ close together. MISA measures this with a statistic called CMD (Central Moment Discrepancy), which compares the averages and spreads of the shared vectors.
- $\mathcal{L}_{\text{diff}}$ (**difference / orthogonality loss**) = pushes each shared part to be orthogonal (dot product near 0) to its private part, and pushes different senses' private parts apart from each other. That's our Check 2.
- $\mathcal{L}_{\text{recon}}$ (**reconstruction loss**) = "Can you rebuild the original embedding from $s + p$?" This makes sure the private drawer holds real information instead of becoming empty.
- $\alpha, \beta, \gamma$ = dials that set how much each penalty matters. (Here $\gamma$ is just a weight, unrelated to the FiLM $\gamma$ from Module 5.)

After training, MISA feeds all six vectors (shared + private for text, image, audio) into a Transformer to fuse them into $z$.

</details>

### Wait — Try It Yourself! (Module 6)

**Puzzle 6.1: The Long Video Bill.** A model gets a 20-second clip: 60 frames × 256 patches each.
(a) How many visual tokens is that?
(b) How many attention scores does full self-attention need per layer?
(c) How many scores does a team of 32 learned queries need to interview all those tokens? How many times cheaper is that?

<details>
<summary>Reveal Answer</summary>

(a) $60 \times 256 = 15{,}360$ tokens.

(b) $15{,}360^2 = 235{,}929{,}600$ scores.

(c) $32 \times 15{,}360 = 491{,}520$ scores. That's $235{,}929{,}600 \div 491{,}520 = 480$ times cheaper. Notice the savings doubled (from 240× to 480×) when the video doubled, because full attention grows quadratically while the reporters grow linearly.

</details>

**Puzzle 6.2: Sort the Drawers.** A model watches a video of the Sarcastic Friend saying "Oh great, another pop quiz..." Sort each item into the **shared** drawer or a **private** drawer:
(1) The friend is unhappy about the quiz. (2) The video is slightly blurry. (3) There's background hum from the classroom fan. (4) The words mention a "pop quiz."
Bonus: if the shared and private vectors had a dot product of 0.8 instead of 0, what would that tell you?

<details>
<summary>Reveal Answer</summary>

- (1) **Shared**: the core meaning (an unhappy feeling about a quiz) shows up in words, voice, and face.
- (2) **Private (image)**: blurriness is a camera detail.
- (3) **Private (audio)**: fan hum is a microphone detail.
- (4) Mostly **shared**: the *topic* (a pop quiz) is meaning that other senses could also confirm, while the exact phrasing ("Oh great, another...") is text-specific style.

**Bonus:** A dot product of 0.8 means the drawers are **leaking into each other**. Style information is mixing with meaning, so the orthogonality (difference) loss would push the model to separate them.

</details>

### Checkpoint Recap (Module 6)

- **Attention** is a weighted locker lookup: Queries compare with Keys, softmax turns matches into weights, and the Values get blended. **Single-stream** models put all tokens in one room (ViLT); **two-stream** models pass cross-attention questions over a bridge (ViLBERT, LXMERT, Flamingo).
- **Token explosion:** attention cost grows like $N^2$, so long videos get very expensive. **Bottlenecks** — Perceiver Resampler, BLIP-2's Q-Former (32 reporters), and MBT bottleneck tokens — compress thousands of tokens into a short briefing.
- **Disentangled representations** (like MISA) split each sense into a **shared core** (meaning) and a **private style** (details), using similarity and orthogonality losses so fusion gets clean ingredients.

**Bridge to Part 4:** So far, we've **encoded** senses into vectors, **aligned** them on a shared map, and **fused** them to *understand* the world. But what if the AI needs to go further: **translate** one sense into another (text into images), **generate** brand-new pictures and sounds, cope when a sense is **missing** entirely, and become a single all-in-one **Omni-Model**? That's where Part 4, Module 7, begins.
