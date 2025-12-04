from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.middleware import admin_required
from app.models.account_model import get_account_by_user_id, update_balance
from app.models.user_model import get_all_customers, update_user_status
from app.models.transaction_model import get_all_transactions, create_transaction
from app.models.loan_model import get_all_loans, update_loan_status, get_loan_by_id
from app.models.audit_model import get_audit_logs, detect_fraud_alerts, create_audit_log
from app.models.kyc_model import get_all_kyc, update_kyc_status
from app.utils.notification_service import notify_loan_status

bp = Blueprint('admin', __name__, url_prefix='/admin')

@bp.route('/dashboard')
@admin_required
def dashboard():
    customers = get_all_customers()
    transactions = get_all_transactions(limit=10)
    loans = get_all_loans()
    fraud_alerts = detect_fraud_alerts()
    
    stats = {
        'total_customers': len(customers) if customers else 0,
        'pending_loans': len([l for l in loans if l['status'] == 'pending']) if loans else 0,
        'fraud_alerts': len(fraud_alerts) if fraud_alerts else 0,
        'total_transactions': len(transactions) if transactions else 0
    }
    
    return render_template('admin/dashboard.html', stats=stats, fraud_alerts=fraud_alerts)

@bp.route('/customers')
@admin_required
def customers():
    customers = get_all_customers()
    kyc_records = get_all_kyc()
    return render_template('admin/customers.html', customers=customers, kyc_records=kyc_records)

@bp.route('/customer/status/<int:user_id>', methods=['POST'])
@admin_required
def update_customer_status(user_id):
    status = request.form.get('status')
    if update_user_status(user_id, status):
        flash(f'Customer status updated to {status}', 'success')
    else:
        flash('Failed to update status', 'error')
    return redirect(url_for('admin.customers'))

@bp.route('/kyc/update/<int:user_id>', methods=['POST'])
@admin_required
def update_kyc(user_id):
    status = request.form.get('status')
    if update_kyc_status(user_id, status):
        flash(f'KYC status updated to {status}', 'success')
    else:
        flash('Failed to update KYC status', 'error')
    return redirect(url_for('admin.customers'))

@bp.route('/transactions')
@admin_required
def transactions():
    all_transactions = get_all_transactions(limit=100)
    return render_template('admin/transactions.html', transactions=all_transactions)

@bp.route('/loans')
@admin_required
def loans():
    all_loans = get_all_loans()
    return render_template('admin/loans.html', loans=all_loans)

@bp.route('/loan/update/<int:loan_id>', methods=['POST'])
@admin_required
def update_loan(loan_id):
    status = request.form.get('status')
    admin_notes = request.form.get('admin_notes')
    
    # Get loan details
    loan = get_loan_by_id(loan_id)
    if not loan:
        flash('Loan not found', 'error')
        return redirect(url_for('admin.loans'))
    
    amount = float(loan['amount'])
    user_id = loan['user_id']

    if amount <= 0:
        flash('Invalid amount', 'error')
        return redirect(url_for('admin.dashboard'))

    account = get_account_by_user_id(user_id)

    if status == 'approved' and update_balance(account['account_id'], amount, 'add'):
        create_transaction(account['account_id'], 'deposit', amount, 'Loan Approved')
        create_audit_log(user_id, 'deposit', f'Loan of {amount} Deposited', request.remote_addr)
        
        # Send notification (don't let this break the flow)
        try:
            notify_loan_status(user_id, loan['loan_type'], amount, status)
        except Exception as e:
            print(f"Loan approval notification failed: {e}")
        
        flash(f'Loan Sanction Successfully of amount ₹{amount}', 'success')
        if update_loan_status(loan_id, status, admin_notes):
            flash(f'Loan status updated to {status}', 'success')
    elif status == 'rejected':
        if update_loan_status(loan_id, status, admin_notes):
            # Send notification (don't let this break the flow)
            try:
                notify_loan_status(user_id, loan['loan_type'], amount, status)
            except Exception as e:
                print(f"Loan status notification failed: {e}")
            flash(f'Loan status updated to {status}', 'success')
    else:
        flash('Failed to update loan status', 'error')
    
    return redirect(url_for('admin.loans'))

@bp.route('/audit-logs')
@admin_required
def audit_logs():
    logs = get_audit_logs(limit=200)
    return render_template('admin/audit_logs.html', logs=logs)
