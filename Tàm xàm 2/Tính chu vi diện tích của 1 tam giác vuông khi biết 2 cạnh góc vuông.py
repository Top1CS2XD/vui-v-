import math
cgv1=float(input('Nhập cạnh góc vuông thứ nhất: '))
cgv2=float(input('Nhập cạnh góc vuông thứ hai: '))
cạnh_huyền=math.sqrt(cgv1**2+cgv2**2)
print('Chu vi của tam giác vuông là:', cạnh_huyền+cgv1+cgv2, "cm")
print("Diện tích của tam giác vuông là:", (cgv1*cgv2)/2, "cm^2")

