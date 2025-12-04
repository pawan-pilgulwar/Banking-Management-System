from app.db import execute_query, get_db_connection
import mysql.connector

def create_transaction(account_id, transaction_type, amount, description, reference_account=None):
    query = """
        INSERT INTO transactions (account_id, transaction_type, amount, description, reference_account)
        VALUES (%s, %s, %s, %s, %s)
    """
    return execute_query(query, (account_id, transaction_type, amount, description, reference_account), commit=True)

def process_transfer(from_account_id, to_account_id, amount, description):
    conn = get_db_connection()
    if not conn:
        return False, "Database connection failed"
    
    try:
        cursor = conn.cursor(dictionary=True)
        conn.start_transaction()
        
        # Lock both accounts
        cursor.execute("SELECT balance, account_number FROM accounts WHERE account_id = %s FOR UPDATE", (from_account_id,))
        from_account = cursor.fetchone()
        
        cursor.execute("SELECT balance, account_number FROM accounts WHERE account_id = %s FOR UPDATE", (to_account_id,))
        to_account = cursor.fetchone()
        
        if not from_account or not to_account:
            conn.rollback()
            return False, "Account not found"
        
        if from_account['balance'] < amount:
            conn.rollback()
            return False, "Insufficient balance"
        
        # Deduct from sender
        new_from_balance = float(from_account['balance']) - amount
        cursor.execute("UPDATE accounts SET balance = %s WHERE account_id = %s", (new_from_balance, from_account_id))
        
        # Add to receiver
        new_to_balance = float(to_account['balance']) + amount
        cursor.execute("UPDATE accounts SET balance = %s WHERE account_id = %s", (new_to_balance, to_account_id))
        
        # Create transactions
        cursor.execute("""
            INSERT INTO transactions (account_id, transaction_type, amount, description, reference_account)
            VALUES (%s, 'transfer', %s, %s, %s)
        """, (from_account_id, amount, description, to_account['account_number']))
        
        cursor.execute("""
            INSERT INTO transactions (account_id, transaction_type, amount, description, reference_account)
            VALUES (%s, 'deposit', %s, %s, %s)
        """, (to_account_id, amount, f"Transfer from {from_account['account_number']}", from_account['account_number']))
        
        conn.commit()
        return True, "Transfer successful"
        
    except mysql.connector.Error as err:
        print(f"Transfer error: {err}")
        conn.rollback()
        return False, str(err)
    finally:
        cursor.close()
        conn.close()

def get_transactions_by_account(account_id, limit=50):
    query = """
        SELECT * FROM transactions
        WHERE account_id = %s
        ORDER BY created_at DESC
        LIMIT %s
    """
    return execute_query(query, (account_id, limit), fetch='all')

def get_all_transactions(limit=100):
    query = """
        SELECT t.*, a.account_number, u.full_name
        FROM transactions t
        JOIN accounts a ON t.account_id = a.account_id
        JOIN users u ON a.user_id = u.user_id
        ORDER BY t.created_at DESC
        LIMIT %s
    """
    return execute_query(query, (limit,), fetch='all')

def get_statement(account_id, start_date, end_date):
    query = """
        SELECT * FROM transactions
        WHERE account_id = %s
        AND DATE(created_at) BETWEEN %s AND %s
        ORDER BY created_at DESC
    """
    return execute_query(query, (account_id, start_date, end_date), fetch='all')
