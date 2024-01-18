# duplicate_operations.py

## Introduction
This script is designed to identify and manage duplicate files within a specified directory. The script efficiently detects duplicates based on file content and provides an option to replace them with symbolic links, thereby saving storage space and maintaining file organization.

## Features
1. **Duplicate File Detection**: Identifies duplicate files in a given directory by comparing file content using SHA-1 hashing.
2. **Handling Duplicates**: Offers the option to replace duplicates with symbolic links to the original file, conserving storage space.
3. **Support for Various File Types**: Capable of handling different file types.
4. **Cross-Platform Compatibility**: Designed to smoothly handle symbolic link creation on Windows, while remaining fully functional on Unix-based systems.
5. **Interactive User Input**: Users interactively provide the directory for duplicate checking.

## Requirements
- Python 3.x
- Standard libraries: `os`, `hashlib`, `subprocess`

## Installation
No separate installation is required, but ensure Python 3.x is installed on your system.

## Usage
Run the script with Python, and you will be prompted to enter the directory path where you wish to check for duplicates.

Example:
```bash
python duplicate_operations.py
```

## Examples
1. Finding and managing duplicates in `example_folder`:
   ```bash
   python duplicate_operations.py
   # Enter `example_folder` when prompted.
   ```

## Troubleshooting
- Ensure the entered directory path is correct and accessible.
- For Windows, the script needs to be run with administrative privileges to create symbolic links.
- Python 3.x is required for running the script.