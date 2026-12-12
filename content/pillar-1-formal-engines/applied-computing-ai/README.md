# Ryan's Complete Field Guide to Applied Computing, Software Engineering & AI/ML

> **Welcome, Ryan!**
> Everything running on your phone, laptop, game console, and favorite AI assistant might look like magic from the outside. It isn't magic — it is a tower of clever, learnable ideas stacked one on top of another. This field guide walks you all the way from tiny silicon switches up to modern AI Agents, one calm, crystal-clear step at a time.

---

## Why This Field Guide Exists

Most computing resources force a bad trade-off: kids' books skip the real ideas, while college textbooks bury you under walls of **jargon** (*insider words that make simple ideas sound scary*).

This handbook takes a third path: **real ideas, zero fluff, zero panic**. Every chapter respects your intelligence, explains every new term in plain English the very first time it appears, and pairs big ideas with everyday analogies, diagrams, tiny code peeks, and interactive experiments.

You do **not** need to memorize this guide or finish it in a week. Think of it as an explorer's atlas you can dip into for **15 minutes a day** over a year.

---

## Quick Launch: Play While You Read

Reading explains the *why*, and experimenting makes it click forever. This handbook comes with two built-in playgrounds that work right on your computer — **no paid accounts and no complicated setup required**.

### 1. Open the Interactive Visual Learning Portal (Works 100% Offline)

Double-click **[portal/index.html](portal/index.html)** in your file explorer (or open it in Chrome, Edge, Firefox, or Safari). Inside, you will find six interactive sandboxes:

- **10-Layer Computing Stack Explorer** — Click any layer from transistors to AI agents and jump straight to its chapter.
- **Curriculum Checklist & Progress Tracker** — Track all 38 chapters (saved automatically in your browser).
- **Binary, RGB & Logic Gate Sandbox** — Flip 8 bits live to see decimal, hex, text, colors, and logic gates react in real time.
- **Big-O Speed Visualizer** — Drag a slider to watch fast algorithms crush slow ones.
- **Gradient Descent & Neuron Playground** — Watch an AI learn by rolling downhill and tweak weights on a live artificial neuron.
- **Transformer Self-Attention Explorer & 15-Question Quiz** — Click words in sentences to see how modern AI tracks meaning, then test yourself.

### 2. Run the Zero-Dependency Python Mini-Labs

Every lab uses only **Python 3's built-in standard library** (*the free tools that already ship with Python, so you don't need to install extra packages*). Open your terminal (PowerShell, Command Prompt, or Mac/Linux Terminal) in the handbook folder and run:

```bash
# Run all 6 hands-on labs back to back and see every experiment pass!
python labs/run_all_labs.py
```

Or run any single lab on its own (see **[labs/README.md](labs/README.md)** for full instructions and "Try Tweaking This!" challenges):

| Lab File | What You'll Watch Happen | Best Paired With |
| :--- | :--- | :--- |
| [labs/01_binary_and_logic_gates.py](labs/01_binary_and_logic_gates.py) | Convert text to binary and build a working 4-bit calculator purely from NAND logic gates | Part 1 (Ch 1–2) |
| [labs/02_algorithms_race.py](labs/02_algorithms_race.py) | Race Linear vs. Binary Search and Bubble vs. Merge Sort with exact step counts | Part 2 (Ch 3) |
| [labs/03_internet_and_crypto_toy.py](labs/03_internet_and_crypto_toy.py) | Simulate DNS, packet reassembly, SHA-256 hashing, and tiny RSA encryption | Part 3 (Ch 1 & 4) |
| [labs/04_clean_code_and_tests.py](labs/04_clean_code_and_tests.py) | Compare messy code vs. clean modular code and run automated unit tests | Part 4 (Ch 2) & Part 5 (Ch 2) |
| [labs/05_classical_ml_from_scratch.py](labs/05_classical_ml_from_scratch.py) | Watch live Gradient Descent train a model, run k-NN, and compute Precision/Recall/F1 | Part 7 (Ch 1, 2 & 5) |
| [labs/06_neural_net_and_attention.py](labs/06_neural_net_and_attention.py) | Train a real neural network from scratch to solve XOR + compute Transformer Self-Attention | Part 8 (Ch 1) & Part 9 (Ch 1) |
| [labs/run_all_labs.py](labs/run_all_labs.py) | Automated runner that executes all 6 labs and verifies every single one passes | Anytime! |

