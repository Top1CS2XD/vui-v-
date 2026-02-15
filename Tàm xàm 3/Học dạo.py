m=int(input('Nhập số m: '))
n=int(input('Nhập số n: '))
if (m+n)%2==0:
    if (m) and (n) not in range(0,99999999999999999999999999999,2):
        print('m và n là hai số cùng lẻ')
    elif (n) and (m) in range(0,9999999999999999999999999999,2):
        print('m và n là hai số cùng chẵn')
else:
    print('m và n không là hai số cùng chẵn hoặc lẻ')
