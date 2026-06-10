# Dữ liệu từ API (Tên, Số trận, MMR)
player_records = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi: Thiếu trường MMR
    ("Optimus", 100, "N/A")   # Lỗi: MMR không phải là số
]

def calculate_bonus(matches, mmr):
    """Hàm chuyên biệt để tính toán tiền thưởng RP"""
    # Ép kiểu mmr sang int để tính toán, nếu mmr là "N/A" sẽ bắn ra ValueError
    return (matches * 10) + (int(mmr) * 0.5)

def process_rewards(records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in records:
        # Luôn lấy tên ở index 0 để thông báo lỗi nếu cần
        player_name = record[0]
        
        try:
            # Thử trích xuất dữ liệu và tính toán
            matches = record[1]
            mmr = record[2] # Có thể gây IndexError
            
            bonus_rp = calculate_bonus(matches, mmr) # Có thể gây ValueError
            print(f"Tuyển thủ {player_name} nhận được {bonus_rp} RP")
            
        except IndexError:
            # Bẫy lỗi thiếu phần tử trong Tuple
            print(f"Tuyển thủ {player_name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue # Tiếp tục xử lý tuyển thủ tiếp theo
            
        except ValueError:
            # Bẫy lỗi dữ liệu MMR không phải là số
            print(f"Tuyển thủ {player_name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue # Tiếp tục xử lý tuyển thủ tiếp theo
            
    print("--- HOÀN TẤT ---")

# Chạy hệ thống trao thưởng
process_rewards(player_records)