# Large Language Models and Alignment

**Estimated read time:** 13–15 minutes  
**Prerequisites:** [Transformers and Self-Attention](01-transformers-and-self-attention.md) and [Reinforcement Learning](../07-classical-machine-learning/04-reinforcement-learning.md)

**What You'll Unlock:**
- The **3-stage training pipeline** — Pre-training, Supervised Fine-Tuning (SFT), and RLHF — that turns a raw Transformer into a helpful assistant like ChatGPT, Gemini, or Claude.
- How **Temperature**, **Top-p sampling**, **Context Windows**, and **Chain-of-Thought reasoning** shape every answer an AI writes.
- Exactly **why LLMs hallucinate** (and why fluency is not the same thing as truth!).

---

## The 30-Second Big Picture

A **Large Language Model (LLM)** is simply a giant decoder-only Transformer — often with billions of learned weights — trained to play one deceptively powerful game: **predict the next token**!

Wait: how can "guess the next word" teach a computer to write Python, explain black holes, and summarize history? Because to predict the next token accurately across trillions of words of books, articles, and code, the model is *forced* to learn grammar, coding logic, world facts, and reasoning patterns underneath!

Still, a raw next-token predictor is NOT a polite assistant yet — if you ask it *"What is the capital of Japan?"*, it might just keep listing more quiz questions! That is why AI teams run **two post-training stages** — **Supervised Fine-Tuning (SFT)** and **Preference Alignment (RLHF)** — to turn a wild internet-text simulator into a helpful, honest, and safe teammate.

---

## The Everyday Analogy

Think of training a modern LLM like raising a super-speed-reading **Apprentice Tutor** in three distinct phases of school:

1. **Stage 1 — Reading the Whole Library (Pre-training):** The apprentice reads millions of books, encyclopedias, web pages, and code manuals, constantly playing "cover the next word and guess it." After this phase, they know *tons* of facts and writing styles — like an eccentric genius who finishes sentences in whatever style you start, even if you wanted an answer instead!
2. **Stage 2 — Watching Master Tutors (Supervised Fine-Tuning / SFT):** Next, the apprentice studies thousands of clean examples of students asking questions and master tutors giving clear, well-structured answers. Now the apprentice knows the *format* of being a helpful assistant!
3. **Stage 3 — Coaching with Taste & Ethics (RLHF / Preference Alignment):** Finally, the apprentice drafts two answers to a tricky question, and human coaches say, *"Answer B is much clearer, calmer, and safer than Answer A."* After thousands of rounds of coaching, the apprentice develops genuine judgment about *how* to be helpful without being reckless.

---

## Step-by-Step Deep Dive

### 1. The 3-Stage LLM Training Pipeline

Every major conversational LLM goes through this three-step assembly line:

```mermaid
flowchart LR
    A["Trillions of Web, Book, and Code Tokens"] --> B["Stage 1: Pre-Training (Next-Token Prediction)"]
    B --> C["Base Model (Smart Autocomplete)"]
    C --> D["Stage 2: SFT (Curated Q and A Examples)"]
    D --> E["Instruction-Following Model"]
    E --> F["Stage 3: Alignment (RLHF or DPO Human Preferences)"]
    F --> G["Helpful, Honest, Safe Assistant"]
```

Let's peek closely at what happens inside each stage:

- **Stage 1: Pre-Training (The Heavy Lifting).**  
  Using massive clusters of GPUs for weeks or months, the Transformer reads billions of sequences and minimizes next-token prediction loss (called **cross-entropy loss**). Almost **95%+ of the total compute cost** happens here! The result is a **base model** — full of compressed world knowledge, but untamed.
- **Stage 2: Supervised Fine-Tuning (SFT).**  
  Engineers collect high-quality demonstrations of real conversations (`User: "Explain gravity simply." -> Assistant: "Gravity is..."`) and continue training the base model on them with a gentle learning rate. This unlocks instruction-following, formatting, and multi-turn chat!
- **Stage 3: RLHF & Preference Alignment.**  
  Sometimes there isn't just *one* right answer — some answers are clearer, kinder, or safer than others. In **RLHF (Reinforcement Learning from Human Feedback)**, humans compare two replies (A vs. B) and pick the winner. A separate **Reward Model** learns to score replies like a human judge, and reinforcement learning nudges the LLM toward higher-scoring replies (modern teams also use streamlined methods like **DPO — Direct Preference Optimization** that skip training a separate reward model!).

---

### 2. Picking the Next Token: Temperature and Top-p

When an LLM finishes a forward pass, it does **not** output a single word. It outputs a **probability score for every single token in its entire vocabulary** (say 50,000+ choices!).

Suppose your prompt is `"My favorite pizza topping is"` and the top probabilities are:
- `"pepperoni"` -> `50%`
- `"cheese"` -> `30%`
- `"mushrooms"` -> `12%`
- `"pineapple"` -> `6%`
- `"skateboard"` -> `0.001%`

