#!/usr/bin/env python3
import os

# LOWE: Local Organizer and Workspace Enhancer
# encryption.py
# Author: Andreas Armanious
# Date: 16th of January 2024
# Last modification: 16th of January 2024

from cryptography.fernet import Fernet
from typing import Optional


def generate_key() -> bytes:
    """
    Generate a key for encryption and decryption.

    Returns:
        bytes: The generated encryption key.
    """
    return Fernet.generate_key()


def save_key_to_file(encryption_key: bytes, filename: str = "encryption_key.key") -> None:
    """
    Save the encryption key to a file.

    Args:
        encryption_key (bytes): The encryption key to be saved.
        filename (str): The name of the file where the key will be saved.
    """
    try:
        with open(filename, "wb") as key_file:
            key_file.write(encryption_key)
            print(f"Key saved successfully at {filename}")
    except IOError as e:
        print(f"Error saving key to file: {e}")


def load_key_from_file(filename: str = "encryption_key.key") -> Optional[bytes]:
    """
    Load the encryption key from a file.

    Args:
        filename (str): The name of the file to load the key from.

    Returns:
        bytes: The encryption key, or None if an error occurred.
    """
    try:
        with open(filename, "rb") as key_file:
            return key_file.read()
    except IOError as e:
        print(f"Error loading key from file: {e}")
        return None


def encrypt_data(data: bytes, encryption_key: bytes) -> Optional[bytes]:
    """
    Encrypt the provided data using the key.

    Args:
        data (bytes): The data to be encrypted.
        encryption_key (bytes): The encryption key.

    Returns:
        bytes: The encrypted data, or None if an error occurred.
    """
    try:
        cipher_suite = Fernet(encryption_key)
        encrypted = cipher_suite.encrypt(data)
        return encrypted
    except Exception as e:
        print(f"Encryption error: {e}")
        return None


def decrypt_data(encrypted: bytes, decryption_key: bytes) -> Optional[bytes]:
    """
    Decrypt the provided encrypted data using the key.

    Args:
        encrypted (bytes): The encrypted data to be decrypted.
        decryption_key (bytes): The encryption key.

    Returns:
        bytes: The decrypted data, or None if an error occurred.
    """
    try:
        cipher_suite = Fernet(decryption_key)
        decrypted = cipher_suite.decrypt(encrypted)
        return decrypted
    except Exception as e:
        print(f"Decryption error: {e}")
        return None


def encrypt_file(file_path: str, encryption_key: bytes) -> None:
    """
    Encrypt a file.

    Args:
        file_path (str): Path to the file to be encrypted.
        encryption_key (bytes): The encryption key.
    """
    output_path = f"{file_path}.encrypted"
    try:
        with open(file_path, 'rb') as file:
            data = file.read()
        encrypted = encrypt_data(data, encryption_key)
        if encrypted is not None:
            with open(output_path, 'wb') as encrypted_file:
                encrypted_file.write(encrypted)
            os.remove(file_path)
            print(f"File encrypted successfully. Encrypted file saved at {os.path.abspath(output_path)}")
        else:
            print("Failed to encrypt data.")
    except Exception as e:
        print(f"Error during file encryption: {e}")


def decrypt_file(file_path: str, decryption_key: bytes) -> None:
    """
    Decrypt a file.

    Args:
        file_path (str): Path to the file to be decrypted.
        decryption_key (bytes): The decryption key.
    """
    if file_path.endswith('.encrypted'):
        output_path = file_path.rsplit('.encrypted', 1)[0]
    else:
        print("The file does not appear to be encrypted.")
        return

    try:
        with open(file_path, 'rb') as encrypted_file:
            encrypted = encrypted_file.read()
        decrypted = decrypt_data(encrypted, decryption_key)
        if decrypted is not None:
            with open(output_path, 'wb') as file:
                file.write(decrypted)
            os.remove(file_path)
            print(f"File decrypted successfully. Decrypted file saved at {os.path.abspath(output_path)}")
        else:
            print("Failed to decrypt data.")
    except Exception as e:
        print(f"Error during file decryption: {e}")


def main():
    data_choice = input("Do you want to encrypt, decrypt data, or generate a key? (encrypt/decrypt/key): ").lower()

    if data_choice == "key":
        # Generate and save a new key
        key = generate_key()
        key_file_path = input("Enter the path to save the key file (including filename): ")
        save_key_to_file(key, key_file_path)

    elif data_choice in ["encrypt", "decrypt"]:
        key_file_path = input("Enter the path to the key file: ")
        key = load_key_from_file(key_file_path)
        if not key:
            print("Failed to load key.")
            return

        if data_choice == "encrypt":
            file_to_process = input("Enter the path to the file to encrypt: ")
            encrypt_file(file_to_process, key)

        elif data_choice == "decrypt":
            file_to_process = input("Enter the path to the encrypted file: ")
            decrypt_file(file_to_process, key)

    else:
        print("Invalid choice for data encryption/decryption. Please try again.")
        main()

if __name__ == "__main__":
    main()