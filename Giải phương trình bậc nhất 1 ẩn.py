#Nhập biến:)
a = float(input("Nhập a "))
b = float(input("Nhập b "))
#Giải phương trình bậc nhất 1 ẩn
if (a == 0):
    if(b == 0):
        print("Phương trình có vô số nghiệm")
    else: print("Phương trình vô nghiệm")
else: print("Phương trình có một nghiệm! x=", -b/a)
