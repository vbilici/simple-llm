import numpy as np

def char_to_onehot(char: str) -> np.ndarray:
      """Convert a lowercase letter to a one-hot vector of length 26."""
      vector = np.zeros(26)
      vector[ord(char) - ord('a')] = 1
      return vector

def onehot_to_char(vector: np.ndarray) -> str:
      """Convert a one-hot vector back to a character."""
      np_index = np.argmax(vector)
      return chr(np_index + ord('a'))

def word_to_matrix(word: str) -> np.ndarray:
      """Convert a word to a matrix where each row is a one-hot vector."""
      return np.array([char_to_onehot(char) for char in word])
