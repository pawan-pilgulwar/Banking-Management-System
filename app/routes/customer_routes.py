from flask import Blueprint, render_template, session
from app.middleware import customer_required
from app.models.account_model import get_account_by_user_id
from app.models.transaction_model import get_transactions_by_account
from app.models.loan_model import get_loans_by_user
from app.models.kyc_model import get_kyc

bp = Blueprint('customer', __name__, url_prefix='/customer')

@bp.route('/dashboard')
@customer_required
def dashboard():
    user_id = session.get('user_id')
    account = get_account_by_user_id(user_id)
    transactions = get_transactions_by_account(account['account_id'], limit=5) if account else []
    kyc = get_kyc(user_id)
    
    return render_template('customer/dashboard.html', 
                         account=account, 
                         transactions=transactions,
                         kyc_status=kyc['status'] if kyc else 'not_submitted')

@bp.route('/statement')
@customer_required
def statement():
    user_id = session.get('user_id')
    account = get_account_by_user_id(user_id)
    transactions = get_transactions_by_account(account['account_id'], limit=50) if account else []
    
    return render_template('customer/statement.html', account=account, transactions=transactions)
