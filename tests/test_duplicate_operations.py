#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# File: test_duplicate_operations.py
# Author: Andreas Armanious, Benedikt Schmatz
# Date: 9th of November 2023
# Last modification: 11th of January 2024


import hashlib
import time
import unittest
import os
import tempfile
import shutil
from lowe.duplicate_operations import file_hash, find_duplicates


class TestDuplicateOperations(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory
        self.test_dir = tempfile.mkdtemp()

        # Create files for testing
        self.file_content = {
            "file1.txt": "Hello World",
            "file2.txt": "Hello World",
            "file3.txt": "Goodbye World",
            "file4.txt": "Another Content"
        }

        # Write content to files
        for filename, content in self.file_content.items():
            with open(os.path.join(self.test_dir, filename), 'w') as f:
                f.write(content)
            time.sleep(0.01)

        # Ensure file2.txt is older than file1.txt
        os.utime(os.path.join(self.test_dir, "file2.txt"), (1, 1))

    def tearDown(self):
        # Remove the directory after the test
        shutil.rmtree(self.test_dir)

    def test_file_hash(self):
        # Test that the file_hash function works correctly
        for filename, content in self.file_content.items():
            filepath = os.path.join(self.test_dir, filename)
            self.assertEqual(file_hash(filepath), hashlib.sha1(content.encode()).hexdigest())
        time.sleep(0.01)

    def test_find_duplicates(self):
        # Test that find_duplicates function identifies duplicates and non-duplicates correctly
        duplicates = find_duplicates(self.test_dir)
        expected_pairs = [
            (os.path.join(self.test_dir, "file1.txt"), os.path.join(self.test_dir, "file2.txt")),
            (os.path.join(self.test_dir, "file2.txt"), os.path.join(self.test_dir, "file1.txt"))
        ]
        self.assertTrue(any(pair in duplicates for pair in expected_pairs))
        time.sleep(0.01)

    def test_oldest_file_preservation(self):
        # Test that the oldest file is preserved as the original
        duplicates = find_duplicates(self.test_dir)
        for dup, orig in duplicates:
            origctime = os.path.getctime(orig)
            dupctime = os.path.getctime(dup)
            self.assertTrue(origctime < dupctime)
        time.sleep(0.01)

if __name__ == '__main__':
    unittest.main()
