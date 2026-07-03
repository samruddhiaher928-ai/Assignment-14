# Import the NumPy library
import numpy as np

# Create a 5x5 array with random integers between 1 and 100
arr = np.random.randint(1, 101, (5, 5))

# Print the original array
print("Array:\n", arr)

# Extract and print the diagonal elements of the array
diagonal = np.diag(arr)
print("\nDiagonal elements:", diagonal)

# Print all elements greater than 50 using boolean indexing
print("\nElements Greater Than 50:")
print(arr[arr > 50])

# Replace all elements less than 30 with 0
arr[arr < 30] = 0

# Print the modified array after replacement
print("\nModified Array:")
print(arr)









