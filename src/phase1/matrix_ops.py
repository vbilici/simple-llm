import numpy as np

def dot_product(a: np.ndarray, b: np.ndarray) -> float:
      """Compute dot product of two vectors without using np.dot."""
      # Implement using only basic operations (multiply + sum)
      return np.sum(a * b)

def matrix_multiply(a: np.ndarray, b: np.ndarray) -> np.ndarray:
      """Multiply two matrices A and B without using np.dot."""
      # Implement using only basic operations (multiply + sum)
      rows = a.shape[0]
      cols = b.shape[1]
      result = np.zeros((rows, cols))

      for i in range(rows):
            for j in range(cols):
                  result[i, j] = dot_product(a[i, :], b[:, j])
      return result
