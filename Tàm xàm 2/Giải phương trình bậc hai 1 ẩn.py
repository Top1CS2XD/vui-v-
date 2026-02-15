import math
a=float(input("nhập a "))
b=float(input('nhập b '))
c=float(input('Nhập c '))
delta=b*b-4*a*c
if delta<0: print('Phương trình vô nghiệm')
elif delta==0: print('Phương trình có nghiệm kép, x1=x2=', -b/(2*a))
else:
    delta>0
    print('Hệ phương trình có hai nghiệm phân biệt')
    print("x1=", (-b+math.sqrt(delta))/(2*a))
    print("x2=", (-b-math.sqrt(delta))/(2*a))

