from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.middleware import customer_required
from app.models.account_model import get_account_by_user_id, update_balance, get_account_by_number
from app.models.account_model import get_daily_withdrawal_total, get_daily_transfer_total
from app.models.transaction_model import create_transaction, process_transfer
from app.models.audit_model import create_audit_log
from app.config import Config
from app.utils.notification_service import notify_credit, notify_debit, notify_transfer

bp = Blueprint('transaction', __name__, url_prefix='/transaction')

@bp.route('/deposit', methods=['GET', 'POST'])
@customer_required
def deposit():
    if request.method == 'POST':
        amount = float(request.form.get('amount', 0))
        description = request.form.get('description', 'Cash deposit')
        
        if amount <= 0:
            flash('Invalid amount', 'error')
            return redirect(url_for('transaction.deposit'))
        
        user_id = session.get('user_id')
        account = get_account_by_user_id(user_id)
        
        if update_balance(account['account_id'], amount, 'add'):
            create_transaction(account['account_id'], 'deposit', amount, description)
            create_audit_log(user_id, 'deposit', f'Deposited {amount}', request.remote_addr)
            
            # Send notification (don't let this break the flow)
            try:
                notify_credit(user_id, amount, description)
            except Exception as e:
                print(f"Credit notification failed: {e}")
            
            flash(f'Successfully deposited ₹{amount}', 'success')
            return redirect(url_for('customer.dashboard'))
        else:
            flash('Deposit failed', 'error')
    
    return render_template('customer/deposit.html')

@bp.route('/withdraw', methods=['GET', 'POST'])
@customer_required
def withdraw():
    if request.method == 'POST':
        amount = float(request.form.get('amount', 0))
        description = request.form.get('description', 'Cash withdrawal')
        
        if amount <= 0:
            flash('Invalid amount', 'error')
            return redirect(url_for('transaction.withdraw'))
        
        user_id = session.get('user_id')
        account = get_account_by_user_id(user_id)
        
        # Check daily limit
        daily_total = float(get_daily_withdrawal_total(account['account_id']))
        if daily_total + amount > Config.DAILY_WITHDRAWAL_LIMIT:
            flash(f'Daily withdrawal limit (₹{Config.DAILY_WITHDRAWAL_LIMIT}) exceeded', 'error')
            return redirect(url_for('transaction.withdraw'))
        
        # Check balance
        if account['balance'] < amount:
            flash('Insufficient balance', 'error')
            return redirect(url_for('transaction.withdraw'))
        
        if update_balance(account['account_id'], amount, 'subtract'):
            create_transaction(account['account_id'], 'withdrawal', amount, description)
            create_audit_log(user_id, 'withdrawal', f'Withdrew {amount}', request.remote_addr)
            
            # Send notification (don't let this break the flow)
            try:
                notify_debit(user_id, amount, description)
            except Exception as e:
                print(f"Debit notification failed: {e}")
            
            flash(f'Successfully withdrew ₹{amount}', 'success')
            return redirect(url_for('customer.dashboard'))
        else:
            flash('Withdrawal failed', 'error')
    
    return render_template('customer/withdraw.html')

@bp.route('/transfer', methods=['GET', 'POST'])
@customer_required
def transfer():
    if request.method == 'POST':
        to_account_number = request.form.get('to_account')
        amount = float(request.form.get('amount', 0))
        description = request.form.get('description', 'Fund transfer')
        
        if amount <= 0:
            flash('Invalid amount', 'error')
            return redirect(url_for('transaction.transfer'))
        
        user_id = session.get('user_id')
        from_account = get_account_by_user_id(user_id)
        to_account = get_account_by_number(to_account_number)
        
        if not to_account:
            flash('Recipient account not found', 'error')
            return redirect(url_for('transaction.transfer'))
        
        if from_account['account_id'] == to_account['account_id']:
            flash('Cannot transfer to same account', 'error')
            return redirect(url_for('transaction.transfer'))
        
        # Check daily limit
        daily_total = float(get_daily_transfer_total(from_account['account_id']))
        if daily_total + amount > Config.DAILY_TRANSFER_LIMIT:
            flash(f'Daily transfer limit (₹{Config.DAILY_TRANSFER_LIMIT}) exceeded', 'error')
            return redirect(url_for('transaction.transfer'))
        
        success, message = process_transfer(from_account['account_id'], to_account['account_id'], amount, description)
        
        if success:
            create_audit_log(user_id, 'transfer', f'Transferred {amount} to {to_account_number}', request.remote_addr)
            
            # Send notifications to both sender and receiver (don't let this break the flow)
            try:
                notify_transfer(user_id, amount, to_account_number, is_sender=True)
                notify_transfer(to_account['user_id'], amount, from_account['account_number'], is_sender=False)
            except Exception as e:
                print(f"Transfer notifications failed: {e}")
            
            flash(f'Successfully transferred ₹{amount}', 'success')
            return redirect(url_for('customer.dashboard'))
        else:
            flash(f'Transfer failed: {message}', 'error')
    
    return render_template('customer/transfer.html')
