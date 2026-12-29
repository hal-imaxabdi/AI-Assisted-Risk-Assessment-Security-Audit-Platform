# AuditShield

A web app for running a cybersecurity audit of a university’s IT systems, based on the NIST Cybersecurity Framework (CSF) 1.1.

![Dashboard](docs/screenshots/dashboard.png)

## What it does

1. **List assets** such as servers, apps and databases.
2. **Record vulnerabilities** and score each risk (likelihood × impact).
3. **Assess controls** and upload evidence.
4. **Track findings** that the auditee can respond to.
5. **Export PDF reports.**

It has three roles: admin, auditor and auditee. An optional local AI model can explain vulnerabilities in plain language.

| Risk matrix | Control checklist |
|---|---|
| ![Risk matrix](docs/screenshots/risk.png) | ![Checklist](docs/screenshots/checklist.png) |

## Built with

Python, Flask, SQLite, ReportLab and Ollama (optional).

## Run it

```bash
python -m venv venv
venv\Scripts\activate        # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python seed_demo.py          # optional sample data
python app.py
```

Open http://localhost:5000. Passwords for `admin`, `auditor` and `auditee` are printed in the terminal the first time the database is created.

For the AI explainer, install [Ollama](https://ollama.com) and run `ollama pull phi3:mini`.

## Security

Hashed passwords, CSRF protection, server-side role checks, login rate limiting and a Content Security Policy.

## Tests

```bash
pip install pytest
python -m pytest
```

## Limitations

- Covers 51 selected CSF 1.1 subcategories, not the full set.
- Report recommendations are rule-based, not AI.
- Meant for local demos, not production.

## Background

Started as a university team project and was later rebuilt by the repository owner.
