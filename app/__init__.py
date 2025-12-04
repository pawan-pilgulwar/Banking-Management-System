from flask import Flask
from app.config import Config
from app.db import init_db
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize database
    init_db()
    
    # Register blueprints
    from app.routes import auth_routes, admin_routes, customer_routes, transaction_routes, loan_routes, kyc_routes
    
    app.register_blueprint(auth_routes.bp)
    app.register_blueprint(admin_routes.bp)
    app.register_blueprint(customer_routes.bp)
    app.register_blueprint(transaction_routes.bp)
    app.register_blueprint(loan_routes.bp)
    app.register_blueprint(kyc_routes.bp)
    
    return app
