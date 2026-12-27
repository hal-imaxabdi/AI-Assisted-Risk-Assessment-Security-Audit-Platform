# AuditShield

Web platform for running NIST Cybersecurity Framework (CSF 1.1) audits of university IT systems.

**Stack:** Python, Flask, SQLite, ReportLab, GSAP, Lenis, Ollama (optional)

## Features

- Role-based access for administrators, auditors and auditees
- Asset inventory with confidentiality, integrity and availability ratings
- OWASP/CWE vulnerability mapping with generated checklists
- Likelihood × impact risk scoring
- Assessment of 51 CSF controls with evidence uploads
- Compliance scoring, findings and auditee responses
- PDF audit and risk reports
- Vulnerability explanations from a local language model

## Security

- Salted password hashing and random first-run passwords
- CSRF protection on all POST requests
- Server-side role checks and login rate limiting
- Authenticated access to evidence files
- Output escaping in HTML and PDF reports
- Content Security Policy, subresource integrity and hardened session cookies

## Setup

```bash
python -m venv venv
venv\Scripts\activate        # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://localhost:5000. Account passwords are printed in the terminal on first run.

| Variable | Purpose |
|----------|---------|
| `SECRET_KEY` | Session signing key |
| `ADMIN_PASSWORD`, `AUDITOR_PASSWORD`, `AUDITEE_PASSWORD` | Initial passwords |
| `HTTPS=1` | Secure cookies |
| `OLLAMA_URL`, `OLLAMA_MODEL` | Model endpoint and name (default `phi3:mini`) |

For the AI explainer, install [Ollama](https://ollama.com) and run `ollama pull phi3:mini`.

## Background

Originally a university team project, since rebuilt by the repository owner.
