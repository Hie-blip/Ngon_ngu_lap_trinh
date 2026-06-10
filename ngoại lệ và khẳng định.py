#!/usr/bin/env python
# coding: utf-8

# ### Kiểm thử hộp trắng 
# 
# Bài 1: 
# 
# Sử dụng phương pháp kiểm thử hộp trắng. Xây dựng bộ kiểm thử đầy đủ cho hàm sau (với giả sử đầu vào là các chuỗi ký tự):
# 
# 
# """ set1 và set2 là một tập hợp các đối tượng, có thể rỗng
# (empty). Giả sử rằng các đối tượng là có cùng một kiểu.
# 
# Mỗi tập hợp set1, set2 không chứa các đối tượng trùng lặp trong nó. Nhưng có thể có đối tượng trong set1 trùng lặp với đối tượng trong set2.
# Hàm trả về tập hợp các đối tượng chứa tất cả các đối tượng của set1 và set2 và không chứa các đối tượng trùng lặp. """
# 
# 
# def union(set1, set2):
# if len(set1) == 0: 
#     return set2
# elif set1[0] in set2:
#       return union(set1[1:], set2)
# else:
#       return set1[0] + union(set1[1:], set2)
# 
# Cách 1: không xét đệ quy ( đi thi nên chọn cách này): 3 test case ứng với 3 nhánh rẽ của hàm
# - set1 rỗng: set1 = [], set2 = [3,4] -> [3,4]
# - set1 khác rỗng và phần tử đầu của set1 nằm trong set2: set1 = [1,2], set2 = [1, 3,4] -> [1,2, 3,4]
# - set1 khác rỗng và phần tử đầu của set1 cũng không nằm trong set2: set1 = [1,2], set2 = [3,4] -> [1,2, 3,4]
# 
# Cách 2: có xét đệ quy, kể cả vậy cũng chỉ cần xét đệ quy chạy 1 lần: 7 test case 
# 
# - set1 rỗng: set1 = [], set2 = [3,4] -> [3,4]
# - set1 khác rỗng và phần tử đầu của set1 nằm trong set2:
#     - set1 sau khi loại đi phần tử đầu thì thành rỗng:
#         - set1 = [1], set2 = [1,4] -> [1,4]
#     - set1 sau khi loại đi phần tử đầu vẫn khác rỗng (set1 từ 2 phần tử trở lên) và phần tử thứ 2 của set1 nằm trong set2: 
#         - set1 = [1, 2], set2 = [1,2, 4] -> [1,2, 4]
#     - set1 có từ 2 phần tử trở lên, và  phần tử thứ 2 của set1 không nằm trong set2    
#         - set1 = [1, 2], set2 = [1,3, 4] -> [1,2,3, 4]
# - set1 khác rỗng và phần tử đầu của set1 cũng không nằm trong set2: 
#     - set1 có 1 phần tử: 
#         - set1 = [1], set2 = [2,4] -> [1,2, 4]
#     - set1 sau khi loại đi phần tử đầu vẫn khác rỗng (set1 từ 2 phần tử trở lên) và phần tử thứ 2 của set1 nằm trong set2: 
#         - set1 = [1, 2], set2 = [2,3, 4] -> [1,2,3, 4]
#     - set1 có từ 2 phần tử trở lên, và  phần tử thứ 2 của set1 không nằm trong set2 
#         - set1 = [1, 2], set2 = [3, 4] -> [1,2,3, 4]

# Bài 2: 
#     
# Sử dụng phương pháp kiểm thử hộp trắng. Xây dựng bộ kiểm thử đầy đủ cho hàm sau: 
# """ x,a: một số nguyên dương"""
# def foo(x, a):
#     count = 0
#     while x >= a:
#         count += 1
#         x = x-a 
#     return count
#     
# Đây là trường hợp kiểm thử hộp trắng với mã có chứa vòng lặp, ta sẽ xây test case cho các khả năng sau: 
# 
# - Không nhảy vào vòng lặp: x < a
#     - x = 1, a = 2 -> 0 
# - Vào vòng lặp 1 lần: x >= a xong x - a < a. Nghĩa là  a <= x < 2*a
#     - x = 3, a = 2 -> 1 
# - Vào vòng lặp trên 1 lần, ví dụ 2 lần x - a >= a, nghĩa là x >= 2*a
#     - x = 5, a = 2 -> 2 
# 

