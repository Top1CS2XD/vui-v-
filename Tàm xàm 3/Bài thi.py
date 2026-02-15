n=int(input('Nhập chiều dài: '))
if 1<=n<=10:
    r=(2/3)*n
    dt=n*r
    print(dt)
else:
    print('Chiều dài phải là 1 số lớn hơn hoặc bằng 1 và bé hơn hoặc bằng 10')