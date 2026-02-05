# Phase 1: Math Foundations

**Goal**: Build intuition for the math that powers neural networks.

## 1.1 Vectors and Matrices

- What is a vector? (A list of numbers representing something)
- What is a matrix? (A grid of numbers, a transformation)
- Why they matter: All data in neural networks is vectors/matrices
- **Exercise**: Represent a word as a vector, an image as a matrix

## 1.2 Matrix Multiplication

- The dot product: How two vectors combine into a single number
- Matrix multiplication: Applying transformations
- Why this is THE core operation: Every neural network layer is a matrix multiply
- **Exercise**: Implement matrix multiplication in pure Python, then NumPy

## 1.3 Derivatives and Gradients

- What is a derivative? (How much output changes when input changes)
- Partial derivatives: When you have multiple inputs
- The gradient: A vector of all partial derivatives
- Why this matters: Gradients tell us how to improve
- **Exercise**: Calculate gradients by hand for simple functions

## 1.4 NumPy Fundamentals

- Creating arrays and matrices
- Broadcasting (how NumPy handles different shapes)
- Vectorized operations (why loops are slow)
- **Exercise**: Reimplement earlier exercises using NumPy efficiently

## Deliverable

`src/phase1/` with math utility functions and exercises
