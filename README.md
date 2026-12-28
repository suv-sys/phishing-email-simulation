# Phishing Email Simulation

A Python-based educational application that simulates phishing emails in a controlled local environment. It helps users understand common phishing techniques, identify suspicious messages, and improve email security awareness.

## Features

- **Simulated Email Inbox:** Displays five fictional emails, including phishing and legitimate examples.
- **Phishing Email Simulation:** Demonstrates common social engineering techniques.
- **Email Preview:** Allows users to inspect sender details, subjects, and message content.
- **Interaction Tracking:** Records email openings, simulated link clicks, and phishing reports.
- **Awareness Dashboard:** Displays email interactions, unsafe clicks, correct reports, false reports, and an awareness score.
- **Data Visualization:** Presents interaction statistics using charts.
- **Simulation Reset:** Allows users to clear stored interaction records and restart the simulation.

## Technologies Used

- Python
- CustomTkinter
- SQLite
- Matplotlib
- Tkinter
- Unittest

## Project Structure

```text
phishing-email-simulation/
│
├── main.py
├── database.py
├── email_manager.py
├── response_tracker.py
├── awareness_report.py
├── dashboard.py
│
├── templates/
│   └── email_templates.py
│
├── database/
│
├── screenshots/
│
├── tests/
│   ├── test_database.py
│   ├── test_email_manager.py
│   └── test_response_tracker.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/phishing-email-simulation.git
cd phishing-email-simulation
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python main.py
```

## Run Automated Tests

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

## Screenshots

Screenshots of the application interface and awareness dashboard are available in the `screenshots/` directory.

## Learning Outcomes

- Understand common phishing techniques and social engineering patterns.
- Identify suspicious email characteristics.
- Understand how user interactions can be tracked.
- Learn how phishing awareness can be measured and improved.
- Gain practical experience with Python GUI development and SQLite database integration.

## Safety and Usage

This project is designed strictly for educational purposes.

- All email examples use fictional senders and simulated content.
- Links are simulated within the local application.
- No real emails are sent.
- No real credentials or sensitive information are collected.

## Author

**Suvarna**

Cybersecurity Learning Project