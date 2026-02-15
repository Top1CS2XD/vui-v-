diem_toan=float(input('Nhập điểm toán: '))
diem_van=float(input('Nhập điểm văn: '))
diem_anh=float(input('Nhập điểm anh: '))
tb=(diem_toan+diem_van+diem_anh)/3
if tb>=8:
    print('Học sinh giỏi')
elif tb>=6.5 and tb<8:
    print('Học sinh khá')
elif tb>=5 and tb<6.5:
    print('Học sinh trung bình')
else:
    print('Học sinh yếu')