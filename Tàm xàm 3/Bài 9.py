n = int(input("Nhập n: "))
for a in range(2, n):
    so_nguyen_to=0
    for j in range(2, a):
        if a % j == 0:
            so_nguyen_to=1
    if so_nguyen_to==2:
        print(a,end=', ')