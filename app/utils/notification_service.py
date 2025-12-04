from app.db import execute_query
from app.utils.email_service import send_email

def create_notification(user_id, notification_type, title, message):
    """Create a notification record"""
    query = """
        INSERT INTO notifications (user_id, type, title, message)
        VALUES (%s, %s, %s, %s)
    """
    return execute_query(query, (user_id, notification_type, title, message), commit=True)

def is_user_verified(user_id):
    """Check if user has verified email"""
    query = "SELECT email_verified FROM users WHERE user_id = %s"
    user = execute_query(query, (user_id,), fetch='one')
    return user['email_verified'] if user else False

def send_notification(user_id, notification_type, title, message, send_email_flag=True):
    """Send notification via email if user is verified"""
    try:
        # Create notification record
        notification_id = create_notification(user_id, notification_type, title, message)
        
        # Check if user is verified
        if not is_user_verified(user_id):
            return False, "User email not verified"
        
        # Get user details
        user_query = "SELECT email, full_name FROM users WHERE user_id = %s"
        user = execute_query(user_query, (user_id,), fetch='one')
        
        if not user:
            return False, "User not found"
        
        email_sent = False
        
        # Send email
        if send_email_flag:
            email_sent = send_email(
                to_email=user['email'],
                subject=title,
                body=message,
                user_id=user_id
            )
        
        # Update notification status
        if notification_id:
            update_query = """
                UPDATE notifications 
                SET email_sent = %s 
                WHERE notification_id = %s
            """
            execute_query(update_query, (email_sent, notification_id), commit=True)
        
        return True, "Notification sent"
    except Exception as e:
        print(f"Notification service error: {e}")
        # Don't let notification failures break the main flow
        return True, "Notification failed but continuing"

def notify_credit(user_id, amount, description):
    """Send credit notification"""
    title = "Amount Credited"
    message = f"₹{amount:.2f} has been credited to your account. {description}"
    return send_notification(user_id, 'credit', title, message)

def notify_debit(user_id, amount, description):
    """Send debit notification"""
    title = "Amount Debited"
    message = f"₹{amount:.2f} has been debited from your account. {description}"
    return send_notification(user_id, 'debit', title, message)

def notify_transfer(user_id, amount, to_account, is_sender=True):
    """Send transfer notification"""
    if is_sender:
        title = "Transfer Successful"
        message = f"₹{amount:.2f} transferred to account {to_account}"
    else:
        title = "Amount Received"
        message = f"₹{amount:.2f} received from account {to_account}"
    return send_notification(user_id, 'transfer', title, message)

def notify_loan_status(user_id, loan_type, amount, status):
    """Send loan status notification"""
    title = f"Loan Application {status.title()}"
    message = f"Your {loan_type} loan application for ₹{amount:.2f} has been {status}."
    return send_notification(user_id, 'loan', title, message)

def notify_account_creation(user_id, account_number):
    """Send account creation notification"""
    title = "Welcome to Our Bank!"
    message = f"Your account has been created successfully. Account Number: {account_number}"
    return send_notification(user_id, 'account_creation', title, message)

def get_user_notifications(user_id, limit=50):
    """Get user notifications"""
    query = """
        SELECT * FROM notifications 
        WHERE user_id = %s 
        ORDER BY created_at DESC 
        LIMIT %s
    """
    return execute_query(query, (user_id, limit), fetch='all')

def mark_notification_read(notification_id):
    """Mark notification as read"""
    query = "UPDATE notifications SET read_status = TRUE WHERE notification_id = %s"
    return execute_query(query, (notification_id,), commit=True)

def get_unread_count(user_id):
    """Get count of unread notifications"""
    query = "SELECT COUNT(*) as count FROM notifications WHERE user_id = %s AND read_status = FALSE"
    result = execute_query(query, (user_id,), fetch='one')
    return result['count'] if result else 0
