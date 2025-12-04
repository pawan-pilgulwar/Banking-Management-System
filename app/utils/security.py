import secrets

def generate_token(length=32):
    return secrets.token_urlsafe(length)

def sanitize_input(text):
    if not text:
        return ''
    return text.strip()
