from app.db import execute_query

def create_loan_application(user_id, loan_type, amount, duration_months, purpose):
    query = """
        INSERT INTO loans (user_id, loan_type, amount, duration_months, purpose, status)
        VALUES (%s, %s, %s, %s, %s, 'pending')
    """
    return execute_query(query, (user_id, loan_type, amount, duration_months, purpose), commit=True)

def get_loans_by_user(user_id):
    query = "SELECT * FROM loans WHERE user_id = %s ORDER BY created_at DESC"
    return execute_query(query, (user_id,), fetch='all')

def get_all_loans():
    query = """
        SELECT l.*, u.full_name, u.email
        FROM loans l
        JOIN users u ON l.user_id = u.user_id
        ORDER BY l.created_at DESC
    """
    return execute_query(query, fetch='all')

def update_loan_status(loan_id, status, admin_notes=None):
    query = "UPDATE loans SET status = %s, admin_notes = %s, updated_at = NOW() WHERE loan_id = %s"
    return execute_query(query, (status, admin_notes, loan_id), commit=True)

def get_loan_by_id(loan_id):
    query = "SELECT * FROM loans WHERE loan_id = %s"
    return execute_query(query, (loan_id,), fetch='one')
