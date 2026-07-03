# Import the NumPy library
import numpy as np

# Create array
arr = np.array([[10, 20, 30, 40],
                [50, 60, 70, 80],
                [90, 100, 110, 120]])
print("Original Array:\n", arr)

# Extract the first row
print("First row : ",arr[0])

# Extract the last column
print("Last column: ",arr[:,-1])

# Extract the center 2x2 submatrix
print("Center 2x2 Submatrix: \n",arr[1:3, 1:3])

# Extract all even numbers using boolean indexing
print("Even Number: ",arr[arr % 2 == 0])
