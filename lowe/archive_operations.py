#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# archive_operations.py
# Author: Andreas Armanious
# Date: 9th of November 2023
# Last modification: 5th of January 2024

import os
import shutil
from datetime import datetime


def archive_old_files(source_dir, archive_dir, days_threshold):
    """
    Archive older files and folders from the source directory to the archive directory.
    """
    current_date = datetime.now()

    for filename in os.listdir(source_dir):
        source_path = os.path.join(source_dir, filename)

        if os.path.isfile(source_path) or os.path.isdir(source_path):
            # Get the modification time of the file
            modification_time = os.path.getmtime(source_path)
            modification_date = datetime.fromtimestamp(modification_time)

            # Calculate the difference in days
            days_difference = (current_date - modification_date).days

            # Archive files and folders older than the specified threshold
            if days_difference > days_threshold:
                archive_subdir = os.path.join(archive_dir, modification_date.strftime("%d.%m.%Y"))

                # Create the archive subdirectory if it doesn't exist
                if not os.path.exists(archive_subdir):
                    os.makedirs(archive_subdir)

                # Create a zip archive with the file or folder
                shutil.make_archive(os.path.join(archive_subdir, filename), 'zip', source_dir, filename)

                # Optionally, remove the original file or folder after archiving
                shutil.rmtree(source_path) if os.path.isdir(source_path) else os.remove(source_path)


def archive_files_by_type(source_dir, archive_dir, file_type, days_threshold):
    """
    Archive files of a specific type from the source directory to the archive directory.
    """
    current_date = datetime.now()

    for filename in os.listdir(source_dir):
        source_path = os.path.join(source_dir, filename)

        if os.path.isfile(source_path) and filename.endswith(f".{file_type}"):
            # Get the modification time of the file
            modification_time = os.path.getmtime(source_path)
            modification_date = datetime.fromtimestamp(modification_time)

            # Calculate the difference in days
            days_difference = (current_date - modification_date).days

            # Archive files older than the specified threshold
            if days_difference > days_threshold:
                archive_subdir = os.path.join(archive_dir, modification_date.strftime("%Y-%m-%d"))

                # Create the archive subdirectory if it doesn't exist
                if not os.path.exists(archive_subdir):
                    os.makedirs(archive_subdir)

                # Create a zip archive with the file
                shutil.make_archive(os.path.join(archive_subdir, filename), 'zip', source_dir, filename)

                # Optionally, remove the original file after archiving
                os.remove(source_path)


def main():
    try:
        source_dir = input("Please enter source directory: ")
        destination_dir = input("Please enter destination directory: ")

        # Create the destination directory if it doesn't exist
        if not os.path.exists(destination_dir):
            os.makedirs(destination_dir)

        days_threshold = int(input("Please enter the maximum age (in days) of files/folders you want to keep: "))

        # Option to archive by file type
        file_type_choice = input("Do you want to archive files of a specific type? (yes/no): ").lower()
        if file_type_choice == "yes":
            file_type = input("Please enter the file type to archive (e.g., txt, pdf): ")
            archive_files_by_type(source_dir, destination_dir, file_type, days_threshold)
        else:
            archive_old_files(source_dir, destination_dir, days_threshold)

        print("Archiving successful!")
    except Exception as e:
        print(f"Error during archiving: {e}")


if __name__ == "__main__":
    main()