---

## How to Use This Handbook Without Overwhelm

- **Brand new to everything?** Start right at **[00-start-here/01-the-big-map.md](00-start-here/01-the-big-map.md)** and read Part 0 first. It takes less than an hour and gives you a map of the whole universe before you zoom into any corner.
- **Want to jump straight to AI?** Read Part 0 first, then jump to **Part 6** — whenever an unfamiliar computing word pops up, look it up in the **[Plain-English Glossary](00-start-here/03-plain-english-glossary.md)** in 5 seconds.
- **Want a steady pace?** Follow the **[12-Month Builder Roadmap](00-start-here/04-12-month-builder-roadmap.md)** and our **[15-Minute Daily Learning System](00-start-here/02-how-to-learn-without-overwhelm.md)**.

---

## Master Table of Contents (All 38 Chapters)

### Track 0 — Start Here: Orientation, Study System, Glossary & Roadmap

| # | Chapter | What You'll Discover |
| :-: | :--- | :--- |
| 0.1 | [The Big Map: The 10-Layer Tower of Computing](00-start-here/01-the-big-map.md) | How sand, code, the internet, engineering, and AI fit together as ONE story |
| 0.2 | [How to Learn Without Overwhelm](00-start-here/02-how-to-learn-without-overwhelm.md) | The 15-minute daily rhythm, Feynman technique, active recall, and reading code calmly |
| 0.3 | [The Plain-English A-to-Z Glossary](00-start-here/03-plain-english-glossary.md) | 185+ essential computing, SWE, and AI terms with 1-line intuitions and everyday analogies |
| 0.4 | [Your 12-Month Junior-High-to-Builder Roadmap](00-start-here/04-12-month-builder-roadmap.md) | Month-by-month milestones, fun mini-projects, free tools, competitions, and online safety |

---

### Track 1 — Applied Computing: How Machines, Code & the Internet Really Work

#### Part 1: Inside the Machine

| # | Chapter | What You'll Discover |
| :-: | :--- | :--- |
| 1.1 | [Electricity, Binary, and Data](01-inside-the-machine/01-electricity-binary-and-data.md) | Transistors as tiny switches, bits & bytes, base-2 math, text (UTF-8), pixels, and audio |
| 1.2 | [Logic Gates and Boolean Magic](01-inside-the-machine/02-logic-gates-and-boolean-magic.md) | NOT, AND, OR, XOR, NAND gates, truth tables, and wiring switches into an adding machine |
| 1.3 | [CPU, Memory, Storage, and GPU](01-inside-the-machine/03-cpu-memory-storage-and-gpu.md) | How processors fetch and run instructions, Cache vs. RAM vs. SSD, and why GPUs power AI |
| 1.4 | [Operating Systems and the Command Line](01-inside-the-machine/04-operating-systems-and-command-line.md) | The kernel, processes & threads, virtual memory, filesystems, and terminal superpowers |

#### Part 2: Programming, Algorithms & Data Structures

| # | Chapter | What You'll Discover |
| :-: | :--- | :--- |
| 2.1 | [Programming Languages and Core Concepts](02-programming-and-algorithms/01-programming-languages-and-core-concepts.md) | From machine code to Python, compilers vs. interpreters, loops, functions, recursion, and paradigms |
| 2.2 | [Data Structures: Organizing Information](02-programming-and-algorithms/02-data-structures-organizing-information.md) | Arrays, linked lists, stacks, queues, hash maps, trees, heaps, and graphs — and when to use each |
| 2.3 | [Algorithms and Big-O Intuition](02-programming-and-algorithms/03-algorithms-and-big-o-intuition.md) | Why speed scales differently, searching & sorting, divide & conquer, dynamic programming, and graph paths |

