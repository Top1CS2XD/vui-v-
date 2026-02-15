#Nhập số liệu:
a=float(input("a= "))
b=float(input("b= "))
m=float(input("m= "))
c=float(input("c= "))
d=float(input("d= "))
n=float(input("n= "))
#Tìm nghiệm:
D=a*d-b*c
Dx=m*d-n*b
Dy=a*n-c*m
if D==0:
    if (Dx==0) and (Dy==0): print('Hệ phương trình vô số nghiệm');
    else: print('Hệ phương trình vô nghiệm')
else:
    print('Hệ phương trình có cặp nghiệm: ')
    print('x=', Dx/D, 'và y=', Dy/D)

