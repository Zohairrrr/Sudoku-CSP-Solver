# 🧩 Sudoku CSP Solver — AI Lab Module 2

An interactive Sudoku solver built with Python and Tkinter, demonstrating **Constraint Satisfaction Problem (CSP)** techniques. Compare **AC-3 Arc Consistency** against **Backtracking Search** with MRV heuristics — live, with a fully playable GUI.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-lightgrey?style=flat-square)
![No Dependencies](https://img.shields.io/badge/Dependencies-None-green?style=flat-square)

---

## ✨ Features

- **Two CSP Algorithms** — AC-3 Arc Consistency + Backtracking, or pure Backtracking with MRV
- **12 Built-in Puzzles** — 4 Easy, 4 Medium, 4 Hard (all verified valid)
- **Fully Playable** — click cells, type numbers, use arrow keys to navigate
- **Real-time Conflict Detection** — invalid entries highlighted in red instantly
- **Hint System** — reveals the next correct cell from the computed solution
- **Check Mode** — validates your current entries and marks errors
- **Solve Timer** — displays algorithm compute time in milliseconds
- **Zero Dependencies** — Tkinter is built into Python, nothing to install

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher (Tkinter included — no pip needed)

### Run

```bash
python module2.py
```

That's it. No virtual environment, no `requirements.txt`, no setup.

---

## 🎮 Controls

| Input | Action |
|-------|--------|
| **Click** a cell | Select it |
| **1–9** | Fill selected cell |
| **Backspace / Delete / 0** | Clear selected cell |
| **Arrow keys** | Move between cells |

### Panel Buttons

| Button | Action |
|--------|--------|
| `SOLVE` | Run the selected algorithm and fill the solution |
| `HINT` | Reveal the next empty cell's correct value |
| `CHECK` | Validate your entries — errors highlighted in red |
| `RESET` | Restore puzzle to its original state |

---

## 🧠 Algorithms

### AC-3 (Arc Consistency-3)
Enforces arc consistency across all cell pairs before solving. Prunes domains aggressively — each cell's possible values are reduced by eliminating values that have no valid support in neighboring cells. Falls back to backtracking if the puzzle cannot be resolved by constraint propagation alone.

### Backtracking Search
Classic recursive search with two optimizations:
- **MRV (Minimum Remaining Values)** — always picks the cell with the fewest legal values, reducing branching
- **Forward Checking** — after each assignment, propagates constraints to prune neighboring domains immediately

### When to use which

| Puzzle Type | Recommended |
|-------------|-------------|
| Easy / Medium | AC-3 (often solves without backtracking) |
| Hard | Backtracking with MRV (handles deeply constrained puzzles) |
| Comparison | Run both and compare the timer |

---

## 🗂️ Puzzle Library

| Difficulty | Count | Description |
|------------|-------|-------------|
| **Easy** | 4 | High clue density, minimal deduction required |
| **Medium** | 4 | Moderate constraint propagation needed |
| **Hard** | 4 | Sparse clues, deep search required |

All 12 puzzles are verified to have a unique solution.

---

## 🖥️ Cell Color Guide

| Color | Meaning |
|-------|---------|
| Dark background | Given clue (immutable) |
| Blue text | Your input |
| Green text / tint | Hint-revealed cell |
| Blue tint | Solver-filled cell |
| Red text / tint | Conflict detected |
| Highlight band | Same row / column / box as selected cell |

---

## 📁 Project Structure

```
module2.py          # Everything — puzzles, CSP logic, and GUI in one file
```

Internal layout of `module2.py`:

| Section | Description |
|---------|-------------|
| `PUZZLES` | 12 hardcoded puzzle grids (3 difficulties × 4) |
| `NEIGHBORS` | Precomputed neighbor map for all 81 cells |
| `build_domains()` | Initialises value domains from the puzzle state |
| `revise()` | Core AC-3 arc revision step |
| `ac3()` | Full AC-3 propagation loop |
| `propagate()` | Iterative single-value domain propagation |
| `is_consistent()` | Constraint check for a candidate assignment |
| `backtrack()` | MRV backtracking search with forward checking |
| `solve_puzzle()` | Unified entry point — runs selected algorithm |
| `SudokuApp` | Tkinter GUI class (drawing, input, buttons) |

---

## 📊 Typical Performance

| Difficulty | AC-3 | Backtracking |
|------------|------|-------------|
| Easy | < 1 ms | < 1 ms |
| Medium | 1–5 ms | 2–8 ms |
| Hard | 5–30 ms | 10–50 ms |

Times measured on a standard laptop. AC-3's constraint propagation typically explores fewer states on easier puzzles; Backtracking with MRV stays competitive on harder ones.

---

## 🔬 CSP Concepts Demonstrated

- **Constraint propagation** via arc consistency (AC-3)
- **Domain reduction** — eliminating impossible values before search
- **Minimum Remaining Values (MRV)** heuristic for variable ordering
- **Forward checking** to detect failures early during backtracking
- **Conflict detection** for real-time user input validation

---

*Built for AI Lab Module 2 — constraint satisfaction problems, heuristic search, and interactive visualisation.*
