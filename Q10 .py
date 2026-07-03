# Import the NumPy library
import numpy as np

# Generate a 2D array of shape (10 students × 5 subjects)
# with random marks between 30 and 100
marks = np.random.randint(30, 101, (10, 5))

# Print the marks of all students
print("Student Marks:\n", marks)

# Calculate the total marks of each student (row-wise)
total_marks = np.sum(marks, axis=1)
print("\nTotal Marks:", total_marks)

# Calculate the average marks of each student
average = np.mean(marks, axis=1)
print("\nAverage Marks:", average)

# Print the highest mark in the class
print("\nHighest Marks:", marks.max())

# Print the lowest mark in the class
print("Lowest Marks:", marks.min())

# Print the overall class mean and standard deviation
print("\nOverall Class Statistics:")
print("Mean:", marks.mean())
print("Standard Deviation:", marks.std())
# Sort the indices of total marks
top3 = np.argsort(total_marks)

# Take the last 3 indices
top3 = top3[-3:]

# Reverse to get highest first
top3 = top3[::-1]

print("Top 3 Students:", top3)
print("Marks of Top 3 Students:")
print(marks[top3])







