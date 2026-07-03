# (Arithmetic Operations)
# Create two arrays:
# a = np.array([10, 20, 30, 40])
# b = np.array([1, 2, 3, 4])
# Perform and print:
# Addition, Subtraction, Multiplication, Division
# Element-wise power (**)
# Session 14 (AIML) - Assignment Questions 2
# Modulo operation (%)

# Import the NumPy library
import numpy as np

# Create the first array
a = np.array([10, 20, 30, 40])

# Create the second array
b = np.array([1, 2, 3, 4])

# Perform element-wise addition
add = a + b
print("Addition: ", add)

# Perform element-wise subtraction
sub = a - b
print("\nSubtraction: ", sub)

# Perform element-wise multiplication
mul = a * b
print("\nMultiplication: ", mul)

# Perform element-wise division
div = a / b
print("\nDivision: ", div)

# Perform element-wise power (a raised to the power of b)
pow = a ** b
print("\nElement-wise power: ", pow)

# Perform element-wise modulo operation (remainder)
mod = a % b
print("\nModulo operation: ", mod)

