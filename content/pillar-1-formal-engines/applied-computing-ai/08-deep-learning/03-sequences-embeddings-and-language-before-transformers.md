# Sequences, Embeddings, and Language Before Transformers

**Estimated read time:** 12–15 minutes  
**Prerequisites:** [Neural Networks and Backpropagation](01-neural-networks-and-backpropagation.md) and [Computer Vision and CNNs](02-computer-vision-and-cnns.md)

**What You'll Unlock:**
- How **tokenization** and **word embeddings** turn messy human words into meaningful GPS coordinates where `King - Man + Woman ≈ Queen`.
- How **Recurrent Neural Networks (RNNs)** and **LSTMs** read sentences one word at a time while carrying a rolling memory note.
- The two painful bottlenecks — **vanishing gradients** and **one-by-one slowness** — that pushed AI researchers to invent Transformers!

---

## The 30-Second Big Picture

Images are easy to hand to a neural network because pixels are already numbers. **Language** is trickier: a computer has no idea what the letters `"cat"` or `"puppy"` mean until we convert text into numbers that capture *meaning*, not just alphabetical order.

The first big breakthrough was **word embeddings**: giving every word (or word piece) a list of coordinates in a giant "meaning map" so similar ideas live in the same neighborhood. Once words become coordinates, you can literally do math with meaning!

The second challenge is **order**: `"The dog chased the cat"` and `"The cat chased the dog"` use the exact same words with opposite meanings! Before 2017, AI read text sequentially using **RNNs** and **LSTMs** — word-by-word conveyor belts that worked well on short sentences, but got forgetful and painfully slow on whole pages. Understanding their limits makes Transformers click immediately.

---

## The Everyday Analogy

Imagine reading a mystery novel through a tiny **keyhole** that only reveals **one word at a time** on a moving conveyor belt.

