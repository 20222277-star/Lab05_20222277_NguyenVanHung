import numpy as np


quantity = np.array([
    [10, 12, 9, 14],
    [5, 7, 8, 6],
    [20, 18, 25, 22]
])

price = np.array([15000, 25000, 10000])

revenue = quantity * price.reshape(3, 1)
sum_product = np.sum(revenue, axis=1)
sum_day = np.sum(revenue, axis=0)
best_day = np.argmax(sum_day) + 1
ratio = sum_product / np.sum(sum_product)

print("So luong san pham ban duoc:")
print(quantity)

print("\nGia cua tung san pham:")
print(price)

print("\n1. Doanh thu tung san pham theo ngay:")
print(revenue)

print("\n2. Tong doanh thu tung san pham:")
print(sum_product)

print("\n3. Tong doanh thu tung ngay:")
print(sum_day)

print("\n4. Ngay co doanh thu cao nhat:")
print("Ngay", best_day, "voi doanh thu", sum_day[best_day - 1])

print("\n5. Ty trong doanh thu cua tung san pham:")
print(np.round(ratio * 100, 2), "%")
