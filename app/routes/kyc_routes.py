# KYC ROUTES - EMPTY LOGIC (MANUAL ADMIN APPROVAL ONLY)
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.middleware import customer_required
from app.models.kyc_model import insert_kyc, get_kyc
from app.models.audit_model import create_audit_log

bp = Blueprint('kyc', __name__, url_prefix='/kyc')

@bp.route('/submit', methods=['GET', 'POST'])
@customer_required
def submit():
    user_id = session.get('user_id')
    
    # Check if already submitted
    existing_kyc = get_kyc(user_id)
    if existing_kyc:
        flash('KYC already submitted', 'info')
        return redirect(url_for('customer.dashboard'))
    
    if request.method == 'POST':
        # Simple text inputs - NO VALIDATION
        aadhaar_number = request.form.get('aadhaar_number', '')
        pan_number = request.form.get('pan_number', '')
        
        # Just insert - no checks
        if insert_kyc(user_id, aadhaar_number, pan_number):
            create_audit_log(user_id, 'kyc_submit', 'KYC submitted', request.remote_addr)
            flash('KYC submitted. Admin will review it.', 'success')
            return redirect(url_for('customer.dashboard'))
        else:
            flash('Failed to submit KYC', 'error')
    
    return render_template('customer/kyc.html')
