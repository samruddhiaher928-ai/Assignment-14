# (Matrix Multiplication)
# Create two 3x3 matrices:
# A = np.array([[1,2,3],[4,5,6],[7,8,9]])
# B = np.array([[9,8,7],[6,5,4],[3,2,1]])
# Perform:
# Element-wise multiplication (*)
# Matrix multiplication (@ or np.dot())
# Print both results and explain the difference in comments.

# Import the NumPy library
import numpy as np

# Create the first 3x3 matrix
A = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])

# Create the second 3x3 matrix
B = np.array([[9, 8, 7],
              [6, 5, 4],
              [3, 2, 1]])

# Perform element-wise multiplication
# Each element of A is multiplied by the corresponding element of B
EleMul = A * B
print("Element-wise Multiplication:\n", EleMul)

# Perform matrix multiplication
# Rows of matrix A are multiplied with columns of matrix B
MatMul = A @ B        # You can also use np.dot(A, B)
print("\nMatrix Multiplication:\n", MatMul)

# Difference:
# (*) performs element-wise multiplication.
# (@) or np.dot() performs actual matrix multiplication
# using the row-by-column multiplication rule.