To follow the story, you keep a single **tiny sticky note** in your hand (that is the network's **hidden state**). Every time a new word slides past the keyhole, you read it, erase part of your sticky note, and scribble an updated summary of the story so far.

At first, this works great! *"The... detective... found... a... blue... key."* Your sticky note easily remembers `"detective has blue key."`

Now imagine 400 words go by before the keyhole shows *"She unlocked the..."* Your tiny sticky note has been erased and overwritten 400 times! The early clue about the `"blue key"` has faded into an unreadable smudge — AND you couldn't ask five friends to help you read faster, because Friend #2 cannot start Page 2 until you finish Page 1 and hand over your sticky note!

---

## Step-by-Step Deep Dive

### 1. Tokenization: Slicing Text into Smart Pieces

Before a model can turn text into numbers, it splits raw text into bite-sized units called **tokens**.

- Splitting by **characters** (`"c"`, `"a"`, `"t"`) keeps the vocabulary tiny, but sentences become super long and individual letters carry almost no meaning.
- Splitting by **whole words** (`"cat"`, `"unbelievable"`) breaks whenever someone invents a new word, uses slang, or makes a typo like `"unbelievablle"`.
- Modern AI uses **subword tokenization** (such as **BPE — Byte Pair Encoding**): common words stay whole (`"apple"`), while rare or long words snap cleanly into reusable LEGO bricks like `["un", "believ", "able"]`! Every token gets an integer ID from a vocabulary table (often 30,000 to 100,000+ entries).

---

### 2. Word Embeddings: GPS Coordinates for Meaning

Wait — if `"cat"` is Token #412, `"kitten"` is Token #8,901, and `"toaster"` is Token #413, we CANNOT just feed those raw IDs into a neuron! Otherwise the math would think `"cat"` (412) is almost identical to `"toaster"` (413) and miles away from `"kitten"` (8,901).

One early fix was **one-hot encoding** — a giant list of all `0`s with a single `1` in that word's slot. That removes fake closeness, *but* every word is equally far from every other word: `"cat"` looks just as unrelated to `"kitten"` as to `"toaster"`!

Enter **Word Embeddings** (made famous by models like **Word2Vec** and **GloVe**): instead of one ID, we represent every word as a compact list of decimal numbers — a **vector** of say 300 or 1,024 coordinates!

Think of a super-simplified 3D meaning map with axes for `(Royalty, Masculinity, Femininity)`:

| Word | Royalty | Masculinity | Femininity |
| :--- | :---: | :---: | :---: |
| **King** | `0.95` | `0.90` | `0.05` |
| **Man** | `0.05` | `0.90` | `0.05` |
| **Woman** | `0.05` | `0.05` | `0.90` |
| **Queen** | `0.95` | `0.05` | `0.90` |

Now watch what happens when we do plain subtraction and addition on those vectors:

```text
King - Man + Woman
= (0.95 - 0.05 + 0.05,  0.90 - 0.90 + 0.05,  0.05 - 0.05 + 0.90)
= (0.95, 0.05, 0.90)  --->  Queen!
```

**How does AI learn these coordinates without a human dictionary?** From the famous rule of linguistics: *"You shall know a word by the company it keeps."* If `"coffee"` and `"espresso"` both keep showing up next to `"mug"`, `"hot"`, `"morning"`, and `"sip"`, backpropagation nudges their embedding vectors into the exact same neighborhood!

---

### 3. RNNs: The Word-by-Word Conveyor Belt

Now suppose we want to read a full sentence — say, to tell whether a movie review is positive or negative, or to predict the next word.

A **Recurrent Neural Network (RNN)** is a neural network with a **loop**: at each time step `t`, it takes two inputs:
1. The **current word's embedding** (`x_t`), and
2. Its own **previous memory summary** — the **hidden state** (`h_{t-1}`).

It blends them together using weights and an activation function to produce the **new hidden state** (`h_t`), which it passes forward to the next word!

```mermaid
flowchart LR
    X1["Word 1: The"] --> R1["RNN Step 1"]
    H0["Empty Memory (h0)"] --> R1
    R1 -->|"Memory h1"| R2["RNN Step 2"]
    X2["Word 2: movie"] --> R2
    R2 -->|"Memory h2"| R3["RNN Step 3"]
    X3["Word 3: was"] --> R3
    R3 -->|"Memory h3"| R4["RNN Step 4"]
    X4["Word 4: awesome"] --> R4
    R4 --> OUT["Final Prediction (Positive)"]
```

Notice something cool: the **exact same weights** are reused at Step 1, Step 2, Step 3, and Step 4! That means an RNN can read a 5-word text message OR a 50-word paragraph without changing its size.

---

### 4. Vanishing Gradients, LSTMs, and the Bottleneck

In theory, RNNs could remember everything forever. In practice, they hit **two huge walls**:

**Wall 1: Vanishing Gradients (Short-Term Amnesia).**  
Remember backpropagation from Chapter 1? To learn how Word #1 affected a prediction at Word #50, the gradient has to multiply backward through **50 steps in a row**!

Quick math check: what happens if you multiply `0.8` by itself `50` times?

```text
0.8 ^ 50 ≈ 0.000014
```

The blame signal shrinks practically to **zero**! Because gradients vanish over long chains, plain RNNs struggle to connect a clue at the start of a paragraph to a word at the end (like *"I grew up in **France**... [30 words later] ...so I speak fluent **___**"*).

To fight amnesia, researchers invented **LSTMs (Long Short-Term Memory)** and **GRUs (Gated Recurrent Units)**. An LSTM adds a protected **"memory highway"** (called the **cell state**) alongside the regular hidden state, controlled by three smart math valves called **gates**:
- **Forget Gate:** Decides which old facts to drop (e.g., when the story switches to a new character).
- **Input Gate:** Decides which new facts from the current word deserve to be written onto the highway.
- **Output Gate:** Decides what part of the highway memory to use right now.

LSTMs were a massive leap forward — they powered early Google Translate, speech recognition, and predictive keyboards!

**Wall 2: The Sequential & Compression Bottlenecks.**  
Even with LSTMs, two deep problems stayed unsolved:
1. **No Parallel Speedup:** Because Step 50 MUST wait for Step 49 to finish, GPUs (which love crunching thousands of items simultaneously!) sat mostly idle waiting in line. Training on giant internet datasets took forever.
2. **Squeezing Everything Through One Straw:** In older translation systems (**Seq2Seq**), an encoder RNN had to cram the *entire* meaning of a 60-word sentence into **one single fixed-size vector** before the decoder started translating. Details inevitably got squished out!

In 2017, researchers asked a daring question: *"What if we threw away the conveyor belt completely and let every word look directly at every other word at the exact same time?"* That question birthed the **Transformer** — waiting for you right in the next chapter!

---

## Tiny Code / Hands-On Peek

Let's test real **meaning-coordinate math** (`King - Man + Woman ≈ Queen`) using **cosine similarity** (measuring how closely two vectors point in the same direction, from `-1` opposite to `+1` identical) in pure Python!

```python
import math

# Toy 4D word embeddings: [royalty, male, female, youth]
embeddings = {
    "king":   [0.95, 0.90, 0.05, 0.20],
    "man":    [0.05, 0.90, 0.05, 0.25],
    "woman":  [0.05, 0.05, 0.90, 0.25],
    "queen":  [0.95, 0.05, 0.90, 0.20],
    "prince": [0.90, 0.85, 0.05, 0.90],
    "apple":  [0.01, 0.01, 0.01, 0.10],
}


def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)


# Compute: king - man + woman
target_vec = [
    k - m + w
    for k, m, w in zip(embeddings["king"], embeddings["man"], embeddings["woman"])
]

print("Closest words to (king - man + woman):")
scores = []
for word, vec in embeddings.items():
    if word not in ("king", "man", "woman"):
        scores.append((cosine_similarity(target_vec, vec), word))

for sim, word in sorted(scores, reverse=True):
    print(f"  {word:8s} -> similarity = {sim:.3f}")
```

Look how `"queen"` shoots straight to the top (`~0.99+`) while `"apple"` lands near the bottom! In real AI models, these vectors have hundreds or thousands of learned coordinates instead of 4 — capturing shades of grammar, tone, geography, and logic all at once.

---

## "Wait, What About...?"

**1. "Do words with two meanings (like 'bank' of a river vs. money 'bank') break static word embeddings?"**  
YES — and that is a super sharp insight! Classic word embeddings like Word2Vec give `"bank"` only **one** fixed coordinate, averaging both meanings together. Modern Transformer models solve this with **contextual embeddings**: the vector for `"bank"` shifts dynamically depending on whether `"river"` or `"deposit"` appears nearby!

**2. "Can a single word ever have 300+ meaningful dimensions? What does Dimension #147 even mean?"**  
Usually, no single dimension corresponds neatly to a human label like `"royalty"`! Instead, concepts are encoded as **directions** across combinations of many dimensions at once. That is why geometric relationships (`France -> Paris` parallel to `Japan -> Tokyo`) still line up even though individual axes look like mysterious decimal mixtures to humans.

**3. "Are RNNs and LSTMs completely dead today?"**  
Mostly replaced by Transformers for big language models, yes — *but* sequential recurrent ideas are actually making a clever comeback in modern **State Space Models** (like **Mamba**) and lightweight on-device audio/sensor models, where tiny memory footprints and streaming speed matter!

---

## Quick Cheat Sheet

- **Tokenization:** Splitting raw text into reusable words or subword chunks (like BPE) mapped to integer IDs.
- **Word Embedding:** A learned dense vector of coordinates placing similar-meaning words close together in "meaning space."
- **Cosine Similarity:** Measures the angle between two embedding vectors (`1.0` = same direction/meaning, `0.0` = unrelated).
- **RNN (Recurrent Neural Network):** Processes sequences one step at a time, updating a rolling **hidden state** memory.
- **Vanishing Gradient:** Repeatedly multiplying numbers smaller than 1 during long backpropagation chains shrinks early learning signals to nearly zero.
- **LSTM (Long Short-Term Memory):** Upgrades an RNN with a protected cell-state highway and forget/input/output gates to keep longer memories.
- **The Pre-Transformer Bottleneck:** Word-by-word sequential processing blocks GPU parallelism and forces long texts through a tiny memory straw.

---

## 3-Question Self-Check

1. **Why is representing words with learned embeddings much better than just feeding dictionary IDs (like `apple = 1`, `apricot = 2`, `zebra = 50000`) into a neural network?**
<details><summary>Show Answer</summary>

Dictionary IDs are arbitrary alphabetical numbers — they tell the math nothing about meaning (making `"cat"` look closer to `"caterpillar"` than to `"kitten"`). **Word embeddings** place words in a multi-dimensional space where coordinates actually capture semantic relationships and similarity!

</details>

2. **What happens during backpropagation through a 100-word sentence in a plain RNN that causes it to "forget" clues from Word #2?**
<details><summary>Show Answer</summary>

The **vanishing gradient** problem! Backpropagation has to multiply gradients backward across nearly 100 steps. When those repeated factors are smaller than 1, the error signal shrinks exponentially toward zero before it reaches the early steps, so the network barely learns from far-away clues.

</details>

3. **Even though LSTMs reduced short-term amnesia, why couldn't they easily scale up to train on trillions of words across giant GPU clusters?**
<details><summary>Show Answer</summary>

Because LSTMs are still **strictly sequential**: they must finish computing Step `t-1` before they can compute Step `t`. That prevents GPUs from processing all words in a sentence in parallel at the same time — the exact bottleneck that Transformers shattered!

</details>

---

**Navigation:** [Prev: Computer Vision and CNNs](02-computer-vision-and-cnns.md) | [Home](../README.md) | [Next: Transformers and Self-Attention](../09-modern-ai-llms-agents/01-transformers-and-self-attention.md)
