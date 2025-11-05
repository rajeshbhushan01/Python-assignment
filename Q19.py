""" Q19. Write a program to create a NumPy 2D array, compute row-wise and columnwise sums, and convert it to a Pandas DataFrame for further processing (e.g., normalization)."""

import numpy as np
import pandas as pd

A = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]], dtype=float)

row_sums = A.sum(axis=1)  
col_sums = A.sum(axis=0)   

print("Row-wise sums   :", row_sums)
print("Column-wise sums:", col_sums)

df = pd.DataFrame(A, columns=['c1', 'c2', 'c3'])
print("\nOriginal DataFrame:\n", df)


df_norm = (df - df.min()) / (df.max() - df.min())
print("\nMin–Max Normalized DataFrame:\n", df_norm)

