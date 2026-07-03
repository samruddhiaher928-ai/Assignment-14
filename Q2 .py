# Import the NumPy library
import numpy as np

# create a 1D array of 20 random numbers between 1 and 50
arr = np.random.randint(1,51,20)
print("1D array: \n",arr)

# Minimum value and its index
print("Minimum value and its index: ",arr.argmin())

# Maximum value and its index 
print("Maximum value and its index: ",arr.argmax())

# Sum of all elements
print("Sum of all elements: ",arr.sum())

# Mean and Standard Deviation
print("Mean: ",arr.mean())
print("Sandard deviation: ",arr.std())
