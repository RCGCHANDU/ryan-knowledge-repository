# Transformers and Self-Attention

**Estimated read time:** 13–15 minutes  
**Prerequisites:** [Sequences, Embeddings, and Language Before Transformers](../08-deep-learning/03-sequences-embeddings-and-language-before-transformers.md) and [Friendly Math for AI](../06-ai-and-math-intuition/02-friendly-math-for-ai.md)

**What You'll Unlock:**
- Why **Transformers** ditched the word-by-word conveyor belt to read entire sentences in parallel at blazing GPU speed.
- How **Self-Attention** works step-by-step using **Queries, Keys, and Values** to figure out what every word refers to.
- How **Positional Encoding**, **Multi-Head Attention**, **Feed-Forward layers**, and **Residual Connections** snap together to build the engine behind modern AI!

---

## The 30-Second Big Picture

In 2017, a team of researchers published a landmark paper with a bold title: *"Attention Is All You Need."* They introduced the **Transformer** — the architecture that now powers ChatGPT, Gemini, Claude, protein-folding models, image generators, and music AI.

The Transformer threw away the slow word-by-word RNN conveyor belt. Instead, it drops **all tokens of a sentence onto the table at once** and lets every word directly shine a spotlight on every other word it needs context from — a mechanism called **Self-Attention**.

Because any word can connect directly to any other word in **one single hop** (even 10,000 words away!) and GPUs can compute all tokens in parallel, Transformers unlocked the giant leap in scale that launched the modern AI era.

---

## The Everyday Analogy

Imagine a group study room where every student holds one word of the sentence:

> *"The **animal** didn't cross the **street** because **it** was too **tired**."*

Now focus on the student holding the word **"it."** On its own, `"it"` is super vague! So `"it"` raises a hand and shouts a question to the whole room (**Query**): *"Hey everyone, I'm a pronoun — who here is a living creature that could be tired?"*

Every student in the room holds up a short badge describing what kind of word they are (**Key**):
- `"animal"` holds up: *"I'm a living noun!"* -> **HUGE match!**
- `"tired"` holds up: *"I'm a feeling describing a creature!"* -> **Strong match!**
- `"street"` holds up: *"I'm a flat paved road."* -> **Weak match.**
- `"the"` holds up: *"Just a tiny helper word."* -> **Almost zero match.**

Now `"it"` gathers information (**Values**) from everyone in proportion to how strongly their badges matched — say `65%` from `"animal"`, `25%` from `"tired"`, `7%` from `"street"`, and `3%` from the rest. Instantly, `"it"` updates its meaning vector to mean **"the tired animal"**!

Now swap the final word from `"tired"` to `"wide"` (*"...because it was too **wide**"*). Suddenly `"street"` lights up as the strongest match, and `"it"` automatically flips to mean **"the wide street"**! No conveyor belt, no fading sticky note — just direct spotlights across the room.

---

## Step-by-Step Deep Dive

### 1. Parallel Reading & Positional Encoding

When a Transformer reads `"Dog bites man"`, it processes `"Dog"`, `"bites"`, and `"man"` simultaneously on the GPU. Wait — catch the catch! If all words enter the room at the exact same instant without a conveyor belt, how does the Transformer tell `"Dog bites man"` apart from `"Man bites dog"`?

Enter **Positional Encoding**: before the tokens enter the first attention layer, we stamp each token's embedding with a unique **position fingerprint** (either smooth sine/cosine wave patterns or learned position vectors, and in newer models relative rotations like **RoPE**).

```text
Token input to Transformer = Word Embedding (what it means) + Position Signal (where it sits)
```

Now `"Dog"` at Position #1 carries a different total vector than `"Dog"` at Position #3 — keeping parallel GPU speed *without* losing word order!

---

### 2. Self-Attention Math: Queries (Q), Keys (K), and Values (V)

Self-Attention sounds intimidating until you see it is only **four tiny arithmetic steps**!

