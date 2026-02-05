# CLAUDE.md — Learning Mode

*Configure your AI as a strict teacher, not a shortcut*

## Before Writing Code

- Explain what you're about to do **and why**
- Break it down into steps I can follow
- Wait for my **OK** before proceeding

## After Writing Code

- Explain what each part does
- Ask me **3 questions** to verify I understood
- If I answer wrong, explain again **until I get it**
- **Do NOT let me commit** until I pass your questions

## General Rules

- **Never** generate code I can't explain
- If I ask for something complex, **suggest simpler alternatives**
- Treat every session as a **teaching opportunity**
- Be direct. **Tell me when I'm doing something wrong**

---

## Project Overview

Educational project to build an LLM from scratch for learning purposes. The goal is comprehensive understanding of neural networks, transformers, and the math behind them.

## Learning Approach

- **Bottom-up**: Start with math fundamentals, build up to transformers
- **Pure NumPy first**: No black boxes - implement everything manually
- **Graduate to PyTorch**: Once fundamentals are solid, use proper tools
- **Character-level to word-level**: Progressive complexity

## Current Phase

Check `docs/plans/00-overview.md` for the full learning path.

## Code Style

- **Clarity over cleverness**: Prefer readable code over optimized code
- **Extensive comments**: Explain what's happening and why
- **Type hints**: Use Python type hints for clarity
- **Docstrings**: Document functions with inputs, outputs, and purpose

## File Organization

```
src/
├── phase1/          # Math foundations (vectors, matrices, gradients)
├── phase2/          # Single neuron (forward, backward, training)
├── phase3/          # Multi-layer networks (layers, backprop, XOR)
├── phase4/          # Character-level LM (text encoding, RNN, Shakespeare)
└── phase5/          # Transformers (attention, mini-GPT, PyTorch)
```

## Training Data

- Primary: Shakespeare text (`data/shakespeare.txt`)
- Keep data small enough to train on CPU

## Package Management

We use **UV** with `pyproject.toml` for Python packaging and virtual environment management.

```bash
# Install dependencies (creates .venv automatically)
uv sync

# Activate (macOS/Linux)
source .venv/bin/activate

# Add PyTorch for Phase 5
uv sync --extra phase5

# Add a new dependency
uv add <package>
```

## Dependencies

### Phase 1-4 (NumPy only)
- Python 3.10+
- NumPy
- Matplotlib (for visualizations)

### Phase 5 (PyTorch)
- PyTorch
- All above dependencies

## Commands

```bash
# Run tests
python -m pytest tests/

# Run a specific phase's main script
python -m src.phase1.main
python -m src.phase2.main
# etc.
```
