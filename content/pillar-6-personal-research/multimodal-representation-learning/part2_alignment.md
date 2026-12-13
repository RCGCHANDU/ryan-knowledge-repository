# Part 2: Alignment — Teaching Different Senses to Share One Map

*Modules 3 & 4 of the Multimodal Representation Learning Guide*

At the end of Part 1, every sense had its own translator. The image encoder $E_{\text{img}}$ turned a photo of Buddy into $v_{\text{img}}$, and the text encoder $E_{\text{txt}}$ turned the words `"a golden retriever with a red ball"` into $v_{\text{txt}}$. But the two vectors lived on **two different maps**, drawn by two mapmakers locked in separate rooms. Part 1 called this the *starting gap*: their cosine similarity meant nothing.

Part 2 unlocks those rooms. By the end, you'll understand how CLIP, SigLIP, and ImageBind make a photo of Buddy and the words "golden retriever" land right next to each other, and why that one trick powers modern image search, zero-shot classifiers, and the "eyes" of chatbots.

Quick notation reminder (same as Part 1):

| Symbol | Plain-English Meaning |
| :--- | :--- |
| $x_{\text{img}}, x_{\text{txt}}, x_{\text{aud}}$ | **Raw inputs** (pixels, words, sound waves) |
| $E_{\text{img}}, E_{\text{txt}}, E_{\text{aud}}$ | **Encoders** ("Sense Translators") |
| $v_{\text{img}}, v_{\text{txt}}, v_{\text{aud}}$ | **Embeddings** (the coordinate vectors encoders produce) |
| $z$ | One **fused / joint** vector blending several senses |
| $\tau$ (tau) | **Temperature**, a "sharpness dial" (new in Module 4) |

Here is the route through Part 2:

```mermaid
flowchart LR
    A["Part 1 ending: separate, unaligned maps"] --> B["Module 3: Two Grand Strategies (Joint vs. Coordinated)"]
    B --> C["Classic tools: CCA and Triplet Loss"]
    C --> D["Module 4: Contrastive Learning (CLIP)"]
    D --> E["Beyond CLIP: SigLIP and ImageBind"]
    E --> F["Fine-grained alignment and the Modality Gap"]
    F --> G["Part 3: Fusion"]
```

---

## Module 3: Joint vs. Coordinated Representation Spaces (The Two Grand Strategies)

Suppose you want an AI that understands both photos and words. There are two big ways to organize its "mind":

1. **Blend everything into one smoothie** — a single vector $z$ made from both senses at once. This is a **Joint Representation**.
2. **Keep separate translators, but make them agree on one shared map** — so a photo of Buddy and the caption about Buddy land at nearby coordinates. This is a **Coordinated Representation**.

Neither is "better." Each is the right tool for different jobs, and you'll see both everywhere in modern AI.

### 3.1 Joint Representations — One Smoothie Vector

#### Layer 1: Everyday Analogy
Think of a fruit smoothie. You toss strawberries and bananas into a blender and get one drink that tastes like neither fruit alone, a brand-new flavor.

That's the power of a joint representation: the blender can capture how the senses **interact**. The weakness is also obvious: if you run out of bananas, you can't make that smoothie at all. The recipe expected both fruits.

#### Layer 2: Tiny Worked Example — The Sarcastic Friend
Your friend says `"Oh great, another pop quiz..."` in a flat, bored voice. Imagine two simple features:

- From the words ($v_{\text{txt}}$): **word positivity** $= 0.9$ ("great" sounds happy).
- From the voice ($v_{\text{aud}}$): **voice flatness** $= 0.8$ (no excitement at all).

A joint model can learn an **interaction** feature that only exists when both senses are present, such as:

$$\text{sarcasm score} = \text{positivity} \times \text{flatness} = 0.9 \times 0.8 = 0.72$$

If the model's rule is "sarcasm when the score is above $0.5$," then $0.72 > 0.5$ means **sarcastic**. Neither sense alone could tell you that: happy words alone suggest "happy," and a flat voice alone suggests "bored."

Now the microphone breaks. A common fix is to fill the missing voice features with zeros, so flatness $= 0$:

$$\text{sarcasm score} = 0.9 \times 0 = 0$$

The model now confidently says "not sarcastic," and it's working with an input pattern it never saw during training. That is the fragility of joint representations.

#### Layer 3: Official AI Name
This is a **Joint Representation**: a single vector $z = f(x_{\text{img}}, x_{\text{txt}})$ (in practice, $f$ usually works on the encoder outputs, so $z = f(v_{\text{img}}, v_{\text{txt}})$). Joint models are the heart of **fusion**, which Part 3 explores in depth.

| Joint Representations | |
| :--- | :--- |
| **Strength** | Captures rich cross-modal **interactions** (like Synergy from Part 1: sarcasm only appears when words *and* tone combine). |
| **Weakness** | Fragile when a modality is **missing** at test time (broken mic, no caption, pitch-black camera). |
| **Weakness** | Every new pair must be re-blended, so searching a million photos means running $f$ a million times per query. |

<details>
<summary>Level-Up Math: What does "joint" mean in symbols?</summary>

$$z = f\big(v_{\text{img}}, v_{\text{txt}}\big), \quad \text{for example } z = \text{MLP}\big([v_{\text{img}} ; v_{\text{txt}}]\big)$$

- $f$: any learned "blender" function (a neural network).
- $[v_{\text{img}} ; v_{\text{txt}}]$: **concatenation**, meaning the two lists of numbers glued end to end. If $v_{\text{img}}$ has 512 numbers and $v_{\text{txt}}$ has 512 numbers, the glued list has 1,024.
- $\text{MLP}$: a "multi-layer perceptron," a stack of simple neural-network layers that can learn interactions like $\text{positivity} \times \text{flatness}$.
- $z$: one vector that represents the *pair* together. You can't get a $z$ for a photo by itself.

</details>

### 3.2 Coordinated Representations — Separate Translators, Shared Map

#### Layer 1: Everyday Analogy
Imagine two pen pals, one who speaks only English and one who speaks only Spanish. Instead of forcing them to merge into one person, you give them each a **shared atlas**. Whenever either one thinks of "dog," they put a pin at the same spot on the atlas.

Now each can work alone. The English speaker can drop pins without the Spanish speaker in the room, and later anyone can compare pins by measuring distances on the atlas.

#### Layer 2: Tiny Worked Example — Rotating Buddy's Map Into Place
Recall Part 1's problem: the image map and text map were drawn with different axes. Suppose, after encoding:

- Photo of Buddy, on the image map: $v_{\text{img}} = (0.6, -0.8)$
- Caption `"a golden retriever with a red ball"`, on the text map: $v_{\text{txt}} = (0.8, 0.6)$

Both vectors have length 1, so their cosine similarity is just the dot product:

$$\cos = (0.6)(0.8) + (-0.8)(0.6) = 0.48 - 0.48 = 0.00$$

Zero: "totally unrelated," even though they describe the same scene. The maps are just rotated relative to each other.

Now add a small **projection** step to the image side: rotate every image vector a quarter-turn counterclockwise, which sends any point $(a, b)$ to $(-b, a)$:

$$(0.6, -0.8) \;\rightarrow\; (0.8, 0.6)$$

Now the projected photo and the caption are identical: $\cos = (0.8)(0.8) + (0.6)(0.6) = 0.64 + 0.36 = 1.00$.

Meanwhile, the caption `"a cheese pizza"` sits at $(-0.6, 0.8)$ on the text map, and its cosine with the projected Buddy photo is $(0.8)(-0.6) + (0.6)(0.8) = -0.48 + 0.48 = 0.00$. Buddy matches Buddy, and pizza stays far away.

Real models learn a much more complicated projection in hundreds of dimensions, but the idea is exactly this: **learn a transformation that lines up the maps.**

#### Layer 3: Official AI Name
This is a **Coordinated Representation**: separate encoders, each followed by a projection, constrained so that matching concepts land close together:

$$v_{\text{img}} = E_{\text{img}}(x_{\text{img}}), \qquad v_{\text{txt}} = E_{\text{txt}}(x_{\text{txt}}), \qquad \cos(v_{\text{img}}, v_{\text{txt}}) \text{ high when they match}$$

The rest of Module 3 and all of Module 4 answer one question: **how does the computer find the right projection?**

