"""
Script to fix admin password in database
Run this after setting up the database
"""
from werkzeug.security import generate_password_hash
import mysql.connector
from app.config import Config

def fix_admin_password():
    # Generate hashed password for 'admin123'
    hashed_password = generate_password_hash('Admin@123')
    
    print("Generated hashed password for 'admin123'")
    print(f"Hash: {hashed_password}\n")
    
    try:
        # Connect to database
        conn = mysql.connector.connect(
            host=Config.DB_HOST,
            port=Config.DB_PORT,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME
        )
        cursor = conn.cursor()
        
        # Update admin password
        query = "UPDATE users SET password = %s WHERE email = 'admin@bank.com'"
        cursor.execute(query, (hashed_password,))
        conn.commit()
        
        print("✓ Admin password updated successfully!")
        print("\nYou can now login with:")
        print("Email: admin@bank.com")
        print("Password: admin123")
        
        cursor.close()
        conn.close()
        
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        print("\nMake sure:")
        print("1. MySQL is running")
        print("2. Database 'banking_system' exists")
        print("3. Admin user exists in the database")

if __name__ == '__main__':
    fix_admin_password()
