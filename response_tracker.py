
from database import initialize_database, save_interaction


class ResponseTracker:

    def __init__(self):
        initialize_database()

    def record_action(self, email, action):

        is_phishing = email["is_phishing"]

        if action == "opened":
            is_correct = None

        elif action == "link_clicked":
            if is_phishing:
                is_correct = 0
            else:
                is_correct = None

        elif action == "reported":
            if is_phishing:
                is_correct = 1
            else:
                is_correct = 0

        else:
            raise ValueError("Invalid interaction action")

        save_interaction(
            email_id=email["id"],
            sender=email["sender"],
            subject=email["subject"],
            action=action,
            is_phishing=is_phishing,
            is_correct=is_correct
        )

        return is_correct
