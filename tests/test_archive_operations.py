#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# test_archive_operations.py
# Author: Andreas Armanious
# Date: 9th of November 2023
# Last modification: 9th of November 2023

import unittest
import os
import tempfile
import shutil
import datetime
from lowe.archive_operations import archive_old_files

class TestArchiveOperations(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory for testing
        self.test_dir = tempfile.mkdtemp()

    def tearDown(self):
        # Remove the temporary directory after testing
        shutil.rmtree(self.test_dir)

    def create_test_file(self, filename, modification_days_ago=0):
        # Create a test file with a modification date in the past
        file_path = os.path.join(self.test_dir, filename)
        with open(file_path, 'w') as file:
            file.write("Test content")

        # Modify the file's modification time to the specified days ago
        modification_time = datetime.datetime.now() - datetime.timedelta(days=modification_days_ago)
        os.utime(file_path, (modification_time.timestamp(), modification_time.timestamp()))

        return file_path

    def test_archive_old_files(self):
        # Create test files with different modification dates
        file1 = self.create_test_file("file1.txt", modification_days_ago=15)
        file2 = self.create_test_file("file2.txt", modification_days_ago=25)
        file3 = self.create_test_file("file3.txt", modification_days_ago=35)

        # Set up the archive directory
        archive_dir = os.path.join(self.test_dir, "archive")

        # Call the function being tested
        archive_old_files(self.test_dir, archive_dir)

        # Verify the expected files in the archive directory
        self.assertTrue(os.path.exists(os.path.join(archive_dir, "2023-10-20", "file1.txt")))
        self.assertTrue(os.path.exists(os.path.join(archive_dir, "2023-10-30", "file2.txt")))
        self.assertFalse(os.path.exists(os.path.join(archive_dir, "2023-11-09", "file3.txt")))

if __name__ == '__main__':
    unittest.main()