```mermaid
flowchart TB
    subgraph JOINT["Joint Representation (one smoothie)"]
        J1["Photo x_img"] --> J3["Blender f"]
        J2["Caption x_txt"] --> J3
        J3 --> J4["One fused vector z"]
    end
    subgraph COORD["Coordinated Representation (shared atlas)"]
        C1["Photo x_img"] --> C2["Image encoder E_img"] --> C3["v_img"]
        C4["Caption x_txt"] --> C5["Text encoder E_txt"] --> C6["v_txt"]
        C3 --> C7["Shared map: compare with cosine similarity"]
        C6 --> C7
    end
```

| | **Joint** ($z = f(x_{\text{img}}, x_{\text{txt}})$) | **Coordinated** ($v_{\text{img}}$ and $v_{\text{txt}}$ on a shared map) |
| :--- | :--- | :--- |
| **Analogy** | One smoothie | Two pen pals with one shared atlas |
| **Cross-modal interactions** | Rich (great for sarcasm, reasoning) | Limited to "how close are these?" |
| **Missing modality at test time** | Fragile | Works fine with one sense at a time |
| **Search over millions of items** | Slow (re-blend every pair) | Fast (encode each item once, compare by cosine) |
| **Famous examples** | Fusion models (Part 3), VQA systems | CCA, CLIP, SigLIP, ImageBind |

<details>
<summary>Level-Up Math: Why coordinated spaces make search fast</summary>

With a coordinated space, you encode all $M$ photos **once** and store their vectors $v_{\text{img}}^{(1)}, \dots, v_{\text{img}}^{(M)}$. For a new text query you compute **one** vector $v_{\text{txt}}$, then score every photo with a cheap dot product:

$$\text{score}_m = v_{\text{img}}^{(m)} \cdot v_{\text{txt}}$$

- $m$: the photo's index number (photo #1, photo #2, ...).
- A dot product of two 512-number vectors is just 512 multiplications and additions, which is tiny for a computer. Special "vector databases" can even skip most photos and still find the best matches.

A joint model would have to run the whole blender network $f$ on every (query, photo) pair: $M$ heavy network runs for each search.

</details>

### 3.3 Classic Coordination Tool #1: Canonical Correlation Analysis (CCA)

#### Layer 1: Everyday Analogy
Shine a flashlight on a twisting wire sculpture and its shadow on the wall changes with the angle. From most angles, the shadow is a mess. From one special angle, the shadow suddenly looks exactly like a dog.

Now imagine two sculptures in two rooms: one made from *camera* data and one from *microphone* data. CCA hunts for **one camera angle per room** so that the two shadows move **in perfect sync** whenever Buddy does something.

#### Layer 2: Tiny Worked Example — Finding the Synced Shadow
We record Buddy at 4 moments in the park, from lazy to energetic. The camera gives two numbers per moment, $(c_1, c_2)$ ("c" for camera) = motion blur in the left and right halves of the frame. The microphone gives two numbers, $(m_1, m_2)$ ("m" for mic) = loudness in the left and right mics.

Sunlight flicker and wind gusts add noise that bounces between the left and right sides.

| Moment | Camera $(c_1, c_2)$ | Mic $(m_1, m_2)$ |
| :--- | :--- | :--- |
| 1 | $(9, 1)$ | $(9, 5)$ |
| 2 | $(3, 11)$ | $(3, 15)$ |
| 3 | $(5, 13)$ | $(17, 5)$ |
| 4 | $(15, 7)$ | $(11, 15)$ |

Look at any single column, such as $c_1 = 9, 3, 5, 15$ and $m_1 = 9, 3, 17, 11$. They barely move together: the correlation of every camera column with every mic column is only about $0.22$ (where $1.00$ means perfect lockstep and $0$ means no relationship).

Now try the "camera angle" that **averages** each pair. Call the camera's shadow $u = \tfrac{1}{2}c_1 + \tfrac{1}{2}c_2$ and the mic's shadow $w = \tfrac{1}{2}m_1 + \tfrac{1}{2}m_2$:

| Moment | Camera shadow $u = \tfrac{1}{2}(c_1 + c_2)$ | Mic shadow $w = \tfrac{1}{2}(m_1 + m_2)$ |
| :--- | :--- | :--- |
| 1 | $\tfrac{1}{2}(9+1) = 5$ | $\tfrac{1}{2}(9+5) = 7$ |
| 2 | $\tfrac{1}{2}(3+11) = 7$ | $\tfrac{1}{2}(3+15) = 9$ |
| 3 | $\tfrac{1}{2}(5+13) = 9$ | $\tfrac{1}{2}(17+5) = 11$ |
| 4 | $\tfrac{1}{2}(15+7) = 11$ | $\tfrac{1}{2}(11+15) = 13$ |

Both shadows now climb by exactly $2$ each moment: $5, 7, 9, 11$ and $7, 9, 11, 13$. Their correlation is a perfect $1.00$. The left-right noise canceled out, and what's left is Buddy's true energy level, seen identically by both senses.

#### Layer 3: Official AI Name
This is **Canonical Correlation Analysis (CCA)**, invented by Harold Hotelling in 1936. It finds weights (the "camera angles") for each modality so that the projected values are as **correlated** as possible. **Deep CCA** (Andrew et al., 2013) replaces the simple weighted sums with neural networks, so it can find curvy, complicated "angles" too.

CCA's limitation: it only cares about moving *in sync* over a dataset. It doesn't directly teach "this photo matches *this* caption and not *that* one." The next tool does exactly that.

<details>
<summary>Level-Up Math: The CCA objective</summary>

$$\max_{a,\, b} \;\; \text{corr}\big(a^\top c,\; b^\top m\big)$$

