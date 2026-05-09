"""Q13. Write a NumPy program to create a 5x5 matrix with random integers and calculate row-wise sum,
column-wise sum, transpose, and determinant."""
import numpy as np

matrix = np.random.randint(1, 10, (5,5))

print(matrix)
print("Row Sum: - Q13.NumPy_Matrix_Operations.py:8", matrix.sum(axis=1))
print("Column Sum: - Q13.NumPy_Matrix_Operations.py:9", matrix.sum(axis=0))
print("Transpose:\n - Q13.NumPy_Matrix_Operations.py:10", matrix.T)
print("Determinant: - Q13.NumPy_Matrix_Operations.py:11", np.linalg.det(matrix))

//Output:
[[5 2 3 1 4]
 [7 8 6 9 2]
 [1 4 5 3 7]
 [6 9 8 2 1]
 [3 7 4 5 6]]