'''17.	Viết chương trình nhập n số nguyên từ bàn phim, các số cách nhau bởi dấu cách, sau đó in ra màn hình:
– Danh sách số đã nhập trên một hàng ngang.
– Số lớn nhất và chỉ số của số lớn nhất.
– Số nhỏ nhất và chỉ số của số nhỏ nhất.'''
ds = list(map(int, input("Nhập các số nguyên, cách nhau bởi dấu cách: ").split()))
print("Danh sách số đã nhập:", end=' ')
for num in ds:
    print(num, end=' ')
max_num = max(ds)
max_index = ds.index(max_num)
min_num = min(ds)
min_index = ds.index(min_num)
print(f"\nSố lớn nhất là {max_num} tại chỉ số {max_index}")
print(f"Số nhỏ nhất là {min_num} tại chỉ số {min_index}")