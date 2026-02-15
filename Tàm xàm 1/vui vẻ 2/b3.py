#b3. Viết chương trình nhập: số giờ làm mỗi tuần, thù lao trên mỗi giờ làm tiêu chuẩn, 
# từ đó tính ra số tiền thực lĩnh của nhân viên. Biết rằng: số giờ tiêu chuẩn mỗi tuần là 44 giờ, và mỗi giờ vượt chuẩn được trả gấp rưỡi so với giờ làm chuẩn.
sogio=int(input('Nhập số giờ tiêu chuẩn: '))
thulao=int(input('Nhập thù lao mỗi giờ tiêu chuẩn: '))
thuclinh=0
if sogio==44:
    thuclinh=44*thulao
elif sogio>44:
    thuclinh=(44*thulao)+((sogio-44)*thulao*1.5)
print(thuclinh)