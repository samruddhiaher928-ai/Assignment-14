# Import the NumPy library
import numpy as np

arr = np.random.randint(20,81,(4,5))
print("Array: \n",arr)

# Minimum and maximum value
print("Minimum value: ",arr.min())
print("Maximum value: ",arr.max())

# Sum of all elements
print("Sum: ",arr.sum())

# Mean and Standard Deviation
print(f"Mean : {arr.mean()} \nStandard deviation : {arr.std()}")

# Sum of each row
row_sum = np.sum(arr, axis=1)
print("Sum of each row:",row_sum)

# Sum of each column
column_sum = np.sum(arr, axis=0)
print("Sum of each column:",column_sum)









