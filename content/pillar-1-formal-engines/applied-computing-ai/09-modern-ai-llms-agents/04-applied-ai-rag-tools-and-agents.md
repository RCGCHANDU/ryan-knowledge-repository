# Applied AI: RAG, Tools, and Agents

**Estimated read time:** 13–15 minutes  
**Prerequisites:** [Large Language Models and Alignment](02-large-language-models-and-alignment.md), [Databases: SQL and NoSQL](../03-networks-data-cloud-security/02-databases-sql-and-nosql.md), and [Software Architecture and Design Patterns](../04-software-engineering-core/03-software-architecture-and-design-patterns.md)

**What You'll Unlock:**
- How engineers turn a standalone LLM into a reliable real-world app using **Prompt Engineering**, **RAG (open-book retrieval)**, and **Function Calling (Tool Use)**.
- How **AI Agents** and **Multi-Agent Teams** work in a `Plan -> Act -> Observe` loop — and how **Evals** keep them trustworthy.
- How **Quantization** shrinks huge open-weight AI models so they run privately right on your own laptop!

---

## The 30-Second Big Picture

A raw LLM sitting alone in a box is like a brilliant trivia player locked in an empty room with no phone, no calculator, and no calendar. It doesn't know today's weather, it can't read your school's private science notes, and it might miscalculate `84,729 * 93,117` in its head!

**Applied AI Engineering** is the craft of building real software *around* the model so it becomes genuinely useful. We hand it an open-book library (**RAG**), real calculators and APIs (**Tool Use**), a step-by-step work loop (**Agents**), and automated grading tests (**Evals**).

Best of all, you don't even need a giant cloud supercomputer to experiment: clever compression called **Quantization** lets capable open-weight models fit comfortably inside a regular home computer!

---

## The Everyday Analogy

Imagine hiring a super-smart junior researcher named Sam to help you build a science-fair project:

- **Prompt Engineering** is giving Sam **crystal-clear instructions** instead of saying *"Make something cool"* (telling Sam the goal, audience, rules, and showing 2 examples of great lab reports).
- **RAG (Retrieval-Augmented Generation)** is turning a closed-book memory exam into an **open-book exam**: before Sam answers, a fast librarian fetches the 3 most relevant pages from your binder and sets them right on Sam's desk!
- **Tool Use (Function Calling)** is handing Sam a **calculator, a thermometer, and a search engine** so Sam stops guessing numbers and measures them for real!
- **An AI Agent** is letting Sam work through a multi-step checklist on their own: *plan the next step -> use a tool -> inspect the result -> adjust until the task is done*!

Notice how none of these tricks require retraining a billion-dollar LLM from scratch — they are **smart software engineering** wrapped around an existing model!

---

## Step-by-Step Deep Dive

### 1. Prompt Engineering: Clear Specs Beat Vague Wishes

Because an LLM predicts continuations from whatever sits in its context window, **how you frame the input dramatically changes the output**. Good prompt engineering isn't secret "magic spells" — it is clear technical writing!

Five high-impact principles that work on *every* model:
1. **State the Role & Goal Clearly:** *"You are a patient science tutor explaining photosynthesis to a 7th grader in 3 short paragraphs."*
2. **Give Concrete Examples (Few-Shot Prompting):** Showing 2–3 examples of `Input -> Desired Output` teaches style and format way faster than a wall of rules.
3. **Request Structured Outputs:** When your Python app calls an LLM, ask for strict **JSON** (like `{"topic": "gravity", "difficulty": 2}`) so your code can parse it cleanly without guessing!
4. **Give Permission to Say "I Don't Know":** Explicitly tell the model: *"If the answer is not in the provided notes, reply 'Not found in notes' instead of guessing."* This slashes hallucinations!
5. **Break Big Jobs into Steps:** Splitting *"read -> plan -> write -> check"* into separate prompts beats cramming ten demands into one giant messy request.

---

### 2. RAG (Retrieval-Augmented Generation): The Open-Book Library

Suppose you want an AI helper that answers questions about *your* robotics club rulebook (updated yesterday — so no LLM on Earth saw it during pre-training!).

You don't need to retrain the model! Instead, you build a **RAG (Retrieval-Augmented Generation)** pipeline powered by a **Vector Database** (a specialized database built to search millions of embedding vectors by meaning similarity in milliseconds):

1. **Index Once (Offline):** Slice your PDFs/notes into neat **chunks** (say 200–400 words each), run an **embedding model** on every chunk to get its meaning vector, and store `(chunk_text, vector)` inside a **Vector Database**.
2. **Retrieve at Question Time:** When a user asks *"What is the max battery voltage allowed?"*, turn their question into an embedding vector too, and find the **Top-K** (e.g., Top 3) chunks whose vectors have the highest **cosine similarity** to the question!
3. **Augment & Generate:** Paste those 3 retrieved chunks straight into the LLM's prompt alongside the question: *"Using ONLY these rulebook excerpts, answer the user's question and cite the section number."*

