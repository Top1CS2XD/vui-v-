#21. Cho danh sách số nguyên, hãy tìm phần tử lớn nhì trong danh sách(đơn giản)
ds = list(map(int, input("Nhập các số nguyên, cách nhau bởi dấu cách: ").split()))
ds.sort()
lonnhi = ds[-2]
print(f"Số lớn nhì là {lonnhi}")
