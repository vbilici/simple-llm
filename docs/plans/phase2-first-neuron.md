# Phase 2: Your First Neuron

**Goal**: Understand the atomic unit of neural networks.

## 2.1 The Neuron Model

- Inputs, weights, and bias
- Weighted sum: `z = w1*x1 + w2*x2 + ... + b`
- Activation functions: Why we need non-linearity
- Common activations: Sigmoid, ReLU, Tanh
- **Exercise**: Implement a single neuron class

## 2.2 Forward Pass

- Input flows through the neuron to produce output
- Multiple inputs, single output
- **Exercise**: Feed data through your neuron

## 2.3 Loss Functions

- What is loss? (A number measuring how wrong we are)
- Mean Squared Error (MSE): For regression
- Cross-Entropy: For classification
- Why loss matters: It's what we minimize
- **Exercise**: Implement MSE and cross-entropy loss

## 2.4 Backward Pass (Single Neuron)

- The chain rule: How to propagate gradients backward
- Computing dL/dw (how loss changes with each weight)
- Computing dL/db (how loss changes with bias)
- **Exercise**: Calculate gradients for your neuron by hand, then in code

## 2.5 Gradient Descent

- The update rule: `w = w - learning_rate * gradient`
- Learning rate: How big a step to take
- Training loop: Forward → Loss → Backward → Update → Repeat
- **Exercise**: Train your neuron to learn a simple function (like AND gate)

## Deliverable

`src/phase2/` with Neuron class, loss functions, and training loop
