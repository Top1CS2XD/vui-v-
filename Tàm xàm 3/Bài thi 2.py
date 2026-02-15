d=int(input('Nhập ngày sinh: '))
m=int(input('Nhập tháng sinh: '))
y=int(input('Nhập năm sinh: '))
if (1<=d<=31) and (1<=m<=31) and (1900<=y<=2019):
    for y in range(1900,2019,4):
       for m in range(2,2):
            for d in range(29,29):
                print(4)
    for