from datetime import datetime

def format_currency(amount):
    return f"₹{amount:,.2f}"

def format_date(date):
    if isinstance(date, str):
        date = datetime.strptime(date, '%Y-%m-%d %H:%M:%S')
    return date.strftime('%d %b %Y, %I:%M %p')

def get_account_type_display(account_type):
    types = {
        'savings': 'Savings Account',
        'current': 'Current Account',
        'fixed': 'Fixed Deposit'
    }
    return types.get(account_type, account_type)
