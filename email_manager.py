
from templates.email_templates import EMAIL_TEMPLATES


class EmailManager:

    def __init__(self):
        self.emails = EMAIL_TEMPLATES

    def get_emails(self):
        return self.emails

    def get_email_by_id(self, email_id):
        for email in self.emails:
            if email["id"] == email_id:
                return email
        return None

    def get_phishing_emails(self):
        return [
            email for email in self.emails
            if email["is_phishing"]
        ]

    def get_legitimate_emails(self):
        return [
            email for email in self.emails
            if not email["is_phishing"]
        ]
