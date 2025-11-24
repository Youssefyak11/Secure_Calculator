# app/security.py

import os
import hashlib
import hmac
from base64 import b64encode, b64decode

# Number of iterations for PBKDF2
PASSWORD_ITERATIONS = 100_000


def hash_password(password: str) -> str:
    """
    Hash a password using PBKDF2-HMAC-SHA256 with a random salt.
    Returns a base64-encoded string containing salt+derived_key.
    """
    if isinstance(password, str):
        password = password.encode("utf-8")

    # 16-byte random salt
    salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", password, salt, PASSWORD_ITERATIONS)
    # store salt + dk together
    return b64encode(salt + dk).decode("ascii")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a password against the stored base64(salt+dk).
    """
    if isinstance(plain_password, str):
        plain_password = plain_password.encode("utf-8")

    raw = b64decode(hashed_password.encode("ascii"))
    salt, stored_dk = raw[:16], raw[16:]
    new_dk = hashlib.pbkdf2_hmac("sha256", plain_password, salt, PASSWORD_ITERATIONS)
    return hmac.compare_digest(stored_dk, new_dk)
