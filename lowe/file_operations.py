#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# file_operations.py
# Author: Andreas Armanious
# Date: 9th of November 2023
# Last modification: 9th of November 2023

import os
import shutil

def sort_files(source_dir, destination_dir):
    """
    Sort files from the source directory into the destination directory based on file type.
    """
    for filename in os.listdir(source_dir):
        source_path = os.path.join(source_dir, filename)
        if os.path.isfile(source_path):
            file_type = filename.split('.')[-1]
            destination_path = os.path.join(destination_dir, file_type)

            # Create the destination directory if it doesn't exist
            if not os.path.exists(destination_path):
                os.makedirs(destination_path)

            # Move the file to the destination directory
            shutil.move(source_path, os.path.join(destination_path, filename))

# Additional functions related to file operations can be added here
