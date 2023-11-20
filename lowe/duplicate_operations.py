#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# duplicate_operations.py
# Author: Andreas Armanious
# Date: 9th of November 2023
# Last modification: 9th of November 2023

import os
from collections import defaultdict

def find_duplicates(source_dir):
    """
    Find duplicate files in the source directory.
    """
    hash_dict = defaultdict(list)

    for filename in os.listdir(source_dir):
        source_path = os.path.join(source_dir, filename)
        if os.path.isfile(source_path):
            # Calculate hash of the file content
            with open(source_path, 'rb') as file:
                file_content = file.read()
                file_hash = hash(file_content)

                # Add the file to the dictionary using its hash as the key
                hash_dict[file_hash].append(source_path)

    # Filter out unique files
    duplicates = [files for files in hash_dict.values() if len(files) > 1]

    return duplicates

def remove_duplicates(source_dir):
    """
    Remove duplicate files in the source directory.
    """
    duplicates = find_duplicates(source_dir)

    for group in duplicates:
        # Keep the first file and delete the rest
        for file_path in group[1:]:
            os.remove(file_path)

# Additional functions related to duplicate operations can be added here
