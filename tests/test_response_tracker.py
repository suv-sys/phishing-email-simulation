
import unittest
from unittest.mock import patch

from response_tracker import ResponseTracker


class TestResponseTracker(unittest.TestCase):

    def setUp(self):
        self.tracker = ResponseTracker()

        self.phishing_email = {
            "id": 1,
            "sender": "Rewards Team",
            "subject": "You Won a Gift Card!",
            "is_phishing": True
        }

        self.legitimate_email = {
            "id": 5,
            "sender": "College Administration",
            "subject": "Semester Examination Schedule",
            "is_phishing": False
        }

    @patch("response_tracker.save_interaction")
    def test_open_phishing_email(self, mock_save):
        result = self.tracker.record_action(
            self.phishing_email, "opened"
        )

        self.assertIsNone(result)
        mock_save.assert_called_once()

    @patch("response_tracker.save_interaction")
    def test_click_phishing_link(self, mock_save):
        result = self.tracker.record_action(
            self.phishing_email, "link_clicked"
        )

        self.assertEqual(result, 0)
        mock_save.assert_called_once()

    @patch("response_tracker.save_interaction")
    def test_click_legitimate_link(self, mock_save):
        result = self.tracker.record_action(
            self.legitimate_email, "link_clicked"
        )

        self.assertIsNone(result)
        mock_save.assert_called_once()

    @patch("response_tracker.save_interaction")
    def test_correct_phishing_report(self, mock_save):
        result = self.tracker.record_action(
            self.phishing_email, "reported"
        )

        self.assertEqual(result, 1)
        mock_save.assert_called_once()

    @patch("response_tracker.save_interaction")
    def test_false_phishing_report(self, mock_save):
        result = self.tracker.record_action(
            self.legitimate_email, "reported"
        )

        self.assertEqual(result, 0)
        mock_save.assert_called_once()

    def test_invalid_action(self):
        with self.assertRaises(ValueError):
            self.tracker.record_action(
                self.phishing_email, "invalid_action"
            )


if __name__ == "__main__":
    unittest.main()

