# encryption.py

## Introduction
This is a script dedicated to data encryption and decryption. It provides functionality for secure handling of sensitive information. The script uses the `cryptography` library to perform encryption and decryption operations, offering both file and data level security.

## Features
1. **Key Generation**: Generates a unique encryption key using Fernet symmetric encryption.
2. **Key Storage**: Facilitates saving and loading of encryption keys to and from files.
3. **Data Encryption**: Encrypts provided data or contents of a file using the generated key.
4. **Data Decryption**: Decrypts encrypted data or files to their original state.
5. **User-friendly Interface**: Allows users to choose between encryption, decryption, or key generation through command-line prompts.

## Requirements
- Python 3.x
- Cryptography library

## Installation
Ensure Python 3.x is installed. Install the cryptography library using pip if it is not already present:
```bash
pip install cryptography
```

## Usage
Run the script using Python. You will be prompted to choose between encrypting data, decrypting data, or generating a key. Follow the instructions based on your choice.

Example:
```bash
python encryption.py
```

## Examples
1. Generating a new encryption key:
   ```bash
   python encryption.py
   # Choose 'key' and follow the prompts to save the key in your preferred destination.
   ```
2. Encrypting a file:
   ```bash
   python encryption.py
   # Choose 'encrypt', provide the path to your created key file and the file to encrypt.
   ```
3. Decrypting a file:
   ```bash
   python encryption.py
   # Choose 'decrypt', provide the path to your created key file and the encrypted file.
   ```

## Troubleshooting
- Ensure the cryptography library is installed and up-to-date.
- Check that the file paths and key file are correctly specified.
- Python 3.x is required for running the script.