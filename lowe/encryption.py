#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# encryption.py
# Author: Andreas Armanious
# Date: 15th of January 2024
# Last modification: 9th of November 2023

from cryptography.fernet import Fernet

def generate_key():
    """
    Generate a key for encryption and decryption.
    """
    return Fernet.generate_key()

def save_key_to_file(key, filename="encryption_key.key"):
    """
    Save the encryption key to a file.
    """
    with open(filename, "wb") as key_file:
        key_file.write(key)

def load_key_from_file(filename="encryption_key.key"):
    """
    Load the encryption key from a file.
    """
    return open(filename, "rb").read()

def encrypt_data(data, key):
    """
    Encrypt the provided data using the key.
    """
    cipher_suite = Fernet(key)
    encrypted_data = cipher_suite.encrypt(data.encode())
    return encrypted_data

def decrypt_data(encrypted_data, key):
    """
    Decrypt the provided encrypted data using the key.
    """
    cipher_suite = Fernet(key)
    decrypted_data = cipher_suite.decrypt(encrypted_data).decode()
    return decrypted_data
