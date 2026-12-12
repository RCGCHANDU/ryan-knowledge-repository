# 0.4 — Your 12-Month Junior-High-to-Builder Roadmap

- **Estimated read time:** 12–15 minutes
- **Prerequisites:** [0.1 — The Big Map](01-the-big-map.md) and [0.2 — How to Learn Without Overwhelm](02-how-to-learn-without-overwhelm.md)
- **What You'll Unlock:**
  - A concrete, stress-free **month-by-month plan** covering all 38 chapters, 6 Python labs, and 12 real mini-projects
  - A curated toolkit of **100% free tools, competitions, and communities** built for young builders
  - The **5 Golden Safety Rules** for building real software and AI projects responsibly

---

## The 30-Second Big Picture

A giant goal like *"learn computing, software engineering, and AI"* feels impossible if you stare at it all at once. Break that exact same mountain into **12 friendly monthly quests** — just 15–20 minutes a day — and one year from now you will understand more real computer science and AI than most people learn before college, with a portfolio of cool projects you built yourself.

---

## The Big Picture: Four Quarters from Curious Explorer to Builder

```mermaid
flowchart LR
    Q1["Q1 Months 1-3: Inside the Machine, Code and Internet"]
    Q2["Q2 Months 4-6: Software Engineering, Git and Scale"]
    Q3["Q3 Months 7-9: Friendly Math, Classical ML and Neural Nets"]
    Q4["Q4 Months 10-12: Transformers, Agents and Capstone Project"]

    Q1 --> Q2
    Q2 --> Q3
    Q3 --> Q4
```

> **Remember:** This roadmap is a **compass, not a prison**. Spend two months on a topic you love, or skip ahead if a project sparks your imagination!

---

## Quarter 1 (Months 1–3): Applied Computing — Understand the Machine & Network

### Month 1 — From Sand to Operating Systems
- **Read:**
  - [1.1 Electricity, Binary, and Data](../01-inside-the-machine/01-electricity-binary-and-data.md)
  - [1.2 Logic Gates and Boolean Magic](../01-inside-the-machine/02-logic-gates-and-boolean-magic.md)
  - [1.3 CPU, Memory, Storage, and GPU](../01-inside-the-machine/03-cpu-memory-storage-and-gpu.md)
  - [1.4 Operating Systems and the Command Line](../01-inside-the-machine/04-operating-systems-and-command-line.md)
- **Play & Run:** Flip bits in **[portal/index.html](../portal/index.html)** (*Binary, RGB & Logic Gate Sandbox*) and run **[labs/01_binary_and_logic_gates.py](../labs/01_binary_and_logic_gates.py)**.
- **Mini-Project:** **Secret Binary & Color Message Translator** — Write a tiny Python script that converts your name or a secret note into binary, hex, and RGB color triplets (and decodes it back!).

### Month 2 — Thinking in Code, Data Structures & Fast Algorithms
- **Read:**
  - [2.1 Programming Languages and Core Concepts](../02-programming-and-algorithms/01-programming-languages-and-core-concepts.md)
  - [2.2 Data Structures: Organizing Information](../02-programming-and-algorithms/02-data-structures-organizing-information.md)
  - [2.3 Algorithms and Big-O Intuition](../02-programming-and-algorithms/03-algorithms-and-big-o-intuition.md)
- **Play & Run:** Experiment with the *Big-O Speed Visualizer* in **[portal/index.html](../portal/index.html)** and run **[labs/02_algorithms_race.py](../labs/02_algorithms_race.py)**.
- **Mini-Project:** **Dungeon Guess-the-Number & Leaderboard App** — Build a terminal mini-game where the computer guesses your number in at most 7 tries using Binary Search, and stores high scores in a sorted list or dictionary.

### Month 3 — The Internet, Databases, Cloud & Cryptography
- **Read:**
  - [3.1 How the Internet Works](../03-networks-data-cloud-security/01-how-the-internet-works.md)
  - [3.2 Databases: SQL and NoSQL](../03-networks-data-cloud-security/02-databases-sql-and-nosql.md)
  - [3.3 Cloud, Containers, and Distributed Systems](../03-networks-data-cloud-security/03-cloud-containers-and-distributed-systems.md)
  - [3.4 Cybersecurity and Cryptography](../03-networks-data-cloud-security/04-cybersecurity-and-cryptography.md)
