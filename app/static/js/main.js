// Main JavaScript for Banking Management System

// Auto-hide flash messages after 5 seconds
document.addEventListener('DOMContentLoaded', function() {
    const flashMessages = document.querySelectorAll('.flash-message');
    
    flashMessages.forEach(function(message) {
        setTimeout(function() {
            message.style.opacity = '0';
            setTimeout(function() {
                message.remove();
            }, 300);
        }, 5000);
    });
});

// Confirm before deleting/rejecting
function confirmAction(message) {
    return confirm(message || 'Are you sure you want to perform this action?');
}

// Format currency
function formatCurrency(amount) {
    return '₹' + parseFloat(amount).toFixed(2).replace(/\d(?=(\d{3})+\.)/g, '$&,');
}

// Validate amount input
function validateAmount(input) {
    const amount = parseFloat(input.value);
    if (isNaN(amount) || amount <= 0) {
        alert('Please enter a valid amount');
        return false;
    }
    return true;
}

// Session timeout warning (25 minutes)
let sessionTimeout;
function resetSessionTimeout() {
    clearTimeout(sessionTimeout);
    sessionTimeout = setTimeout(function() {
        alert('Your session will expire in 5 minutes. Please save your work.');
    }, 25 * 60 * 1000);
}

// Reset timeout on user activity
document.addEventListener('mousemove', resetSessionTimeout);
document.addEventListener('keypress', resetSessionTimeout);
resetSessionTimeout();
