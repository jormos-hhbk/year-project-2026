import hashlib

#hashing the password function
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user():
    hashed = hash_password(password)
