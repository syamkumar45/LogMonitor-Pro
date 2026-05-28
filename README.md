# LogMonitor Pro — SOC Log Monitoring Dashboard

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python)
![Splunk](https://img.shields.io/badge/Splunk-SIEM-green?style=flat-square)
![Flask](https://img.shields.io/badge/Flask-Email%20Backend-lightgrey?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)

A production-grade, single-file real-time log monitoring and alerting tool built to replicate enterprise SOC workflows — featuring live dashboards, Splunk SIEM integration, automated email/webhook alerts, and drag-and-drop log file analysis.

---

## Features

- **Live Dashboard** — real-time event charts, severity counters, source breakdown
- **Alert Triage** — auto-fires alerts when error/warning thresholds are crossed, with independent cooldown timers
- **Multi-source Filtering** — filter by Security / System / Application / File Upload, level, or keyword
- **Splunk HEC Connector** — configurable host, token, SPL query templates, and poll intervals
- **Email Alerts** — Python Flask SMTP backend with Gmail/STARTTLS support and HTML-formatted alert emails
- **Webhook Dispatch** — Slack, Microsoft Teams, PagerDuty, Discord with live JSON payload preview
- **Log File Upload** — drag-and-drop `.log` / `.txt` parsing with auto-severity detection
- **inputs.conf Generator** — in-browser config builder and one-click download
- **CSV Export** — export filtered log data anytime

---

## Project Structure

```
LogMonitor-Pro/
├── LogMonitor_Pro.html     # Full dashboard — open in any browser, no install needed
├── email_server.py         # Python Flask SMTP backend for email alerts
├── requirements.txt        # Python dependencies
└── README.md
```

---

## Quick Start

### Dashboard
Just open `LogMonitor_Pro.html` in Chrome or Edge — no server or install needed.

### Email Backend
```bash
pip install -r requirements.txt
python email_server.py
```
Server runs at `http://localhost:5000`. Fill in SMTP config inside the dashboard's **Webhooks & Email** page.

### Splunk Integration
1. Enable HTTP Event Collector (HEC) in your Splunk instance
2. Enter your HEC token and host in the dashboard's **Splunk Connect** page
3. Download the generated `inputs.conf` and place it at:
```
C:\Program Files\SplunkUniversalForwarder\etc\system\local\inputs.conf
```
4. Restart SplunkForwarder via `services.msc`

---

## Alert Logic

| Alert Type | Threshold | Cooldown |
|------------|-----------|----------|
| Error spike | ≥ 5 ERROR events in buffer | 5 minutes |
| Warning spike | ≥ 15 WARN events in buffer | 5 minutes |

Both timers are independent — one firing does not delay the other. Alerts dispatch simultaneously to the dashboard panel, email, and configured webhooks.

---

## API Endpoints (email_server.py)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Server status check |
| POST | `/config/email` | Save SMTP configuration |
| POST | `/email/test` | Send a test alert email |
| POST | `/email/alert` | Trigger a real alert email |

---

## Tech Stack

`Splunk` · `SPL` · `Python 3` · `Flask` · `Flask-CORS` · `SMTP/STARTTLS` · `HTML/CSS/JS` · `Chart.js` · `Webhooks`

---

## Certifications Context

Built as a practical application of concepts from:
- EC-Council Digital Forensics Essentials (DFE)
- EC-Council Ethical Hacking Essentials (EHE)
- INFOSEC Cyber Incident Response

---

## Disclaimer

> This tool is intended for authorized monitoring and educational purposes only.
> Always obtain proper authorization before deploying in any environment.
