"""Q30. Write a NumPy program to create two matrices and perform addition, subtraction, multiplication, and
inverse operations."""
import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Addition:
", A + B)
print("Subtraction:
", A - B)
print("Multiplication:
", A.dot(B))
print("Inverse of A:
", np.linalg.inv(A))

//Output:
Addition:
 [[ 6  8]
 [10 12]]
Subtraction:
 [[-4 -4]
 [-4 -4]]
Multiplication:
 [[19 22]
 [43 50]]
Inverse of A:
 [[-2.   1. ]
 [ 1.5 -0.5]]