
from database import get_all_interactions


def generate_awareness_report():

    records = get_all_interactions()

    total_opened = 0
    correct_reports = 0
    unsafe_clicks = 0
    false_reports = 0

    for record in records:

        action = record["action"]
        is_phishing = record["is_phishing"]
        is_correct = record["is_correct"]

        if action == "opened":
            total_opened += 1

        elif action == "reported":

            if is_phishing and is_correct == 1:
                correct_reports += 1

            elif not is_phishing and is_correct == 0:
                false_reports += 1

        elif action == "link_clicked":

            if is_phishing:
                unsafe_clicks += 1

    total_decisions = (
        correct_reports + unsafe_clicks + false_reports
    )

    correct_decisions = correct_reports

    if total_decisions > 0:
        awareness_score = round(
            (correct_decisions / total_decisions) * 100
        )
    else:
        awareness_score = 0

    report = {
        "total_opened": total_opened,
        "correct_reports": correct_reports,
        "unsafe_clicks": unsafe_clicks,
        "false_reports": false_reports,
        "awareness_score": awareness_score
    }

    return report


if __name__ == "__main__":

    report = generate_awareness_report()

    print("\nPHISHING AWARENESS REPORT")
    print("=" * 40)

    print(f"Total emails opened: {report['total_opened']}")
    print(f"Correct phishing reports: {report['correct_reports']}")
    print(f"Unsafe link clicks: {report['unsafe_clicks']}")
    print(f"False reports: {report['false_reports']}")
    print(f"Awareness score: {report['awareness_score']}%")

    print("=" * 40)
