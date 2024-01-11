#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# file_operations.py
# Author: Andreas Armanious
# Date: 9th of November 2023
# Last modification: 9th of November 2023

import os
import shutil


def move_files(file_type, directory, custom_starting_directory):
    # Use the custom starting directory if specified
    if custom_starting_directory:
        os.chdir(custom_starting_directory)

    # Create the directory if it doesn't exist
    if not os.path.exists(directory):
        os.makedirs(directory)

    # Move files of the specified type into the directory
    for file in os.listdir('.'):
        if file.endswith(file_type):
            shutil.move(file, os.path.join(directory, file))
    print(f"Moved all {file_type} files to {directory}")

# Additional functions related to file operations can be added here
