#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# test_file_operations.py
# Author: Andreas Armanious
# Date: 9th of November 2023
# Last modification: 9th of November 2023

import unittest
import os
import tempfile
import shutil
from lowe import file_operations

class TestFileOperations(unittest.TestCase):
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

    def test_sort_files(self):
        # Create test files in the source directory
        file1 = self.create_test_file("document1.txt")
        file2 = self.create_test_file("image1.jpg")

        # Set up the destination directory
        dest_dir = os.path.join(self.test_dir, "sorted")

        # Call the function being tested
        file_operations.sort_files(self.test_dir, dest_dir)

        # Verify the expected files in the destination directory
        self.assertTrue(os.path.exists(os.path.join(dest_dir, "txt", "document1.txt")))
        self.assertTrue(os.path.exists(os.path.join(dest_dir, "jpg", "image1.jpg")))

if __name__ == '__main__':
    unittest.main()
