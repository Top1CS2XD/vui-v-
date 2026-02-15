a=float(input('Nhập số a: '))
b=float(input('Nhập số b: '))
c=float(input('Nhập số c: '))
if (a>b) and (b>c):
    print(f'{a}, {b}, {c}')
elif (b>a) and (a>c):
    print(f'{b}, {a}, {c}')
elif (c>a) and (a>b):
    print(f'{c}, {a}, {b}')
elif (c>a) and (a>b):
    print(f'{c}, {a}, {b}')
elif (c>b) and (b>a):
    print(f'{c}, {b}, {a}')