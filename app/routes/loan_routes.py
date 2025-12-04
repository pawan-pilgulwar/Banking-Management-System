from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.middleware import customer_required
from app.models.loan_model import create_loan_application, get_loans_by_user
from app.models.audit_model import create_audit_log
from app.utils.notification_service import notify_loan_status

bp = Blueprint('loan', __name__, url_prefix='/loan')

@bp.route('/apply', methods=['GET', 'POST'])
@customer_required
def apply():
    if request.method == 'POST':
        loan_type = request.form.get('loan_type')
        amount = float(request.form.get('amount', 0))
        duration_months = int(request.form.get('duration_months', 0))
        purpose = request.form.get('purpose')
        
        if amount <= 0 or duration_months <= 0:
            flash('Invalid loan details', 'error')
            return redirect(url_for('loan.apply'))
        
        user_id = session.get('user_id')
        
        if create_loan_application(user_id, loan_type, amount, duration_months, purpose):
            create_audit_log(user_id, 'loan_application', f'Applied for {loan_type} loan of ₹{amount}', request.remote_addr)
            
            # Send notification (don't let this break the flow)
            try:
                notify_loan_status(user_id, loan_type, amount, 'submitted')
            except Exception as e:
                print(f"Loan submission notification failed: {e}")
            
            flash('Loan application submitted successfully', 'success')
            return redirect(url_for('loan.my_loans'))
        else:
            flash('Failed to submit loan application', 'error')
    
    return render_template('customer/apply_loan.html')

@bp.route('/my-loans')
@customer_required
def my_loans():
    user_id = session.get('user_id')
    loans = get_loans_by_user(user_id)
    return render_template('customer/my_loans.html', loans=loans)
