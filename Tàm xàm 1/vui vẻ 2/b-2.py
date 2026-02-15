#viết chương trình giải phương trình ax^2+bx+c=0
a=int(input('Nhập a: '))
b=int(input('Nhập b: '))
c=int(input('Nhập c: '))
delta=b**2-4*a*c
if a==0:
    if b==0:
        print('Pt vô số nghiệm')
    else:
        print('Pt vô nghiệm')
elif a!=0:
    if delta<0:
        print('Pt vô nghiệm')
    else:
        x1=(-b+delta**0.5)/(2*a)
        x2=(-b-delta**0.5)/(2*a)
        print(f'Pt có 2 nghiệm x1={x1}, x2={x2}')

else:
    x=(-b)/a
    print(x)