# ## Ngoại lệ và khẳng định 
# 
# Định nghĩa: 
# 
# Ngoại lệ là một tình huống bất thường xảy ra khi chạy chương trình. Đó có thể là do lỗi cú pháp (tham chiếu biến chưa tồn tại), lỗi ngữ nghĩa tĩnh (lấy một số chia một xâu), lỗi thời gian chạy (phép chia cho 0). Nó có thể gây ra bởi sai sót của lập trình viên và cũng có thể từ tình trạng khi đó của hệ thống (ví dụ lỗi tràn bộ đệm) 
# 
# Lập trình hướng đối tượng đóng gói ngoại lệ thành các đối tượng, bên trong chứa dữ liệu mô tả về tình huống bất thường xảy ra từ một đoạn mã. Ta nói là đoạn mã này "ném ra" (raise) ngoại lệ đó. Khi bị ném, ngoại lệ có thể được xử lý, ta gọi là được "bắt". Ngoại lệ cũng có thể được ném tiếp lên mã ở cấp cao hơn (ví dụ mã gọi đến hàm chứa đoạn mã sinh lỗi). Nói chung, ngoại lệ là một cơ chế xử lý lỗi một cách hệ thống và linh hoạt, cho phép ta gom lỗi về nơi có đủ thông tin và thẩm quyền để xử lý. Ta có thể có một đoạn mã này ném ra các ngoại lệ khi một điều kiện bất thường nào đó xảy ra, ta có thể cảnh báo rằng đoạn mã kia sẽ có thể ném ra ngoại lệ, và ta cũng có thể xử lý ngoại lệ ấy ở một đoạn mã nữa hoàn toàn khác mà ta cho rằng phù hợp. Điều này cũng đồng thời hỗ trợ cả việc tách rời logic chương trình chính và logic để xử lý lỗi, giúp mã chương trình dễ đọc, dễ hiểu, và dễ bảo trì. 
# 
# ### Bắt ngoại lệ: 
# 
# Dùng cú pháp: 
# 
# try 
# 
#     <mã cần kiểm tra> 
# 
# except <loại ngoại lệ muốn bắt, không điền thì hiểu là ngoại lệ bất kỳ> 
# 
#     <mã xử lý ngoại lệ sau khi bắt được> 
#     
# else: 
# 
#     <mã chạy tiếp nếu không có ngoại lệ nào> 
#     
# final: 
# 
#     <mã chạy cuối cùng bất kể có ngoại lệ xảy ra không> 
#     
# <đoạn mã sau khi mọi thứ đã được kiểm tra và bắt> 
# 
# Tại sao cần có khối else: nếu ta không muốn bắt ngoại lệ có thể sinh ở mã trong khối này
# 
# https://stackoverflow.com/questions/855759/what-is-the-intended-use-of-the-optional-else-clause-of-the-try-statement-in
# 
# ![Screen%20Shot%202023-03-08%20at%205.30.12%20PM.png](attachment:Screen%20Shot%202023-03-08%20at%205.30.12%20PM.png)
# 
# 

# In[ ]:


Bài 1: 

Cho đoạn chương trình sau, sử dụng cấu trúc try... except để tránh lỗi IndexError: 

lst=[5, 10, 20] 
print(lst[5])


# In[5]:


lst = [5, 10, 20]
try:
    print(lst[5])
except IndexError:
    msg = "Chỉ số vượt giới hạn"
print(msg)


# Bài 2: 
#     
# Viết chương trình yêu cầu người dùng nhập vào một số nguyên từ 1 đến 10. 
# 
# Nếu số nhập vào nằm ngoài phạm vi, hãy sử dụng hàm raise để sinh ra một lỗi 
# 
# ValueError và thông báo rằng dữ liệu là không hợp lệ.

