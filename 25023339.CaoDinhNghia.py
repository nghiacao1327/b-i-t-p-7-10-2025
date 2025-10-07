#W3A2
a=5
b=9
a = a^b
b = a^b
a = a^b
print(f"Giá trị sau khi hoán đổi của a: {a}; b: {b}")
#W3A3
n=int(input("nhập số n:  "))
if n&(n-1)==0:
    print(f"{n} là lũy thừa của 2")
else:
    print(f"{n} không phải là lũy thừa của 2")
#W3A4
m=int(input("nhập số m: "))
n=int(input("nhập số n: "))
if n !=0 :
    divide=m//n
    print(f"kết quả phép chia làm tròn lên là :{divide}")
else:
    print("không thực hiện được phép chia ")
#W3A5
m=int(input("nhập số m: "))
n=int(input("nhập số n: "))
if n !=0 :
    divide=math.ceil(m//n)
    print(f"kết quả phép chia làm tròn lên là :{divide}")
else:
    print("không thực hiện được phép chia ")
#W3A6
x=int(input("nhập số dương x: "))
if x%2==0:
    print ("Even")
else:
    print("Odd")
#W3A7
a=int(input("nhập số nguyên a: "))
b=int(input("Nhập số nguyên b: "))
if a < 0 and b < 0:
    print("Yes")
else:
    print("No")
#W3A8
a=input("nhập các chuỗi a(các chữ cái thường): ")
b=input("nhập các chuỗi b(các chữ cái thường): ")
if len(a)>len(b):
    print("True")
else:
    print("False")
#W3A9
a=float(input("độ dài cạnh a: "))
b=float(input("dộ dài cạnh b: "))
c=float(input("độ dài cạnh c: "))
if a+b>c or a+c>b or b+c>a:
    print("Yes")
else:
    print("No")
#W3A10
a=int(input("số nguyên thứ nhất: "))
b=int(input("số nguyên thứ hai: "))
c=int(input("số nguyên thứ ba: "))
d=int(input("số nguyên thứ tư: "))
max_num=max(a,b,c,d)
print(f"số lớn nhất:{max_num}")
#W3A11
a=int(input("nhập cạnh a: "))
b=int(input("nhập cạnh b: "))
c=int(input("nhập cạnh c: "))
if a + b <= c or a + c <= b or b + c <= a:
    print("Không phải tam giác")
else:
    if a==b==c:
        print("Tam giác đều")
    elif a == b or a == c or b == c:
        print("Tam giác cân")
    else:
        print("Tam giác thường")
#W3A12
year=int(input("nhập năm: "))
if (year%4==0 and year%100!=0) or (year%400==0):
    print("Yes")
else:
    print("No")
#W3A14
a=float(input("nhập số thực a:  "))
b=float(input("nhập số thực b:  "))
if a==0:
    if b==0:print("vô số nghiệm")
    else:print("vô nghiệm")
else:
    x=-b/a
    print(f"nghiệm của phương trình x = :{x:.2f}")
#W3A15
score=float(input("nhập điểm trung bình của học sinh: "))
if score>=8.0:
    print("Giỏi")
elif 8>score>=6.5:
    print("Khá")
elif 6>score>=5.0:
    print("Trung bình")
else:
    print("Yếu")
#W3A16
a=float(input("nhập số thực:  "))
phan_nguyen=int(a)
phan_thap_phan=a-phan_nguyen
if a>=0:
    down=phan_nguyen
else:
    down=phan_nguyen-1
if a>=0:
    up=phan_nguyen+1
else:
    up=phan_nguyen
if a>=0:
   if phan_thap_phan>=0.5:
       nearest=phan_nguyen+1
   else:
       nearest=phan_nguyen
else:
    if abs(phan_thap_phan)>=0.5:
        nearest=phan_nguyen-1
    else:
        nearest=phan_nguyen
print(down,up,nearest)
#W3A17
a = int(input("nhập số a:  "))
b = int(input("nhập số b:  "))
c = int(input("nhập số c:  "))
d = int(input("nhập số d:  "))
q1=b/a
q2=c/b
q3=d/c
if b%a==c%b==d%c==0:
    if q1==q2==q3:
        print("dãy này là cấp số nhân ")
    else:
        print("dãy không là cấp số nhân  ")
else:
    print("dãy không là cấp số nhân")
















