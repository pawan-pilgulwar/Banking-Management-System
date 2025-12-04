import mysql.connector
from mysql.connector import pooling
from app.config import Config

connection_pool = None

def init_db():
    global connection_pool
    try:
        # SSL configuration for cloud databases
        ssl_config = {}
        if not Config.DB_SSL_DISABLED and Config.DB_HOST != 'localhost':
            # For most cloud providers (PlanetScale, AWS RDS, etc.)
            ssl_config = {
                'ssl_disabled': False,
                'ssl_verify_cert': False,
                'ssl_verify_identity': False
            }
            # Uncomment below for providers with self-signed certificates
            # ssl_config = {
            #     'ssl_disabled': False,
            #     'ssl_verify_cert': False,
            #     'ssl_verify_identity': False
            # }
        else:
            ssl_config = {'ssl_disabled': True}
            
        connection_pool = pooling.MySQLConnectionPool(
            pool_name="banking_pool",
            pool_size=5,
            host=Config.DB_HOST,
            port=Config.DB_PORT,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME,
            autocommit=True,
            **ssl_config
        )
        print("Database connection pool created successfully")
    except mysql.connector.Error as err:
        print(f"Error creating connection pool: {err}")

def get_db_connection():
    try:
        return connection_pool.get_connection()
    except mysql.connector.Error as err:
        print(f"Error getting connection from pool: {err}")
        return None

def execute_query(query, params=None, fetch=False, commit=False):
    conn = get_db_connection()
    if not conn:
        return None
    
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(query, params or ())
        
        if commit:
            conn.commit()
            # Return lastrowid if it's greater than 0, otherwise return True for successful operations
            lastrowid = cursor.lastrowid
            return lastrowid if lastrowid > 0 else True
        
        if fetch:
            result = cursor.fetchall() if fetch == 'all' else cursor.fetchone()
            return result
        
        return True
    except mysql.connector.Error as err:
        print(f"Database error: {err}")
        conn.rollback()
        return None
    finally:
        cursor.close()
        conn.close()
