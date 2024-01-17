#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# File: duplicate_operations.md.py
# Author: Andreas Armanious, Benedikt Schmatz
# Date: 9th of November 2023
# Last modification: 16th of January 2024

import os
import hashlib
import subprocess


def file_hash(filepath):
    # make a hash object
    h = hashlib.sha1()

    # open file for reading in binary mode
    with open(filepath, 'rb') as file:
        chunk = None
        while chunk != b'':
            # read only 1024 bytes at a time
            chunk = file.read(1024)
            h.update(chunk)
    # return the hex representation of digest
    return h.hexdigest()


def find_duplicates(directory):
    """This function returns a list of duplicate files in the given directory, considering file content and type."""
    # Dictionaries to hold file hashes and paths
    hashes = {}
    duplicates = []

    # Walk through each file in the directory
    for dirpath, dirnames, filenames in os.walk(directory):
        for filename in filenames:
            file_path = os.path.join(dirpath, filename)
            # Calculate hash
            file_hash_val = file_hash(file_path)
            # Get the file extension
            _, file_ext = os.path.splitext(file_path)
            # Create a composite key of the hash and file extension
            hash_key = (file_hash_val, file_ext.lower())
            if hash_key in hashes:
                # Compare creation times and keep the oldest file as the original
                existing_file = hashes[hash_key]
                if os.path.getctime(file_path) < os.path.getctime(existing_file):
                    duplicates.append((existing_file, file_path))
                    hashes[hash_key] = file_path
                else:
                    duplicates.append((file_path, existing_file))
            else:
                hashes[hash_key] = file_path
    return duplicates


def create_symlink_windows(target, link):
    """Create a symlink on Windows using mklink command."""
    # /H creates a hard link, change to /J for a directory junction or /D for a symlink
    subprocess.run(f'mklink /H "{link}" "{target}"', shell=True, check=True)


def replace_with_symlink(duplicates):
    """This function replaces duplicate files with symlinks"""
    for dup, orig in duplicates:
        try:
            # Remove the duplicate file
            os.remove(dup)
            # Create a symlink
            if os.name == 'nt':  # If the system is Windows
                create_symlink_windows(orig, dup)
            else:
                os.symlink(orig, dup)
            print(f"Replaced {dup} with a symlink to {orig}")
        except Exception as e:
            print(f"Error replacing {dup}: {e}")


def main():
    print("Current directory:", os.getcwd())
    directory = input("Enter the directory path to check for duplicates: ")
    directory = os.path.abspath(directory)
    duplicates = find_duplicates(directory)
    if duplicates:
        replace_with_symlink(duplicates)
    else:
        print("No duplicate files found.")


if __name__ == "__main__":
    main()