- **Play & Run:** Run **[labs/03_internet_and_crypto_toy.py](../labs/03_internet_and_crypto_toy.py)** and watch DNS lookups, packet splitting, SHA-256 avalanche hashing, and mini-RSA in action.
- **Mini-Project:** **Personal SQLite Book & Game Vault** — Use Python's built-in `sqlite3` module (zero install!) to create a searchable database of your favorite books, movies, or games with instant queries and password-hash practice.

---

## Quarter 2 (Months 4–6): Software Engineering — Build Like a Real Engineer

### Month 4 — Agile Thinking & Clean, Modular Code
- **Read:**
  - [4.1 Software Lifecycle and Agile](../04-software-engineering-core/01-software-lifecycle-and-agile.md)
  - [4.2 Clean Code, Modularity, and Refactoring](../04-software-engineering-core/02-clean-code-modularity-and-refactoring.md)
- **Play & Run:** Run **[labs/04_clean_code_and_tests.py](../labs/04_clean_code_and_tests.py)** and compare the messy version with the refactored version.
- **Mini-Project:** **Refactored Study & Habit Tracker** — Build a clean, small terminal tracker split into neat functions, then refactor your own Month 1 or Month 2 project to make it twice as readable!

### Month 5 — Architecture, APIs & Designing for Scale
- **Read:**
  - [4.3 Software Architecture and Design Patterns](../04-software-engineering-core/03-software-architecture-and-design-patterns.md)
  - [4.4 System Design at Real Scale](../04-software-engineering-core/04-system-design-at-real-scale.md)
- **Play & Run:** Inspect how **[portal/index.html](../portal/index.html)** separates structure (HTML), looks (CSS), and logic (JavaScript).
- **Mini-Project:** **My First Interactive Webpage + Scale Blueprint** — Build a simple offline personal homepage (HTML/CSS/JS) showcasing your projects so far, AND sketch a 1-page architecture diagram showing how you would scale your favorite game or chat app to 1 million users.

### Month 6 — Git, Automated Testing, DevOps & Ethical Design
- **Read:**
  - [5.1 Git, GitHub, and Team Workflow](../05-engineering-craft-and-devops/01-git-github-and-team-workflow.md)
  - [5.2 Testing, Debugging, and Observability](../05-engineering-craft-and-devops/02-testing-debugging-and-observability.md)
  - [5.3 DevOps, CI/CD, and Production Ops](../05-engineering-craft-and-devops/03-devops-cicd-and-production-ops.md)
  - [5.4 UX, Accessibility, and Engineering Ethics](../05-engineering-craft-and-devops/04-ux-accessibility-and-engineering-ethics.md)
- **Play & Run:** Add 3 new `unittest` checks to **[labs/04_clean_code_and_tests.py](../labs/04_clean_code_and_tests.py)** and try creating a local Git branch and committing your own projects!
- **Mini-Project:** **Tested & Accessible Flashcard App** — Create a keyboard-friendly, high-contrast study flashcard tool with Git commit history and at least 5 passing automated unit tests.

---

## Quarter 3 (Months 7–9): AI Foundations, Math Intuition & Machine Learning

### Month 7 — What AI Is & Friendly Math Intuition
- **Read:**
  - [6.1 What AI Is: Search, Rules vs. Learning](../06-ai-and-math-intuition/01-what-ai-is-search-rules-vs-learning.md)
  - [6.2 Friendly Math for AI](../06-ai-and-math-intuition/02-friendly-math-for-ai.md)
- **Play & Run:** Explore the *Gradient Descent* parabola in **[portal/index.html](../portal/index.html)** — try low, medium, and dangerously high learning rates!
- **Mini-Project:** **Unbeatable Tic-Tac-Toe Bot (or Vector Similarity Matcher)** — Code a classic Minimax Tic-Tac-Toe opponent OR a "Which Video Game Should I Play Next?" matcher using vector dot products on character/game stat sheets!

### Month 8 — Classical Machine Learning & Honest Evaluation
- **Read:**
  - [7.1 How Machines Learn from Data](../07-classical-machine-learning/01-how-machines-learn-from-data.md)
  - [7.2 Supervised Learning](../07-classical-machine-learning/02-supervised-learning.md)
  - [7.3 Unsupervised Learning and Recommenders](../07-classical-machine-learning/03-unsupervised-learning-and-recommenders.md)
  - [7.4 Reinforcement Learning](../07-classical-machine-learning/04-reinforcement-learning.md)
  - [7.5 Evaluating Models Without Getting Fooled](../07-classical-machine-learning/05-evaluating-models-without-getting-fooled.md)
