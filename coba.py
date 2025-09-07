import numpy as np

print("test")
# Create two matrices
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

# Matrix addition
add_result = A + B
print("Addition:\n", add_result)

# Matrix multiplication
mul_result = np.dot(A, B)
print("Multiplication:\n", mul_result)

# Matrix transpose
transpose_A = A.T
print("Transpose of A:\n", transpose_A)

# Matrix determinant
det_A = np.linalg.det(A)
print("Determinant of A:", det_A)
print("this is a test")


# Matrix inverse
inv_A = np.linalg.inv(A)
print("Inverse of A:\n", inv_A)