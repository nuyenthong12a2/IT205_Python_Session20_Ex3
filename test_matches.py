import unittest
# Giả sử hàm determine_winner nằm trong file main.py
from main import determine_winner

class TestTournamentLogic(unittest.TestCase):

    def test_team_a_wins(self):
        """Test case 1: Đội A thắng (score_a > score_b)"""
        match = {
            "match_id": "M01",
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 2,
            "score_b": 0,
            "status": "Completed"
        }
        self.assertEqual(determine_winner(match), "T1")

    def test_match_draw(self):
        """Test case 2: Trận đấu hòa (score_a == score_b và đã hoàn thành)"""
        match = {
            "match_id": "M02",
            "team_a": "JDG",
            "team_b": "BLG",
            "score_a": 1,
            "score_b": 1,
            "status": "Completed"
        }
        self.assertEqual(determine_winner(match), "Draw")

    def test_match_pending(self):
        """Test case 3: Trận đấu chưa diễn ra (status = "Pending")"""
        match = {
            "match_id": "M03",
            "team_a": "G2",
            "team_b": "FNC",
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }
        self.assertEqual(determine_winner(match), "Not Started")

    def test_team_b_wins(self):
        """Test case bổ sung: Đội B thắng"""
        match = {
            "match_id": "M04",
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 1,
            "score_b": 2,
            "status": "Completed"
        }
        self.assertEqual(determine_winner(match), "GenG")

if __name__ == '__main__':
    unittest.main()