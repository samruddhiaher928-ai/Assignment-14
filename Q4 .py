# Import the NumPy library
import numpy as np
arr = np.arange(1,25)
print("1D array: ",arr)

# Reshape it into (4, 6)
arr1 = arr.reshape(4, 6)
print("\nReshaped Array (4, 6): \n",arr1)

# Reshape it into (3, 8)
arr2 = arr.reshape(3, 8)
print("\nReshaped Array (3, 8): \n",arr2)

# Reshape it into (2, 3, 4) (3D array)
arr3 = arr.reshape(2, 3, 4)
print("\nReshaped Array (2, 3, 4): \n",arr3)







