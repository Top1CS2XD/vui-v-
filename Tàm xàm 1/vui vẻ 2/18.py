'''18.	Cho trước xâu kí tự S và xâu substr. Viết đoạn chương trình tính số lần lặp của xâu con substr trong xâu S, cho phép chồng lấn của các xâu con này.
Ví dụ nếu S = “12121332121432121”, substr = “121” thì số lần lặp là 4.'''
s=input('Nhập ký tự: ')
sub=input('Nhập substring: ')
dem=0
i=0
while i <=len(s)-len(sub):
    if s[i:i+len(sub)]==sub:
        dem+=1
    i+=1
print('Số lần lặp của xâu con là: ',dem)