import numpy as np


scores = np.array([
    [7.5, 8.0, 6.5, 9.0],
    [6.0, 7.0, 7.5, 8.0],
    [8.5, 9.0, 8.0, 9.5],
    [5.5, 6.0, 6.5, 7.0],
    [9.0, 8.5, 9.5, 8.0]
])

print("Ma tran diem ban dau:")
print(scores)

mean_col = np.mean(scores, axis=0)
std_col = np.std(scores, axis=0)
z_scores = (scores - mean_col) / std_col

print("\n1. Trung binh tung mon:")
print(mean_col)

print("\n2. Do lech chuan tung mon:")
print(std_col)

print("\n3. Ma tran chuan hoa Z-score:")
print(np.round(z_scores, 2))

print("\n4. Trung binh cac cot sau chuan hoa:")
print(np.mean(z_scores, axis=0))

# Mo rong: chuan hoa ve khoang [0, 1] theo tung mon.
min_col = np.min(scores, axis=0)
max_col = np.max(scores, axis=0)
min_max_scores = (scores - min_col) / (max_col - min_col)

print("\n5. Ma tran chuan hoa Min-Max [0, 1]:")
print(np.round(min_max_scores, 2))
