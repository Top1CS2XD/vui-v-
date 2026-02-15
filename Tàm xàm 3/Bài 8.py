n = int(input("Nhập số tự nhiên: "))
nguyen_to = 0
uoc=0
for i in range(1, n+1):
    if n % i == 0:
        uoc+=1
    if uoc==2:
        nguyen_to+=1
print(nguyen_to)