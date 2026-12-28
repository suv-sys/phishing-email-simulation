
EMAIL_TEMPLATES = [
    {
        "id": 1,
        "sender": "Rewards Team",
        "sender_email": "rewards@example.test",
        "subject": "Congratulations! You Won a Gift Card!",
        "body": (
            "Dear User,\n\n"
            "Congratulations! You have been selected to receive "
            "a special gift card.\n\n"
            "Claim your reward using the link below before it expires.\n\n"
            "Thank you,\nRewards Team"
        ),
        "link_text": "Claim Your Reward",
        "is_phishing": True,
        "warning_signs": [
            "Unexpected prize notification",
            "Creates urgency with an expiry warning",
            "Generic greeting instead of your name"
        ],
        "explanation": (
            "Unexpected prize messages that pressure recipients "
            "to act quickly are common phishing patterns."
        )
    },
    {
        "id": 2,
        "sender": "Account Security",
        "sender_email": "security@example.test",
        "subject": "Urgent: Your Account Needs Verification",
        "body": (
            "Dear Customer,\n\n"
            "We noticed unusual activity on your account. "
            "Please verify your account immediately to avoid "
            "temporary restrictions.\n\n"
            "Regards,\nAccount Security Team"
        ),
        "link_text": "Verify Account",
        "is_phishing": True,
        "warning_signs": [
            "Uses fear and urgency",
            "Requests immediate account verification",
            "Generic sender identity"
        ],
        "explanation": (
            "Phishing emails often use fear and urgency to make "
            "people act without checking the message."
        )
    },
    {
        "id": 3,
        "sender": "Delivery Support",
        "sender_email": "delivery@example.test",
        "subject": "Delivery Failed - Action Required",
        "body": (
            "Hello,\n\n"
            "We could not complete your recent delivery. "
            "Please review the delivery details using the link below.\n\n"
            "Thank you,\nDelivery Support"
        ),
        "link_text": "Track Package",
        "is_phishing": True,
        "warning_signs": [
            "Unexpected delivery problem",
            "Encourages clicking an unverified link",
            "Does not identify a specific order"
        ],
        "explanation": (
            "Fake delivery notifications can trick recipients "
            "into visiting suspicious websites."
        )
    },
    {
        "id": 4,
        "sender": "Password Support",
        "sender_email": "password@example.test",
        "subject": "Password Reset Request",
        "body": (
            "Dear User,\n\n"
            "A password reset request has been initiated for "
            "your account. If you did not request this change, "
            "review the activity using the link below.\n\n"
            "Regards,\nPassword Support"
        ),
        "link_text": "Review Account Activity",
        "is_phishing": True,
        "warning_signs": [
            "Unexpected password reset notification",
            "Encourages action through an unverified link",
            "Sender identity cannot be independently verified"
        ],
        "explanation": (
            "Unexpected password reset messages should be checked "
            "through the official website or application, not "
            "through an email link."
        )
    },
    {
        "id": 5,
        "sender": "College Administration",
        "sender_email": "admin@college.example.test",
        "subject": "Notice: Semester Examination Schedule",
        "body": (
            "Dear Students,\n\n"
            "The semester examination schedule will be shared "
            "through the official college notice board.\n\n"
            "Please check the college portal for further updates.\n\n"
            "Regards,\nCollege Administration"
        ),
        "link_text": None,
        "is_phishing": False,
        "warning_signs": [],
        "explanation": (
            "This is a simulated legitimate announcement. "
            "It directs students to the official college portal "
            "rather than asking them to follow an unexpected link."
        )
    }
]
