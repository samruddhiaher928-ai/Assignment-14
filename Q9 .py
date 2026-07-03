# (Combined - Properties + Operations + Indexing)
# Generate a 6x6 matrix of random numbers using np.random.randn().
# Print its shape, size, and dtype.
# Find the index of the maximum and minimum value.
# Extract the top-left 3x3 submatrix.
# Replace all negative numbers with their absolute value.
# Print the mean of the modified matrix.

# Import the NumPy library
import numpy as np

# Generate a 6x6 matrix with random numbers
arr = np.random.randn(6, 6)

# Print the original matrix
print(arr)

# Print the shape of the matrix
print("Shape:", arr.shape)

# Print the total number of elements
print("Size:", arr.size)

# Print the data type of the elements
print("Data type:", arr.dtype)

# Print the index of the minimum value (flattened array index)
print("Index of Minimum value:", arr.argmin())

# Print the index of the maximum value (flattened array index)
print("Index of Maximum value:", arr.argmax())

# Extract and print the top-left 3x3 submatrix
print("Top-left 3x3 submatrix:")
print(arr[0:3, 0:3])

# Replace all negative numbers with their absolute values
arr = np.abs(arr)

# Print the modified matrix
print("Modified matrix:")
print(arr)

# Print the mean of the modified matrix
print("Mean of modified matrix:", arr.mean())





