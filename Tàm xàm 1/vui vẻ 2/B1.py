# viết chương trình giải phương trình ax+b=0
a=int(input('Nhập a: '))
b=int(input('Nhập b: '))
if a==0:
    if b==0:
        print('Pt vô số nghiệm')
    else:
        print('Pt vô nghiệm')
else:
    x=(-b)/a
    print(x)