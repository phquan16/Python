#Khai báo biến lưu thông tin một cuốn sách (ten_sach, so_trang, gia_ban, con_hang) với đủ 4 kiểu dữ liệu (str, int, float, bool) rồi in tất cả ra màn hình.
ten_sach = "Cuoc doi phieu luu cua chu de men"
so_trang = 100
gia_ban = 140000 
con_hang = True
print("cuon sang la:", ten_sach)
print("so trang trong cuon sach:", so_trang)
print("gia ban 1 cuon sach:", gia_ban)
print("cuoc sach con tren trang k:", con_hang)
#In ra kiểu dữ liệu của từng biến trong bài 1 bằng type().
print(type(ten_sach))
print(type(so_trang))
print(type(gia_ban))
print(type(con_hang))
#Tạo biến chieu_dai và chieu_rong cho một hình chữ nhật (tự chọn số), tạo thêm biến chu_vi và dien_tich do Python tự tính từ hai biến trên, rồi in kết quả.
chieu_dai = 8
chieu_rong = 4.2
print("chu vi hinh chu nhat:", (chieu_dai + chieu_rong)* 2)
print("dien tich hinh chu nhat:", (chieu_dai * chieu_rong))
#Viết đoạn code minh họa việc gán lại giá trị mới cho một biến so_du_tai_khoan (ban đầu 500000, sau khi nạp thêm 200000 thì in số dư mới bằng biến cũ cộng thêm).
so_du_tai_khoan = 500000
tien_vao = so_du_tai_khoan + 200000
print("bien do so du:", tien_vao)
#Khai báo hằng quy ước THUE_VAT = 0.1 và tính tien_thue, tong_thanh_toan cho một sản phẩm có biến gia_goc = 250000.
THUE_VAT = 0.1
gia_goc = 250000
tien_thue = gia_goc * THUE_VAT
tong_thanh_toan = gia_goc + tien_thue
print("tong thanh toan:", tong_thanh_toan)