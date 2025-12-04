# Banking Management System - Complete Documentation

## Table of Contents
1. System Overview
2. Architecture
3. Database Design
4. Module Descriptions
5. API Endpoints
6. Security Implementation
7. Testing Guide

---

## 1. System Overview

### Purpose
A complete banking management system that handles customer accounts, transactions, loans, and KYC verification with admin oversight.

### Key Features
- User Authentication & Authorization
- Account Management
- Transaction Processing (Deposit, Withdrawal, Transfer)
- Loan Management
- KYC Verification (Manual Admin Approval)
- Audit Logging
- Fraud Detection

### Technology Stack
- **Backend:** Flask (Python 3.8+)
- **Database:** MySQL 8.0+
- **Frontend:** HTML5, TailwindCSS, JavaScript
- **Template Engine:** Jinja2
- **Security:** Werkzeug (Password Hashing)

---

## 2. Architecture

### System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Presentation Layer                    │
│  (HTML Templates + TailwindCSS + Jinja2)                │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│                   Application Layer                      │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐             │
│  │  Routes  │  │Middleware│  │  Utils   │             │
│  └──────────┘  └──────────┘  └──────────┘             │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│                    Business Layer                        │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐             │
│  │  Models  │  │Validators│  │ Security │             │
│  └──────────┘  └──────────┘  └──────────┘             │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│                     Data Layer                           │
│              MySQL Database (ACID)                       │
└─────────────────────────────────────────────────────────┘
```

### Application Flow

```
User Request → Route → Middleware (Auth Check) → Model → Database
                ↓                                    ↓
            Template ← Controller ← Business Logic ← Result
```

---

## 3. Database Design

### Entity Relationship Diagram (ERD)

```
┌─────────────┐         ┌─────────────┐         ┌─────────────┐
│    USERS    │1       1│  ACCOUNTS   │1       *│TRANSACTIONS │
│─────────────│─────────│─────────────│─────────│─────────────│
│ user_id (PK)│         │account_id(PK)│         │transaction_id│
│ email       │         │ user_id (FK)│         │account_id(FK)│
│ password    │         │account_number│         │ type        │
│ full_name   │         │account_type │         │ amount      │
│ phone       │         │ balance     │         │ description │
│ role        │         │ status      │         │ created_at  │
│ status      │         │ created_at  │         └─────────────┘
└─────────────┘         └─────────────┘
      │1                      
      │                 ┌─────────────┐
      │                *│    LOANS    │
      │─────────────────│─────────────│
      │                 │ loan_id (PK)│
      │                 │ user_id (FK)│
      │                 │ loan_type   │
      │                 │ amount      │
      │                 │ duration    │
      │                 │ status      │
      │                 │ admin_notes │
      │                 └─────────────┘
      │1
      │                 ┌─────────────┐
      │                1│     KYC     │
      │─────────────────│─────────────│
      │                 │ kyc_id (PK) │
      │                 │ user_id (FK)│
      │                 │ aadhaar_no  │
      │                 │ pan_number  │
      │                 │ status      │
      │                 └─────────────┘
      │1
      │                 ┌─────────────┐
      │                *│ AUDIT_LOGS  │
      └─────────────────│─────────────│
                        │ log_id (PK) │
                        │ user_id (FK)│
                        │ action      │
                        │ details     │
                        │ ip_address  │
                        │ created_at  │
                        └─────────────┘