(Textbooks usually write $x$ and $y$ here; we use $c$ and $m$ so they don't get mixed up with our raw inputs like $x_{\text{img}}$.)

- $c$: the camera's list of features for one moment, like $(c_1, c_2)$.
- $m$: the microphone's list of features for the same moment, like $(m_1, m_2)$.
- $a, b$: the weights, our "camera angles." In the example, $a = (\tfrac{1}{2}, \tfrac{1}{2})$ and $b = (\tfrac{1}{2}, \tfrac{1}{2})$.
- $a^\top c$: "multiply each feature by its weight and add up," so $a^\top c = \tfrac{1}{2}c_1 + \tfrac{1}{2}c_2$ (the camera shadow $u$).
- $\text{corr}$: the correlation across all moments, from $-1$ (opposite) through $0$ (unrelated) to $+1$ (perfect lockstep).
- $\max_{a,b}$: "search over all possible weights and keep the best ones."

CCA can find several such directions, each one uncorrelated with the previous ones, giving a multi-dimensional shared space. **Deep CCA** swaps $a^\top c$ and $b^\top m$ for neural networks $f(c)$ and $g(m)$.

</details>

### 3.4 Classic Coordination Tool #2: Metric Learning & Triplet Loss

#### Layer 1: Everyday Analogy
Picture a playground with a rule: **"Friends must stand closer to you than strangers, by at least one fence-width."** If a friend is already close and every stranger is well past the fence, nobody moves. If a stranger sneaks too close, a teacher pulls your friend in and pushes the stranger back out past the fence.

The fence-width is a **safety buffer**. It's not enough for the stranger to be slightly farther than the friend; they have to be clearly farther.

#### Layer 2: Tiny Worked Example — Buddy's Triplet
On a 2D shared map, we pick three points:

- **Anchor** (the reference): Buddy's photo, $v_{\text{img}} = (1.0, 1.0)$
- **Positive** (should be close): caption `"a golden retriever with a red ball"`, $v_{\text{txt}} = (1.3, 1.4)$
- **Margin** (the fence-width): $m = 0.5$

Distance from anchor to positive (using Euclidean distance from Part 1):

$$d(a, p) = \sqrt{(1.3 - 1.0)^2 + (1.4 - 1.0)^2} = \sqrt{0.09 + 0.16} = \sqrt{0.25} = 0.5$$

**Case 1 — a tricky stranger.** Negative caption `"a fluffy yellow cat"` at $(1.6, 1.0)$:

$$d(a, n) = \sqrt{(1.6 - 1.0)^2 + (1.0 - 1.0)^2} = \sqrt{0.36} = 0.6$$

The rule requires $d(a, n) \ge d(a, p) + m = 0.5 + 0.5 = 1.0$. But $0.6 < 1.0$, so the stranger is inside the fence. The penalty is:

$$\text{loss} = \max(0,\; 0.5 - 0.6 + 0.5) = \max(0,\; 0.4) = 0.4$$

Training will nudge the vectors to pull the golden-retriever caption closer and push the cat caption away.

**Case 2 — an easy stranger.** Negative caption `"a cheese pizza"` at $(2.2, 1.5)$:

$$d(a, n) = \sqrt{(2.2 - 1.0)^2 + (1.5 - 1.0)^2} = \sqrt{1.44 + 0.25} = \sqrt{1.69} = 1.3$$

$$\text{loss} = \max(0,\; 0.5 - 1.3 + 0.5) = \max(0,\; -0.3) = 0$$

Zero penalty: the pizza is already well past the fence, so training ignores it. This is why researchers love **hard negatives** (like the yellow cat): they are the examples that actually teach the model something.

#### Layer 3: Official AI Name
This is **Metric Learning** with the **Triplet Loss**, made famous by Google's FaceNet (Schroff et al., 2015) for face recognition. The three items are the **Anchor**, **Positive**, and **Negative**, and the fence-width is the **margin**. In multimodal learning, the anchor can be an image while the positive and negative are captions, which builds a coordinated space directly.

The limitation: each update only compares **one** negative. Module 4's contrastive learning compares against *many* negatives at once.

<details>
<summary>Level-Up Math: The triplet loss formula</summary>

$$\mathcal{L}_{\text{triplet}} = \max\Big(0,\;\; d(a, p) \;-\; d(a, n) \;+\; m\Big)$$

- $a$: the **anchor** vector (Buddy's photo, $v_{\text{img}}$).
- $p$: the **positive** vector (the matching caption, $v_{\text{txt}}$).
- $n$: the **negative** vector (a non-matching caption).
- $d(\cdot, \cdot)$: distance on the map (Euclidean, or $1 - \cos$).
- $m$: the **margin**, the minimum "safety gap" we demand.
- $\max(0, \dots)$: "if the answer is negative, round it up to zero," so already-happy triplets cost nothing.

The loss is zero exactly when $d(a, n) \ge d(a, p) + m$: the stranger is past the fence.

</details>

---

### Wait — Try It Yourself! (Module 3)

**Puzzle 3.1 — Pick the Strategy**
You're building two apps:
- **App A:** A photo-search engine. Users type `"dog with a red ball"` and get matching photos from a library of 10 million images.
- **App B:** A video-call assistant that detects when someone is being sarcastic, using their words *and* tone of voice together.

Which app should use a **joint** representation, and which a **coordinated** one? Give one reason for each.

<details>
<summary>Reveal Answer</summary>

- **App A → Coordinated.** You can encode all 10 million photos once, store their $v_{\text{img}}$ vectors, and compare each new text query $v_{\text{txt}}$ by fast cosine similarity. A joint model would have to re-blend the query with all 10 million photos on every search. The query also arrives as text only, and coordinated spaces handle one modality at a time perfectly.
- **App B → Joint.** Sarcasm is **Synergy**: it only appears when positive words *combine* with a flat tone ($0.9 \times 0.8 = 0.72$ in our example). A joint representation $z = f(v_{\text{txt}}, v_{\text{aud}})$ can learn that interaction, while a coordinated space only measures "how close are these two vectors?"

</details>

**Puzzle 3.2 — Triplet Loss by Hand**
On a 2D map: anchor $a = (0, 0)$, positive $p = (0.3, 0.4)$, negative $n = (0.6, 0.8)$, margin $m = 0.8$. Compute $d(a, p)$, $d(a, n)$, and the triplet loss. Will training move anything?

<details>
<summary>Reveal Answer</summary>

- $d(a, p) = \sqrt{0.3^2 + 0.4^2} = \sqrt{0.09 + 0.16} = \sqrt{0.25} = 0.5$
- $d(a, n) = \sqrt{0.6^2 + 0.8^2} = \sqrt{0.36 + 0.64} = \sqrt{1.00} = 1.0$
- $\text{loss} = \max(0,\; 0.5 - 1.0 + 0.8) = \max(0,\; 0.3) = 0.3$

**Yes, training will move things.** The negative is farther than the positive ($1.0 > 0.5$), but not by the full margin: we need $d(a, n) \ge 0.5 + 0.8 = 1.3$. Training will push $n$ away (and/or pull $p$ closer) until the gap is at least $0.8$.

</details>

### Checkpoint Recap (Module 3)
- **Joint representations** blend senses into one vector $z = f(x_{\text{img}}, x_{\text{txt}})$: great for interactions like sarcasm, fragile when a sense goes missing.
- **Coordinated representations** keep separate encoders but align them on one shared map, so matching concepts land close together: perfect for search and for working with one sense at a time.
- Classic tools for coordination: **CCA** finds the "camera angles" where two modalities move in sync, and the **triplet loss** pulls friends closer and pushes strangers past a margin "fence."

*Bridge to Module 4:* The triplet loss compares one friend against one stranger at a time — next, we'll play a giant **Memory Matching Game** that compares every friend against every stranger in the batch at once, and that game is exactly how CLIP was trained.

---

## Module 4: Contrastive Learning & Cross-Modal Alignment (CLIP, SigLIP, ImageBind, Fine-Grained Alignment)

### 4.1 Contrastive Learning — The Giant Memory Matching Game

#### Layer 1: Everyday Analogy
Remember the card game *Memory*? Cards are face-down, and you try to match pairs. Now imagine a supercharged version: you're handed $N$ photos and $N$ captions, all shuffled, and your job is to match each photo to its correct caption.

You'd score yourself on two things: how **confident** you are in each right match, and how strongly you **rejected** all the wrong ones. Contrastive learning plays this game millions of times, and each round nudges the encoders to get better at it.

#### Layer 2: The N x N Scoreboard
Put the photos down the rows and the captions across the columns. Each cell holds the cosine similarity between one photo and one caption. Since photo #1 goes with caption #1, photo #2 with caption #2, and so on, all the correct matches sit on the **diagonal**.

| | Caption 1 | Caption 2 | Caption 3 |
| :--- | :---: | :---: | :---: |
| **Photo 1** | **match (make it HOT)** | wrong (make it cold) | wrong (make it cold) |
| **Photo 2** | wrong (make it cold) | **match (make it HOT)** | wrong (make it cold) |
| **Photo 3** | wrong (make it cold) | wrong (make it cold) | **match (make it HOT)** |

The whole training goal fits in one sentence: **make the diagonal hot and everything else cold.**

Notice the bonus. A **batch** is the group of photo-caption pairs the model studies in one training step. In a batch of $N$ pairs, every photo gets $N - 1$ wrong captions to push away, for free. With CLIP's batch size of 32,768, that's 32,767 strangers per photo, per step.

#### Layer 3: Official AI Name
This is **Contrastive Learning**, and the scoring rule is called the **InfoNCE loss** (introduced in "Contrastive Predictive Coding" by van den Oord et al., 2018). The diagonal cells are **positive pairs**; everything off the diagonal is a **negative pair**. Let's play one full round by hand.

### 4.2 A Complete 3 x 3 Worked Example (Buddy, Pizza, Guitar)

We'll use a tiny 3D map whose three axes mean roughly **dog-ness**, **food-ness**, and **music-ness**. Every vector has length exactly $1$, so cosine similarity is simply the dot product.

**Step 1 — The vectors.**

| Item | Vector | Length check |
| :--- | :--- | :--- |
| Photo 1: Buddy with his red ball ($v_{\text{img}}$) | $(0.96,\; 0.28,\; 0.00)$ | $0.9216 + 0.0784 + 0 = 1$ |
| Photo 2: Cheese pizza ($v_{\text{img}}$) | $(0.00,\; 0.96,\; -0.28)$ | $0 + 0.9216 + 0.0784 = 1$ |
| Photo 3: Electric guitar ($v_{\text{img}}$) | $(0.36,\; -0.48,\; 0.80)$ | $0.1296 + 0.2304 + 0.64 = 1$ |
| Caption 1: `"a golden retriever with a red ball"` ($v_{\text{txt}}$) | $(1,\; 0,\; 0)$ | $1$ |
| Caption 2: `"a cheese pizza"` ($v_{\text{txt}}$) | $(0,\; 1,\; 0)$ | $1$ |
| Caption 3: `"an electric guitar"` ($v_{\text{txt}}$) | $(0,\; 0,\; 1)$ | $1$ |

(Why is the guitar photo a little dog-ish, at $0.36$? It's honey-colored wood, a bit like golden fur. Real embeddings are full of small coincidences like this.)

**Step 2 — Fill in the similarity scoreboard.** For example, Photo 3 with Caption 1:

$$(0.36)(1) + (-0.48)(0) + (0.80)(0) = 0.36$$

Doing all nine dot products gives:

| Cosine similarity | Caption 1 (dog) | Caption 2 (pizza) | Caption 3 (guitar) |
| :--- | :---: | :---: | :---: |
| **Photo 1 (Buddy)** | **0.96** | 0.28 | 0.00 |
| **Photo 2 (Pizza)** | 0.00 | **0.96** | -0.28 |
| **Photo 3 (Guitar)** | 0.36 | -0.48 | **0.80** |

The diagonal is already the biggest number in every row: these encoders are fairly well trained. But how *confident* is the model? That depends on the temperature.

**Step 3 — Divide by the temperature $\tau$.** We'll use $\tau = 0.2$, which means multiplying every score by $5$. (Why? $0.2$ is one-fifth, and dividing by one-fifth is the same as multiplying by $5$, just as $1 \div \tfrac{1}{5} = 5$.)

| Score $\div\ \tau$ ($\tau = 0.2$) | Caption 1 | Caption 2 | Caption 3 |
| :--- | :---: | :---: | :---: |
| **Photo 1** | **4.8** | 1.4 | 0.0 |
| **Photo 2** | 0.0 | **4.8** | -1.4 |
| **Photo 3** | 1.8 | -2.4 | **4.0** |

**Step 4 — Turn each row into probabilities (softmax).** Softmax is a fair way to turn scores into percentages that add up to 100%. Raise $e \approx 2.718$ to each score (making everything positive and stretching the gaps), then divide each result by the row's total.

Row 1 (Buddy's photo asks: "which caption is mine?"):

$$e^{4.8} \approx 121.51, \quad e^{1.4} \approx 4.06, \quad e^{0} = 1.00, \quad \text{total} \approx 126.57$$

$$P(\text{Caption 1}) = \frac{121.51}{126.57} \approx 96.01\%, \quad P(\text{Caption 2}) \approx 3.20\%, \quad P(\text{Caption 3}) \approx 0.79\%$$

All three rows, worked the same way:

| Photo picks a caption | Caption 1 | Caption 2 | Caption 3 | Penalty $-\ln(P_{\text{correct}})$ |
| :--- | :---: | :---: | :---: | :---: |
| **Photo 1 (Buddy)** | **96.01%** | 3.20% | 0.79% | 0.0408 |
| **Photo 2 (Pizza)** | 0.81% | **98.98%** | 0.20% | 0.0102 |
| **Photo 3 (Guitar)** | 9.96% | 0.15% | **89.89%** | 0.1066 |

(Row 2 adds up to 99.99% only because of rounding to two decimals.)

**Step 5 — Score the round.** The penalty for each row is $-\ln(P_{\text{correct}})$: it's $0$ for a 100%-confident correct answer and grows quickly as confidence drops. The guitar row is the "weakest student" ($89.89\%$, penalty $0.1066$) because the guitar photo is slightly dog-ish. Averaging the three rows gives the **image-to-text loss**:

$$\mathcal{L}_{\text{img}\rightarrow\text{txt}} = \frac{0.0408 + 0.0102 + 0.1066}{3} \approx 0.0525$$

**Step 6 — Play the game in the other direction, too.** CLIP also asks each *caption* to pick its photo, using softmax down each **column**:

| Caption picks a photo | Photo 1 | Photo 2 | Photo 3 | Penalty |
| :--- | :---: | :---: | :---: | :---: |
| **Caption 1 (dog)** | **94.52%** | 0.78% | 4.71% | 0.0564 |
| **Caption 2 (pizza)** | 3.23% | **96.70%** | 0.07% | 0.0336 |
| **Caption 3 (guitar)** | 1.79% | 0.44% | **97.77%** | 0.0226 |

(Column 1 adds up to 100.01%, again just rounding.)

$$\mathcal{L}_{\text{txt}\rightarrow\text{img}} = \frac{0.0564 + 0.0336 + 0.0226}{3} \approx 0.0375, \qquad \mathcal{L}_{\text{CLIP}} = \frac{0.0525 + 0.0375}{2} = 0.0450$$

The two directions give different numbers. From the caption side, "dog" is the least confident (Photo 3's dog-ish $0.36$ distracts it). From the photo side, the guitar row was the weakest. Averaging both directions makes sure every photo *and* every caption gets trained.

During real training, the computer computes this loss, then adjusts millions of encoder weights so the diagonal gets hotter and the off-diagonals get colder next time.

```mermaid
flowchart LR
    P["Batch of N photos"] --> EI["Image encoder E_img"] --> VI["N image vectors v_img (length 1)"]
    T["Batch of N captions"] --> ET["Text encoder E_txt"] --> VT["N text vectors v_txt (length 1)"]
    VI --> S["N x N cosine similarity scoreboard"]
    VT --> S
    S --> D["Divide by temperature tau"]
    D --> L["Softmax across rows AND columns"]
    L --> G["Loss: make the diagonal hot, off-diagonals cold"]
    G -.->|"update both encoders"| EI
    G -.->|"update both encoders"| ET
```

<details>
<summary>Level-Up Math: The symmetric InfoNCE (CLIP) loss</summary>

Let $s_{ij} = \cos\big(v_{\text{img}}^{(i)}, v_{\text{txt}}^{(j)}\big)$ be the scoreboard cell for photo $i$ and caption $j$.

$$\mathcal{L}_{\text{img}\rightarrow\text{txt}} = -\frac{1}{N} \sum_{i=1}^{N} \ln \frac{e^{s_{ii}/\tau}}{\sum_{j=1}^{N} e^{s_{ij}/\tau}}, \qquad \mathcal{L}_{\text{txt}\rightarrow\text{img}} = -\frac{1}{N} \sum_{j=1}^{N} \ln \frac{e^{s_{jj}/\tau}}{\sum_{i=1}^{N} e^{s_{ij}/\tau}}$$

$$\mathcal{L}_{\text{CLIP}} = \tfrac{1}{2}\big(\mathcal{L}_{\text{img}\rightarrow\text{txt}} + \mathcal{L}_{\text{txt}\rightarrow\text{img}}\big)$$

- $N$: number of pairs in the batch (3 in our example, 32,768 in CLIP).
- $s_{ii}$: a **diagonal** cell (correct match).
- $\tau$: the temperature, the sharpness dial.
- $\frac{e^{s_{ii}/\tau}}{\sum_j e^{s_{ij}/\tau}}$: the softmax probability of the correct caption in row $i$.
- $\sum_{j=1}^{N}$: "add up over every caption in the row."
- $\ln$: the natural logarithm. $-\ln(1) = 0$ (perfect), and $-\ln(0.01) \approx 4.6$ (bad).
- The first formula softmaxes **across rows**; the second softmaxes **down columns**. CLIP averages both.

This is exactly cross-entropy classification where the "correct class" for photo $i$ is caption $i$, and the other $N-1$ captions in the batch act as wrong classes.

</details>

### 4.3 Temperature $\tau$ — The Confidence / Sharpness Dial

#### Layer 1: Everyday Analogy
Think of a photo-editing contrast slider. Turn it down and every color washes toward gray: differences are hard to see. Turn it up and bright things get brighter, dark things darker, and the winner pops right out.

Temperature works the same way, but in reverse: **low $\tau$ = high contrast (sharp, confident)**, while **high $\tau$ = low contrast (soft, unsure)**.

#### Layer 2: Tiny Worked Example — Turning the Dial on Buddy's Row
Buddy's similarity scores are fixed at $0.96, 0.28, 0.00$. Only $\tau$ changes:

| $\tau$ | Scores $\div\ \tau$ | P(Caption 1) | P(Caption 2) | P(Caption 3) | Penalty |
| :---: | :--- | :---: | :---: | :---: | :---: |
| $1.0$ (soft) | $0.96,\; 0.28,\; 0.00$ | 52.92% | 26.81% | 20.26% | 0.6363 |
| $0.2$ (medium) | $4.8,\; 1.4,\; 0.0$ | 96.01% | 3.20% | 0.79% | 0.0408 |
| $0.1$ (sharp) | $9.6,\; 2.8,\; 0.0$ | 99.88% | 0.11% | 0.01% | 0.0012 |

Same vectors, same ranking, wildly different confidence. At $\tau = 1$, a cosine score can only range from $-1$ to $+1$, so the softmax can never get very confident. Dividing by a small $\tau$ stretches those small gaps into big ones.

#### Layer 3: Official AI Name
$\tau$ is the **temperature**, a **hyperparameter**: a setting that controls *how* the model learns, rather than something the model learns about the data. CLIP actually **learns** $\tau$ during training: it starts at $\tau = 0.07$ and is capped so the scores are never multiplied by more than $100$ (that is, $\tau \ge 0.01$).

Too high, and the model can't separate pairs strongly, so it learns slowly. Too low, and it obsesses over the single hardest negative and training becomes unstable. Learning $\tau$ lets the model find a good balance itself.

<details>
<summary>Level-Up Math: Why dividing by τ sharpens</summary>

For two options with scores $s_1 > s_2$, softmax gives:

$$\frac{P_1}{P_2} = \frac{e^{s_1/\tau}}{e^{s_2/\tau}} = e^{(s_1 - s_2)/\tau}$$

- $s_1 - s_2$: the gap between the winner and the runner-up.
- Dividing the gap by $\tau$: halving $\tau$ doubles the exponent, which **squares** the ratio.

Example: Buddy's gap between Caption 1 and Caption 2 is $0.96 - 0.28 = 0.68$. At $\tau = 1$ the ratio is $e^{0.68} \approx 1.97$. At $\tau = 0.1$ it's $e^{6.8} \approx 898$. Same gap, very different confidence.

</details>

### 4.4 CLIP and Zero-Shot Classification

#### Layer 1: Everyday Analogy
Imagine learning about animals not from flashcards labeled "dog," "cat," "fox," but by reading millions of captioned photos across the internet: news photos, pet blogs, museum archives. One day, someone shows you a photo and asks, "Is this a fox, a golden retriever, or a skateboard?"

You've never taken a quiz with those exact three choices. But because you understand what both the words and the pictures *mean*, you can just compare the photo to each word and pick the closest. That is zero-shot classification.

#### Layer 2: Tiny Worked Example — A Brand-New Quiz
A new photo of a golden retriever puppy comes in, with $v_{\text{img}} = (0.60, 0.80)$ on a tiny 2D shared map. We turn each label into a sentence using the template `"a photo of a ___"` and encode it with $E_{\text{txt}}$:

| Text prompt | $v_{\text{txt}}$ | Cosine with puppy photo | $\div\ \tau$ ($\tau = 0.1$) | Probability |
| :--- | :--- | :---: | :---: | :---: |
| `"a photo of a golden retriever"` | $(0.80, 0.60)$ | $0.48 + 0.48 = 0.96$ | $9.6$ | **97.33%** |
| `"a photo of a red fox"` | $(1.00, 0.00)$ | $0.60 + 0 = 0.60$ | $6.0$ | 2.66% |
| `"a photo of a skateboard"` | $(-0.80, 0.60)$ | $-0.48 + 0.48 = 0.00$ | $0.0$ | 0.01% |

(Softmax check: $e^{9.6} \approx 14{,}764.78$, $e^{6.0} \approx 403.43$, $e^{0} = 1$; total $\approx 15{,}169.21$; $14{,}764.78 \div 15{,}169.21 \approx 97.33\%$.)

The fox gets a little probability because foxes are also furry and orange-gold. The skateboard gets essentially none. Nobody ever trained a "retriever vs. fox vs. skateboard" classifier: we invented that quiz on the spot by typing three sentences.

#### Layer 3: Official AI Name
This is **CLIP** (Contrastive Language-Image Pre-training, Radford et al., OpenAI, 2021). CLIP trained an image encoder (a ResNet or Vision Transformer) and a text encoder (a Transformer) with the symmetric contrastive loss from Section 4.2, on **400 million image-text pairs** collected from the internet.

The magic trick is **zero-shot classification**: classifying images into categories the model was never explicitly trained to label, just by turning label names into text prompts.

How good is it? **ImageNet** is a famous benchmark of photos sorted into 1,000 categories, and **ResNet-50** is a classic image-recognition network. The largest CLIP model reached about 76% accuracy on ImageNet zero-shot. That roughly matches a ResNet-50 trained on ImageNet's 1.28 million labeled photos, and CLIP used none of them.

| | **Classic classifier** | **CLIP zero-shot** |
| :--- | :--- | :--- |
| **Training data** | Photos with fixed labels (e.g., 1,000 categories) | 400M photos with free-form captions |
| **New category?** | Collect labeled photos and retrain | Just type a new prompt |
| **Output layer** | Fixed list of classes | Any list of text prompts you write |

<details>
<summary>Level-Up Math: Zero-shot classification in symbols</summary>

Given a photo $x_{\text{img}}$ and $K$ candidate labels, build prompts $t_k = $ `"a photo of a {label k}"`, then:

$$P(\text{label } k \mid x_{\text{img}}) = \frac{e^{\cos(v_{\text{img}},\, v_{\text{txt}}^{(k)})/\tau}}{\sum_{k'=1}^{K} e^{\cos(v_{\text{img}},\, v_{\text{txt}}^{(k')})/\tau}}$$

- $v_{\text{img}} = E_{\text{img}}(x_{\text{img}})$: the photo's vector.
- $v_{\text{txt}}^{(k)} = E_{\text{txt}}(t_k)$: the vector of prompt number $k$.
- $K$: how many labels you're choosing between (3 in our example).
- This is exactly one **row** of the Memory Matching Game, where the "captions" are your label prompts.

CLIP's authors also found that averaging several prompts per label (`"a photo of a big ___"`, `"a drawing of a ___"`, ...) improves accuracy. This trick is called **prompt ensembling**.

</details>

### 4.5 Beyond CLIP #1: SigLIP — Independent Yes/No Checks

#### Layer 1: Everyday Analogy
CLIP's softmax is like a **talent show with one trophy**: in each row, every caption competes against every other caption for 100% of the votes. You can't judge one contestant without knowing everyone else's score.

SigLIP is like a **driving test**. Each (photo, caption) pair gets its own independent pass/fail: "Do these two match? Yes or no?" You can grade each pair without looking at anyone else.

#### Layer 2: Tiny Worked Example — Buddy's Row as Three Separate Tests
Reuse Buddy's row of similarities: $0.96, 0.28, 0.00$. SigLIP computes a score $\ell = t \cdot s + b$ for each pair, using a learned scale $t = 10$ and a learned bias $b = -5$ (friendly numbers chosen for this example). The letter $\ell$ stands for **logit**, a raw score before it becomes a probability.

Then SigLIP squashes $\ell$ into a yes-probability with the **sigmoid** function, $\sigma(\ell) = \frac{1}{1 + e^{-\ell}}$.

| Pair | Should match? | $\ell = 10s - 5$ | $P(\text{yes}) = \sigma(\ell)$ | Penalty |
| :--- | :---: | :---: | :---: | :---: |
| Buddy photo + dog caption | Yes | $10(0.96) - 5 = 4.6$ | 99.00% | $-\ln(0.9900) \approx 0.0100$ |
| Buddy photo + pizza caption | No | $10(0.28) - 5 = -2.2$ | 9.98% | $-\ln(1 - 0.0998) \approx 0.1051$ |
| Buddy photo + guitar caption | No | $10(0.00) - 5 = -5.0$ | 0.67% | $-\ln(1 - 0.0067) \approx 0.0067$ |

The probabilities in that column **don't add up to 100%**, and they don't need to. Each pair is its own yes/no question. The biggest penalty comes from the pizza caption, because $9.98\%$ "yes" is still a bit too hopeful for a wrong match.

#### Layer 3: Official AI Name
This is **SigLIP** (Sigmoid Loss for Language-Image Pre-training, Zhai et al., Google, 2023). It replaces CLIP's batch-wide softmax with an independent **pairwise sigmoid** loss on every cell of the $N \times N$ scoreboard: diagonal cells are labeled "yes" ($+1$), off-diagonal cells "no" ($-1$). In the real paper, $t$ starts at $10$ and $b$ starts at $-10$; the large negative bias reflects that almost every cell is a "no."

Why does it scale better?

- **No global "total" to compute.** Softmax needs the sum over the whole row, which forces computers sharing the work to collect every embedding. SigLIP's pairs are independent, so the scoreboard can be processed in chunks with less memory.
- **Works well with small batches.** Softmax quality depends on having many competitors per row; SigLIP's yes/no checks don't. The paper found the biggest wins at smaller batch sizes.
- **Handles huge batches too.** The authors trained with batches up to about one million, and found the benefits of growing the batch level off around 32,000.

| | **CLIP (softmax)** | **SigLIP (sigmoid)** |
| :--- | :--- | :--- |
| **Question per cell** | "Which caption in this row wins?" | "Do these two match: yes or no?" |
| **Probabilities in a row** | Must sum to 100% | Each independent |
| **Needs the whole batch to normalize?** | Yes (row and column totals) | No |
| **Small batches** | Weaker | Stronger |

<details>
<summary>Level-Up Math: The SigLIP loss</summary>

$$\mathcal{L}_{\text{SigLIP}} = -\frac{1}{N} \sum_{i=1}^{N} \sum_{j=1}^{N} \ln \sigma\big(y_{ij}\,(t \cdot s_{ij} + b)\big), \qquad \sigma(\ell) = \frac{1}{1 + e^{-\ell}}$$

- $s_{ij}$: cosine similarity of photo $i$ and caption $j$.
- $y_{ij}$: the answer key, $+1$ if $i = j$ (match) and $-1$ otherwise.
- $t$: a learned **scale** (it plays the role of $1/\tau$).
- $b$: a learned **bias** that shifts the yes/no threshold.
- $\sigma$: the **sigmoid**, which squashes any number into the range 0 to 1. $\sigma(0) = 0.5$, big positive numbers approach $1$, big negative numbers approach $0$.
- Multiplying by $y_{ij} = -1$ flips a "no" pair, so $\sigma(-\ell) = 1 - \sigma(\ell)$ becomes "probability of correctly saying no."

Using our numbers and $b = -5$, Buddy's row contributes $0.0100 + 0.1051 + 0.0067 = 0.1218$ to the double sum. Notice there is no denominator summing over the row: that's the whole difference from CLIP.

</details>

### 4.6 Beyond CLIP #2: ImageBind — One Hub to Bind Six Senses

#### Layer 1: Everyday Analogy
Picture an international school where every student speaks their own language plus English. Spanish and Japanese students never took a class together, yet they can still communicate, because both learned to map their words onto English.

English is the **hub**. In ImageBind, **images** play that role: if sounds line up with images, and heat-camera pictures line up with images, then sounds and heat pictures automatically line up with each other.

#### Layer 2: Tiny Worked Example — The Dark-Room Robot Finds Buddy
Our Dark-Room Robot has a microphone and a **thermal (heat) camera**, but its regular camera is useless in the dark. It hears a bark and must figure out which warm blob is the dog. It was **never trained on (audio, thermal) pairs**: only on (image, audio) pairs and (image, thermal) pairs.

| Vector | Value | Trained with... |
| :--- | :--- | :--- |
| Image of Buddy, $v_{\text{img}}$ | $(1.00,\; 0.00,\; 0.00)$ | the hub |
| Bark sound, $v_{\text{aud}}$ | $(0.96,\; 0.28,\; 0.00)$ | images only |
| Thermal blob A (dog-shaped, warm) | $(0.96,\; 0.00,\; 0.28)$ | images only |
| Thermal blob B (a warm radiator) | $(0.00,\; 0.00,\; 1.00)$ | images only |

Training pulled each sense toward the image: $\cos(\text{Buddy image}, \text{bark}) = 0.96$, and $\cos(\text{Buddy image}, \text{blob A}) = 0.96$. Now compare the two senses that were never paired:

$$\cos(\text{bark}, \text{blob A}) = (0.96)(0.96) + (0.28)(0) + (0)(0.28) = 0.9216$$

$$\cos(\text{bark}, \text{blob B}) = (0.96)(0) + (0.28)(0) + (0)(1.00) = 0.00$$

The bark strongly matches the dog-shaped heat blob and ignores the radiator. Nobody taught the robot that link: it **emerged** because both senses were tied to the same hub.

#### Layer 3: Official AI Name
This is **ImageBind** (Girdhar et al., Meta AI, 2023). It aligns **six modalities** (Image, Text, Audio, Depth, Thermal, and IMU motion sensors) into one embedding space, using only pairs that each include images (or video frames). The image and text encoders come from a pretrained CLIP-style model and stay **frozen**: their weights are locked, so training doesn't change them.

That makes images the **binding hub**, a kind of Rosetta Stone. (The Rosetta Stone is an ancient stone carved with the same message in three scripts, which let scholars finally decode Egyptian hieroglyphs.)

The payoff is **emergent zero-shot alignment**: links between modalities that never appeared together in training. The paper's headline result is audio-to-text classification and retrieval with zero (audio, text) training pairs; the same logic applies to any pair, like audio and thermal in our robot example. It even supports "embedding arithmetic": adding an image vector to an audio vector to search for scenes that match both.

```mermaid
flowchart TB
    IMG["Image (the binding hub)"]
    TXT["Text"] ---|"trained pairs"| IMG
    AUD["Audio"] ---|"trained pairs"| IMG
    DEP["Depth"] ---|"trained pairs"| IMG
    THM["Thermal"] ---|"trained pairs"| IMG
    IMU["IMU (motion sensor)"] ---|"trained pairs"| IMG
    AUD -.->|"emergent link, never paired"| THM
    AUD -.->|"emergent link, never paired"| TXT
```

<details>
<summary>Level-Up Math: Why the emergent link works</summary>

ImageBind trains each new modality $M$ (audio, depth, thermal, IMU) with a contrastive InfoNCE loss against images only:

$$\mathcal{L}_{\text{img},M} = \text{InfoNCE}\big(v_{\text{img}},\; v_M\big)$$

- $v_M$: the embedding from modality $M$'s encoder (e.g., $v_{\text{aud}} = E_{\text{aud}}(x_{\text{aud}})$).
- If training succeeds, $v_{\text{aud}} \approx v_{\text{img}}$ and $v_{\text{thm}} \approx v_{\text{img}}$ for the same scene.
- Since both are close to the same point, they're close to each other. In our example, both had cosine $0.96$ with the hub, and their mutual cosine came out to $0.96 \times 0.96 = 0.9216$.

That product is special to our example: the bark and the heat blob each tilt away from the hub in **perpendicular** directions. In general, a cosine of $0.96$ is an angle of about $16.3^\circ$. In the worst case the two tilts point opposite ways and add up to about $32.5^\circ$, so two bridges at $0.96$ still **guarantee** an emergent cosine of at least $\cos(32.5^\circ) \approx 0.84$.

The link is only as strong as its bridges to the hub. That's why emergent results are impressive but usually a bit lower than directly trained ones.

</details>

### Quick Pause — You've Got the Core

Take a breath. You now understand the engine behind modern multimodal alignment: the Memory Matching Game (CLIP), its yes/no cousin (SigLIP), and the hub trick (ImageBind). Sections 4.7–4.10 are **precision tools and a surprising discovery** built on top of that core.

**Mini check:** Which method fits each situation? (a) Your computer can only handle small batches. (b) You want to link sounds to heat-camera images, but you have no (sound, heat) training pairs.

<details>
<summary>Reveal Answer</summary>

(a) **SigLIP**: its independent yes/no checks don't depend on having many competitors in each row, so it holds up well with small batches. (b) **ImageBind**: pair both sounds and heat images with ordinary images, and the sound-heat link emerges through the image hub.

</details>

### 4.7 Global (Coarse) vs. Local (Fine-Grained) Alignment

#### Layer 1: Everyday Analogy
**Global alignment** is like judging whether a book matches its cover by glancing at the whole cover once. **Local alignment** is like checking each character's description in the book against each figure drawn on the cover.

CLIP is global: one vector for the whole photo, one for the whole caption. That's fast and powerful, but it can blur details. A whole-picture vector might not notice whether the ball is red or blue, or whether the dog is on the left or the right.

#### Layer 2: Tiny Worked Example — Words Pointing at Patches
Split Buddy's photo into 4 patches (as a Vision Transformer does from Part 1), and the caption into 2 phrases. Here is the similarity of each phrase with each patch:

| Phrase \ Patch | Buddy's head | Buddy's body | Red ball | Grass |
| :--- | :---: | :---: | :---: | :---: |
| `"golden retriever"` | **0.82** | 0.75 | 0.10 | 0.05 |
| `"red ball"` | 0.08 | 0.12 | **0.91** | 0.20 |

Each phrase "points at" its best patch: $0.82$ for the retriever and $0.91$ for the ball. Averaging gives a fine-grained match score of $(0.82 + 0.91) \div 2 = 0.865$. If the caption had said `"blue ball"`, that phrase would find no strong patch, and the score would drop. A single global vector can easily miss that.

#### Layer 3: Official AI Name
- **Global (coarse) alignment:** whole image vector $\leftrightarrow$ whole caption vector (CLIP, SigLIP, ImageBind).
- **Local (fine-grained) alignment:** individual words or phrases $\leftrightarrow$ individual image patches or regions. The "best patch per word, then average" trick above is the core of **FILIP** (Yao et al., 2021).

Fine-grained alignment helps with **grounding** (pointing to *where* something is), counting, colors, and spatial words like "left of." But it's more expensive, since every word is compared with every patch. Two classic ideas make local alignment smarter: **Optimal Transport** and **Dynamic Time Warping**.

### 4.8 Soft Alignment with Optimal Transport

#### Layer 1: Everyday Analogy
Imagine bakeries (supplies) delivering bread to cafés (demands) around town. Each bakery has a fixed amount to send, each café needs a fixed amount, and driving costs money. You want the **cheapest delivery plan** that satisfies everyone, and a bakery is allowed to **split** its bread between several cafés.

In alignment, the "bakeries" are words, the "cafés" are image patches, and the "driving cost" is how badly a word and patch mismatch.

#### Layer 2: Tiny Worked Example — Delivering Words to Patches
The phrase `"golden retriever"` has $0.6$ units of "meaning" to deliver, and `"red ball"` has $0.4$. The patches need: Buddy's head $0.3$, Buddy's body $0.3$, ball $0.4$. The cost is low when the word and patch match:

| Cost | Head (needs 0.3) | Body (needs 0.3) | Ball (needs 0.4) |
| :--- | :---: | :---: | :---: |
| `"golden retriever"` (has 0.6) | 0.10 | 0.20 | 0.90 |
| `"red ball"` (has 0.4) | 0.80 | 0.70 | 0.10 |

**Smart plan:** send $0.3$ of "golden retriever" to the head and $0.3$ to the body (the word **splits** across two patches), and all $0.4$ of "red ball" to the ball patch:

$$0.3 \times 0.10 + 0.3 \times 0.20 + 0.4 \times 0.10 = 0.03 + 0.06 + 0.04 = 0.13$$

**Lazy plan:** spread every word evenly over the patches in proportion to their needs ($30\%, 30\%, 40\%$). That sends $0.18, 0.18, 0.24$ from "golden retriever" and $0.12, 0.12, 0.16$ from "red ball":

$$0.018 + 0.036 + 0.216 + 0.096 + 0.084 + 0.016 = 0.466$$

The smart plan costs $0.13$, the minimum possible here, and its low cost is itself a signal: "this caption fits this image well." Notice the **soft** part: one word was allowed to cover two patches, because a dog takes up more than one square.

#### Layer 3: Official AI Name
This is **Optimal Transport (OT)**, a branch of math going back to Gaspard Monge in 1781. In multimodal learning it provides **soft alignment**: a "transport plan" saying how much each word aligns with each patch. The UNITER model (Chen et al., 2020), for example, used OT for word-region alignment. A fast approximate solver called the **Sinkhorn algorithm** makes OT practical inside neural networks.

<details>
<summary>Level-Up Math: The Optimal Transport problem</summary>

$$\min_{P \ge 0} \;\sum_{i}\sum_{j} P_{ij}\, C_{ij} \quad \text{such that} \quad \sum_j P_{ij} = a_i, \;\; \sum_i P_{ij} = b_j$$

- $C_{ij}$: the **cost** of matching word $i$ with patch $j$ (often $1 - \cos$ of their vectors).
- $P_{ij}$: the **transport plan**, meaning how much of word $i$ goes to patch $j$. In the smart plan, $P_{\text{retriever, head}} = 0.3$.
- $a_i$: word $i$'s **supply** (the $0.6$ and $0.4$).
- $b_j$: patch $j$'s **demand** (the $0.3$, $0.3$, $0.4$).
- The constraints say every word delivers all its supply and every patch receives exactly its demand.
- $\min$: find the cheapest valid plan. The resulting minimum cost is called the **Wasserstein distance** ("earth mover's distance").

</details>

### 4.9 Matching Different Speeds with Dynamic Time Warping (DTW)

#### Layer 1: Everyday Analogy
A band plays a fast cover of a slow song. The notes are the same, but every section is squeezed into less time. To line them up, you'd **stretch** the cover's notes (or squeeze the original's) so the chorus meets the chorus and the bridge meets the bridge.

The same happens with speech and video: a slow talker holds their lips open longer on "ahh," while the audio from a faster recording rushes past. DTW lines them up anyway.

#### Layer 2: Tiny Worked Example — A Fast Cover vs. the Original
Measure loudness once per beat:

- Fast cover: $[1, 5, 2]$ (quiet, LOUD, medium), 3 beats.
- Slow original: $[1, 1, 5, 5, 2]$, 5 beats.

**Naive matching** (beat 1 with beat 1, beat 2 with beat 2, and so on) compares only the first three beats:

$$|1 - 1| + |5 - 1| + |2 - 5| = 0 + 4 + 3 = 7$$

That's a big mismatch, and two beats of the original are left over. **DTW matching** lets one beat stretch over several: the cover's $1$ matches both of the original's $1$s, its $5$ matches both $5$s, and its $2$ matches the $2$:

$$|1-1| + |1-1| + |5-5| + |5-5| + |2-2| = 0$$

A perfect match: the songs are the same, just at different speeds.

#### Layer 3: Official AI Name
This is **Dynamic Time Warping (DTW)**, a classic algorithm from 1970s speech recognition. It finds the best **monotonic** alignment between two sequences, meaning time can stretch and squeeze but never run backwards. In multimodal AI, related ideas align audio **phonemes** (the smallest speech sounds, like the "b" in "ball") to lip movements in video, spoken words to transcripts, and dance moves to music.

<details>
<summary>Level-Up Math: The DTW recurrence</summary>

$$D(i, j) = \text{cost}(i, j) + \min\big\{ D(i-1, j),\; D(i, j-1),\; D(i-1, j-1) \big\}$$

- $\text{cost}(i, j)$: how different beat $i$ of sequence A is from beat $j$ of sequence B (here $|A_i - B_j|$).
- $D(i, j)$: the cheapest total cost of aligning the first $i$ beats of A with the first $j$ beats of B.
- The three options mean: $D(i-1, j)$ = "A moves ahead while B holds still," $D(i, j-1)$ = "B moves ahead while A holds still," and $D(i-1, j-1)$ = "both move ahead together."
- The answer is $D(\text{last}, \text{last})$, which is $0$ in our example.

You fill a grid one cell at a time, left to right and top to bottom. This step-by-step table-filling is called **dynamic programming**.

</details>

### 4.10 The Surprising Geometry Discovery — The Modality Gap in Practice

#### Layer 1: Everyday Analogy
Picture a globe. After CLIP training, you might expect photos and captions to be mixed together evenly all over it. Instead, researchers found something odd: **all the photos cluster in one region, like one continent, and all the captions cluster on a neighboring continent**, with a strait of water between them.

Yet the two continents are lined up. Buddy's photo sits on the image continent directly across the water from Buddy's caption on the text continent. Matching still works; there's just a consistent gap to cross.

(This is different from Part 1's *starting gap*. There, the two maps had nothing to do with each other. Here, the maps *are* aligned, but they still sit in separate regions.)

#### Layer 2: Tiny Worked Example — Two Cones on a Sphere
Four unit-length vectors in 3D (each length $1$; check: $0.48^2 + 0.36^2 + 0.80^2 = 0.2304 + 0.1296 + 0.64 = 1$):

| Item | Vector | Lives in... |
| :--- | :--- | :--- |
| Photo of Buddy | $(0.48,\; 0.36,\; 0.80)$ | image cone |
| Photo of pizza | $(-0.48,\; 0.36,\; 0.80)$ | image cone |
| Caption "Buddy" | $(0.48,\; 0.80,\; -0.36)$ | text cone |
| Caption "pizza" | $(-0.48,\; 0.80,\; -0.36)$ | text cone |

Now compute three similarities:

| Pair | Cosine | Meaning |
| :--- | :---: | :--- |
| Buddy photo vs. pizza photo | $-0.2304 + 0.1296 + 0.64 = 0.5392$ | Different topics, **same modality**: surprisingly close! |
| Buddy photo vs. Buddy caption | $0.2304 + 0.288 - 0.288 = 0.2304$ | Matching pair, across the gap |
| Buddy photo vs. pizza caption | $-0.2304 + 0.288 - 0.288 = -0.2304$ | Non-matching pair, across the gap |

Strange but true: Buddy's photo is closer to a *pizza photo* ($0.54$) than to its own caption ($0.23$). That's the modality gap.

But contrastive learning only cares about the **ranking within each comparison**: is the correct caption above the wrong ones? With $\tau = 0.07$, the scores $0.2304$ and $-0.2304$ become about $3.29$ and $-3.29$, and softmax gives the correct caption about **99.86%**. The gap is real, but matching still works.

This matches what people see in real CLIP models: matching image-caption pairs often have cosine similarity around $0.3$, not $0.9$.

#### Layer 3: Official AI Name
This is the **Modality Gap**, documented by Weixin Liang and colleagues in "Mind the Gap" (NeurIPS 2022). They traced it to two causes:

1. **The cone effect at initialization.** Even before any training, a deep neural network tends to squeeze all its outputs into a narrow cone, a small region of the sphere. The image encoder and text encoder start from different random weights, so they start in **different cones**.
2. **Contrastive training preserves the gap.** The loss rewards getting the *ranking* right inside each row and column. Moving the whole image cone onto the text cone doesn't help that ranking much, especially at low temperatures, so the gap survives training.

Is the gap bad? Not necessarily. The researchers found that artificially shifting the cones closer can change zero-shot accuracy and fairness, sometimes up and sometimes down. The key lesson is to **compare across modalities using rankings, not raw cosine values**: a cosine of $0.30$ between an image and a caption can be an excellent match.

```mermaid
flowchart LR
    subgraph IC["Image cone"]
        I1["Buddy photo"]
        I2["Pizza photo"]
    end
    subgraph TC["Text cone"]
        T1["Caption: Buddy"]
        T2["Caption: pizza"]
    end
    I1 -.->|"matched across the gap (0.23)"| T1
    I2 -.->|"matched across the gap (0.23)"| T2
    I1 ---|"same cone (0.54)"| I2
```

<details>
<summary>Level-Up Math: Measuring the gap</summary>

The gap is often summarized as the vector between the two cone centers:

$$\vec{\Delta}_{\text{gap}} = \frac{1}{n}\sum_{k=1}^{n} v_{\text{img}}^{(k)} \;-\; \frac{1}{n}\sum_{k=1}^{n} v_{\text{txt}}^{(k)}$$

- $\frac{1}{n}\sum_k v_{\text{img}}^{(k)}$: the **average** (center) of all image embeddings.
- $\frac{1}{n}\sum_k v_{\text{txt}}^{(k)}$: the center of all text embeddings.
- $\vec{\Delta}_{\text{gap}}$: an arrow pointing from the text continent to the image continent.

In our example, the image center is $(0, 0.36, 0.80)$ and the text center is $(0, 0.80, -0.36)$, so $\vec{\Delta}_{\text{gap}} = (0, -0.44, 1.16)$. Notice the left-right "topic" axis (Buddy vs. pizza, the $\pm 0.48$) is identical on both sides: the cones are aligned across the gap.

</details>

### Summary Table: The Alignment Toolbox

| Method | Year | Core idea | Analogy |
| :--- | :--- | :--- | :--- |
| **CCA / Deep CCA** | 1936 / 2013 | Find projections where modalities are maximally correlated | Best camera angle for synced shadows |
| **Triplet loss** | 2015 (FaceNet) | Anchor closer to positive than negative, by a margin | Friends closer, strangers past the fence |
| **CLIP** | 2021 | Symmetric softmax contrastive loss over an $N \times N$ scoreboard | Giant Memory Matching Game |
| **SigLIP** | 2023 | Independent sigmoid yes/no per pair | Driving test, not a talent show |
| **ImageBind** | 2023 | Bind 6 modalities through images as a hub | Everyone learns English |
| **FILIP / OT / DTW** | various | Fine-grained word-patch or time-step alignment | Delivery routes and stretching songs |

---

### Wait — Try It Yourself! (Module 4)

**Puzzle 4.1 — Turn the Temperature Dial**
A photo has cosine similarity $0.80$ with its correct caption and $0.40$ with a wrong caption (just two choices). Compute the softmax probability of the correct caption at $\tau = 1.0$ and at $\tau = 0.1$. (Hint: $e^{0.4} \approx 1.4918$ and $e^{4} \approx 54.598$.)

<details>
<summary>Reveal Answer</summary>

Trick: for two options, $P(\text{correct}) = \dfrac{e^{s_1/\tau}}{e^{s_1/\tau} + e^{s_2/\tau}} = \dfrac{e^{(s_1 - s_2)/\tau}}{e^{(s_1 - s_2)/\tau} + 1}$.

- **$\tau = 1.0$:** gap $= (0.80 - 0.40) / 1.0 = 0.4$, so $P = \dfrac{1.4918}{1.4918 + 1} = \dfrac{1.4918}{2.4918} \approx \mathbf{59.87\%}$.
- **$\tau = 0.1$:** gap $= (0.80 - 0.40) / 0.1 = 4$, so $P = \dfrac{54.598}{54.598 + 1} = \dfrac{54.598}{55.598} \approx \mathbf{98.20\%}$.

Same vectors, same ranking. Turning $\tau$ down from $1.0$ to $0.1$ changes "slightly prefers" into "almost certain." That's the sharpness dial.

</details>

**Puzzle 4.2 — Is CLIP Broken?**
Your friend tests a CLIP model and reports: "$\cos(\text{photo of Buddy}, \text{photo of a pizza}) = 0.54$, but $\cos(\text{photo of Buddy}, \text{caption about Buddy}) = 0.23$. The model thinks Buddy looks more like pizza than his own description. It's broken!" Is your friend right? Explain using the modality gap, and say what comparison they *should* make.

<details>
<summary>Reveal Answer</summary>

**Your friend is not right.** This is the **modality gap**: image embeddings live in one cone and text embeddings in another, so *any* two images tend to have higher cosine similarity than an image and a caption. Comparing an image-image score to an image-text score is comparing across the gap, which isn't fair.

The right test is a **ranking within the same comparison**: for Buddy's photo, is his caption scored higher than the *other captions*? In our example, the Buddy caption scored $0.23$ versus $-0.23$ for the pizza caption, and at $\tau = 0.07$ softmax gives the correct caption about $99.86\%$. The model is working exactly as intended.

The gap comes from (1) the **cone effect**, where each randomly initialized encoder squeezes its outputs into its own narrow cone, and (2) **contrastive training**, which cares about rankings and has little reason to close the gap.

</details>

### Checkpoint Recap (Module 4)
- **Contrastive learning** plays a giant Memory Matching Game on an $N \times N$ scoreboard: the **InfoNCE** loss makes the diagonal hot and the off-diagonals cold, and the temperature $\tau$ is the sharpness dial. **CLIP** used it on 400M image-text pairs to unlock **zero-shot classification** with prompts like `"a photo of a ___"`.
- **SigLIP** swaps the batch-wide softmax for independent sigmoid yes/no checks (more memory-friendly, strong at small and huge batches). **ImageBind** binds six modalities through images as a hub, unlocking **emergent** links like audio and thermal that were never paired.
- **Global** alignment matches whole images to whole captions; **local** alignment matches words to patches (FILIP, **Optimal Transport**) and sequences at different speeds (**DTW**). Even after training, images and texts sit in separate cones (the **Modality Gap**), but they stay aligned across it.

*Bridge to Part 3 (Module 5):* Alignment lets senses **match and compare** — "Does this photo go with this caption?" — but catching sarcasm or guiding the Dark-Room Robot needs more than matching; next, in **Part 3: Fusion**, we learn how to blend senses together so an AI can actually **reason** with them.