# In[1]:


number = int(input("Nhập số trong khoảng [1,10]: "))
if number not in range(1, 11):
    raise ValueError(f"Số cần trong khoảng [1,10], bạn vừa nhập số {number}.")


# Bài 7: 
# Giả sử bạn có một tệp văn bản có tên data.txt (giả sử tệp này chứa dòng chữ “test exception”). Đọc tệp và hiển thị nội dung lên màn hình, sử dụng cấu trúc try .. except bắt ngoại lệ phát sinh nếu tệp không tồn tại.

# In[38]:


try:
    with open("data.txt", "r") as text_file:
        print(text_file.read()) 
except FileNotFoundError:
    print("Không thấy data.txt") 
else:
    text_file.close()


# In[ ]:


Bài 9: 
Viết hàm nhận một danh sách (list) các số nguyên làm đối số và trả về danh sách các số chẵn.
Yêu cầu:
- Trong hàm sử dụng lệnh assert để kiểm tra điều kiện đầu vào là một danh sách (list) số nguyên không được rỗng
- Sử dụng các câu lệnh assert để kiểm thử hàm.


# In[2]:


def so_chan(ls):
    assert len(ls)!=0, 'Không thể rỗng' 
    EVEN = []
    for num in ls:
        if num % 2 == 0: EVEN.append(num)
    return EVEN
assert so_chan([1, 2, 3]) == [2]
assert so_chan([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]) == [-4, -2, 2, 4]
assert so_chan([-4, -3, 1]) == [-4]
assert so_chan([1, 1, 1, 1, 1, 1]) == [x]
print("Hàm chạy đúng.")


# ## Lập trình hướng đối tượng 
# 
# Xây dựng các kiểu dữ liệu mới, gọi là các lớp đối tượng. 
# Các biến thuộc kiểu này còn gọi là các đối tượng. 
# 
# Một lớp đối tượng sẽ có các thành phần dữ liệu (còn gọi là thuộc tính) và hành vi (còn gọi là phương thức), thực chất chính là các biến và hàm. Biến đại diện cho thông tin bên trong mỗi đối tượng lớp, còn hàm đại diện cho  các hành động nào ta có thể thực hiện với đối tượng lớp đó. 
# 
# VD Lớp SinhVien có các thông tin tên sinh viên, năm vào trường, mã sinh viên, số tín tích luỹ, có thể ứng với các biến name, year, ID, credits. Ta có thể thực hiện các hành động sinh ra một sinh viên, in ra thông tin sinh viên đó, so sánh năm vào trường của 2 sinh viên, lấy thông tin năm vào trường, ... Đó có thể ứng với các hàm __init__, __str__, __lt__, getYear, ...
# 
# 
# Cú pháp xây dựng lớp: 
# 
# class <Tên lớp> (<tên lớp cha, nếu không có thì mặc định là lớp object>): 
#     <khai báo các hàm> 

# In[ ]:


Bài 1: 
Viết class Coordinate (tọa độ) mô tả tọa độ 2D của một điểm. class này yêu cầu 2 thuộc tính dạng số là hoành độ X và tung độ Y.
● Xây dựng phương thức khởi tạo truyền vào 2 tham số khởi tạo cho hoành độ và tung độ
● Xây dựng phương thức __str__ để có thể in các đối tượng Coordinate dưới dạng “(1.5, 2.3)”
● Xây dựng phương thức tính khoảng cách giữa 2 đối tượng Coordinate Viết đoạn mã sử dụng lớp Coordinate và các phương thức 
vừa xây dựng


# In[2]:



class Coordinate(object):
    def __init__(self, x, y): 
        self.x = x
        self.y = y  
    def __str__(self): 
        return f'({self.x}, {self.y})'
    def kc (self, other): 
        return ((self.x - other.x)**2+(self.y - other.y)**2)**0.5
a = Coordinate(1,2)
b = Coordinate(4,6)
print(a)
print(b)
print (a.kc(b))


# In[ ]:


Bài 2: 
    
