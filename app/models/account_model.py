from app.db import execute_query, get_db_connection
import random
import mysql.connector

def generate_account_number():
    return ''.join([str(random.randint(0, 9)) for _ in range(12)])

def create_account(user_id, account_type='savings'):
    account_number = generate_account_number()
    query = """
        INSERT INTO accounts (user_id, account_number, account_type, balance)
        VALUES (%s, %s, %s, 0)
    """
    return execute_query(query, (user_id, account_number, account_type), commit=True)

def get_account_by_user_id(user_id):
    query = "SELECT * FROM accounts WHERE user_id = %s"
    return execute_query(query, (user_id,), fetch='one')

def get_account_by_number(account_number):
    query = "SELECT * FROM accounts WHERE account_number = %s"
    return execute_query(query, (account_number,), fetch='one')

def update_balance(account_id, amount, operation='add'):
    conn = get_db_connection()
    if not conn:
        return False
    
    try:
        cursor = conn.cursor(dictionary=True)
        
        # Start transaction
        conn.start_transaction()
        
        # Lock the row for update
        cursor.execute("SELECT balance FROM accounts WHERE account_id = %s FOR UPDATE", (account_id,))
        result = cursor.fetchone()
        
        if not result:
            conn.rollback()
            return False
        
        current_balance = float(result['balance'])
        
        if operation == 'add':
            new_balance = current_balance + amount
        else:
            new_balance = current_balance - amount
            if new_balance < 0:
                conn.rollback()
                return False
        
        cursor.execute("UPDATE accounts SET balance = %s WHERE account_id = %s", (new_balance, account_id))
        conn.commit()
        return True
        
    except mysql.connector.Error as err:
        print(f"Error updating balance: {err}")
        conn.rollback()
        return False
    finally:
        cursor.close()
        conn.close()

def get_daily_withdrawal_total(account_id):
    query = """
        SELECT COALESCE(SUM(amount), 0) as total
        FROM transactions
        WHERE account_id = %s 
        AND transaction_type = 'withdrawal'
        AND DATE(created_at) = CURDATE()
    """
    result = execute_query(query, (account_id,), fetch='one')
    return result['total'] if result else 0

def get_daily_transfer_total(account_id):
    query = """
        SELECT COALESCE(SUM(amount), 0) as total
        FROM transactions
        WHERE account_id = %s 
        AND transaction_type = 'transfer'
        AND DATE(created_at) = CURDATE()
    """
    result = execute_query(query, (account_id,), fetch='one')
    return result['total'] if result else 0
