n=int(input('Nhập năm: '))
if n%400==0:
    print(f'{n} là năm nhuận')
elif (n%4==0) and (n%100!=0):
    print(f'{n} là năm nhuận')
else:
    print(f'{n} là năm thường')