#### Part 3: Networks, Databases, Cloud & Security

| # | Chapter | What You'll Discover |
| :-: | :--- | :--- |
| 3.1 | [How the Internet Works](03-networks-data-cloud-security/01-how-the-internet-works.md) | Packets, routers, IP addresses, DNS phonebooks, TCP vs. UDP, HTTP/HTTPS, and WebSockets |
| 3.2 | [Databases: SQL and NoSQL](03-networks-data-cloud-security/02-databases-sql-and-nosql.md) | Tables, JOINs, indexes, ACID safety, NoSQL document/graph stores, and Vector Databases for AI |
| 3.3 | [Cloud, Containers, and Distributed Systems](03-networks-data-cloud-security/03-cloud-containers-and-distributed-systems.md) | Data centers, virtual machines, Docker containers, Kubernetes, CDNs, caching, and CAP trade-offs |
| 3.4 | [Cybersecurity and Cryptography](03-networks-data-cloud-security/04-cybersecurity-and-cryptography.md) | Symmetric vs. public-key encryption, password hashing, TLS certificates, 2FA, and common attacks |

---

### Track 2 — Software Engineering: Building Real Systems People Rely On

#### Part 4: Thinking Like a Software Engineer

| # | Chapter | What You'll Discover |
| :-: | :--- | :--- |
| 4.1 | [Software Lifecycle and Agile](04-software-engineering-core/01-software-lifecycle-and-agile.md) | Coding vs. engineering, planning to maintenance, Waterfall vs. Agile/Scrum/Kanban, and MVPs |
| 4.2 | [Clean Code, Modularity, and Refactoring](04-software-engineering-core/02-clean-code-modularity-and-refactoring.md) | Writing code humans love to read, DRY/KISS/SOLID in plain English, code smells, and technical debt |
| 4.3 | [Software Architecture and Design Patterns](04-software-engineering-core/03-software-architecture-and-design-patterns.md) | Frontend, backend, APIs (REST, GraphQL, gRPC), monoliths vs. microservices, and 5 core design patterns |
| 4.4 | [System Design at Real Scale](04-software-engineering-core/04-system-design-at-real-scale.md) | Scaling an app from 10 users to 100 million with load balancers, caching, sharding, and rate limits |

#### Part 5: Engineering Craft, Quality & DevOps

| # | Chapter | What You'll Discover |
| :-: | :--- | :--- |
| 5.1 | [Git, GitHub, and Team Workflow](05-engineering-craft-and-devops/01-git-github-and-team-workflow.md) | Time-traveling code with commits, branches, merges, pull requests, code reviews, and open source |
| 5.2 | [Testing, Debugging, and Observability](05-engineering-craft-and-devops/02-testing-debugging-and-observability.md) | The Testing Pyramid, Test-Driven Development, scientific debugging, and logs/metrics/traces |
| 5.3 | [DevOps, CI/CD, and Production Ops](05-engineering-craft-and-devops/03-devops-cicd-and-production-ops.md) | Automated build pipelines, dev/staging/prod, feature flags, canary deploys, rollbacks, and postmortems |
| 5.4 | [UX, Accessibility, and Engineering Ethics](05-engineering-craft-and-devops/04-ux-accessibility-and-engineering-ethics.md) | Designing for real humans, accessibility for everyone, privacy by design, dark patterns, and ethics |

---

### Track 3 — Artificial Intelligence & Machine Learning: From Friendly Math to Modern Agents

#### Part 6: AI Foundations & Friendly Math Intuition

| # | Chapter | What You'll Discover |
| :-: | :--- | :--- |
| 6.1 | [What AI Actually Is: Search, Rules vs. Learning](06-ai-and-math-intuition/01-what-ai-is-search-rules-vs-learning.md) | AI vs. ML vs. Deep Learning vs. GenAI, game search trees (A* & Minimax), and why ML changed everything |
| 6.2 | [Friendly Math for AI (Zero-Tears Intuition)](06-ai-and-math-intuition/02-friendly-math-for-ai.md) | Vectors as stat sheets, dot products, matrices, slopes for gradient descent, and Bayes' Rule detective work |

