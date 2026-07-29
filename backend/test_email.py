from app.utils.email import send_otp_email

send_otp_email(
    "venkatadivya22@gmail.com",   # Replace with the email where you want to receive the OTP
    "123456"
)

print("Email sent successfully!")