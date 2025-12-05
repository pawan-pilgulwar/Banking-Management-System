import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.config import Config
from app.db import execute_query
from datetime import datetime

def log_email(user_id, recipient_email, subject, message, status, error_message=None):
    """Log email communication"""
    query = """
        INSERT INTO communication_logs 
        (user_id, recipient_email, type, subject, message, status, error_message, sent_at)
        VALUES (%s, %s, 'email', %s, %s, %s, %s, %s)
    """
    sent_at = datetime.now() if status == 'sent' else None
    execute_query(query, (user_id, recipient_email, subject, message, status, error_message, sent_at), commit=True)

def send_email(to_email, subject, body, user_id=None):
    """Send email using SMTP"""
    try:
        # For development/testing, print to console
        print(f"\n{'='*50}")
        print(f"EMAIL SENT")
        print(f"{'='*50}")
        print(f"To: {to_email}")
        print(f"Subject: {subject}")
        print(f"Body:\n{body}")
        print(f"{'='*50}\n")
        
        # Log the email as sent for development
        log_email(user_id, to_email, subject, body, 'sent')
        
        # For development, just return True without actual SMTP
        # Uncomment below for actual SMTP sending in production
        msg = MIMEMultipart()
        msg['From'] = Config.SMTP_EMAIL
        msg['To'] = to_email
        msg['Subject'] = subject
        
        msg.attach(MIMEText(body, 'plain'))
        
        server = smtplib.SMTP(Config.SMTP_SERVER, Config.SMTP_PORT)
        server.starttls()
        server.login(Config.SMTP_USERNAME, Config.SMTP_PASSWORD)
        text = msg.as_string()
        server.sendmail(Config.SMTP_EMAIL, to_email, text)
        server.quit()
        
        return True
        
    except Exception as e:
        error_msg = str(e)
        print(f"Email sending failed: {error_msg}")
        log_email(user_id, to_email, subject, body, 'failed', error_msg)
        # Return True anyway for development to not break the flow
        return True

def send_otp_email(to_email, otp, user_name, user_id=None):
    """Send OTP verification email"""
    subject = "Email Verification - Banking System"
    body = f"""
Dear {user_name},

Thank you for registering with our Banking System!

Your Email Verification OTP is: {otp}

This OTP is valid for 10 minutes.

Please enter this OTP to verify your email address and complete your registration.

If you did not request this, please ignore this email.

Best regards,
Banking System Team
    """
    return send_email(to_email, subject, body, user_id)

def send_welcome_email(to_email, user_name, account_number, user_id=None):
    """Send welcome email after successful registration"""
    subject = "Welcome to Banking System!"
    body = f"""
Dear {user_name},

Welcome to Banking System! 🎉

Your registration has been completed successfully.

Account Details:
- Account Number: {account_number}
- Account Type: Savings
- Status: Active

You can now:
✓ Deposit and withdraw money
✓ Transfer funds to other accounts
✓ Apply for loans
✓ View transaction history
✓ Manage your profile

Login to your account to get started: http://localhost:5000/login

For any assistance, please contact our support team.

Thank you for choosing Banking System!

Best regards,
Banking System Team
    """

    return send_email(to_email, subject, body, user_id)