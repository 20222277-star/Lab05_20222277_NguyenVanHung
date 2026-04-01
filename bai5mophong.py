import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


np.random.seed(42)

steps = np.random.choice([-1, 1], size=100)
walk = np.cumsum(steps)

print("1. 100 buoc ngau nhien:")
print(steps)

print("\n2. Vi tri sau moi buoc:")
print(walk)

print("\n3. 10 vi tri dau tien:")
print(walk[:10])

print("\n4. Thong tin random walk:")
print("Vi tri cuoi cung:", walk[-1])
print("Vi tri lon nhat:", np.max(walk))
print("Vi tri nho nhat:", np.min(walk))

plt.figure(figsize=(10, 5))
plt.plot(walk, color="blue", linewidth=2)
plt.title("Random Walk 1 chieu")
plt.xlabel("Buoc")
plt.ylabel("Vi tri")
plt.grid(True)
plt.tight_layout()
plt.savefig("random_walk.png")
plt.close()

print("\nDo thi da duoc luu thanh file random_walk.png")

# Nang cao: mo phong 100 random walk, moi walk gom 100 buoc.
steps_many = np.random.choice([-1, 1], size=(100, 100))
walks_many = np.cumsum(steps_many, axis=1)
final_positions = walks_many[:, -1]
positive_walks = np.sum(final_positions > 0)
hit_10 = np.any(np.abs(walks_many) >= 10, axis=1)

print("\n5. Mo phong 100 random walk:")
print("So walk ket thuc duong:", positive_walks)
print("So walk cham nguong |10|:", np.sum(hit_10))