**Why RAG is a superpower:** Answers stay **up to date** the instant you update a document, **hallucinations drop sharply**, and you get clickable **source citations** so humans can verify every claim!

---

### 3. Function Calling (Tool Use): Giving the AI Hands

An LLM can only output text tokens — it cannot directly click buttons, query SQL, or run Python on its own. **Function Calling (Tool Use)** bridges that gap safely!

Here is the exact back-and-forth handshake between **your app code** and **the LLM**:
1. Your app sends the user's question (`"What is 15% tip on $84.60?"`) PLUS a menu of available tools described in JSON (e.g., `calculator(expression)`).
2. Instead of guessing in its head, the LLM replies with a structured **tool call**: `{"tool": "calculator", "args": {"expression": "84.60 * 0.15"}}`.
3. **Your app** validates the request, runs the real Python calculator, and gets `12.69`.
4. Your app feeds `"Tool result: 12.69"` back into the LLM's context window, and the LLM writes the friendly final reply: *"A 15% tip on $84.60 is **$12.69**!"*

---

### 4. AI Agents & Multi-Agent Teams: The Loop in Action

Put an LLM, tools, short-term memory, and a **while-loop** together, and you have an **AI Agent**! Instead of answering in a single turn, an agent repeats a **Plan -> Act -> Observe** cycle until the goal is achieved:

```mermaid
flowchart LR
    GOAL["User Goal"] --> PLAN["LLM Plans Next Step"]
    PLAN --> ACT["Act (Call Tool or RAG Search)"]
    ACT --> OBS["Observe Real Result"]
    OBS --> DEC{"Goal Met or Max Steps?"}
    DEC -->|"Not Yet"| PLAN
    DEC -->|"Done"| ANS["Final Verified Answer"]
```

For example, a coding agent fixing a bug might: **(1)** read the failing test -> **(2)** inspect the broken file -> **(3)** edit a function -> **(4)** run `pytest` -> **(5)** observe a syntax typo -> **(6)** fix it and re-run tests until all tests pass!

**Multi-Agent Teams:** Just as a big software project works better with specialized teammates than one person wearing ten hats, engineers sometimes connect multiple focused agents — e.g., a **Researcher** gathering facts, a **Builder** writing code, and a **Verifier** independently checking for bugs!

