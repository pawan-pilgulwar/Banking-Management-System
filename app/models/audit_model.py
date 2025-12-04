from app.db import execute_query

def create_audit_log(user_id, action, details, ip_address=None):
    query = """
        INSERT INTO audit_logs (user_id, action, details, ip_address)
        VALUES (%s, %s, %s, %s)
    """
    return execute_query(query, (user_id, action, details, ip_address), commit=True)

def get_audit_logs(limit=100):
    query = """
        SELECT a.*, u.full_name, u.email
        FROM audit_logs a
        LEFT JOIN users u ON a.user_id = u.user_id
        ORDER BY a.created_at DESC
        LIMIT %s
    """
    return execute_query(query, (limit,), fetch='all')

def get_audit_logs_by_user(user_id, limit=50):
    query = """
        SELECT * FROM audit_logs
        WHERE user_id = %s
        ORDER BY created_at DESC
        LIMIT %s
    """
    return execute_query(query, (user_id, limit), fetch='all')

def detect_fraud_alerts():
    query = """
        SELECT 
            a.account_id,
            a.account_number,
            u.full_name,
            COUNT(*) as transaction_count,
            SUM(t.amount) as total_amount
        FROM transactions t
        JOIN accounts a ON t.account_id = a.account_id
        JOIN users u ON a.user_id = u.user_id
        WHERE DATE(t.created_at) = CURDATE()
        AND t.transaction_type IN ('withdrawal', 'transfer')
        GROUP BY a.account_id
        HAVING transaction_count > 10 OR total_amount > 100000
    """
    return execute_query(query, fetch='all')
