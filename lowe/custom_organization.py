#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# File: custom_organization.py
# Author: Andreas Armanious
# Date: 9th of November 2023
# Last modification: 9th of November 2023

import os

def apply_custom_rules(source_dir):
    """
    Apply custom organization rules to files in the source directory.
    """
    for filename in os.listdir(source_dir):
        source_path = os.path.join(source_dir, filename)
        if os.path.isfile(source_path):
            # TODO: Implement other custom organization rules here
            # Example: Move all PDF files to a 'pdf_files' directory
            if filename.lower().endswith('.pdf'):
                pdf_dir = os.path.join(source_dir, 'pdf_files')
                if not os.path.exists(pdf_dir):
                    os.makedirs(pdf_dir)
                os.rename(source_path, os.path.join(pdf_dir, filename))

# Additional functions related to custom organization can be added here
