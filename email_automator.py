"""
Email Automator
A simple Python script to send automated emails via SMTP (Gmail).

Setup:
1. Use a Gmail account
2. Generate an App Password: Google Account > Security > 2-Step Verification > App Passwords
3. Set the SENDER_EMAIL and SENDER_PASSWORD (app password) below or as environment variables
"""

import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


# --- Configuration ---
SENDER_EMAIL = os.environ.get("SENDER_EMAIL", "your_email@gmail.com")
SENDER_PASSWORD = os.environ.get("SENDER_PASSWORD", "your_app_password")
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587


def send_email(to_email: str, subject: str, body: str, html: bool = False) -> bool:
    """
    Send an automated email.

    Args:
        to_email: Recipient email address
        subject: Email subject line
        body: Email body content
        html: If True, send body as HTML; otherwise plain text

    Returns:
        True if sent successfully, False otherwise
    """
    msg = MIMEMultipart()
    msg["From"] = SENDER_EMAIL
    msg["To"] = to_email
    msg["Subject"] = subject

    content_type = "html" if html else "plain"
    msg.attach(MIMEText(body, content_type))

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)
        print(f"Email sent successfully to {to_email}")
        return True
    except Exception as e:
        print(f"Failed to send email: {e}")
        return False


if __name__ == "__main__":
    # Example usage: send a test automated email
    recipient = SENDER_EMAIL  # send to self for testing
    subject = "Automated Email Test"
    body = "This is a test email sent automatically by email_automator.py"

    send_email(recipient, subject, body)
