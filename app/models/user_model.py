from app.db import execute_query
from werkzeug.security import generate_password_hash, check_password_hash

def create_user(email, password, full_name, phone, role='customer'):
    hashed_password = generate_password_hash(password)
    query = """
        INSERT INTO users (email, password, full_name, phone, role, status)
        VALUES (%s, %s, %s, %s, %s, 'active')
    """
    return execute_query(query, (email, hashed_password, full_name, phone, role), commit=True)

def get_user_by_email(email):
    query = "SELECT * FROM users WHERE email = %s"
    return execute_query(query, (email,), fetch='one')

def get_user_by_id(user_id):
    query = "SELECT * FROM users WHERE user_id = %s"
    return execute_query(query, (user_id,), fetch='one')

def verify_password(user, password):
    return check_password_hash(user['password'], password)

def get_all_customers():
    query = """
        SELECT u.*, a.account_number, a.account_type, a.balance, k.status as kyc_status
        FROM users u
        LEFT JOIN accounts a ON u.user_id = a.user_id
        LEFT JOIN kyc k ON u.user_id = k.user_id
        WHERE u.role = 'customer'
        ORDER BY u.created_at DESC
    """
    return execute_query(query, fetch='all')

def update_user_status(user_id, status):
    query = "UPDATE users SET status = %s WHERE user_id = %s"
    return execute_query(query, (status, user_id), commit=True)
