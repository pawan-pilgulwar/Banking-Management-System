import os

class Config:
    # Environment
    FLASK_ENV = os.environ.get('FLASK_ENV', 'development')
    IS_PRODUCTION = FLASK_ENV == 'production'
    
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # MySQL Database Configuration
    DB_HOST = os.environ.get('DB_HOST') or 'localhost'
    DB_USER = os.environ.get('DB_USER') or 'root'
    DB_PASSWORD = os.environ.get('DB_PASSWORD') or 'Pawan@06032004'
    DB_NAME = os.environ.get('DB_NAME') or 'banking_system'
    DB_PORT = int(os.environ.get('DB_PORT') or 3306)
    DB_SSL_DISABLED = os.environ.get('DB_SSL_DISABLED', 'false').lower() == 'true'

    
    # Banking Configuration
    DAILY_WITHDRAWAL_LIMIT = 50000
    DAILY_TRANSFER_LIMIT = 100000
    MIN_BALANCE = 1000
    
    # Session Configuration
    PERMANENT_SESSION_LIFETIME = 1800  # 30 minutes
    
    # Email Configuration (SMTP)
    SMTP_SERVER = os.environ.get('SMTP_SERVER') or 'smtp.gmail.com'
    SMTP_PORT = int(os.environ.get('SMTP_PORT') or 587)
    SMTP_USERNAME = os.environ.get('SMTP_USERNAME')
    SMTP_EMAIL = os.environ.get('SMTP_EMAIL') or 'pawanpilgulwar@gmail.com'
    SMTP_PASSWORD = os.environ.get('SMTP_PASSWORD') or 'zplu tmlh hxhb ykkn'
    
    # OTP Configuration
    OTP_EXPIRY_MINUTES = 10
    OTP_LENGTH = 6
