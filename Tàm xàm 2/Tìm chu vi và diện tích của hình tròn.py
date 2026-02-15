#Lựa chọn yêu cầu
pi=3.14
choice = input('Bạn muốn tính diện tích hay chu vi của hình tròn? dt/cv:')
r = float(input('Nhập bán kính của hình tròn: '))
#Giải theo yêu cầu
if choice == "dt": print('Diện tích của hình tròn là:', r*r*pi, 'cm^2')
if choice == "cv":   print('Chu vi của hình tròn là:', r*2*pi, 'cm')