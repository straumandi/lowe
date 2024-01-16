#!/usr/bin/env python3
# LOWE: Local Organizer and Workspace Enhancer
# File: test_encryption.py
# Author: Andreas Armanious, Benedikt Schmatz
# Date: 15th of January 2024
# Last modification: 16th of January 2024

import unittest
import tempfile
import shutil
from lowe.encryption import *


class TestEncryption(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.test_dir = tempfile.mkdtemp()

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.test_dir)

    def test_generate_key(self):
        key = generate_key()
        self.assertEqual(len(key), 44)  # Fernet keys are 44 bytes

    def test_save_and_load_key(self):
        key = generate_key()
        file_path = os.path.join(self.test_dir, "test.key")
        save_key_to_file(key, file_path)
        loaded_key = load_key_from_file(file_path)
        self.assertEqual(key, loaded_key)

    def test_encrypt_and_decrypt_data(self):
        key = generate_key()
        data = b"Test data for encryption"
        encrypted_data = encrypt_data(data, key)
        decrypted_data = decrypt_data(encrypted_data, key)
        self.assertEqual(data, decrypted_data)

    def create_dummy_file(self, filename, content):
        with open(os.path.join(self.test_dir, filename), 'wb') as f:
            f.write(content)

    def test_encrypt_and_decrypt_file(self):
        key = generate_key()
        file_name = "test_file.txt"
        self.create_dummy_file(file_name, b"Dummy file content for encryption test")
        original_file_path = os.path.join(self.test_dir, file_name)
        encrypted_file_path = original_file_path + ".encrypted"

        # Test encryption
        encrypt_file(original_file_path, key)
        self.assertTrue(os.path.isfile(encrypted_file_path))
        self.assertFalse(os.path.isfile(original_file_path))

        # Test decryption
        decrypt_file(encrypted_file_path, key)
        decrypted_file_path = original_file_path
        self.assertTrue(os.path.isfile(decrypted_file_path))
        self.assertFalse(os.path.isfile(encrypted_file_path))

        with open(decrypted_file_path, 'rb') as f:
            decrypted_content = f.read()
        self.assertEqual(decrypted_content, b"Dummy file content for encryption test")


if __name__ == '__main__':
    unittest.main()
