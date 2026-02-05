# Simple LLM Learning Journey

A bottom-up approach to understanding and building a language model from scratch.

## Goals

- **Understand the math**: Linear algebra, calculus, and how they apply to neural networks
- **Build from scratch**: Implement everything in pure NumPy first, no black boxes
- **See it work**: Train a model that generates Shakespeare-like text
- **Graduate to PyTorch**: Rebuild with proper tools once fundamentals are solid

## Approach

- Start with pure Python + NumPy to understand fundamentals
- Progress to PyTorch once concepts are internalized
- Begin with character-level prediction, scale to word-level
- Train on Shakespeare text

## Phases

| Phase | Topic | File |
|-------|-------|------|
| 1 | Math Foundations | [phase1-math-foundations.md](phase1-math-foundations.md) |
| 2 | Your First Neuron | [phase2-first-neuron.md](phase2-first-neuron.md) |
| 3 | Multi-layer Networks | [phase3-multilayer-networks.md](phase3-multilayer-networks.md) |
| 4 | Character-level LM | [phase4-character-lm.md](phase4-character-lm.md) |
| 5 | Transformers | [phase5-transformers.md](phase5-transformers.md) |

## Project Structure

```
simple-llm/
├── CLAUDE.md              # Project context and instructions
├── README.md              # Project overview
├── docs/
│   └── plans/             # Learning journey and notes
├── data/
│   └── shakespeare.txt    # Training data
├── src/
│   ├── phase1/            # Math foundations
│   ├── phase2/            # Single neuron
│   ├── phase3/            # Multi-layer networks
│   ├── phase4/            # Character-level LM
│   └── phase5/            # Transformer
├── notebooks/             # Jupyter notebooks for exploration
└── tests/                 # Unit tests for implementations
```

## Success Criteria

By the end of this journey, you will be able to:

1. **Explain** how matrix multiplication enables neural networks
2. **Derive** backpropagation equations by hand
3. **Implement** a neural network from scratch in NumPy
4. **Train** a model that generates Shakespeare-like text
5. **Build** a transformer architecture and explain each component
6. **Translate** your NumPy code to PyTorch
7. **Understand** what GPT/ChatGPT is doing under the hood

## Resources

### Books
- "Neural Networks and Deep Learning" by Michael Nielsen (free online)
- "Deep Learning" by Goodfellow, Bengio, Courville (the "bible")

### Videos
- 3Blue1Brown: Neural Networks series
- Andrej Karpathy: "Let's build GPT from scratch"

### Code References
- micrograd by Andrej Karpathy (tiny autograd engine)
- minGPT by Andrej Karpathy (minimal GPT implementation)
