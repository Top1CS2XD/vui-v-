import math
option=input('Chọn tính độ dài cạnh nào? ')
if option==('cạnh huyền'):
    n = float(input('Nhập cạnh thứ nhất: '))
    m = float(input('Nhập cạnh thứ hai: '))
    if n < 0 or m < 0:
        print('Độ dài cạnh không hợp lệ')
    else:
        e = math.sqrt(n * n + m * m)
        print('Độ dài cạnh huyền là:',e)
elif option==('cạnh góc vuông'):
    n = float(input('Nhập cạnh huyền: '))
    m = float(input('Nhập cạnh góc vuông còn lại: '))
    if(n<m):
        print('Độ dài cạnh không hợp lệ')
    elif n<0 or m<0:
        print('Độ dài cạnh không hợp lệ')
    else:
        e = math.sqrt(n * n - m * m)
        print('Độ dài cạnh góc vuông là:', e)