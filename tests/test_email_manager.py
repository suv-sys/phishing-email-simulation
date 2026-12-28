
import unittest

from email_manager import EmailManager


class TestEmailManager(unittest.TestCase):

    def setUp(self):
        self.manager = EmailManager()

    def test_load_emails(self):
        emails = self.manager.get_emails()

        self.assertIsInstance(emails, list)
        self.assertEqual(len(emails), 5)

    def test_email_has_required_fields(self):
        emails = self.manager.get_emails()

        required_fields = [
            "id",
            "sender",
            "sender_email",
            "subject",
            "body",
            "is_phishing"
        ]

        for email in emails:
            for field in required_fields:
                self.assertIn(field, email)

    def test_email_classification(self):
        phishing = self.manager.get_phishing_emails()
        legitimate = self.manager.get_legitimate_emails()

        self.assertEqual(len(phishing), 4)
        self.assertEqual(len(legitimate), 1)

    def test_get_email_by_id(self):
        email = self.manager.get_email_by_id(1)

        self.assertIsNotNone(email)
        self.assertEqual(email["id"], 1)

    def test_invalid_email_id(self):
        email = self.manager.get_email_by_id(999)

        self.assertIsNone(email)


if __name__ == "__main__":
    unittest.main()