For every token in the sentence, the Transformer multiplies its embedding by three small learned weight matrices to create three custom vectors:
- **Query (`Q`):** *"What information am I looking for right now?"* (Like your library search bar.)
- **Key (`K`):** *"What topic or role do I offer to others?"* (Like the title printed on a book's spine.)
- **Value (`V`):** *"What actual information should I hand over if you pick me?"* (Like the pages inside the book.)

Now watch how one token (`"it"`) computes its updated meaning using a concrete worked example! Suppose `"it"` has Query `Q = [1.0, 0.5]`, and we compare it against two Keys (with vector length `d_k = 2`):
- `"animal"` has Key `K_animal = [1.0, 1.0]`
- `"street"` has Key `K_street = [0.0, 0.2]`

**Step 1 — Match Scores (Dot Product `Q · K`):** Multiply matching coordinates and sum them:
- Score with `"animal"` = `(1.0 * 1.0) + (0.5 * 1.0) = 1.50`
- Score with `"street"` = `(1.0 * 0.0) + (0.5 * 0.2) = 0.10`

**Step 2 — Scale Down (Divide by `sqrt(d_k)`):** When vectors have 64 or 128 coordinates, raw dot products can grow huge, pushing Softmax into extreme `100% / 0%` cliffs where gradients freeze. Dividing by `sqrt(d_k)` keeps scores calm and well-behaved! Here `sqrt(2) ≈ 1.414`:
- Scaled `"animal"` = `1.50 / 1.414 ≈ 1.06`
- Scaled `"street"` = `0.10 / 1.414 ≈ 0.07`

**Step 3 — Turn Scores into Attention Percentages (`Softmax`):** Softmax turns `[1.06, 0.07]` into positive weights summing to `100%`:
- `"animal"` gets **73%** (`0.73`) of the spotlight!
- `"street"` gets **27%** (`0.27`) of the spotlight!

**Step 4 — Blend the Values (`Weighted Sum`):** Multiply each token's `Value` vector by its attention percentage and add them up:

```text
New meaning of "it" = 0.73 * V_animal + 0.27 * V_street
```

Every token runs those exact four steps in parallel via one clean matrix multiplication! In formula form (now totally demystified!):

```text
Attention(Q, K, V) = softmax( (Q · K^T) / sqrt(d_k) ) · V
```

---

### 3. Multi-Head Attention: Wearing Eight Pairs of Glasses at Once

A single sentence has *many* relationships happening simultaneously! In `"The animal didn't cross the street because it was tired"`, you might want to track:
- **Head 1:** Which noun does `"it"` point back to? (`"it" -> "animal"`)
- **Head 2:** Which action happened and did it happen or not? (`"didn't" -> "cross"`)
- **Head 3:** What is the cause-and-effect link? (`"because" -> "tired"`)

Instead of forcing one single spotlight to juggle everything, **Multi-Head Attention** runs **multiple independent attention heads in parallel** (say 8, 32, or 96 heads!), each with its own learned `Q`, `K`, and `V` projections. At the end, the Transformer stitches all heads' discoveries back together!

---

### 4. Inside a Full Transformer Block

Attention alone only *moves and mixes* information between words — it doesn't do deep thinking on its own! So a real **Transformer Block** pairs Multi-Head Attention with three crucial partners:

```mermaid
flowchart TD
    IN["Token Embeddings + Position"] --> N1["Layer Norm 1"]
    N1 --> MHA["Multi-Head Self-Attention (Gather Context)"]
    IN --> ADD1["Residual Add (+)"]
    MHA --> ADD1
    ADD1 --> N2["Layer Norm 2"]
    N2 --> FFN["Feed-Forward MLP (Process Facts per Token)"]
    ADD1 --> ADD2["Residual Add (+)"]
    FFN --> ADD2
    ADD2 --> OUT["Output to Next Transformer Block (Repeat N Times)"]
```

Let's unpack those three helper parts in plain English:
- **Feed-Forward Network (FFN / MLP):** After every token gathers clues from its neighbors via attention, each token independently passes through a small 2-layer neural network (from Part 8 Ch. 1!) to digest those clues and recall stored knowledge. Think of Attention as **"talking to teammates"** and FFN as **"thinking quietly at your desk."**
- **Residual Connections (`+` Skip Highways):** Notice the bypass arrows jumping *around* Attention and FFN and adding the original vector right back in (`output = input + block(input)`). These skip highways prevent gradients from vanishing even when you stack **100+ Transformer blocks** tall!
- **Layer Normalization:** Rescales each token's numbers so they stay nicely balanced (neither exploding to millions nor shrinking to zero) as they travel up the skyscraper of layers.

**Quick Bonus — Causal Masking (How LLMs Predict the Future):**  
During training of next-token models like ChatGPT or Gemini, we don't want Word #3 to cheat by peeking at Word #4! So **decoder-only Transformers** apply a **causal mask** that blocks every token from attending to future tokens to its right — turning the attention spotlight strictly backward and onto itself.

---

## Tiny Code / Hands-On Peek

Let's compute real **Scaled Dot-Product Self-Attention** from scratch in pure Python — watching `"it"` shine its spotlight onto `"animal"`!

```python
import math


def softmax(scores):
    max_s = max(scores)  # Keeps math numerically safe
    exps = [math.exp(s - max_s) for s in scores]
    total = sum(exps)
    return [e / total for e in exps]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


# Toy 2D vectors: [living_thing_clue, road_object_clue]
query_it = [1.0, 0.2]  # "it" is looking for a tired living creature

keys = {
    "The":    [0.0, 0.0],
    "animal": [1.0, 0.1],
    "street": [0.1, 1.0],
    "tired":  [0.8, 0.0],
}

values = {
    "The":    [0.0, 0.0],
    "animal": [1.0, 0.0],
    "street": [0.0, 1.0],
    "tired":  [0.9, 0.0],
}

d_k = len(query_it)
words = list(keys.keys())

# Step 1 & 2: Dot product Q . K divided by sqrt(d_k)
scaled_scores = [dot(query_it, keys[w]) / math.sqrt(d_k) for w in words]

# Step 3: Softmax turns scores into attention percentages
weights = softmax(scaled_scores)

# Step 4: Weighted blend of Value vectors
blended = [0.0, 0.0]
for w, weight in zip(words, weights):
    print(f"Attention from 'it' -> '{w:6s}': {weight * 100:5.1f}%")
    blended[0] += weight * values[w][0]
    blended[1] += weight * values[w][1]

print("Updated 'it' vector:", [round(x, 3) for x in blended])
```

**Want to see it in full action?** Run [06_neural_net_and_attention.py](../labs/06_neural_net_and_attention.py) (see [Labs Guide](../labs/README.md)) AND try clicking words live in the **Transformer Self-Attention Explorer** inside the [Interactive Learning Portal](../portal/index.html)!

---

## "Wait, What About...?"

**1. "If Self-Attention compares EVERY token to EVERY other token, isn't there a speed limit for super-long books?"**  
Spot on! Comparing `N` tokens against all `N` tokens takes `N x N` (`O(N^2)`) pairs! Double the text length, and attention takes `4x` more work. That is why engineers invented clever speedups like **FlashAttention** (reorganizing GPU memory reads so exact attention runs much faster), **Grouped-Query Attention**, and sparse/sliding-window attention to handle book-length inputs smoothly!

**2. "What is the difference between an Encoder Transformer (like BERT) and a Decoder Transformer (like GPT)?"**  
An **Encoder** lets every word look both left AND right (awesome for reading comprehension, search embeddings, and classifying text). A **Decoder** uses a **causal mask** so each word can only look left (awesome for generating text one token at a time). Most modern chat LLMs are **decoder-only** Transformers!

**3. "Where does a Transformer actually store facts like 'Paris is the capital of France'?"**  
Researchers found that facts aren't stored in a neat little database table! Instead, knowledge is distributed across millions of weights — especially inside the **Feed-Forward (MLP) layers**, which behave a bit like giant key-value memory banks triggered once Attention assembles the right context clues!

---

## Quick Cheat Sheet

- **Transformer:** Reads all tokens in parallel instead of sequentially, connecting distant words in one direct step.
- **Positional Encoding:** Adds location information to token embeddings so word order isn't lost.
- **Self-Attention (`Q, K, V`):** Every token sends a **Query**, compares against all **Keys** via scaled dot product + **Softmax**, and blends **Values** by the resulting attention weights.
- **Multi-Head Attention:** Runs many attention spotlights in parallel to capture grammar, pronouns, meaning, and tone at once.
- **Feed-Forward Layer (FFN):** Per-token mini neural net that processes gathered context.
- **Residual Connection & Layer Norm:** Skip highways and number balancers that keep deep stacks of blocks trainable.
- **Causal Mask:** Hides future tokens so text-generating models cannot peek ahead while learning.

---

## 3-Question Self-Check

1. **In Self-Attention, what job does each of the three vectors — Query (`Q`), Key (`K`), and Value (`V`) — perform?**
<details><summary>Show Answer</summary>

- **Query (`Q`):** What the current token is *looking for*.
- **Key (`K`):** What each token *advertises* about itself so Queries can score how well it matches.
- **Value (`V`):** The actual *information content* that gets blended together according to the final attention weights.

</details>

2. **Why do Transformers NEED Positional Encoding, whereas older RNNs did not?**
<details><summary>Show Answer</summary>

An RNN naturally knows order because it reads Word 1, then Word 2, then Word 3 sequentially. A Transformer reads all words **at the exact same time**; without Positional Encoding, `"Cat ate fish"` and `"Fish ate cat"` would look identical to Self-Attention!

</details>

3. **Why do we divide the dot-product score `Q · K` by `sqrt(d_k)` right before applying Softmax?**
<details><summary>Show Answer</summary>

When vector dimensions (`d_k`) are large, raw dot products can become very huge positive or negative numbers. Feeding huge numbers into Softmax makes one token get ~100% weight and all others ~0%, which flattens the slopes (gradients) and stalls learning. Scaling by `sqrt(d_k)` keeps scores in a smooth, learnable range!

</details>

---

**Navigation:** [Prev: Sequences, Embeddings, and Language Before Transformers](../08-deep-learning/03-sequences-embeddings-and-language-before-transformers.md) | [Home](../README.md) | [Next: Large Language Models and Alignment](02-large-language-models-and-alignment.md)
