# Phase 3: Multi-layer Networks

**Goal**: Scale from one neuron to networks that can learn complex patterns.

## 3.1 Layers of Neurons

- A layer: Multiple neurons processing the same input
- Hidden layers: Layers between input and output
- Architecture notation: [input_size, hidden_size, output_size]
- **Exercise**: Implement a Layer class

## 3.2 The Chain Rule at Scale

- Backpropagation: Applying chain rule through multiple layers
- Gradient flow: How errors propagate backward
- Vanishing/exploding gradients: Why depth is hard
- **Exercise**: Derive backprop equations for a 2-layer network by hand

## 3.3 Building a Neural Network

- Network class: Stacking layers together
- Forward pass through all layers
- Backward pass through all layers
- **Exercise**: Implement a NeuralNetwork class

## 3.4 Training on XOR

- Why XOR? It requires a hidden layer (not linearly separable)
- Data preparation
- Training loop with batches
- Visualizing the decision boundary
- **Exercise**: Train your network to solve XOR

## 3.5 Improving Training

- Weight initialization: Why starting values matter
- Batch vs. stochastic gradient descent
- Learning rate tuning
- Recognizing overfitting
- **Exercise**: Experiment with different hyperparameters

## Deliverable

`src/phase3/` with Layer, NeuralNetwork classes, XOR training
