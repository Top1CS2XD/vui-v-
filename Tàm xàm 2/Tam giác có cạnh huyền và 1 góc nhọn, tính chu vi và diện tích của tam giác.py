import math
canh_huyen=float(input("Cạnh huyền bằng: "))
goc_nhon=float(input("Góc nhọn bằng "))
goc_nhon=math.radians(goc_nhon)
cgv1=canh_huyen*math.sin(goc_nhon)
cgv2=canh_huyen*math.cos(goc_nhon)
print('Chu vi của tam giác vuông là:', (canh_huyen)+cgv1+cgv2, 'cm')
print('Diện tích của tam giác vuông là:', (cgv1*cgv2)/2, 'cm^2')