ho_ten = "Ph_Quan"
luong_mot_ngay = 850000
so_ngay_cong = 30
thuong = 1500000
co_muon_di = False
TY_LE_BAO_HIEM = 0.08
luong_co_ban = luong_mot_ngay * so_ngay_cong
dong_bao_hiem = luong_co_ban * TY_LE_BAO_HIEM
tien_lanh = luong_co_ban + thuong - dong_bao_hiem
print("luong co ban:", luong_co_ban)
print("tien dong bao hiem:", dong_bao_hiem )
print("tien nhan ve tui:", tien_lanh)