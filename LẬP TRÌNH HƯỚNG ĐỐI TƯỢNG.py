#!/usr/bin/env python
# coding: utf-8

# In[91]:


#ví dụ mẫu hãy viết một hàm sách gồm : Tên sách , năm sinh , ID , so tin
# setter funtion 
# getter funtion
# dùng toán tử
class SinhVien(object):
    def __init__(self, ten, namsinh, ID, sotin ):
        self.ten = ten
        self.namsinh = namsinh
        self.ID = ID
        self.sotin = sotin
    def __str__(self):
        return self.ten + '\n' + str(self.namsinh) + '\n' + self.ID + '\n' + str(self.sotin)
# hàm setter
    def setTen(self, ten):
        self.ten = ten
    def setNamsinh(self, namsinh):
        self.namsinh = namsinh
    def setID(self, ID):
        self.ID = ID
    def setSotin(self, sotin):
        self.sotin = sotin
# hàm getter
    def getTen(self):
        return self.ten
    def getNamsinh(self):
        return self.namsinh
    def getID(self):
        return self.ID
    def getSotin(self):
        return self.sotin
# dùng toán tử 
    def __eq__(self, other):
        return self.namsinh == other.namsinh
    def __qt__(self,other):
        return self.sotin > other.sotin
    def __lt__(self,other):
        return self.namsinh>other.namsinh
    def __add__(self, other):
        return self.sotin + other.sotin
    
n = int(input())
l = []
for i in range(n):
    ten, namsinh , ID, sotin = input(), int(input()), input(), int(input())
    sv = SinhVien(ten, namsinh, ID, sotin)
    l = append(sv)
min_ = l[0]
for i in range(l,n):
    if l [i]<min:
        min_ = l[i]
print(min_)
#sv1 = SinhVien('NGUYEN VAN HIEU', 2004, 'a45041', 14)
#sv2 = SinhVien('Nguyen Thi Linh', 2004, 'a45040', 26)
#print(sv1==sv2)
#sv1.__qt__(sv2)
#sv1.__add__(sv2)
#print(sv1)
#sv1.setTen('Nguyen Van Khai')
#print(sv)
#print(sv.getTen())


# In[55]:


#hãy viết một hàm sách gồm : Tên sách , năm xuất bản , tên tác giả , giá tiền , số bản đang có
#viết hàm trả về xâu , cho về gọi hàm print 

class Sach(object):
    def __init__(self,ten_sach,nam_suat_ban,ten_tac_gia,gia_tien, so_ban):
        self.ten_sach=ten_sach
        self.nam_suat_ban=nam_suat_ban
        self.ten_tac_gia=ten_tac_gia
        self.gia_tien=gia_tien
        self.so_ban=so_ban
    def __str__(self):
        return self.ten_sach + '\n' + str(self.nam_suat_ban) + '\n' + self.ten_tac_gia + '\n'+ str(self.gia_tien) + '\n'+ str(self.so_ban)
    def setTen(self,ten):
        self.ten=ten
    def setNam_suat_ban(self,nam_suat_ban):
        self.nam_suat_ban=nam_suat_ban
    def setTen_tac_gia(self,ten_tac_gia):
        self.ten_tac_gia=ten_tac_gia
    def setGia_tien(self,gia_tien):
        self.gia_tien=gia_tien
    def setSo_ban(self,so_ban):
        self.so_ban=so_ban
    def getTen(self):
        return self.ten
    def getNam_suat_ban(self):
        return self.nam_suat_ban
    def getTen_tac_gia(self):
        return self.ten_tac_gia
    def getGia_tien(self):
        return self.gia_tien
    def getSo_ban(self):
        return self.so_ban

a=Sach("Toan","2004","Nguyen Van A","100000","15")
print(a)
a.setTen_tac_gia("abc")
a.setNam_suat_ban("2023")
print(a)
print(a.getNam_suat_ban())


# In[80]:


#viết một hàm NhanVien gồm : tên , tuổi , số điện thoại , lương
#viết hàm trả về xâu , cho về gọi hàm print , 
#thêm hàm setter, getter 

class NhanVien():
    def __init__(self, ten, tuoi, sodienthoai, luong ):
        self.ten = ten
        self.tuoi = tuoi
        self.sodienthoai = sodienthoai
        self.luong = luong
    def __str__(self):
        return f'{self.ten}\n{self.tuoi}\n{self.sodienthoai}\n{str(self.luong)}'
    def setTen(self, ten):
        self.ten = ten
    def setTuoi(self, tuoi):
        self.tuoi = tuoi
    def setSodienthoai(self, sodienthoai):
        self.sodienthoai = sodienthoai
    def setLuong(self, luong):
        self.luong = luong
    def getTen(self):
        return self.ten
    def getTuoi(self):
        return self.tuoi
    def getSodienthoai(self):
        return self.sodienthoai
    def getLuong(self):
        return self.luong
    def __eq__(self, other):
        return self.tuoi == other.tuoi
    def __qt__(self,other):
        return self.luong > other.luong
    def __add__(self, n):
        if -10000<=n<=10000:
            self.luong += n
        if self.luong < 0:
            self.luong = 0
        return self
a = NhanVien('nguyenvanhieu', '18' , '399037722', 10000000 )
print(a + 1000)
#b = NhanVien('nguyenvanhai','18', '3456789', '12.000.000')
#print(a==b)
#a.__qt__(b)
print(a)
a.setTen('Nguyen Thi Hanh')
#a.setTuoi('52')
#a.setSodienthoai('385267195')
#print(a)
print(a.getTen())
#print(a.getTuoi())
#print(a.getSodienthoai())


# In[93]:


class SinhVien(object):
    def __init__(self, ten, namsinh, ID, sotin ):
        self.ten = ten
        self.namsinh = namsinh
        self.ID = ID
        self.sotin = sotin
    def __str__(self):
        return self.ten + '\n' + str(self.namsinh) + '\n' + self.ID + '\n' + str(self.sotin)
# hàm setter
    def setTen(self, ten):
        self.ten = ten
    def setNamsinh(self, namsinh):
        self.namsinh = namsinh
    def setID(self, ID):
        self.ID = ID
    def setSotin(self, sotin):
        self.sotin = sotin
# hàm getter
    def getTen(self):
        return self.ten
    def getNamsinh(self):
        return self.namsinh
    def getID(self):
        return self.ID
    def getSotin(self):
        return self.sotin
# dùng toán tử 
    def __eq__(self, other):
        return self.namsinh == other.namsinh
    def __qt__(self,other):
        return self.sotin > other.sotin
    def __lt__(self,other):
        return self.namsinh>other.namsinh
    def __add__(self, other):
        return self.sotin + other.sotin
    
n = int(input())
l = []
for i in range(n):
    ten, namsinh , ID, sotin = input(), int(input()), input(), int(input())
    sv = SinhVien(ten, namsinh, ID, sotin)
    l = append(sv)
min_ = l[0]
for i in range(l,n):
    if l [i]<min:
        min_ = l[i]
print(min_)


# In[ ]:





# In[ ]:





# In[ ]:




