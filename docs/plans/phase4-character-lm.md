# Phase 4: Character-level Language Model

**Goal**: Apply neural networks to language. Generate Shakespeare.

## 4.1 Text as Numbers

- Characters to integers (char2idx mapping)
- One-hot encoding: Why and how
- Sequences: Context window of characters
- **Exercise**: Build text encoding/decoding utilities

## 4.2 The Prediction Task

- Given N characters, predict the next one
- Sliding window over text
- Creating training examples from Shakespeare
- **Exercise**: Create a dataset class for character sequences

## 4.3 Adding Context (Simple RNN Concepts)

- The problem: Vanilla networks don't remember
- Hidden state: Carrying information forward
- Simple recurrence: h_t = f(h_{t-1}, x_t)
- **Exercise**: Implement a simple recurrent layer

## 4.4 Training the Language Model

- Softmax: Converting outputs to probabilities
- Cross-entropy loss for next-character prediction
- Sampling from the model: Temperature and randomness
- **Exercise**: Train on Shakespeare, generate text

## 4.5 Analyzing Results

- What patterns did it learn?
- Common failure modes
- The limitations of simple RNNs
- Why we need something better → Transformers

## Deliverable

`src/phase4/` with text processing, RNN, Shakespeare generation
