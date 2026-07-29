import smtplib
from email.mime.text import MIMEText

from app.config import EMAIL, EMAIL_PASSWORD


def send_otp_email(receiver_email: str, otp: str):
    subject = "PrepSync - Email Verification OTP"

    body = f"""
Hello,

Welcome to PrepSync!

Your OTP for email verification is:

{otp}

This OTP is valid for 5 minutes.

If you did not register, please ignore this email.

Regards,
PrepSync Team
"""

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL
    msg["To"] = receiver_email

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(EMAIL, EMAIL_PASSWORD)
        server.send_message(msg)