**Crucial Agent Guardrails:** Never hand an agent an infinite loop or a delete-everything button! Well-engineered agents enforce:
- A **max-step budget** (e.g., stop after 15 steps so it doesn't spin forever burning money).
- **Sandboxed tools** (safe read-only or isolated environments).
- **Human-in-the-loop approval** before risky actions like sending emails, spending money, or modifying production databases!

---

### 5. Evals & Local Quantization: Measuring Quality & Shrinking Models

**Evals (Automated AI Evaluations):** Remember unit tests from software engineering? Testing an AI app is trickier because the model can phrase a correct answer in 20 different valid ways! So AI teams build **Evals** — curated test suites of 50 to 1,000 real examples graded automatically using:
- **Deterministic checks** (Did it output valid JSON? Did it call the right tool? Did the generated Python code pass unit tests?).
- **Reference / Groundedness checks** (Does every claim match the RAG source chunks?).
- **LLM-as-a-Judge** (Using a strong, carefully calibrated grader model with a clear rubric — verified against human spot-checks — to score helpfulness and accuracy).

Never tweak a prompt or swap models blindly based on "vibes" — run your Evals first to prove the change actually improved scores!

**Running Open Models Locally with Quantization:**  
Want to run an open-weight model (like Llama, Gemma, Qwen, or Mistral) right on a regular laptop with zero internet and total privacy? One big obstacle is **RAM / VRAM**!

Each model weight is normally stored as a **16-bit floating-point number (FP16)** = 2 bytes. So an **8-billion-parameter** model needs `8 billion * 2 bytes ≈ 16 GB` of memory just to load!

**Quantization** shrinks each weight by storing fewer decimal digits — like rounding `3.1415926` to `3.1`! Converting weights from **16-bit (`FP16`) down to 4-bit (`INT4`)** slashes memory by **4x** (from `~16 GB` down to `~4.5 GB`!) and runs way faster — often while keeping **95%+ of the original smarts**!

---

## Tiny Code / Hands-On Peek

Let's build a **tiny working RAG Retriever + Tool-Using Agent** in pure Python — zero external packages! Watch how it pulls the right fact from a mini knowledge base AND calls a real calculator tool!

```python
import math


def word_bag_similarity(text_a, text_b):
    # Mini stand-in for embedding cosine similarity using shared words
    words_a = set(text_a.lower().replace("?", "").split())
    words_b = set(text_b.lower().replace("?", "").split())
    if not words_a or not words_b:
        return 0.0
    overlap = len(words_a & words_b)
    return overlap / math.sqrt(len(words_a) * len(words_b))


# Mini RAG knowledge base (our "open-book binder")
club_notes = [
    "Rule 1: Robotics club meets every Thursday at 3:30 PM in Room 204.",
    "Rule 2: Maximum allowed battery pack voltage is 12 volts.",
    "Rule 3: Each team budget cap is 150 dollars per semester.",
]


def retrieve_top_chunk(question, docs):
    scored = [(word_bag_similarity(question, d), d) for d in docs]
    scored.sort(reverse=True)
    return scored[0]


def calculator_tool(a, b):
    return a * b


# Simulate a tiny 2-step Agent answering a combined question!
user_q = "What is the max battery voltage and what is 12 times 3?"
score, best_doc = retrieve_top_chunk(user_q, club_notes)
calc_result = calculator_tool(12, 3)

print(f"[RAG Retrieved | score={score:.2f}] {best_doc}")
print(f"[Tool Executed | calculator(12, 3)] -> {calc_result}")
print(f"[Agent Answer] According to club notes, max battery voltage is 12V, and 12 * 3 = {calc_result}.")
```

In a real app, you simply swap `word_bag_similarity` for real neural embeddings + a vector database, and let an LLM decide which tools to invoke inside the loop!

---

## "Wait, What About...?"

**1. "When should I use RAG versus Fine-Tuning an LLM?"**  
Use **RAG** when you want the model to know **new, changing, or private facts** (like company docs, class notes, or today's news) with citations. Use **Fine-Tuning** when you want to teach the model a **specific style, specialized formatting, or domain skill** (like translating medical shorthand) — and you can even combine both!

**2. "Are AI Agents always better than a simple fixed workflow?"**  
Nope! If a task always follows the exact same 3 steps (`fetch article -> summarize -> format bullet points`), a **simple, predictable code workflow** is faster, cheaper, and way less error-prone than a free-roaming agent. Save open-ended agents for messy tasks where the next step genuinely depends on what you discover along the way!

**3. "Doesn't 4-bit Quantization ruin an AI model's accuracy?"**  
Surprisingly, no! Neural networks are remarkably tolerant of tiny rounding noise because knowledge is spread across billions of weights. Modern quantization techniques (like grouping weights into small blocks with dedicated scale factors) keep quality shockingly close to 16-bit — which is why people now run impressive coding and chat models right on consumer laptops and phones!

---

## Quick Cheat Sheet

- **Prompt Engineering:** Clear roles, concrete few-shot examples, structured JSON output, and explicit "say I don't know" rules.
- **RAG (Retrieval-Augmented Generation):** Chunk docs -> embed into a **Vector Database** -> retrieve top matching chunks -> inject into prompt for grounded, cited answers.
- **Tool Use (Function Calling):** The LLM outputs a structured request; *your code* runs the real tool (calculator, search, SQL) and returns the result.
- **AI Agent:** An LLM inside a `Plan -> Act -> Observe` loop with tools, memory, and safety guardrails (max steps + approval gates).
- **Evals:** Automated test suites measuring real app accuracy, format validity, and groundedness before shipping changes.
- **Quantization:** Storing weights in 8-bit or 4-bit numbers instead of 16-bit, shrinking model memory by `2x–4x` so open models run locally!

---

## 3-Question Self-Check

1. **Your school wants an AI chatbot that answers student questions about this year's constantly changing lunch menu and club schedule without making things up. Should you retrain an LLM every week or build a RAG pipeline? Why?**
<details><summary>Show Answer</summary>

Build a **RAG pipeline**! Retraining an LLM is slow, expensive, and still prone to hallucination. With RAG, updating the lunch menu or club schedule takes seconds (just re-index the updated chunks in the vector database!), and the chatbot reads the exact live text before answering.

</details>

2. **In Function Calling (Tool Use), who actually executes the calculator or database query — the neural network itself or your application code?**
<details><summary>Show Answer</summary>

**Your application code!** The LLM only outputs a structured text/JSON request saying *which* tool it wants to call and with *what arguments*. Your program safely checks the request, runs the actual function, and hands the output back to the LLM.

</details>

3. **Roughly how much memory does an 8-billion-parameter model save when you quantize its weights from 16-bit (`2 bytes` each) down to 4-bit (`0.5 bytes` each)?**
<details><summary>Show Answer</summary>

It shrinks by **4x** — dropping from roughly **16 GB** (`8B * 2 bytes`) down to roughly **4 GB** (`8B * 0.5 bytes`, plus a little extra overhead for scaling factors and context cache), making it small enough to run right on an everyday laptop!

</details>

---

**Navigation:** [Prev: Diffusion, Multimodal, and Audio AI](03-diffusion-multimodal-and-audio-ai.md) | [Home](../README.md) | [Next: MLOps, AI Safety, and Your Future](05-mlops-ai-safety-and-your-future.md)
