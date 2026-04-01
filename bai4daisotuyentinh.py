import numpy as np


A = np.array([
    [2, 1],
    [1, 3]
])

B = np.array([
    [4, 2],
    [1, 5]
])

print("Ma tran A:")
print(A)

print("\nMa tran B:")
print(B)

print("\n1. A + B =")
print(A + B)

print("\n2. A - B =")
print(A - B)

print("\n3. A @ B =")
print(A @ B)

det_A = np.linalg.det(A)
inv_A = np.linalg.inv(A)

print("\n4. det(A) =")
print(det_A)

print("\n5. A^-1 =")
print(inv_A)

b = np.array([5, 7])
solution = np.linalg.solve(A, b)

print("\n6. Nghiem he phuong trinh:")
print(solution)

# Mo rong: kiem tra lai nghiem bang cach thay vao he.
check = A @ solution
print("\nKiem tra A @ nghiem =")
print(check)
print("Vector ve phai b =")
print(b)

if np.isclose(det_A, 0):
    print("\nMa tran A khong kha nghich vi dinh thuc bang 0.")
else:
    print("\nMa tran A kha nghich vi dinh thuc khac 0.")