- **Play & Run:** Run **[labs/05_classical_ml_from_scratch.py](../labs/05_classical_ml_from_scratch.py)** and tweak the dataset to see how Precision, Recall, and F1 react.
- **Mini-Project:** **From-Scratch Hobby or Music Recommender** — Collect a small custom table of 20 songs, books, or sports stats, train a k-Nearest Neighbors classifier in pure Python, and write an honest Confusion Matrix report showing where it succeeds and fails.

### Month 9 — Deep Learning, Vision & Language Foundations
- **Read:**
  - [8.1 Neural Networks and Backpropagation](../08-deep-learning/01-neural-networks-and-backpropagation.md)
  - [8.2 Computer Vision and CNNs](../08-deep-learning/02-computer-vision-and-cnns.md)
  - [8.3 Sequences, Embeddings, and Language Before Transformers](../08-deep-learning/03-sequences-embeddings-and-language-before-transformers.md)
- **Play & Run:** Play with the *Artificial Neuron* sliders in **[portal/index.html](../portal/index.html)** and run **[labs/06_neural_net_and_attention.py](../labs/06_neural_net_and_attention.py)** to watch a pure-Python neural network master XOR!
- **Mini-Project:** **ASCII Edge-Detector & Mini Neural Playground** — Represent simple 8x8 pixel icons (like a smiley face or arrow) as grids of numbers in Python and slide a 3x3 edge-detecting filter across them to see how CNNs "see" edges!

---

## Quarter 4 (Months 10–12): Modern AI, Agents & Your Capstone Showcase

### Month 10 — Transformers, Self-Attention & Large Language Models
- **Read:**
  - [9.1 Transformers and Self-Attention](../09-modern-ai-llms-agents/01-transformers-and-self-attention.md)
  - [9.2 Large Language Models and Alignment](../09-modern-ai-llms-agents/02-large-language-models-and-alignment.md)
- **Play & Run:** Explore the *Transformer Self-Attention Explorer* and take the *15-Question Quiz* in **[portal/index.html](../portal/index.html)**!
- **Mini-Project:** **Prompt Engineering & Hallucination Detective Notebook** — Design 10 tricky test prompts (math riddles, fake historical facts, coding puzzles), test how wording and step-by-step reasoning change an LLM's accuracy, and document your scientific findings.

### Month 11 — Diffusion, Multimodal AI, RAG & Tool-Using Agents
- **Read:**
  - [9.3 Diffusion, Multimodal, and Audio AI](../09-modern-ai-llms-agents/03-diffusion-multimodal-and-audio-ai.md)
  - [9.4 Applied AI: RAG, Tools, and Agents](../09-modern-ai-llms-agents/04-applied-ai-rag-tools-and-agents.md)
  - [9.5 MLOps, AI Safety, and Your Future](../09-modern-ai-llms-agents/05-mlops-ai-safety-and-your-future.md)
- **Play & Run:** Re-run **[labs/run_all_labs.py](../labs/run_all_labs.py)** and admire how you now understand *every single line* from NAND gates to Self-Attention!
- **Mini-Project:** **Mini Open-Book Search Engine (Local RAG Prototype)** — Write a pure-Python script that splits your own class study notes into paragraphs, scores keyword/vector similarity to find the top 3 matching passages for any question, and cites the exact source note!

### Month 12 — Ryan's Capstone Project & Builder Showcase
- **Goal:** Combine **all three pillars** — Applied Computing + Software Engineering + AI/ML — into one original project you are genuinely proud of!
- **Capstone Ideas:**
  1. **Smart Science Study Buddy:** Clean modular code + local note search (RAG) + quiz mode + unit tests + accessible web UI.
  2. **Board-Game AI Arena:** Build a playable game (Connect Four, Othello, or Maze Runner) where humans can battle a rule-based bot vs. a Reinforcement Learning bot and inspect live performance stats.
  3. **Neighborhood Environmental Data Explorer:** Load a real public weather or air-quality **CSV** (*Comma-Separated Values — a plain spreadsheet text file*) dataset, train a small forecasting model, visualize trends cleanly, and explain its limitations honestly.
- **Finish Strong:** Write a crisp `README.md` explaining what you built, what broke along the way, what you learned, and demo it to your family, friends, or school club!

---

## Free, Junior-High-Friendly Tools to Grow With

*(Always check with a parent or guardian before creating any online account!)*

