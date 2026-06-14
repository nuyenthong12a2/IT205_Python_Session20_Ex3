import logging

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)


matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed",
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending",
    },
]


def determine_winner(match):
    if match.get("status") == "Pending":
        return "Not Started"
    if match.get("score_a", 0) > match.get("score_b", 0):
        return match.get("team_a")
    elif match.get("score_a", 0) < match.get("score_b", 0):
        return match.get("team_b")
    else:
        return "Draw"


def display_matches(matches):
    if not matches:
        print("Hiện chưa có trận đấu nào trong hệ thống!")
        return
    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã Trận':<8}|{'Đội A':<10}|{'Đội B':<10}|{'Tỷ số':<8}|{'Trạng thái'}")
    print("-" * 60)
    for m in matches:
        print(
            f"{m['match_id']:<8}|{m['team_a']:<10}|{m['team_b']:<10}|{m['score_a']}-{m['score_b']:<7}|{m['status']}"
        )
    logging.info("User viewed the match list.")


def add_match(matches):
    print("\n---- THÊM TRẬN ĐẤU MỚI ----")
    match_id = input("Nhập mã trận đấu: ").strip()
    if not match_id:
        print("Mã trận đấu không được để trống!")
        logging.warning("User tried to add a match with empty match ID.")
        return
    if any(m["match_id"] == match_id for m in matches):
        print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
        logging.warning(f"Match ID {match_id} already exists.")
        return

    team_a = input("Nhập tên đội A: ").strip()
    team_b = input("Nhập tên đội B: ").strip()
    if not team_a or not team_b:
        print("Tên đội không được để trống!")
        logging.warning("User tried to add a match with empty team name.")
        return

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending",
    }
    matches.append(new_match)
    print(f"Thành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")


def update_score(matches):
    print("\n---- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ----")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    match = next((m for m in matches if m["match_id"] == match_id), None)

    if not match:
        print(f"Không tìm thấy trận đấu mang mã {match_id}")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return
    try:
        score_a = int(input("Nhập điểm Đội A: "))
        score_b = int(input("Nhập điểm Đội B: "))
        if score_a < 0 or score_b < 0:
            print("Điểm số phải lớn hơn hoặc bằng 0")
            logging.error(f"Negative score input detected")
            return
        match["score_a"], match["score_b"] = score_a, score_b
        match["status"] = "Completed"
        print("Thành công: Đã cập nhật tỷ số.")
        logging.info(f"Match {match_id} score updated successfully")
    except ValueError:
        print("Điểm số phải là số nguyên!")
        logging.error("Invalid score input (non-integer)")

def main():
    
 while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
    print(
        "1. Hiển thị lịch thi đấu và kết quả\n2. Thêm trận đấu mới\n3. Cập nhật tỷ số trận đấu\n4. Báo cáo thống kê\n5. Thoát"
    )
    choice = input("Chọn chức năng (1-5): ").strip()

    if choice == "1":
        display_matches(matches)
    elif choice == "2":
        add_match(matches)
    elif choice == "3":
        update_score(matches)
    elif choice == "5":
        print("Kết thúc chương trình rồi . Hẹn gặp lại bạn nhé ")
        break
    else:
        print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()
    