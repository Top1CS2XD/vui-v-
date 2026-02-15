# Cho danh sách số nguyên, hãy tìm phần tử lớn nhất trong danh sách
ds = list(map(int, input("Nhập các số nguyên, cách nhau bởi dấu cách: ").split()))
max_num = max(ds)
print(f"Số lớn nhất là {max_num}") 