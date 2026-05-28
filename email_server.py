"""
LogMonitor Pro - Email Alert Backend
Flask SMTP server for sending automated alert emails from the dashboard.

Usage:
    pip install flask flask-cors
    python email_server.py

Server runs at: http://localhost:5000
"""

import smtplib
import logging
import json
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

# In-memory config store
email_config = {}


def send_email(subject, html_body, recipients):
    """Send an HTML email via SMTP using stored config."""
    cfg = email_config
    if not cfg:
        raise ValueError("Email not configured. POST /config/email first.")

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = cfg["username"]
    msg["To"] = ", ".join(recipients)
    msg.attach(MIMEText(html_body, "html"))

    host = cfg["smtp_host"]
    port = int(cfg["smtp_port"])
    sec = cfg.get("smtp_sec", "TLS").upper()

    logging.info(f"Connecting to {host}:{port} ({sec})")

    if sec == "SSL":
        server = smtplib.SMTP_SSL(host, port, timeout=10)
    else:
        server = smtplib.SMTP(host, port, timeout=10)
        if sec == "TLS":
            server.starttls()

    server.login(cfg["username"], cfg["password"])
    server.sendmail(cfg["username"], recipients, msg.as_string())
    server.quit()

    logging.info(f"Email sent to: {recipients}")


def build_alert_html(level, count, source, events):
    """Build a styled HTML email body for an alert."""
    color = "#e05252" if level == "ERROR" else "#e0a052"
    rows = ""
    for e in events[:10]:
        rows += f"""
        <tr>
            <td style="padding:6px 10px;border-bottom:1px solid #1e2a3a;color:#aac;">{e.get('time','')}</td>
            <td style="padding:6px 10px;border-bottom:1px solid #1e2a3a;color:{color};font-weight:bold;">{e.get('level','')}</td>
            <td style="padding:6px 10px;border-bottom:1px solid #1e2a3a;color:#8ab;">{e.get('source','')}</td>
            <td style="padding:6px 10px;border-bottom:1px solid #1e2a3a;color:#cde;">{e.get('msg','')}</td>
        </tr>"""

    return f"""
    <html><body style="background:#0a0e1a;font-family:monospace;color:#cde;padding:24px;">
    <div style="max-width:700px;margin:auto;background:#0d1525;border:1px solid #1e3a5f;border-radius:8px;overflow:hidden;">
        <div style="background:{color};padding:16px 24px;">
            <h2 style="margin:0;color:#fff;">⚠ LogMonitor Pro Alert</h2>
            <p style="margin:4px 0 0;color:#fff;opacity:0.85;">{level} threshold exceeded</p>
        </div>
        <div style="padding:20px 24px;">
            <table style="width:100%;border-collapse:collapse;margin-bottom:16px;">
                <tr>
                    <td style="padding:8px;color:#5ab4d4;font-weight:bold;">Level</td>
                    <td style="padding:8px;color:{color};font-weight:bold;">{level}</td>
                </tr>
                <tr>
                    <td style="padding:8px;color:#5ab4d4;font-weight:bold;">Event Count</td>
                    <td style="padding:8px;">{count}</td>
                </tr>
                <tr>
                    <td style="padding:8px;color:#5ab4d4;font-weight:bold;">Source</td>
                    <td style="padding:8px;">{source}</td>
                </tr>
                <tr>
                    <td style="padding:8px;color:#5ab4d4;font-weight:bold;">Time</td>
                    <td style="padding:8px;">{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</td>
                </tr>
            </table>
            <h3 style="color:#5ab4d4;border-bottom:1px solid #1e3a5f;padding-bottom:8px;">Recent Events</h3>
            <table style="width:100%;border-collapse:collapse;font-size:12px;">
                <thead>
                    <tr style="background:#0d1f3c;">
                        <th style="padding:8px 10px;text-align:left;color:#4a7ab5;">Time</th>
                        <th style="padding:8px 10px;text-align:left;color:#4a7ab5;">Level</th>
                        <th style="padding:8px 10px;text-align:left;color:#4a7ab5;">Source</th>
                        <th style="padding:8px 10px;text-align:left;color:#4a7ab5;">Message</th>
                    </tr>
                </thead>
                <tbody>{rows}</tbody>
            </table>
        </div>
        <div style="padding:12px 24px;background:#080d16;color:#2a5a8a;font-size:11px;">
            LogMonitor Pro · Automated Alert System · {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        </div>
    </div>
    </body></html>
    """


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "server": "LogMonitor Email Backend v1.0"})


@app.route("/config/email", methods=["POST"])
def config_email():
    global email_config
    data = request.get_json(force=True)
    email_config = {
        "smtp_host": data.get("smtp_host", "smtp.gmail.com"),
        "smtp_port": data.get("smtp_port", 587),
        "smtp_sec":  data.get("smtp_sec", "TLS"),
        "username":  data.get("username", ""),
        "password":  data.get("password", ""),
        "recipients": [r.strip() for r in data.get("recipients", "").split(",") if r.strip()],
        "subject_tpl": data.get("subject_tpl", "[LogMonitor] {level} alert — {count} events detected"),
    }
    logging.info(f"Email config saved for: {email_config['username']}")
    return jsonify({"status": "saved"})


@app.route("/email/test", methods=["POST"])
def test_email():
    try:
        cfg = email_config
        recipients = cfg.get("recipients", [])
        if not recipients:
            return jsonify({"status": "error", "message": "No recipients configured"}), 400

        subject = "[LogMonitor Pro] Test Alert — Connection Successful"
        html = build_alert_html("INFO", 1, "Test", [
            {"time": datetime.now().strftime("%H:%M:%S"), "level": "INFO",
             "source": "LogMonitor", "msg": "Test email from LogMonitor Pro dashboard"}
        ])
        send_email(subject, html, recipients)
        return jsonify({"status": "sent", "recipients": recipients})
    except Exception as e:
        logging.error(f"Test email failed: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/email/alert", methods=["POST"])
def send_alert():
    try:
        data = request.get_json(force=True)
        level   = data.get("level", "ERROR")
        count   = data.get("count", 0)
        source  = data.get("source", "Unknown")
        events  = data.get("events", [])

        cfg = email_config
        recipients = cfg.get("recipients", [])
        if not recipients:
            return jsonify({"status": "error", "message": "No recipients configured"}), 400

        tpl = cfg.get("subject_tpl", "[LogMonitor] {level} alert — {count} events detected")
        subject = tpl.format(level=level, count=count)
        html = build_alert_html(level, count, source, events)
        send_email(subject, html, recipients)
        return jsonify({"status": "sent", "recipients": recipients})
    except Exception as e:
        logging.error(f"Alert email failed: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500


if __name__ == "__main__":
    print("╔══════════════════════════════════════════════╗")
    print("║     LogMonitor Pro — Email Backend v1.0      ║")
    print("║     Running at: http://localhost:5000         ║")
    print("║     Press Ctrl+C to stop                     ║")
    print("╚══════════════════════════════════════════════╝")
    app.run(host="0.0.0.0", port=5000, debug=False)
