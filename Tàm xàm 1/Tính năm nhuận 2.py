n=int(input'Nhập số năm')
thang=int(input('Nhập số tháng'))
if thang==1 or thang==3 or thang==5 or thang==7 or thang==8 or thang==10 or thang==12:
    print('Tháng',thang,'năm',n,'có 31 ngày')
else:
    print('tháng',thang,'năm',n,'có 30 ngày')