Viết class Fraction (phân số) mô tả khái niệm phân số. Mỗi phân số có 2 thuộc tính dạng 
số nguyên là tử số và mẫu số (mẫu số phải khác không)
● Xây dựng phương thức khởi tạo truyền vào 2 tham số khởi tạo cho tử số và mẫu số
● Xây dựng phương thức __str__ để có thể in các đối tượng Fraction dưới dạng “2/3”
● Xây dựng phương thức tính cộng, trừ 2 phân số
● Xây dựng phương thức trả lại giá trị của phân số dưới dạng float
● Xây dựng phương thức trả lại phân số nghịch đảo
Viết đoạn mã sử dụng lớp Fraction và các phương thức vừa xây dựng


# In[43]:



class Fraction(object): 
    def __init__(self, tu, mau): 
        self.tu = tu
        self.mau = mau
    def __str__(self): 
        return f'{self.tu}/{self.mau}'
    def cong(self, other): 
        tu = self.tu * other.mau + self.mau * other.tu
        mau = self.mau * other.mau 
        return Fraction (tu, mau)
    def tru(self, other): 
        tu = self.tu * other.mau + self.mau * other.tu
        mau = self.mau * other.mau 
        return Fraction (tu, mau)
    def __add__(self, other): 
        tu = self.tu * other.mau + self.mau * other.tu
        mau = self.mau * other.mau 
        return Fraction (tu, mau)
    def __sub__(self, other): 
        tu = self.tu * other.mau + self.mau * other.tu
        mau = self.mau * other.mau 
        return Fraction (tu, mau) 
    def chuyen(self): 
        return self.tu/self.mau
    def __float__(self): 
        return self.tu/self.mau
    def nghichdao(self): 
        return Fraction (mau, tu)
a = Fraction(1,2) 
b = Fraction (1,3)
print (a, b)
print(a.cong(b))
print (a + b)
print(a.tru(b))
print (a - b)
print(a.chuyen())
print(float(a))
        


# In[ ]:


Bài 3: 
    
Viết class IntSet (tập hợp các số nguyên) mô tả một tập hợp các số nguyên. 
Class này cho phép khởi tạo, thêm, bớt số nguyên vào tập hợp, cho phép kiểm 
tra một số nguyên có nằm trong tập hợp hay không, cho phép in ra danh sách 
các số trong tập hợp.
Viết đoạn mã sử dụng lớp IntSet và các phương thức vừa xây dựng


# In[ ]:


# cách 1: 
# 1. Khởi tạo với tập rỗng 
# 2. gọi các hàm qua toán tử . 

class IntSet(object): 
    def __init__(self): 
        self.vals = []
    def add(self, num): 
        if num not in self.vals: 
            self.vals.append(num)
    def remove(self, num): 
        if num in self.vals: 
            self.vals.remove(num)
    def isElement(self, num): 
        return num in self.vals
    def __str__(self): 
        s = ''
        for i in self.vals: 
            s +=  str(i) + " "
        return s

a = IntSet()
a.add(3)
print(a)
a.add(5)
print(a)
a.add(5)
print(a)
a.add(7)
print(a)
a.remove(7)
print(a)
a.remove(2)
print(a)
a.remove(7)
print(a)
print(a.isElement(6))


# In[ ]:


# cách 2: Cải tiến hơn: 
# 1. Khởi tạo ngay với một danh sách
# 2. gọi cách hàm qua toán tử +, _, in 

class IntSet(object): 
    def __init__(self, list):
        self.vals = []
        for i in list: 
            self + i
        
    def __add__(self, num): # toán tử + 
        if num not in self.vals: 
            self.vals.append(num) 
        return self
            
        
    def __sub__(self, num):  # toán tử -  
        if num in self.vals: 
            self.vals.remove(num)
        return self
    
    def __contains__(self, num): # toán tử in 
        return num in self.vals
    
    def __str__(self): 
        s = ''
        for i in self.vals: 
            s +=  str(i) + " "
        return s

l = [3, 5, 7, 5]
a = IntSet(l)
print(a)
print(a + 8.5)
print(a - 7)
print(a - 2)
print(a - 7)
print(6 in a)

