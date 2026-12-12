# The Complete Guide to Theoretical Physics (Ryan's Edition)

Welcome, Ryan! This is a complete, junior-high-friendly, mathematically honest journey through all of theoretical physics — starting from everyday motion and simple algebra, and building step-by-step to Einstein's relativity, quantum mechanics, the Standard Model of particle physics, cosmology, and today's unsolved frontiers.

---

## Quick Start: Two Ways to Read

### Option 1: The Interactive Web Reader & Physics Labs (Recommended!)
1. Open this folder in **Windows File Explorer**.
2. **Double-click `index.html`** — it opens right in Chrome, Edge, or Firefox.
3. **Zero internet required, zero servers, zero setup!** Everything runs 100% offline.

Inside `index.html`, you get:
- **Calm, Anti-Overwhelm Study Controls**: Switch between **Light**, **Sepia**, and **Dark** themes, adjust font size (`A-` / `A+`), and toggle **Focus (Zen) Mode** to hide the sidebar while reading.
- **Progress Tracker**: Check off chapters as you master them (automatically saved in your browser).
- **Styled Study Cards**: Distinct `Math Unlocked` boxes, `Myth vs. Reality` callouts, crisp rendered equations, clean diagrams, and click-to-reveal quiz answers.
- **6 Interactive Physics Labs** you can poke and experiment with live:
  1. **Newton's Cannonball & Orbits** *(Chapter 02)* — Fire projectiles around Earth to explore sub-orbital drops, circular orbits, elliptical orbits, and escape velocity with live energy conservation bars.
  2. **Einstein's Light Clock & Time Dilation** *(Chapter 06)* — Accelerate a spaceship up to `0.99c` and watch its zigzag photon clock slow down while the Lorentz factor grows.
  3. **Spacetime Curvature & Gravitational Lensing** *(Chapter 07)* — Aim light rays past a star or black hole along exact General Relativity null geodesics and watch gravity bend starlight.
  4. **Boltzmann Entropy & Arrow of Time** *(Chapter 08)* — Open a divider wall trapping 120 gas particles and watch entropy $S = k_B \ln \Omega$ climb toward equilibrium in real time.
  5. **Quantum Double-Slit Interference Lab** *(Chapters 09–10)* — Fire single photons/electrons one by one and toggle a which-slit detector ON/OFF to see quantum interference appear and vanish.
  6. **Standard Model Particle Explorer** *(Chapter 13)* — Explore all 17 fundamental particles with exact masses, charges, spins, and forces, then build a Proton, Neutron, and Hydrogen Atom.

---

### Option 2: Read the Markdown Chapters Directly
Every chapter is also saved as a clean, plain-text Markdown file in the `chapters/` folder, numbered in reading order from `00` to `17`:

#### Volume I: Foundations & The Classical World
- `chapters/00-start-here-and-map.md` — Start Here & The Grand Map of Physics
- `chapters/01-math-toolkit.md` — The Math Toolkit (Units, Vectors, Calculus Intuition, Waves, Matrices, Symmetry)
- `chapters/02-newtonian-mechanics.md` — Newtonian Mechanics & Gravity

#### Volume II: Symmetry, Waves & Invisible Fields
- `chapters/03-analytical-mechanics.md` — Analytical Mechanics, Least Action & Noether's Theorem
- `chapters/04-waves-fluids-and-continuum.md` — Waves, Fourier Analysis & Fluid Mechanics
- `chapters/05-electromagnetism.md` — Electromagnetism, Maxwell's Equations & Light

#### Volume III: Spacetime, Gravity & Entropy
- `chapters/06-special-relativity.md` — Special Relativity & Minkowski Spacetime
- `chapters/07-general-relativity.md` — General Relativity, Curved Spacetime & Black Holes
- `chapters/08-thermodynamics-and-stat-mech.md` — Thermodynamics, Statistical Mechanics & The Arrow of Time

#### Volume IV: The Quantum Realm
- `chapters/09-quantum-foundations.md` — Quantum Foundations & The Double-Slit Mystery
- `chapters/10-quantum-machinery.md` — The Schrödinger Equation, Tunneling & Uncertainty
- `chapters/11-entanglement-and-interpretations.md` — Entanglement, Bell's Theorem & Quantum Computing

#### Volume V: Quantum Fields, Particles & Emergence
- `chapters/12-quantum-field-theory.md` — Quantum Field Theory, Antimatter & Renormalization
- `chapters/13-standard-model.md` — The Standard Model of Particle Physics
- `chapters/14-condensed-matter-and-emergence.md` — Condensed Matter, Quasiparticles & Superconductivity

#### Volume VI: The Cosmos, Frontiers & Mastery
- `chapters/15-cosmology.md` — Cosmology, The Big Bang, Dark Matter & Dark Energy
- `chapters/16-quantum-gravity-and-frontiers.md` — Quantum Gravity, Hawking Radiation & Unsolved Mysteries
- `chapters/17-rosetta-stone-glossary-and-roadmap.md` — Equation Rosetta Stone, Glossary, Mastery Quizzes & Real-World Roadmap

---

## Rebuilding the Interactive Bundle (If You Edit Any Chapter)

If you ever edit or add notes to any Markdown file in `chapters/`, simply run:

```bash
python build_reader.py
```

This refreshes `chapters_data.js` automatically so `index.html` immediately displays your updated chapters offline.

---

## Tips for Enjoying Physics Without Getting Overwhelmed

1. **Read slowly and playfully.** One section at a time is plenty.
2. **Pause at every `Test Your Intuition` question** before clicking to reveal the answer — guessing first wires your brain way faster than skimming!
3. **Play with the Interactive Labs** right after reading the matching chapter. Seeing an equation come alive makes it unforgettable.
4. **Never fear an unfamiliar symbol.** Every equation comes with a Symbol Decoder, and Chapter 17 has a full Equation Rosetta Stone & Glossary whenever you want a quick refresher.
