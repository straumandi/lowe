# archive_operations.py

## Introduction
This script is designed to help users archive old files and folders efficiently. It automates the process of moving older files from a source directory to an archive directory, thus helping in workspace organization and management.

## Features
1. **Archive Old Files**: Archives files and folders from a source directory that are older than a specified age threshold.
2. **Archive by File Type**: Optionally, users can choose to archive only files of a specific type (like `.txt`, `.pdf`, etc.) that are older than the specified days threshold.
3. **Automatic Directory Creation**: Creates new subdirectories in the archive directory based on the modification date of each file or folder.
4. **Zip Compression**: Archives are stored as zip files for space efficiency.
5. **Flexible Usage**: Can be used interactively through command line inputs.

## Requirements
- Python 3.x
- Standard libraries: `os`, `shutil`, `datetime`

## Installation
No separate installation is required. Ensure that Python 3.x is installed on your system.

## Usage
Run the script using a Python interpreter. You will be prompted to enter:
- The source directory (from where files will be archived).
- The destination (archive) directory.
- The age threshold in days (files older than this will be archived).
- Optionally, whether to archive files of a specific type.

Example:
```bash
python archive_operations.py
```

## Examples
1. Archiving files older than 30 days in `source_folder` to `archive_folder`:
   ```bash
   python archive_operations.py
   # Follow the prompts to enter `source_folder`, `archive_folder`, and `30`.
   ```
2. Archiving only `.txt` files older than 15 days:
   ```bash
   python archive_operations.py
   # Choose the option to archive by file type and enter `.txt` when prompted.
   ```

## Troubleshooting
- Ensure the source directory exists and is correctly entered. (destination will be created if it does not exist)
- Check Python version compatibility (Python 3.x required).
- For any unhandled exceptions, please refer to the error message printed on the console.