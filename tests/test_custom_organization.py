#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# test_custom_operations.py
# Author: Andreas Armanious
# Date: 9th of November 2023
# Last modification: 9th of November 2023

import unittest
import os
import tempfile
import shutil
from lowe import custom_organization

class TestCustomOrganization(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory for testing
        self.test_dir = tempfile.mkdtemp()

    def tearDown(self):
        # Remove the temporary directory after testing
        shutil.rmtree(self.test_dir)

    def create_test_file(self, filename):
        # Create a test file
        file_path = os.path.join(self.test_dir, filename)
        with open(file_path, 'w') as file:
            file.write("Test content")
        return file_path

    def test_apply_custom_rules(self):
        # Create test files in the source directory
        pdf_file = self.create_test_file("document1.pdf")
        txt_file = self.create_test_file("document2.txt")

        # Call the function being tested
        custom_organization.apply_custom_rules(self.test_dir)

        # Verify the expected organization based on custom rules
        self.assertFalse(os.path.exists(os.path.join(self.test_dir, "document1.pdf")))
        self.assertTrue(os.path.exists(os.path.join(self.test_dir, "pdf_files", "document1.pdf")))
        self.assertTrue(os.path.exists(os.path.join(self.test_dir, "document2.txt")))

if __name__ == '__main__':
    unittest.main()
