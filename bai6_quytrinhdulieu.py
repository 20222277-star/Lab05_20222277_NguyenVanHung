import numpy as np
import pandas as pd


print("PHAN 1. MO TA QUY TRINH THU THAP DU LIEU")
print("1. Xac dinh muc tieu nghien cuu: phan tich anh huong cua gio tu hoc va gio dung mang xa hoi den diem trung binh.")
print("2. Xac dinh doi tuong khao sat: sinh vien nam 2 va nam 3 cua mot nganh hoc cu the.")
print("3. Thiet ke phieu khao sat: MaSV, Tuoi, GioiTinh, GioTuHoc, GioMangXaHoi, DiemTB.")
print("4. Thu thap va luu du lieu tho bang Google Form, Excel hoac CSV.")
print("5. Kiem tra chat luong du lieu: thieu, trung lap, sai dinh dang, ngoai le.")
print("6. Lam sach va chuan hoa du lieu de san sang cho thong ke va mo hinh hoa.")

data = {
    "MaSV": ["SV01", "SV02", "SV03", "SV03", "SV05", "SV06", "SV07", "SV08"],
    "Tuoi": [20, 21, 19, 19, None, 22, 35, 20],
    "GioiTinh": ["Nam", "Nu", "nu", "nu", "Nam", "Nu", "Nam", None],
    "GioTuHoc": [2.5, 3, None, 4, 2, 10, -1, 3.5],
    "GioMangXaHoi": [4, 5, 3.5, 3.5, 20, 2, 5, None],
    "DiemTB": [3.1, 2.8, 3.5, 3.5, 2.0, 3.8, 4.5, None]
}

df = pd.DataFrame(data)

print("\nPHAN 2. DU LIEU THO BAN DAU")
print(df)

print("\nPHAN 3. XU LY DU LIEU")
print("1. Kich thuoc du lieu:", df.shape)

print("\n2. So gia tri thieu theo tung cot:")
print(df.isnull().sum())

print("\n3. Xoa cac ban ghi trung lap theo MaSV")
df = df.drop_duplicates(subset="MaSV").copy()
print(df)

print("\n4. Dien gia tri thieu cho cac bien so bang gia tri trung binh")
numeric_cols = ["Tuoi", "GioTuHoc", "GioMangXaHoi", "DiemTB"]
for col in numeric_cols:
    df[col] = df[col].fillna(df[col].mean())

print("\n5. Chuan hoa cot GioiTinh")
df["GioiTinh"] = df["GioiTinh"].replace({
    "nu": "Nu",
    "Nu": "Nu",
    "Nam": "Nam"
})
df["GioiTinh"] = df["GioiTinh"].fillna("Khong ro")

print("\n6. Phat hien du lieu bat thuong")
outliers = {
    "Tuoi > 30": df[df["Tuoi"] > 30][["MaSV", "Tuoi"]],
    "GioTuHoc < 0": df[df["GioTuHoc"] < 0][["MaSV", "GioTuHoc"]],
    "GioMangXaHoi > 12": df[df["GioMangXaHoi"] > 12][["MaSV", "GioMangXaHoi"]],
    "DiemTB > 4.0": df[df["DiemTB"] > 4.0][["MaSV", "DiemTB"]]
}

for label, value in outliers.items():
    print(label)
    print(value if not value.empty else "Khong co")

print("\n7. Thay gia tri bat thuong bang gia tri trung binh hop ly")
tuoi_mean = df.loc[df["Tuoi"] <= 30, "Tuoi"].mean()
gio_tu_hoc_mean = df.loc[df["GioTuHoc"] >= 0, "GioTuHoc"].mean()
gio_mxh_mean = df.loc[df["GioMangXaHoi"] <= 12, "GioMangXaHoi"].mean()
diem_tb_mean = df.loc[df["DiemTB"] <= 4.0, "DiemTB"].mean()

df.loc[df["Tuoi"] > 30, "Tuoi"] = tuoi_mean
df.loc[df["GioTuHoc"] < 0, "GioTuHoc"] = gio_tu_hoc_mean
df.loc[df["GioMangXaHoi"] > 12, "GioMangXaHoi"] = gio_mxh_mean
df.loc[df["DiemTB"] > 4.0, "DiemTB"] = diem_tb_mean

print("\n8. Du lieu sach sau xu ly")
print(df)

print("\n9. Chuan hoa Min-Max")
df_minmax = df.copy()
for col in numeric_cols:
    df_minmax[col] = (df[col] - df[col].min()) / (df[col].max() - df[col].min())
print(df_minmax)

print("\n10. Chuan hoa Z-score")
df_zscore = df.copy()
for col in numeric_cols:
    df_zscore[col] = (df[col] - df[col].mean()) / df[col].std()
print(df_zscore)

print("\n11. So sanh truoc va sau chuan hoa")
print("Du lieu goc giu nguyen don vi do, de hieu nhung kho so sanh giua cac bien.")
print("Min-Max dua gia tri ve khoang [0, 1], phu hop khi can dua cac bien ve cung thang do.")
print("Z-score dua du lieu ve trung binh 0 va do lech chuan 1, huu ich cho phan tich thong ke va mo hinh hoa.")