#### Part 7: Classical Machine Learning

| # | Chapter | What You'll Discover |
| :-: | :--- | :--- |
| 7.1 | [How Machines Learn from Data](07-classical-machine-learning/01-how-machines-learn-from-data.md) | Features, labels, loss functions, optimizers, train/validation/test splits, and overfitting vs. underfitting |
| 7.2 | [Supervised Learning](07-classical-machine-learning/02-supervised-learning.md) | Linear & logistic regression, k-NN, decision trees, random forests, gradient boosting, and SVMs |
| 7.3 | [Unsupervised Learning and Recommenders](07-classical-machine-learning/03-unsupervised-learning-and-recommenders.md) | Learning without answer keys: K-Means clustering, PCA, anomaly detection, and YouTube/Spotify recommenders |
| 7.4 | [Reinforcement Learning](07-classical-machine-learning/04-reinforcement-learning.md) | Agents, rewards, exploration vs. exploitation, Q-learning intuition, and how game-playing AIs learn |
| 7.5 | [Evaluating Models Without Getting Fooled](07-classical-machine-learning/05-evaluating-models-without-getting-fooled.md) | The 99% accuracy trap, confusion matrices, precision vs. recall, F1, MAE vs. RMSE, and data leakage |

#### Part 8: Deep Learning & Neural Networks

| # | Chapter | What You'll Discover |
| :-: | :--- | :--- |
| 8.1 | [Neural Networks and Backpropagation](08-deep-learning/01-neural-networks-and-backpropagation.md) | Artificial neurons, weights, biases, activation functions, deep layers, and tracing error backward to learn |
| 8.2 | [Computer Vision and CNNs](08-deep-learning/02-computer-vision-and-cnns.md) | Seeing images as number grids, sliding filters, pooling, object detection, segmentation, and Vision Transformers |
| 8.3 | [Sequences, Embeddings, and Language Before Transformers](08-deep-learning/03-sequences-embeddings-and-language-before-transformers.md) | Meaning-coordinates for words, tokenization, RNNs/LSTMs, and the bottleneck that sparked Transformers |

#### Part 9: Modern AI: Transformers, LLMs, Multimodal AI & Agents

| # | Chapter | What You'll Discover |
| :-: | :--- | :--- |
| 9.1 | [Transformers and Self-Attention](09-modern-ai-llms-agents/01-transformers-and-self-attention.md) | Reading sentences in parallel, positional encoding, Query/Key/Value attention spotlights, and multi-head blocks |
| 9.2 | [Large Language Models and Alignment](09-modern-ai-llms-agents/02-large-language-models-and-alignment.md) | Pre-training, instruction fine-tuning, RLHF alignment, temperature, context windows, reasoning, and hallucinations |
| 9.3 | [Diffusion, Multimodal, and Audio AI](09-modern-ai-llms-agents/03-diffusion-multimodal-and-audio-ai.md) | Sculpting images from noise with diffusion, connecting sight and text (CLIP), and speech/audio AI |
| 9.4 | [Applied AI: RAG, Tools, and Agents](09-modern-ai-llms-agents/04-applied-ai-rag-tools-and-agents.md) | Prompt engineering, open-book AI with RAG, function calling, agent loops, evals, and local quantization |
| 9.5 | [MLOps, AI Safety, and Your Future](09-modern-ai-llms-agents/05-mlops-ai-safety-and-your-future.md) | Running AI reliably in the real world, data drift, fairness, deepfakes, energy use, and your path as a builder |

---

## Ready to Begin?

1. Open **[01 — The Big Map: The 10-Layer Tower of Computing](00-start-here/01-the-big-map.md)** for a 10-minute bird's-eye flight over the entire field.
2. Keep **[portal/index.html](portal/index.html)** open in a browser tab so you can check off chapters and play with interactive sandboxes as you go.
3. Have fun, stay curious, and break things safely in **[labs/](labs/README.md)**!
