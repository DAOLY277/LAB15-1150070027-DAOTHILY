# Xoa dong nay, tu go ma theo hinh trong tai lieu Lab 6.
# 1. Bien va kieu du lieu
ten_bai = "Lab 6"
cong = 8080
print(ten_bai)
print("Cong web:", cong)

# 2. Dieu kien if / elif / else
duong_dan = "/admin"

if duong_dan == "/":
    print("Day la trang chu")
elif duong_dan == "/admin":
    print("Day la trang quan tri")
else:
    print("Khong tim thay trang")

# 3. Vong lap for
for so_cong in [80, 443, 8080]:
    print("Kiem tra cong", so_cong)

# 4. Ham
def chao(ten):
    return "Xin chao " + ten

print(chao("Dao Thi Ly"))

# 5. Tu dien
trang = {"/": "index.html", "/admin": "admin.html"}
print(trang.get("/admin"))
print(trang.get("/abc"))

# 6. Bat loi
try:
    so = int("abc")
except ValueError:
    print("Loi: 'abc' khong phai la so")