# Simple LLM

Building a language model from scratch for learning purposes.

## What This Is

A bottom-up educational journey through neural networks and transformers. Starting with basic math, ending with a working GPT-like model that generates Shakespeare.

## Learning Path

| Phase | Topic | Tools |
|-------|-------|-------|
| 1 | Math Foundations | NumPy |
| 2 | Your First Neuron | NumPy |
| 3 | Multi-layer Networks | NumPy |
| 4 | Character-level LM | NumPy |
| 5 | Transformers | NumPy → PyTorch |

See `docs/plans/2026-02-05-llm-learning-journey.md` for the detailed curriculum.

## Setup

Using [UV](https://github.com/astral-sh/uv) with `pyproject.toml`:

```bash
# Install dependencies (creates .venv automatically)
uv sync

# Activate (macOS/Linux)
source .venv/bin/activate

# For Phase 5 (adds PyTorch)
uv sync --extra phase5
```

## Project Structure

```
simple-llm/
├── src/
│   ├── phase1/    # Vectors, matrices, gradients
│   ├── phase2/    # Single neuron, forward/backward pass
│   ├── phase3/    # Layers, backprop, XOR problem
│   ├── phase4/    # Text encoding, RNN, Shakespeare
│   └── phase5/    # Attention, transformers, mini-GPT
├── data/          # Training data (Shakespeare)
├── notebooks/     # Jupyter notebooks for exploration
├── tests/         # Unit tests
└── docs/plans/    # Learning journey documentation
```

## Running

```bash
# Run tests
python -m pytest tests/

# Run a phase
python -m src.phase1.main
```

## Goals

By the end, you'll be able to:
- Derive backpropagation by hand
- Build a neural network from scratch
- Implement the transformer architecture
- Generate Shakespeare-like text
- Understand what GPT is doing under the hood
