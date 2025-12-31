import secrets

def generate_secret():
    return secrets.token_hex(32)
