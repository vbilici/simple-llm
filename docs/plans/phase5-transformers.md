# Phase 5: Transformer Architecture

**Goal**: Understand and build the architecture behind modern LLMs.

## 5.1 The Attention Insight

- Why RNNs struggle with long sequences
- Attention: "Look at everything at once"
- Query, Key, Value: The QKV framework
- **Exercise**: Implement basic attention by hand

## 5.2 Self-Attention

- Each position attends to all positions
- Attention scores and weights
- Scaled dot-product attention
- **Exercise**: Implement self-attention layer

## 5.3 Multi-Head Attention

- Why multiple heads? Different types of relationships
- Splitting and concatenating
- **Exercise**: Implement multi-head attention

## 5.4 The Transformer Block

- Attention + Feed-forward
- Residual connections: Why skip connections help
- Layer normalization
- **Exercise**: Implement a transformer block

## 5.5 Positional Encoding

- The problem: Attention has no sense of order
- Sinusoidal encodings
- Learned position embeddings
- **Exercise**: Implement positional encoding

## 5.6 Mini-GPT in NumPy

- Putting it all together
- Decoder-only architecture (like GPT)
- Training on Shakespeare
- **Exercise**: Build and train mini-GPT

## 5.7 Graduating to PyTorch

- Reimplementing in PyTorch
- Using autograd instead of manual backprop
- Leveraging GPU acceleration
- Training a larger model
- **Exercise**: Port your NumPy implementation to PyTorch

## 5.8 Scaling Up

- Larger context windows
- More layers and heads
- Better text generation
- Understanding what you built vs. ChatGPT

## Deliverable

`src/phase5/` with Transformer components, mini-GPT in NumPy and PyTorch