```

### Database Tables

#### 1. users
- **Purpose:** Store user accounts (customers and admin)
- **Key Fields:** user_id, email, password, role, status
- **Relationships:** One-to-One with accounts, One-to-Many with loans, audit_logs

#### 2. accounts
- **Purpose:** Store bank account information
- **Key Fields:** account_id, user_id, account_number, balance
- **Relationships:** Many-to-One with users, One-to-Many with transactions

#### 3. transactions
- **Purpose:** Record all financial transactions
- **Key Fields:** transaction_id, account_id, type, amount
- **Relationships:** Many-to-One with accounts

#### 4. loans
- **Purpose:** Store loan applications
- **Key Fields:** loan_id, user_id, amount, status
- **Relationships:** Many-to-One with users

#### 5. kyc
- **Purpose:** Store KYC submissions (NO VALIDATION)
- **Key Fields:** kyc_id, user_id, aadhaar_number, pan_number, status
- **Relationships:** One-to-One with users
- **Special:** Manual admin approval only

#### 6. audit_logs
- **Purpose:** Track all system activities
- **Key Fields:** log_id, user_id, action, details, ip_address
- **Relationships:** Many-to-One with users

---

## 4. Module Descriptions

### 4.1 Authentication Module (auth_routes.py)

**Functions:**
- User Registration
- User Login
- Session Management
- Logout

**Security:**
- Password hashing using Werkzeug
- Session-based authentication
- Email validation
- Phone validation

### 4.2 Customer Module (customer_routes.py)

**Functions:**
- View Dashboard
- View Account Details
- View Recent Transactions
- View Full Statement
- Check KYC Status

**Access Control:**
- Requires customer role
- Session validation

### 4.3 Transaction Module (transaction_routes.py)

**Functions:**
- Deposit Money
- Withdraw Money (with daily limit check)
- Transfer Money (ACID transaction)
- Balance validation
- Daily limit enforcement

**Security:**
- ACID transaction for transfers
- Row-level locking
- Balance validation
- Daily limit checks

### 4.4 Loan Module (loan_routes.py)

**Functions:**
- Apply for Loan
- View Loan Applications
- Track Loan Status

**Loan Types:**
- Personal Loan
- Home Loan
- Car Loan
- Education Loan
- Business Loan

### 4.5 KYC Module (kyc_routes.py) - EMPTY LOGIC

**Functions:**
- Submit KYC (Aadhaar & PAN as text)
- View KYC Status

**Special Requirements:**
- NO validation
- NO file uploads
- NO regex checks
- Manual admin approval only

### 4.6 Admin Module (admin_routes.py)

**Functions:**
- Dashboard with statistics
- Customer management
- KYC approval/rejection
- Loan approval/rejection
- Transaction monitoring
- Audit log viewing
- Fraud alert detection

**Access Control:**
- Requires admin role
- Full system access

### 4.7 Audit Module (audit_model.py)

**Functions:**
- Log all critical actions
- Track user activities
- Fraud detection
- IP address logging

**Logged Actions:**
- Login/Logout
- Transactions
- KYC submissions
- Loan applications
- Admin actions

---

## 5. API Endpoints

### Authentication Endpoints

| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| GET | `/login` | Login page | Public |
| POST | `/login` | Process login | Public |
| GET | `/register` | Registration page | Public |
| POST | `/register` | Process registration | Public |
| GET | `/logout` | Logout user | Authenticated |

### Customer Endpoints

| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| GET | `/customer/dashboard` | Customer dashboard | Customer |
| GET | `/customer/statement` | Account statement | Customer |

### Transaction Endpoints

| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| GET | `/transaction/deposit` | Deposit form | Customer |
| POST | `/transaction/deposit` | Process deposit | Customer |
| GET | `/transaction/withdraw` | Withdrawal form | Customer |
| POST | `/transaction/withdraw` | Process withdrawal | Customer |
| GET | `/transaction/transfer` | Transfer form | Customer |
| POST | `/transaction/transfer` | Process transfer | Customer |

### Loan Endpoints

| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| GET | `/loan/apply` | Loan application form | Customer |
| POST | `/loan/apply` | Submit loan application | Customer |
| GET | `/loan/my-loans` | View my loans | Customer |

### KYC Endpoints

| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| GET | `/kyc/submit` | KYC submission form | Customer |
| POST | `/kyc/submit` | Submit KYC | Customer |

### Admin Endpoints

| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| GET | `/admin/dashboard` | Admin dashboard | Admin |
| GET | `/admin/customers` | Customer list | Admin |
| POST | `/admin/customer/status/<id>` | Update customer status | Admin |
| POST | `/admin/kyc/update/<id>` | Approve/Reject KYC | Admin |
| GET | `/admin/transactions` | All transactions | Admin |
| GET | `/admin/loans` | All loans | Admin |
| POST | `/admin/loan/update/<id>` | Approve/Reject loan | Admin |
| GET | `/admin/audit-logs` | Audit logs | Admin |

---

## 6. Security Implementation

### 6.1 Password Security
- Werkzeug password hashing (scrypt algorithm)
- Minimum 6 characters
- Stored as hash in database

### 6.2 Session Security
- Flask session management
- 30-minute timeout
- Secure session cookies

### 6.3 Access Control
- Role-based access (admin/customer)
- Middleware decorators
- Route protection

### 6.4 SQL Injection Prevention
- Parameterized queries
- MySQL connector with prepared statements
- Input sanitization

### 6.5 Transaction Security
- ACID compliance
- Row-level locking (FOR UPDATE)
- Rollback on failure
- Balance validation

### 6.6 Audit Trail
- All critical actions logged
- IP address tracking
- Timestamp recording
- User identification

### 6.7 Fraud Detection
- Daily transaction count monitoring
- Amount threshold alerts
- Suspicious activity detection

---

## 7. Testing Guide

### 7.1 Unit Testing Scenarios

#### Authentication Tests
- ✅ Register with valid data
- ✅ Register with duplicate email
- ✅ Login with correct credentials
- ✅ Login with wrong password
- ✅ Access protected route without login

#### Transaction Tests
- ✅ Deposit positive amount
- ✅ Deposit negative amount (should fail)
- ✅ Withdraw within balance
- ✅ Withdraw exceeding balance (should fail)
- ✅ Withdraw exceeding daily limit (should fail)
- ✅ Transfer to valid account
- ✅ Transfer to invalid account (should fail)
- ✅ Transfer to same account (should fail)
- ✅ Concurrent transfer (ACID test)

#### Loan Tests
- ✅ Apply for loan with valid data
- ✅ Apply for loan with invalid amount
- ✅ Admin approve loan
- ✅ Admin reject loan

#### KYC Tests
- ✅ Submit KYC with any text (no validation)
- ✅ Submit KYC twice (should fail)
- ✅ Admin approve KYC
- ✅ Admin reject KYC

### 7.2 Integration Testing

#### Customer Flow
1. Register → Login → View Dashboard
2. Deposit → Check Balance → Withdraw
3. Transfer → View Statement
4. Apply Loan → Check Status
5. Submit KYC → Wait for Approval

#### Admin Flow
1. Login → View Dashboard
2. View Customers → Manage Status
3. Review KYC → Approve/Reject
4. Review Loans → Approve/Reject
5. Monitor Transactions
6. Check Audit Logs
7. Review Fraud Alerts

### 7.3 Security Testing

- ✅ SQL Injection attempts
- ✅ XSS attempts
- ✅ CSRF protection
- ✅ Session hijacking prevention
- ✅ Unauthorized access attempts
- ✅ Password strength validation

### 7.4 Performance Testing

- ✅ Concurrent transactions
- ✅ Database connection pooling
- ✅ Query optimization
- ✅ Large transaction volume

---

## 8. Business Rules

### Transaction Rules
1. Minimum balance: ₹1,000 (configurable)
2. Daily withdrawal limit: ₹50,000
3. Daily transfer limit: ₹1,00,000
4. Negative balance not allowed
5. Transfer to same account not allowed

### Loan Rules
1. Minimum loan amount: ₹10,000
2. Maximum duration: 360 months (30 years)
3. Minimum duration: 6 months
4. Admin approval required
5. Status: pending → approved/rejected → disbursed

### KYC Rules
1. One submission per user
2. Manual admin approval only
3. NO automatic validation
4. Status: pending → approved/rejected
5. Text input only (no file uploads)

### Account Rules
1. One account per user
2. Auto-generated account number (12 digits)
3. Default account type: Savings
4. Initial balance: ₹0
5. Account created on registration

### Fraud Detection Rules
1. Alert if > 10 transactions per day
2. Alert if total withdrawal/transfer > ₹1,00,000 per day
3. Admin notification on dashboard

---

## 9. Error Handling

### Database Errors
- Connection failures → Retry logic
- Query errors → Rollback transaction
- Constraint violations → User-friendly message

### Business Logic Errors
- Insufficient balance → Flash message
- Daily limit exceeded → Flash message
- Invalid account → Flash message
- Duplicate submission → Flash message

### Authentication Errors
- Invalid credentials → Flash message
- Session expired → Redirect to login
- Unauthorized access → Redirect with message

---

## 10. Future Enhancements

### Potential Features
1. Email notifications
2. SMS alerts
3. Two-factor authentication
4. Password reset functionality
5. Account statements (PDF download)
6. Loan EMI calculator
7. Interest calculation
8. Fixed deposit management
9. Beneficiary management
10. Transaction search and filters
11. Export data to Excel/CSV
12. Mobile responsive design improvements
13. API for mobile app
14. Real-time notifications
15. Credit score integration

---

## 11. Maintenance

### Regular Tasks
1. Database backup (daily)
2. Log rotation
3. Security updates
4. Performance monitoring
5. Audit log review

### Monitoring
1. Server uptime
2. Database performance
3. Transaction success rate
4. Error logs
5. Fraud alerts

---

## 12. Deployment Checklist

- [ ] Change SECRET_KEY
- [ ] Set DEBUG=False
- [ ] Use production database
- [ ] Enable HTTPS
- [ ] Set up firewall
- [ ] Configure backup
- [ ] Set up monitoring
- [ ] Enable logging
- [ ] Rate limiting
- [ ] CAPTCHA on login
- [ ] Email configuration
- [ ] SMS gateway
- [ ] Load balancer
- [ ] CDN for static files
- [ ] Database replication

---

**Document Version:** 1.0  
**Last Updated:** 2024  
**Status:** Complete
