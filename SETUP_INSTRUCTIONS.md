# Banking Management System - Setup Instructions

## Prerequisites

1. **Python 3.8 or higher**
   - Download from: https://www.python.org/downloads/
   - Verify: `python --version`

2. **MySQL Server**
   - Download from: https://dev.mysql.com/downloads/mysql/
   - Or use XAMPP/WAMP for Windows
   - Verify: `mysql --version`

3. **pip (Python Package Manager)**
   - Usually comes with Python
   - Verify: `pip --version`

## Step-by-Step Installation

### Step 1: Extract Project
Extract the `banking_management_system` folder to your desired location.

### Step 2: Create Virtual Environment

Open terminal/command prompt in the project directory:

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### Step 3: Install Python Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Flask (Web Framework)
- mysql-connector-python (Database Driver)
- Werkzeug (Security)

### Step 4: Setup MySQL Database

#### Option A: Using MySQL Command Line

1. Start MySQL Server
2. Login to MySQL:
```bash
mysql -u root -p
```

3. Run the database script:
```sql
source database.sql
```

Or:
```bash
mysql -u root -p < database.sql
```

#### Option B: Using phpMyAdmin (XAMPP/WAMP)

1. Open phpMyAdmin (http://localhost/phpmyadmin)
2. Click "Import" tab
3. Choose `database.sql` file
4. Click "Go"

### Step 5: Generate Admin Password Hash

The default admin password needs to be hashed. Run this Python script:

```bash
python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('admin123'))"
```

Copy the output and update the INSERT statement in `database.sql` if needed.

### Step 6: Configure Database Connection

Edit `app/config.py`:

```python
DB_HOST = 'localhost'      # Your MySQL host
DB_USER = 'root'           # Your MySQL username
DB_PASSWORD = 'your_pass'  # Your MySQL password
DB_NAME = 'banking_system' # Database name
```

### Step 7: Run the Application

```bash
python run.py
```

You should see:
```
* Running on http://0.0.0.0:5000
* Debug mode: on
```

### Step 8: Access the Application

Open your browser and go to:
```
http://localhost:5000
```

## Default Login Credentials

### Admin Account
- **Email:** admin@bank.com
- **Password:** admin123

### Customer Account
Register a new account through the registration page.

## Testing the System

### Test Customer Flow:
1. Click "Register" and create a new customer account
2. Login with customer credentials
3. View dashboard (account created automatically)
4. Submit KYC (Aadhaar & PAN)
5. Deposit money
6. Withdraw money
7. Transfer to another account
8. Apply for a loan
9. View statement

### Test Admin Flow:
1. Login as admin (admin@bank.com / admin123)
2. View dashboard statistics
3. Go to "Customers" tab
4. Approve/Reject KYC submissions
5. Manage customer status
6. Go to "Loans" tab
7. Approve/Reject loan applications
8. View transactions
9. Check audit logs
10. Monitor fraud alerts

## Troubleshooting

### Issue: "Module not found"
**Solution:** Make sure virtual environment is activated and dependencies are installed:
```bash
pip install -r requirements.txt
```

### Issue: "Can't connect to MySQL server"
**Solution:** 
- Check if MySQL server is running
- Verify credentials in `app/config.py`
- Check MySQL port (default: 3306)

### Issue: "Database 'banking_system' doesn't exist"
**Solution:** Run the database.sql script again:
```bash
mysql -u root -p < database.sql
```

### Issue: "Port 5000 already in use"
**Solution:** Change port in `run.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Issue: "Admin login not working"
**Solution:** 
1. Generate new password hash:
```bash
python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('admin123'))"
```
2. Update the hash in database manually:
```sql
UPDATE users SET password='<new_hash>' WHERE email='admin@bank.com';
```

## Features to Test

### ✅ Authentication
- [x] User Registration
- [x] User Login
- [x] Session Management
- [x] Logout

### ✅ Customer Features
- [x] View Dashboard
- [x] Deposit Money
- [x] Withdraw Money (with daily limit)
- [x] Transfer Money (with daily limit)
- [x] View Statement
- [x] Apply for Loan
- [x] Submit KYC

### ✅ Admin Features
- [x] Dashboard Statistics
- [x] Customer Management
- [x] KYC Manual Approval/Rejection
- [x] Loan Approval/Rejection
- [x] Transaction Monitoring
- [x] Audit Logs
- [x] Fraud Detection

### ✅ Security Features
- [x] Password Hashing
- [x] Role-based Access Control
- [x] Session Security
- [x] SQL Injection Prevention
- [x] ACID Transaction Safety
- [x] Audit Logging

## Daily Limits

- **Withdrawal Limit:** ₹50,000 per day
- **Transfer Limit:** ₹1,00,000 per day

## Fraud Detection Triggers

System alerts admin when:
- More than 10 transactions per day from single account
- Total withdrawal/transfer exceeds ₹1,00,000 per day

## KYC Module (Special Note)

The KYC module has NO backend validation:
- Customer enters Aadhaar and PAN as plain text
- NO regex validation
- NO file uploads
- NO automatic verification
- Admin manually approves or rejects

This is by design as per requirements.

## Support

For issues or questions:
1. Check this documentation
2. Review the code comments
3. Check the README.md file

## Next Steps

After successful setup:
1. Test all customer features
2. Test all admin features
3. Review the code structure
4. Customize as needed
5. Add additional features

## Production Deployment Notes

Before deploying to production:
1. Change SECRET_KEY in config.py
2. Set DEBUG=False in run.py
3. Use production-grade WSGI server (Gunicorn/uWSGI)
4. Enable HTTPS
5. Use environment variables for sensitive data
6. Set up proper database backups
7. Implement rate limiting
8. Add CAPTCHA for login
9. Enable email notifications
10. Set up monitoring and logging

## Database Backup

To backup the database:
```bash
mysqldump -u root -p banking_system > backup.sql
```

To restore:
```bash
mysql -u root -p banking_system < backup.sql
```

## Stopping the Application

Press `Ctrl + C` in the terminal where the app is running.

To deactivate virtual environment:
```bash
deactivate
```

---

**Project Status:** ✅ Complete and Fully Functional

**Last Updated:** 2024
