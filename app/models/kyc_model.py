# KYC MODEL - EMPTY LOGIC (MANUAL ADMIN APPROVAL ONLY)
from app.db import execute_query

def insert_kyc(user_id, aadhaar_number, pan_number):
    """Simple insert - no validation"""
    query = """
        INSERT INTO kyc (user_id, aadhaar_number, pan_number, status)
        VALUES (%s, %s, %s, 'pending')
    """
    return execute_query(query, (user_id, aadhaar_number, pan_number), commit=True)

def get_kyc(user_id):
    """Get KYC record"""
    query = "SELECT * FROM kyc WHERE user_id = %s"
    return execute_query(query, (user_id,), fetch='one')

def update_kyc_status(user_id, status):
    """Admin manually updates status - no validation"""
    query = "UPDATE kyc SET status = %s WHERE user_id = %s"
    return execute_query(query, (status, user_id), commit=True)

def get_all_kyc():
    """Get all KYC records for admin"""
    query = """
        SELECT k.*, u.full_name, u.email
        FROM kyc k
        JOIN users u ON k.user_id = u.user_id
        ORDER BY k.submitted_at DESC
    """
    return execute_query(query, fetch='all')
