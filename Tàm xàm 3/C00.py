n=int(input('Nhập số n: '))
for a in range(1, n+1):
    uoc=0
    for i in range(1, a+1):
        if a%i== 0:
            uoc+=1
    if uoc==2:
        p
