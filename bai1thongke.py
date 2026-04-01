import numpy as np


scores = np.array([
    [7.5, 8.0, 6.5, 9.0],
    [6.0, 7.0, 7.5, 8.0],
    [8.5, 9.0, 8.0, 9.5],
    [5.5, 6.0, 6.5, 7.0],
    [9.0, 8.5, 9.5, 8.0]
])

print("1. Ma tran diem:")
print(scores)

print("\n2. Diem trung binh toan bo ma tran:")
print(np.mean(scores))

print("\n3. Diem trung binh theo tung sinh vien:")
avg_students = np.mean(scores, axis=1)
print(avg_students)

print("\n4. Diem trung binh theo tung mon:")
avg_subjects = np.mean(scores, axis=0)
print(avg_subjects)

print("\n5. Diem cao nhat va thap nhat trong ma tran:")
print("Diem cao nhat:", np.max(scores))
print("Diem thap nhat:", np.min(scores))

print("\n6. Do lech chuan theo tung mon:")
std_subjects = np.std(scores, axis=0)
print(std_subjects)

print("\n7. Sinh vien co diem trung binh cao nhat:")
best_student = np.argmax(avg_students)
print("Vi tri sinh vien:", best_student)
print("Diem trung binh cao nhat:", avg_students[best_student])
