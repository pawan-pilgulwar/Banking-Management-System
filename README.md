# Banking Management System

A complete banking system with email OTP verification and notifications built with Flask and MySQL.

## Features

### User Management
- Customer registration with email OTP verification
- Admin and customer roles
- Secure password hashing
- Session management

### Banking Operations
- Deposit money
- Withdraw money
- Transfer funds between accounts
- View transaction history
- Account statements

### Loan Management
- Apply for loans (personal, home, car, education, business)
- Admin approval/rejection
- Loan amount credited to account on approval
- View loan status

### Email Notifications
- Welcome email after registration
- Transaction notifications (deposit, withdrawal, transfer)
- Loan status updates
- All notifications logged in database

### Admin Features
- View all customers
- Manage customer accounts
- Approve/reject loans
- View all transactions
- Audit logs
- Fraud detection alerts

## Quick Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Database
Edit `app/config.py`:
```python
DB_HOST = 'localhost'
DB_USER = 'root'
DB_PASSWORD = 'your_password'
DB_NAME = 'banking_system'
```

### 3. Create Database
```bash
python create_database_simple.py
```

### 4. Set Admin Password
```bash
python fix_admin_password.py
```

### 5. Run Application
```bash
python run.py
```

### 6. Access Application
- URL: http://localhost:5000
- Admin Login: admin@bank.com / admin123

## Registration Flow

1. Customer fills registration form
2. System generates 6-digit OTP
3. OTP sent to customer's email
4. Customer enters OTP on verification page
5. Account created after successful verification
6. Welcome email sent automatically
7. Customer can login and receive all notifications

## Email Notifications

Notifications are sent for:
- Account creation (welcome email)
- Deposits (credit notifications)
- Withdrawals (debit notifications)
- Transfers (both sender and receiver)
- Loan applications
- Loan approvals/rejections

**Note:** In development mode, emails are printed to console. For production, configure SMTP settings in `app/config.py`.

## Database Structure

### Tables
1. **users** - User accounts with email verification
2. **accounts** - Bank accounts
3. **transactions** - All transactions
4. **loans** - Loan applications
5. **kyc** - KYC verification
6. **audit_logs** - System audit trail
7. **notifications** - User notifications
8. **communication_logs** - Email logs

## Project Structure

```
BankingSystem/
├── app/
│   ├── models/          # Database models
│   ├── routes/          # Application routes
│   ├── templates/       # HTML templates
│   ├── static/          # CSS, JS files
│   └── utils/           # Utility functions
├── database.sql         # Database schema
├── create_database_simple.py  # Database setup
├── fix_admin_password.py      # Admin password setup
├── run.py              # Application entry point
└── requirements.txt    # Python dependencies
```

## Configuration

### Email Settings (Production)
Update `app/config.py`:
```python
SMTP_EMAIL = 'your-email@gmail.com'
SMTP_PASSWORD = 'your-app-password'
```

Uncomment production code in `app/utils/email_service.py` (line 30-45)

### Banking Limits
```python
DAILY_WITHDRAWAL_LIMIT = 50000
DAILY_TRANSFER_LIMIT = 100000
MIN_BALANCE = 1000
```

## Testing

### Test Registration
1. Go to http://localhost:5000/register
2. Fill registration form
3. Check console for OTP email
4. Enter OTP to verify
5. Login successfully

### Test Transactions
1. Login as customer
2. Deposit money → Check console for email
3. Withdraw money → Check console for email
4. Transfer money → Check console for emails

### Test Loans
1. Customer applies for loan
2. Check console for application email
3. Admin approves loan
4. Check console for approval email
5. Check customer account balance (credited)

## Security Features

- Password hashing (Werkzeug)
- Email OTP verification
- Session management
- SQL injection prevention
- Input validation
- Role-based access control
- Audit logging
- Fraud detection

## Troubleshooting

### Database Connection Failed
- Check MySQL is running
- Verify credentials in config.py
- Ensure database exists

### Admin Can't Login
```bash
python fix_admin_password.py
```

### Emails Not Showing
- Check console output (dev mode)
- Verify email_service.py is working
- Check communication_logs table

## Documentation

- **DOCUMENTATION.md** - Detailed technical documentation
- **SETUP_INSTRUCTIONS.md** - Step-by-step setup guide
- **EMAIL_VERIFICATION_GUIDE.md** - Email verification details

## Support

For issues or questions, check the documentation files or review the code comments.

---

**Version**: 1.0
**Python**: 3.8+
**Database**: MySQL 5.7+
**Framework**: Flask
