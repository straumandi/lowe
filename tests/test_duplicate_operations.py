#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# test_duplicate_operations.py
# Author: Andreas Armanious
# Date: 9th of November 2023
# Last modification: 9th of November 2023

import unittest
import os
import tempfile
import shutil
from lowe import duplicate_operations

class TestDuplicateOperations(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory for testing
        self.test_dir = tempfile.mkdtemp()

    def tearDown(self):
        # Remove the temporary directory after testing
        shutil.rmtree(self.test_dir)

    def create_test_file(self, filename, content="Test content"):
        # Create a test file
        file_path = os.path.join(self.test_dir, filename)
        with open(file_path, 'w') as file:
            file.write(content)
        return file_path

    def test_find_duplicates(self):
        # Create duplicate files in the source directory
        file1 = self.create_test_file("duplicate_file.txt")
        file2 = self.create_test_file("duplicate_file.txt", content="Duplicate content")

        # Call the function being tested
        duplicates = duplicate_operations.find_duplicates(self.test_dir)

        # Verify the expected duplicates
        self.assertEqual(len(duplicates), 1)
        self.assertIn(file1, duplicates[0])
        self.assertIn(file2, duplicates[0])

if __name__ == '__main__':
    unittest.main()
