#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# archive_operations.py
# Author: Andreas Armanious
# Date: 9th of November 2023
# Last modification: 9th of November 2023

import os
import shutil
import datetime

def archive_old_files(source_dir, archive_dir):
    """
    Archive older files from the source directory to the archive directory.
    """
    for filename in os.listdir(source_dir):
        source_path = os.path.join(source_dir, filename)
        if os.path.isfile(source_path):
            # Get the modification time of the file
            modification_time = os.path.getmtime(source_path)
            modification_date = datetime.datetime.fromtimestamp(modification_time).strftime("%Y-%m-%d")

            # Archive files modified more than 30 days ago
            if (datetime.datetime.now() - datetime.datetime.fromtimestamp(modification_time)).days > 30:
                archive_subdir = os.path.join(archive_dir, modification_date)

                # Create the archive subdirectory if it doesn't exist
                if not os.path.exists(archive_subdir):
                    os.makedirs(archive_subdir)

                # Move the file to the archive subdirectory
                shutil.move(source_path, os.path.join(archive_subdir, filename))


# Additional functions related to archiving operations can be added here
