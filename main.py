import logging

# Cấu hình logging
logging.basicConfig(
    filename='tournament_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def setup_data():
    """Khởi tạo dữ liệu mẫu cho hệ thống."""
    return [
        {"match_id": "M01", "team_a": "T1", "team_b": "GenG", "score_a": 2, "score_b": 1, "status": "Completed"},
        {"match_id": "M02", "team_a": "JDG", "team_b": "BLG", "score_a": 0, "score_b": 0, "status": "Pending"}
    ]

def display_matches(match_list):
    """Hiển thị danh sách trận đấu."""
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
    else:
        print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
        print(f"{'Mã trận':<10} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | {'Trạng thái'}")
        print("-" * 65)
        for m in match_list:
            print(f"{m['match_id']:<10} | {m['team_a']:<15} | {m['team_b']:<15} | "
                  f"{m['score_a']}-{m['score_b']:<5} | {m['status']}")
    logging.info("User viewed the match list.")

def add_match(match_list):
    """Thêm một trận đấu mới vào hệ thống."""
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")
    m_id = input("Nhập mã trận đấu: ").strip()
    if not m_id:
        print("Mã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return

    if any(m['match_id'] == m_id for m in match_list):
        print(f"Lỗi: Mã trận đấu {m_id} đã tồn tại.")
        logging.warning(f"Match ID {m_id} already exists.")
        return

    t_a = input("Nhập tên Đội A: ").strip()
    t_b = input("Nhập tên Đội B: ").strip()
    if not t_a or not t_b:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    new_match = {"match_id": m_id, "team_a": t_a, "team_b": t_b, "score_a": 0, "score_b": 0, "status": "Pending"}
    match_list.append(new_match)
    print(f"Thành công: Đã thêm trận đấu {m_id}.")
    logging.info(f"Match {m_id} added successfully")

def update_score(match_list):
    """Cập nhật tỷ số trận đấu với cơ chế bắt lỗi nhập liệu."""
    m_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    match = next((m for m in match_list if m['match_id'] == m_id), None)
    
    if not match:
        print(f"Không tìm thấy trận đấu mang mã {m_id}.")
        logging.warning(f"User tried to update non-existing match {m_id}")
        return

    try:
        s_a = int(input("Nhập điểm Đội A: "))
        s_b = int(input("Nhập điểm Đội B: "))
        
        if s_a < 0 or s_b < 0:
            print("Điểm số phải lớn hơn hoặc bằng 0.")
            logging.error(f"Negative score input detected: {s_a if s_a < 0 else s_b}")
            return

        match['score_a'], match['score_b'] = s_a, s_b
        
        # Logic cập nhật trạng thái
        if s_a == 0 and s_b == 0:
            confirm = input("Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ")
            match['status'] = "Completed" if confirm.lower() == 'y' else "Pending"
        else:
            match['status'] = "Completed"
            
        print(f"Thành công: Đã cập nhật tỷ số trận đấu {m_id}.")
        logging.info(f"Match {m_id} score updated successfully")
    except ValueError as e:
        print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
        logging.error(f"Invalid score input. Error: {e}")

def determine_winner(match):
    """Hàm phụ trợ xác định người thắng."""
    try:
        if match['status'] == "Pending": return "Not Started"
        if match['score_a'] > match['score_b']: return match['team_a']
        if match['score_b'] > match['score_a']: return match['team_b']
        return "Draw"
    except KeyError:
        return "Error"

def generate_report(match_list):
    """Hiển thị báo cáo thống kê."""
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    completed = [m for m in match_list if m['status'] == "Completed"]
    if not completed:
        print("Chưa có trận đấu nào hoàn thành.")
    else:
        for m in completed:
            winner = determine_winner(m)
            print(f"{m['match_id']}: {m['team_a']} {m['score_a']}-{m['score_b']} {m['team_b']} | Kết quả: {winner}")
    print(f"Tổng số trận đã hoàn thành: {len(completed)}")
    logging.info("User generated tournament report.")

def main():
    matches = setup_data()
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả\n2. Thêm trận đấu mới\n3. Cập nhật tỷ số trận đấu\n4. Báo cáo thống kê\n5. Thoát chương trình")
        choice = input("Chọn chức năng (1-5): ")
        
        if choice == '1': display_matches(matches)
        elif choice == '2': add_match(matches)
        elif choice == '3': update_score(matches)
        elif choice == '4': generate_report(matches)
        elif choice == '5':
            logging.info("System exited.")
            break
        else:
            print("Lựa chọn không hợp lệ.")
            logging.warning("Invalid menu choice selected")

if __name__ == "__main__":
    main()