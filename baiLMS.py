import json
import os

FILENAME = "data.json"

players = []
if os.path.exists(FILENAME):
    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            players = json.load(f)
    except Exception:
        players = []
else:
    try:
        with open(FILENAME, "w", encoding="utf-8") as f:
            json.dump([], f, ensure_ascii=False, indent=4)
    except Exception:
        pass

print("="*30 + " MENU CHỨC NĂNG " + "="*30)
print("1. Hiển thị danh sách cầu thủ                                         ")
print("2. Thêm mới cầu thủ                                                   ")
print("3. Cập nhật thông tin cầu thủ                                         ")
print("4. Xoá cầu thủ                                                        ")
print("5. Tìm kiếm cầu thủ                                                   ")
print("6. Sắp xếp danh sách cầu thủ                                          ")
print("7. Thống kê cầu thủ theo danh hiệu                                    ")
print("8. Thống kê số lượng cầu thủ theo danh hiệu                           ")
print("9. Hiển thị danh sách cầu thủ có nhiều danh hiệu và ít danh hiệu nhất ")
print("10. Thoát                                         ")
print("="*76)
print("* Lưu ý: Menu chỉ hiển thị 1 lần ở trên cùng. Hãy chọn số chức năng bên dưới.")

while True:
    print("\n" + "-"*76)
    choice = input("Nhập lựa chọn của bạn (1-10): ").strip()
    print("-"*76)
    
    if choice == '1':
        if not players:
            print("Danh sách cầu thủ hiện đang trống!")
        else:
            print("\n" + "="*85)
            print(f"{'Mã CT':<10}{'Tên Cầu Thủ':<20}{'Số Trận':<10}{'Bàn Thắng':<12}{'Kiến Tạo':<10}{'Điểm TT':<10}{'Danh Hiệu':<10}")
            print("="*85)
            for p in players:
                print(f"{p['ma_ct']:<10}{p['ten_ct']:<20}{p['so_tran']:<10}{p['ban_thang']:<12}{p['kien_tao']:<10}{p['diem_thanh_tich']:<10}{p['danh_hieu']:<10}")
            print("="*85)

    elif choice == '2':
        print("\n--- THÊM MỚI CẦU THỦ ---")
        
        while True:
            ma_ct = input("Nhập Mã CT: ").strip().upper()
            if not ma_ct:
                print("Mã cầu thủ không được để trống!")
                continue
            
            trung_ma = False
            for p in players:
                if p['ma_ct'] == ma_ct:
                    trung_ma = True
                    break
            
            if trung_ma:
                print("Mã cầu thủ đã tồn tại! Vui lòng nhập mã khác.")
            else:
                break
                
        ten_ct = input("Nhập Tên cầu thủ: ").strip()
        
        while True:
            try:
                so_tran = int(input("Nhập Số trận: "))
                if so_tran >= 0: break
                print("Số trận phải lớn hơn hoặc bằng 0.")
            except ValueError:
                print("Vui lòng nhập một số nguyên hợp lệ.")
                
        while True:
            try:
                ban_thang = int(input("Nhập Số bàn thắng: "))
                if ban_thang >= 0: break
                print("Số bàn thắng phải lớn hơn hoặc bằng 0.")
            except ValueError:
                print("Vui lòng nhập một số nguyên hợp lệ.")
                
        while True:
            try:
                kien_tao = int(input("Nhập Số kiến tạo: "))
                if kien_tao >= 0: break
                print("Số kiến tạo phải lớn hơn hoặc bằng 0.")
            except ValueError:
                print("Vui lòng nhập một số nguyên hợp lệ.")
        
        diem_thanh_tich = (ban_thang * 2) + kien_tao
        if diem_thanh_tich > 40:
            danh_hieu = "Vàng"
        elif diem_thanh_tich > 20:
            danh_hieu = "Bạc"
        else:
            danh_hieu = "Đồng"
            
        new_player = {
            "ma_ct": ma_ct,
            "ten_ct": ten_ct,
            "so_tran": so_tran,
            "ban_thang": ban_thang,
            "kien_tao": kien_tao,
            "diem_thanh_tich": diem_thanh_tich,
            "danh_hieu": danh_hieu
        }
        players.append(new_player)
        
        with open(FILENAME, "w", encoding="utf-8") as f:
            json.dump(players, f, ensure_ascii=False, indent=4)
        print(f"Thêm thành công cầu thủ {ten_ct}!")

    elif choice == '3':
        print("\n--- CẬP NHẬT CHỈ SỐ CẦU THỦ ---")
        ma_ct = input("Nhập Mã CT cần cập nhật: ").strip().upper()
        
        found = False
        for p in players:
            if p['ma_ct'] == ma_ct:
                found = True
                print(f"Tìm thấy cầu thủ: {p['ten_ct']}")
                
                while True:
                    try:
                        p['ban_thang'] = int(input(f"Nhập số Bàn thắng mới (Hiện tại: {p['ban_thang']}): "))
                        if p['ban_thang'] >= 0: break
                        print("Số bàn thắng phải lớn hơn hoặc bằng 0.")
                    except ValueError:
                        print("Vui lòng nhập số nguyên hợp lệ.")
                        
                while True:
                    try:
                        p['kien_tao'] = int(input(f"Nhập số Kiến tạo mới (Hiện tại: {p['kien_tao']}): "))
                        if p['kien_tao'] >= 0: break
                        print("Số kiến tạo phải lớn hơn hoặc bằng 0.")
                    except ValueError:
                        print("Vui lòng nhập số nguyên hợp lệ.")
                
                p['diem_thanh_tich'] = (p['ban_thang'] * 2) + p['kien_tao']
                if p['diem_thanh_tich'] > 40:
                    p['danh_hieu'] = "Vàng"
                elif p['diem_thanh_tich'] > 20:
                    p['danh_hieu'] = "Bạc"
                else:
                    p['danh_hieu'] = "Đồng"
                
                # Lưu file dữ liệu mới
                with open(FILENAME, "w", encoding="utf-8") as f:
                    json.dump(players, f, ensure_ascii=False, indent=4)
                print("Cập nhật thông tin và tính lại danh hiệu thành công!")
                break
                
        if not found:
            print("Không tìm thấy cầu thủ có mã vừa nhập.")

    elif choice == '4':
        print("\n--- XÓA CẦU THỦ ---")
        ma_ct = input("Nhập Mã CT cần xóa: ").strip().upper()
        
        found = False
        for p in players:
            if p['ma_ct'] == ma_ct:
                found = True
                confirm = input(f"Bạn có chắc muốn xóa cầu thủ {p['ten_ct']}? (y/n): ").strip().lower()
                if confirm == 'y':
                    players.remove(p)
                    # Ghi lại file sau khi xóa
                    with open(FILENAME, "w", encoding="utf-8") as f:
                        json.dump(players, f, ensure_ascii=False, indent=4)
                    print("Đã xóa cầu thủ thành công.")
                else:
                    print("Hủy thao tác xóa.")
                break
                
        if not found:
            print("Không tìm thấy cầu thủ có mã vừa nhập.")

    elif choice == '5':
        print("\n--- TÌM KIẾM CẦU THỦ ---")
        keyword = input("Nhập Tên (gần đúng) hoặc Mã cầu thủ cần tìm: ").strip().lower()
        
        results = []
        for p in players:
            if keyword in p['ten_ct'].lower() or keyword == p['ma_ct'].lower():
                results.append(p)
                
        if results:
            print(f"\nTìm thấy {len(results)} kết quả thỏa mãn:")
            print("="*85)
            print(f"{'Mã CT':<10}{'Tên Cầu Thủ':<20}{'Số Trận':<10}{'Bàn Thắng':<12}{'Kiến Tạo':<10}{'Điểm TT':<10}{'Danh Hiệu':<10}")
            print("="*85)
            for p in results:
                print(f"{p['ma_ct']:<10}{p['ten_ct']:<20}{p['so_tran']:<10}{p['ban_thang']:<12}{p['kien_tao']:<10}{p['diem_thanh_tich']:<10}{p['danh_hieu']:<10}")
            print("="*85)
        else:
            print("Không tìm thấy cầu thủ nào phù hợp.")

    elif choice == '6':
        if not players:
            print("Danh sách trống, không thể sắp xếp.")
        else:
            print("\n--- SẮP XẾP DANH SÁCH ---")
            print("1. Sắp xếp theo Điểm thành tích giảm dần")
            print("2. Sắp xếp theo Bàn thắng giảm dần")
            sort_choice = input("Chọn kiểu sắp xếp (1-2): ").strip()
            
            if sort_choice == '1':

                sorted_players = list(players)
                n = len(sorted_players)
                for i in range(n):
                    for j in range(0, n-i-1):
                        if sorted_players[j]['diem_thanh_tich'] < sorted_players[j+1]['diem_thanh_tich']:
                            sorted_players[j], sorted_players[j+1] = sorted_players[j+1], sorted_players[j]
                            
                print("\n[DANH SÁCH SAU KHI SẮP XẾP THEO ĐIỂM THÀNH TÍCH GIẢM DẦN]")
                print("="*85)
                print(f"{'Mã CT':<10}{'Tên Cầu Thủ':<20}{'Số Trận':<10}{'Bàn Thắng':<12}{'Kiến Tạo':<10}{'Điểm TT':<10}{'Danh Hiệu':<10}")
                print("="*85)
                for p in sorted_players:
                    print(f"{p['ma_ct']:<10}{p['ten_ct']:<20}{p['so_tran']:<10}{p['ban_thang']:<12}{p['kien_tao']:<10}{p['diem_thanh_tich']:<10}{p['danh_hieu']:<10}")
                print("="*85)
                
            elif sort_choice == '2':
                sorted_players = list(players)
                n = len(sorted_players)
                for i in range(n):
                    for j in range(0, n-i-1):
                        if sorted_players[j]['ban_thang'] < sorted_players[j+1]['ban_thang']:
                            sorted_players[j], sorted_players[j+1] = sorted_players[j+1], sorted_players[j]
                            
                print("\n[DANH SÁCH SAU KHI SẮP XẾP THEO BÀN THẮNG GIẢM DẦN]")
                print("="*85)
                print(f"{'Mã CT':<10}{'Tên Cầu Thủ':<20}{'Số Trận':<10}{'Bàn Thắng':<12}{'Kiến Tạo':<10}{'Điểm TT':<10}{'Danh Hiệu':<10}")
                print("="*85)
                for p in sorted_players:
                    print(f"{p['ma_ct']:<10}{p['ten_ct']:<20}{p['so_tran']:<10}{p['ban_thang']:<12}{p['kien_tao']:<10}{p['diem_thanh_tich']:<10}{p['danh_hieu']:<10}")
                print("="*85)
            else:
                print("Lựa chọn kiểu sắp xếp không hợp lệ.")

    elif choice == '7' or choice == '8':
        print("\n--- THỐNG KÊ SỐ LƯỢNG THEO DANH HIỆU ---")
        count_vang = 0
        count_bac = 0
        count_dong = 0
        
        for p in players:
            dh = p.get('danh_hieu', 'Đồng')
            if dh == "Vàng": count_vang += 1
            elif dh == "Bạc": count_bac += 1
            else: count_dong += 1
                
        print(f"  - Danh hiệu Vàng: {count_vang} cầu thủ")
        print(f"  - Danh hiệu Bạc : {count_bac} cầu thủ")
        print(f"  - Danh hiệu Đồng: {count_dong} cầu thủ")

    elif choice == '9':
        if not players:
            print("Danh sách trống, không thể thống kê danh hiệu.")
        else:
            print("\n--- CẦU THỦ CÓ DANH HIỆU CAO NHẤT VÀ THẤP NHẤT ---")
            
            max_tier = -1
            min_tier = 4
            
            for p in players:
                dh = p['danh_hieu']
                if dh == "Vàng": tier = 3
                elif dh == "Bạc": tier = 2
                else: tier = 1
                
                if tier > max_tier: max_tier = tier
                if tier < min_tier: min_tier = tier
            
            max_players = []
            min_players = []
            for p in players:
                dh = p['danh_hieu']
                if dh == "Vàng": tier = 3
                elif dh == "Bạc": tier = 2
                else: tier = 1
                
                if tier == max_tier: max_players.append(p)
                if tier == min_tier: min_players.append(p)
            
            print(f"\n[Cầu thủ có danh hiệu CAO NHẤT hiện tại (Bậc quy đổi: {max_tier})]:")
            print("="*85)
            print(f"{'Mã CT':<10}{'Tên Cầu Thủ':<20}{'Số Trận':<10}{'Bàn Thắng':<12}{'Kiến Tạo':<10}{'Điểm TT':<10}{'Danh Hiệu':<10}")
            print("="*85)
            for p in max_players:
                print(f"{p['ma_ct']:<10}{p['ten_ct']:<20}{p['so_tran']:<10}{p['ban_thang']:<12}{p['kien_tao']:<10}{p['diem_thanh_tich']:<10}{p['danh_hieu']:<10}")
            print("="*85)
            
            # In danh sách cầu thủ có danh hiệu thấp nhất
            print(f"\n[Cầu thủ có danh hiệu THẤP NHẤT hiện tại (Bậc quy đổi: {min_tier})]:")
            print("="*85)
            print(f"{'Mã CT':<10}{'Tên Cầu Thủ':<20}{'Số Trận':<10}{'Bàn Thắng':<12}{'Kiến Tạo':<10}{'Điểm TT':<10}{'Danh Hiệu':<10}")
            print("="*85)
            for p in min_players:
                print(f"{p['ma_ct']:<10}{p['ten_ct']:<20}{p['so_tran']:<10}{p['ban_thang']:<12}{p['kien_tao']:<10}{p['diem_thanh_tich']:<10}{p['danh_hieu']:<10}")
            print("="*85)
    elif choice == '10':
        print("\nCảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
        break
        
    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 10.")