import sys
import os 
from main import determine_winner



def run_tests():
    print("--- ĐANG CHẠY KIỂM THỬ ---")

    # Test 1: Đội A thắng
    match1 = {
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 0,
        "status": "Completed",
    }
    result1 = determine_winner(match1)
    assert result1 == "T1", f"Test 1 thất bại: Mong đợi T1, nhận được {result1}"
    print("Test 1: Đội A thắng - OK")

    # Test 2: Trận hòa
    match2 = {
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 1,
        "score_b": 1,
        "status": "Completed",
    }
    result2 = determine_winner(match2)
    assert result2 == "Draw", f"Test 2 thất bại: Mong đợi Draw, nhận được {result2}"
    print("Test 2: Trận hòa - OK")

    # Test 3: Trận chưa đấu
    match3 = {"status": "Pending"}
    result3 = determine_winner(match3)
    assert (
        result3 == "Not Started"
    ), f"Test 3 thất bại: Mong đợi Not Started, nhận được {result3}"
    print("Test 3: Trận chưa diễn ra - OK")

    print("\n=> TẤT CẢ CÁC BÀI KIỂM THỬ ĐỀU THÀNH CÔNG!")


if __name__ == "__main__":
    run_tests()
