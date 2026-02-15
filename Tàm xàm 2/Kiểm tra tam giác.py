import math
a=float(input('Nhập độ dài cạnh a: '))
b=float(input('Nhập độ dài cạnh b: '))
c=float(input('Nhập độ dài cạnh c: '))
if (a+b>c and a+c>b and b+c>a):
    if math.sqrt(a*a+b*b)==c:
        print('Đây là tam giác vuông!')
    elif a==b==c:
        print('Đây là tam giác đều!')
    elif a==b or b==c or a==c:
        print('Đây là tam cân!')
    elif 
else:
    print("Không phải là tam giác!")