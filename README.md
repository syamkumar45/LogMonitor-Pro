# LogMonitor Pro — SOC Log Monitoring Dashboard

A production-grade, single-file real-time log monitoring tool built for SOC environments.

## Features
- Live dashboard with severity-based alert triage (Error / Warn / Info)
- Multi-source log filtering: Security, System, Application, File Upload
- Splunk HEC connector with configurable SPL query templates and poll intervals
- Python Flask email backend — SMTP/STARTTLS alerts with independent cooldown timers
- Webhook dispatch for Slack, Microsoft Teams, PagerDuty, and Discord
- In-browser inputs.conf generator and one-click CSV export

## Tech Stack
`Splunk` `SPL` `Python` `Flask` `SMTP` `HTML/JS` `Webhooks` `SIEM`

## Project Structure
LogMonitor-Pro/
├── LogMonitor_Pro.html     # Full dashboard (single-file, open in browser)
├── email_server.py         # Python Flask SMTP backend
└── README.md
## Setup

### Dashboard
Just open `LogMonitor_Pro.html` in any browser — no install needed.

### Email Backend
```bash
pip install flask flask-cors
python email_server.py
```
Then fill in SMTP config inside the dashboard's Webhooks & Email page.

### Splunk Integration
1. Enable HTTP Event Collector (HEC) in Splunk
2. Enter your HEC token and host in the dashboard's Splunk Connect page
3. Download the generated `inputs.conf` and place it in:
   `C:\Program Files\SplunkUniversalForwarder\etc\system\local\`
4. Restart SplunkForwarder service

## Alert Logic
- Error alert fires when ≥5 ERROR events appear in the rolling buffer
- Warning alert fires when ≥15 WARN events appear
- Both have independent 5-minute cooldown timers
- Alerts dispatch simultaneously to dashboard, email, and webhooks

## Screenshots
> Dashboard · Alert Center · Splunk Connect · Webhooks Config

## Certifications Context
Built as a practical application of concepts from:
- EC-Council Digital Forensics Essentials
- EC-Council Ethical Hacking Essentials
- INFOSEC Cyber Incident Response
