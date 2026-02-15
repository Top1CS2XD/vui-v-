a=int(input('Nhập số a: '))
uoc=0
for i in range(1, a+1):
    if a % i == 0:
        uoc+=1
print(uoc)