Always picking the #1 highest word (**greedy decoding**) makes writing robotic and repetitive. Instead, the model **samples** (rolls weighted dice!) controlled by two handy dials:

- **Temperature (`T`):** Controls how bold or cautious the dice are!
  - **Low Temperature (`T = 0.0` to `0.3`):** Sharpens the probabilities so `"pepperoni"` jumps toward `90%+`. Great for math, code, and factual extraction!
  - **High Temperature (`T = 0.8` to `1.2`):** Flattens the curve so `"mushrooms"` and `"pineapple"` get a real chance. Great for brainstorming stories and jokes — though set it too high (`T = 2.0`), and `"skateboard"` sneaks in as gibberish!
- **Top-p (Nucleus Sampling):** Cuts off the weird long tail of silly choices! For example, `top_p = 0.90` sorts tokens from most likely to least likely, keeps just enough top choices whose probabilities add up to `90%` (`50% + 30% + 12% = 92%` -> keeps `"pepperoni"`, `"cheese"`, `"mushrooms"`), throws away `"skateboard"`, and samples ONLY from that safe nucleus!

---

### 3. Context Windows: The Model's Short-Term Desk

An LLM has **no built-in permanent memory between brand-new chats**. Everything it knows about your *current* conversation lives inside its **Context Window** — the maximum number of tokens (your prompt + chat history + files + the model's own reply so far) that the Transformer can attend to at once.

- Early LLMs had tiny desks (`2,048` tokens — roughly 3–4 pages).
- Modern LLMs have huge desks (`128,000` to `1,000,000+` tokens — entire novels or codebases!).

Two smart things to know about context windows:
1. **Why chatbots don't re-read from scratch on every single word:** As the model writes token #501, it saves the earlier Keys (`K`) and Values (`V`) in GPU memory — a speedup trick called the **KV Cache** (Key-Value Cache)!
2. **Bigger isn't always sharper:** Just like a cluttered study desk, stuffing 200 pages into a prompt costs more time/money and can occasionally cause the model to miss one tiny detail buried in the middle (known as the **"lost in the middle"** effect).

---

### 4. Reasoning & Chain-of-Thought Models

Here is a wild quirk of Transformers: every single token gets the **exact same fixed amount of computation** (one trip through the Transformer blocks).

Ask a standard LLM: *"What is `37 * 48`? Answer with ONLY the number immediately."* Trying to solve that in ONE single token pass is like forcing a student to shout the answer without touching scratch paper!

Now let the model write **step-by-step thinking tokens first** — a technique called **Chain-of-Thought (CoT)**:
1. `37 * 40 = 1480`
2. `37 * 8 = 296`
3. `1480 + 296 = 1776`

Every reasoning token the model writes feeds back into its own context window, giving the Transformer **fresh rounds of attention and MLP compute**! Modern **reasoning models** are specifically trained with reinforcement learning on verifiable math, logic, and coding puzzles to *think*, check their own work, backtrack when they spot a mistake, and only then deliver the final answer!

---

### 5. Why LLMs Hallucinate (No Magic, Just Math!)

Sometimes an LLM will invent a fake book title, a nonexistent scientific paper, or a wrong birthday — and state it with 100% polite confidence! Engineers call this a **hallucination** (or **confabulation**).

Why does it happen? Remember what an LLM *actually* is: a **statistical next-token predictor**, NOT a verified encyclopedia database!

When you ask for a super obscure fact that barely appeared in training data (or happened yesterday, after its **knowledge cutoff**), the model still has to output a probability distribution over next tokens. The pattern of an encyclopedia biography says *"After `was born in`, a year like `1974` and a city like `Boston` sound super smooth!"* — so the model stitches together a plausible-sounding sentence that happens to be completely false.

The cure? Never treat a raw LLM's memory as an infallible fact checker — verify important claims, or connect the model to real search and documents (which you'll learn to build with **RAG** and **Tools** in Chapter 4!).

---

## Tiny Code / Hands-On Peek

Let's watch **Temperature** and **Top-p (Nucleus Sampling)** change an LLM's next-token probabilities right before our eyes in pure Python!