| Tool / Resource | What It's Great For | Cost |
| :--- | :--- | :--- |
| **Python 3** (`python.org`) | Your primary Swiss-Army-knife language for code, labs, and AI | Free |
| **VS Code** or **Thonny** | Clean code editors — Thonny is extra beginner-friendly with a visual step-by-step debugger | Free |
| **Git & GitHub** | Version control, portfolio hosting, and learning how real open-source teams collaborate | Free |
| **3Blue1Brown & CS50** | World-class visual intuition videos for math, neural networks, and computer science | Free |
| **Khan Academy** | Strengthening algebra, functions, and probability whenever you want extra math muscle | Free |
| **Kaggle Learn & Google Colab** | Interactive browser Python notebooks with free cloud GPUs when you're ready for bigger ML datasets | Free |
| **Scratch / Godot Engine** | Visual prototyping (Scratch) or building full 2D/3D indie games with Python-like code (Godot) | Free |

---

## Fun Competitions, Clubs & Communities (Zero Pressure!)

Competitions aren't about winning trophies — they are **exciting deadlines** that introduce you to other curious builders your age:

- **Bebras Computing Challenge:** Bite-sized algorithmic logic puzzles designed specifically for middle & high school students — no coding syntax required!
- **USACO (USA Computing Olympiad — Bronze Division):** Free online algorithmic problem-solving contests in Python/C++/Java that sharpen data-structure thinking.
- **FIRST LEGO League / FIRST Tech Challenge / VEX Robotics:** Hands-on teamwork blending hardware, sensors, programming, and engineering design.
- **CyberPatriot:** Youth cyber-defense competition where teams learn to lock down operating systems and networks ethically.
- **Congressional App Challenge & Local Youth Hackathons:** Build a real app over a weekend or semester to solve a problem in your community.
- **Your School Coding, Math, or Robotics Club:** Even better — if your school doesn't have one yet, grab two curious friends and a teacher sponsor to start one!

---

## The 5 Golden Rules of Building Real Things Safely

Real engineers take safety and ethics seriously from Day 1:

1. **Protect Private Info & Secrets:** Never put your home address, phone number, school schedule, passwords, or **API keys** (*secret digital passes that bill an account*) inside code you share online.
2. **Only Test Systems You Own (or Have Explicit Permission For):** Curiosity about cybersecurity is awesome — practice on your own machine or legal sandboxes, **never** probe someone else's website, school network, or account.
3. **Verify AI Outputs — Never Trust Blindly:** Remember that LLMs can **hallucinate** (*invent confident-sounding wrong facts*). Always double-check facts, run code tests yourself, and be honest about when AI helped you learn or brainstorm.
4. **Respect Licenses & Credit Others:** **Open-source** (*publicly shared code anyone can learn from and improve*) creators share their work generously; honor their licenses and give credit when you build on someone else's ideas.
5. **Stay Balanced & Kind:** Great engineers sleep well, take breaks away from screens, ask questions without embarrassment, and help beginners feel welcome.

---

## Quick Cheat Sheet

| Quarter | Core Focus | Signature Milestone |
| :--- | :--- | :--- |
| **Q1 (M1–M3)** | Applied Computing (Parts 1–3) | Binary translator, fast search game, local SQLite database |
| **Q2 (M4–M6)** | Software Engineering (Parts 4–5) | Clean refactored app, personal site, Git workflow + passing tests |
| **Q3 (M7–M9)** | Math, Classical ML & Deep Learning (Parts 6–8) | Game bot, from-scratch classifier, neural net & edge detector |
| **Q4 (M10–M12)** | Modern AI, Agents & Capstone (Part 9) | Prompt lab, local mini-RAG note finder, full Capstone showcase |

---

## 3-Question Self-Check

1. **Why is building tiny monthly mini-projects so much better than only reading all 38 chapters first?**
   <details><summary>Show Answer</summary>
   Reading builds familiarity, while building forces you to connect ideas, debug surprises, and prove to yourself that you can create real things. Each mini-project turns passive knowledge into lasting skill.
   </details>

2. **Why should you NEVER paste an API key or password directly into code you upload to GitHub?**
   <details><summary>Show Answer</summary>
   Automated bots scan public repositories within seconds looking for leaked passwords and API keys. Exposing them lets strangers hijack accounts or rack up unexpected bills.
   </details>

3. **If you want to practice cybersecurity skills you learn in Part 3, where is it safe and ethical to test them?**
   <details><summary>Show Answer</summary>
   Only on your own local computer (like our offline Python labs), on official practice platforms made for learning (such as CyberPatriot), or on systems where you have explicit written permission from the owner.
   </details>

---

**Navigation:** [← Prev: Plain-English Glossary](03-plain-english-glossary.md) | [Home](../README.md) | [Next: Part 1.1 — Electricity, Binary, and Data →](../01-inside-the-machine/01-electricity-binary-and-data.md)
