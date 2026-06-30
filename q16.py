import numpy as np

arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])

# Condition indexing
print(arr[arr > 5])

# Modify conditionally
arr[arr % 2 == 0] = 0
print(arr)