```python
import math


def apply_temperature(logits, temperature):
    # Dividing logits by temperature sharpens (T < 1) or flattens (T > 1) choices
    scaled = [z / temperature for z in logits]
    max_s = max(scaled)
    exps = [math.exp(z - max_s) for z in scaled]
    total = sum(exps)
    return [e / total for e in exps]


def top_p_filter(tokens, probs, p_limit=0.90):
    # Keep the smallest set of top tokens whose probabilities sum to >= p_limit
    ranked = sorted(zip(probs, tokens), reverse=True)
    kept = []
    running_sum = 0.0
    for prob, tok in ranked:
        kept.append((tok, prob))
        running_sum += prob
        if running_sum >= p_limit:
            break
    # Renormalize kept probabilities so they add back up to 1.0
    kept_total = sum(prob for _, prob in kept)
    return [(tok, prob / kept_total) for tok, prob in kept]


vocab = ["pepperoni", "cheese", "mushrooms", "pineapple", "skateboard"]
raw_logits = [3.0, 2.4, 1.5, 0.8, -4.0]  # Raw unnormalized Transformer scores

for temp in (0.4, 1.0, 1.6):
    probs = apply_temperature(raw_logits, temp)
    summary = ", ".join(f"{t}:{p * 100:.1f}%" for t, p in zip(vocab, probs))
    print(f"Temp {temp:.1f} -> {summary}")

print("\nAfter Top-p (0.90) at Temp 1.0:")
nucleus = top_p_filter(vocab, apply_temperature(raw_logits, 1.0), p_limit=0.90)
for tok, prob in nucleus:
    print(f"  {tok:10s}: {prob * 100:.1f}%")
```

Watch how `Temp 0.4` locks hard onto `"pepperoni"`, `Temp 1.6` lets `"pineapple"` get way bolder, and `Top-p = 0.90` cleanly kicks `"skateboard"` completely off the menu!

---

## "Wait, What About...?"

**1. "Does an LLM secretly keep learning from my chats every time I message it?"**  
During a live chat, its weights are **frozen**! It only remembers what you typed earlier *in that session* because the whole conversation gets re-fed into its **Context Window** on every turn (or saved into an external memory note by the app). Model weights only change when the AI lab deliberately runs a new training job later.

**2. "Does 'Temperature = 0' guarantee the model will always tell the truth?"**  
Nope! `Temperature = 0` only guarantees the model picks the **highest-probability** next token every time (making it consistent and deterministic). If the model's highest-probability guess for an obscure trivia question is wrong, `Temperature = 0` will calmly repeat the exact same wrong answer every time!

**3. "Are bigger LLMs (more parameters) ALWAYS smarter than smaller ones?"**  
Not anymore! A well-trained **small model** trained on cleaner, higher-quality data (plus strong post-training and reasoning) often beats an older model 10x its size — while running faster, cheaper, and even offline on a laptop!

---

## Quick Cheat Sheet

- **Pre-training:** Predicting the next token on trillions of words to build a knowledgeable **base model**.
- **SFT (Supervised Fine-Tuning):** Training on curated Q&A dialogues so the model learns to follow instructions.
- **RLHF / DPO (Alignment):** Shaping model behavior from human preference rankings to be helpful, honest, and safe.
- **Temperature:** Sampling dial — low = safe/focused, high = creative/varied.
- **Top-p (Nucleus Sampling):** Keeps only the top tokens summing to probability `p`, trimming bizarre outliers.
- **Context Window & KV Cache:** The model's short-term working memory for one conversation, sped up by caching past Attention Keys and Values.
- **Chain-of-Thought (Reasoning):** Giving the model scratchpad tokens so it gets extra compute steps on hard logic, math, and coding.
- **Hallucination:** Fluent, confident falsehoods caused by statistical next-token guessing when verified facts aren't present.

---

## 3-Question Self-Check

1. **Why isn't Stage 1 (Pre-training on trillions of web tokens) enough by itself to create a great chat assistant?**
<details><summary>Show Answer</summary>

A pre-trained **base model** only learned to *continue text* like whatever document it thinks it's reading — so if you ask it a question, it might generate five more questions instead of answering! Stage 2 (**SFT**) teaches it the helpful assistant format, and Stage 3 (**RLHF / Alignment**) refines its judgment, honesty, and safety.

</details>

2. **You are building a coding helper that needs rock-solid, predictable Python bug fixes, plus a creative story generator for a game. How should you set `Temperature` for each?**
<details><summary>Show Answer</summary>

Use a **low Temperature** (e.g., `0.0–0.2`) for the coding helper so it sticks closely to the highest-probability, most accurate syntax and logic, and a **higher Temperature** (e.g., `0.7–1.0`, paired with `top_p` around `0.9`) for the creative story generator so it explores fun, varied ideas without devolving into nonsense!

</details>

3. **Why does letting an LLM write step-by-step Chain-of-Thought scratchpad work dramatically improve its accuracy on multi-step math problems?**
<details><summary>Show Answer</summary>

A Transformer uses a fixed amount of computation per generated token. Writing out intermediate steps gives the model **multiple extra forward passes** — breaking one hard leap into small, easy steps whose results stay visible inside the context window for later steps to attend to!

</details>

---

**Navigation:** [Prev: Transformers and Self-Attention](01-transformers-and-self-attention.md) | [Home](../README.md) | [Next: Diffusion, Multimodal, and Audio AI](03-diffusion-multimodal-and-audio-ai.md)
