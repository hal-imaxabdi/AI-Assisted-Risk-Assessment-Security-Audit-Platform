# AuditShield

A web app for running cybersecurity audits based on the NIST Cybersecurity Framework 1.1. Track assets, score risks, assess controls and export PDF reports.

<p align="center">
  <img src="docs/screenshots/login.png" alt="Login page" width="49%">
  <img src="docs/screenshots/dashboard.png" alt="Dashboard" width="49%">
</p>

## Features

- Separate admin, auditor and auditee roles
- Likelihood × impact risk scoring
- Control assessment with evidence uploads
- Findings and PDF reports
- Optional local AI explanations (Ollama)

**Built with** Python, Flask, SQLite and ReportLab.

## Run it

```bash
python -m venv venv
venv\Scripts\activate        # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python seed_demo.py          # sample data
python app.py
```

Open http://localhost:5000 and use the passwords printed in the terminal on first setup.
