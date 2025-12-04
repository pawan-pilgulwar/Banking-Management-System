from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from app.models.user_model import create_user, get_user_by_email, verify_password, get_user_by_id
from app.models.account_model import create_account, get_account_by_user_id
from app.models.audit_model import create_audit_log
from app.utils.validators import validate_email, validate_phone
from app.utils.email_service import send_otp_email, send_welcome_email
from app.utils.notification_service import notify_account_creation
from app.db import execute_query
from datetime import datetime, timedelta
import random
import string

bp = Blueprint('auth', __name__)

def generate_otp(length=6):
    """Generate a random OTP"""
    return ''.join(random.choices(string.digits, k=length))

@bp.route('/')
def index():
    if 'user_id' in session:
        if session.get('role') == 'admin':
            return redirect(url_for('admin.dashboard'))
        return redirect(url_for('customer.dashboard'))
    return redirect(url_for('auth.login'))

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = get_user_by_email(email)
        
        if user and verify_password(user, password):
            # Check if email is verified
            if not user.get('email_verified'):
                flash('Please verify your email before logging in.', 'error')
                return redirect(url_for('auth.login'))
            
            if user['status'] != 'active':
                flash('Your account is inactive. Contact admin.', 'error')
                return redirect(url_for('auth.login'))
            
            session['user_id'] = user['user_id']
            session['email'] = user['email']
            session['full_name'] = user['full_name']
            session['role'] = user['role']
            
            create_audit_log(user['user_id'], 'login', 'User logged in', request.remote_addr)
            
            if user['role'] == 'admin':
                return redirect(url_for('admin.dashboard'))
            return redirect(url_for('customer.dashboard'))
        else:
            flash('Invalid email or password', 'error')
    
    return render_template('auth/login.html')

@bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        full_name = request.form.get('full_name')
        phone = request.form.get('phone')
        
        # Validation
        if not validate_email(email):
            flash('Invalid email format', 'error')
            return redirect(url_for('auth.register'))
        
        if not validate_phone(phone):
            flash('Invalid phone number', 'error')
            return redirect(url_for('auth.register'))
        
        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return redirect(url_for('auth.register'))
        
        if len(password) < 6:
            flash('Password must be at least 6 characters', 'error')
            return redirect(url_for('auth.register'))
        
        # Check if user exists
        if get_user_by_email(email):
            flash('Email already registered', 'error')
            return redirect(url_for('auth.register'))
        
        # Generate OTP
        email_otp = generate_otp()
        expires_at = datetime.now() + timedelta(minutes=10)
        
        # Store registration data in session
        session['pending_registration'] = {
            'email': email,
            'password': password,
            'full_name': full_name,
            'phone': phone,
            'email_otp': email_otp,
            'expires_at': expires_at.isoformat()
        }
        
        # Send OTP via email (don't let this break the flow)
        try:
            send_otp_email(email, email_otp, full_name)
        except Exception as e:
            print(f"OTP email failed: {e}")
            # Continue anyway for development
        
        flash('Registration initiated! Please check your email for OTP.', 'success')
        return redirect(url_for('auth.verify_otp'))
    
    return render_template('auth/register.html')

@bp.route('/verify-otp', methods=['GET', 'POST'])
def verify_otp():
    pending_reg = session.get('pending_registration')
    
    if not pending_reg:
        flash('No pending registration found. Please register first.', 'error')
        return redirect(url_for('auth.register'))
    
    # Check if OTP expired
    expires_at = datetime.fromisoformat(pending_reg['expires_at'])
    if datetime.now() > expires_at:
        session.pop('pending_registration', None)
        flash('OTP expired. Please register again.', 'error')
        return redirect(url_for('auth.register'))
    
    if request.method == 'POST':
        email_otp = request.form.get('email_otp')
        
        # Verify OTP
        if email_otp == pending_reg['email_otp']:
            # OTP is correct - create user and account
            user_id = create_user(
                pending_reg['email'],
                pending_reg['password'],
                pending_reg['full_name'],
                pending_reg['phone']
            )
            
            if user_id:
                # Get the actual user_id if it's True (successful but no lastrowid)
                if user_id is True:
                    # Get the user by email to get the user_id
                    user = get_user_by_email(pending_reg['email'])
                    user_id = user['user_id'] if user else None
                
                if user_id:
                    # Mark user as verified
                    query = "UPDATE users SET email_verified = TRUE WHERE user_id = %s"
                    execute_query(query, (user_id,), commit=True)
                    
                    # Create account
                    account_result = create_account(user_id)
                    
                    if account_result:
                        # Get account details
                        account = get_account_by_user_id(user_id)
                        
                        # Send welcome email (don't let this break the flow)
                        try:
                            send_welcome_email(pending_reg['email'], pending_reg['full_name'], account['account_number'], user_id)
                        except Exception as e:
                            print(f"Welcome email failed: {e}")
                        
                        # Send account creation notification (don't let this break the flow)
                        try:
                            notify_account_creation(user_id, account['account_number'])
                        except Exception as e:
                            print(f"Account creation notification failed: {e}")
                        
                        # Create audit log
                        try:
                            create_audit_log(user_id, 'register', 'New user registered and verified', request.remote_addr)
                        except Exception as e:
                            print(f"Audit log failed: {e}")
                        
                        # Clear session
                        session.pop('pending_registration', None)
                        
                        flash('Registration and verification successful! You can now login.', 'success')
                        return redirect(url_for('auth.login'))
                    else:
                        flash('Failed to create account. Please try again.', 'error')
                        return redirect(url_for('auth.register'))
                else:
                    flash('Failed to create user. Please try again.', 'error')
                    return redirect(url_for('auth.register'))
            else:
                flash('Failed to create account. Please try again.', 'error')
                return redirect(url_for('auth.register'))
        else:
            flash('Invalid OTP. Please try again.', 'error')
    
    return render_template('auth/verify_otp.html', email=pending_reg['email'])

@bp.route('/resend-otp', methods=['POST'])
def resend_otp():
    pending_reg = session.get('pending_registration')
    
    if not pending_reg:
        flash('No pending registration found', 'error')
        return redirect(url_for('auth.register'))
    
    # Generate new OTP
    email_otp = generate_otp()
    expires_at = datetime.now() + timedelta(minutes=10)
    
    # Update session
    pending_reg['email_otp'] = email_otp
    pending_reg['expires_at'] = expires_at.isoformat()
    session['pending_registration'] = pending_reg
    
    # Resend OTP (don't let this break the flow)
    try:
        send_otp_email(pending_reg['email'], email_otp, pending_reg['full_name'])
    except Exception as e:
        print(f"Resend OTP email failed: {e}")
        # Continue anyway for development
    
    flash('OTP resent successfully!', 'success')
    return redirect(url_for('auth.verify_otp'))

@bp.route('/logout')
def logout():
    if 'user_id' in session:
        create_audit_log(session['user_id'], 'logout', 'User logged out', request.remote_addr)
    session.clear()
    flash('Logged out successfully', 'success')
    return redirect(url_for('auth.login'))
