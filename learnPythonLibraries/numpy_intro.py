import numpy as np

print("--- NumPy Introduction ---")

# 1. Creating NumPy Arrays
print("\n1. Creating a 1D array (vector):")
arr1d = np.array([1, 2, 3, 4, 5])
print(arr1d)
print(f"Shape: {arr1d.shape}, Dimension: {arr1d.ndim}, Data Type: {arr1d.dtype}")

print("\n2. Creating a 2D array (matrix):")
arr2d = np.array([[10, 20, 30], [40, 50, 60]])
print(arr2d)
print(f"Shape: {arr2d.shape}, Dimension: {arr2d.ndim}, Data Type: {arr2d.dtype}")

# 3. Special Array Creation Functions
print("\n3. Array of zeros (3x4):")
print(np.zeros((3, 4)))

print("\n4. Array of ones (2x2):")
print(np.ones((2, 2)))

print("\n5. Array with a range of numbers (np.arange):")
print(np.arange(10)) # 0 to 9

print("\n6. Array with linearly spaced numbers (np.linspace):")
print(np.linspace(0, 1, 5)) # 5 numbers from 0 to 1, inclusive

# 4. Basic Array Operations (Element-wise)
print("\n7. Element-wise addition (arr1d + 10):")
print(arr1d + 10)

print("\n8. Element-wise multiplication (arr1d * 2):")
print(arr1d * 2)

print("\n9. Element-wise operations between two arrays (arr1d + arr1d):")
print(arr1d + arr1d)

# 5. Aggregation Functions
print("\n10. Sum of all elements in arr1d:")
print(np.sum(arr1d))

print("\n11. Mean of elements in arr1d:")
print(np.mean(arr1d))

print("\n12. Max value in arr2d:")
print(np.max(arr2d))

print("\n13. Sum along an axis (sum of columns in arr2d): np.sum(arr2d, axis=0)")
print(np.sum(arr2d, axis=0))

print("\n14. Sum along an axis (sum of rows in arr2d): np.sum(arr2d, axis=1)")
print(np.sum(arr2d, axis=1))

# 6. Random Number Generation (used heavily in our data scripts)
print("\n15. Generating 3 random integers between 1 and 100 (np.random.randint):")
print(np.random.randint(1, 101, 3))

print("\n16. Generating 4 random floats between 0 and 1 (np.random.rand):")
print(np.random.rand(4))

print("\n17. Generating 2 random floats from a normal distribution (np.random.randn):")
print(np.random.randn(2))

# 7. Reshaping Arrays
print("\n18. Reshaping arr1d (from 1D to 5x1 2D array):")
print(arr1d.reshape(5, 1))

print("\n19. Reshaping arr2d (from 2x3 to 3x2 2D array):")
print(arr2d.reshape(3, 2))

# --- New Enriched Examples ---

# 20. Indexing and Slicing
print("\n20. Indexing and Slicing:")
my_array = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90])
print(f"Original array: {my_array}")
print(f"Element at index 2: {my_array[2]}") # 3rd element
print(f"Elements from index 3 to 6 (exclusive): {my_array[3:6]}") # [40 50 60]
print(f"Every other element: {my_array[::2]}") # [10 30 50 70 90]

matrix_slice = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"\nOriginal matrix:\n{matrix_slice}")
print(f"First row: {matrix_slice[0, :]}") # [1 2 3]
print(f"Second column: {matrix_slice[:, 1]}") # [2 5 8]
print(f"Sub-matrix (top-right 2x2):\n{matrix_slice[:2, 1:]}") # [[2 3]\n                                #  [5 6]]

# 21. Broadcasting
print("\n21. Broadcasting (adding a 1D array to a 2D array):")
matrix_b = np.array([[1, 2, 3], [4, 5, 6]])
vector_b = np.array([10, 20, 30])
print(f"Matrix:\n{matrix_b}")
print(f"Vector: {vector_b}")
print(f"Result (Matrix + Vector):\n{matrix_b + vector_b}") # Vector is 'stretched' to match matrix dimensions

# 22. Conditional Selection (Boolean Indexing)
print("\n22. Conditional Selection (select elements > 50):")
large_array = np.array([10, 60, 30, 80, 20, 90, 40, 70, 50])
print(f"Original array: {large_array}")
print(f"Elements > 50: {large_array[large_array > 50]}") # [60 80 90 70]

# 23. Basic Linear Algebra (Dot Product)
print("\n23. Basic Linear Algebra (Dot Product):")
matrix_a = np.array([[1, 2], [3, 4]])
matrix_b_dot = np.array([[5, 6], [7, 8]])
print(f"Matrix A:\n{matrix_a}")
print(f"Matrix B:\n{matrix_b_dot}")
print(f"Dot Product (A @ B):\n{matrix_a @ matrix_b_dot}")
print(f"Dot Product (np.dot(A, B)):\n{np.dot(matrix_a, matrix_b_dot)}")