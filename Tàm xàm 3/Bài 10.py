n = int(input("Nhập n: "))
tong=0
for a in range(1, n+1):
    uoc=0
    for i in range(1, a+1):
        if a%i==0:
            tong+=1
print(tong)
