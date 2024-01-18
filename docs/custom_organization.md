# custom_organization.py

## Introduction
This script focuses on custom organization of files in a user's workspace. It offers various methods to categorize and organize files based on their type, such as images, music, and documents, making file management more efficient and organized.

## Features
1. **Organize Images**: Categorizes image files into subdirectories based on their resolution.
2. **Organize Music**: Arranges music files into subdirectories based on artist and album metadata.
3. **Organize Documents**: Files are organized into directories named after their file extensions.
4. **General File Organization**: Provides the option to organize files by their type, automatically creating directories for each file extension.
5. **Interactive User Input**: Users can choose the organization method via command-line prompts.

## Requirements
- Python 3.x
- Libraries: `os`, `shutil`, `PIL` (Python Imaging Library), `mutagen` (for audio metadata handling)

## Installation
No separate installation is required, but ensure that Python 3.x is installed along with the `PIL` and `mutagen` libraries. They can be installed via pip if not already present:
```bash
pip install Pillow mutagen
```

## Usage
Run the script with Python, and you will be prompted to choose an organization method and specify the source directory.

Example:
```bash
python custom_organization.py
```

## Examples
1. Organizing images by resolution in `source_folder`:
   ```bash
   python custom_organization.py
   # Choose the 'res' option and enter `source_folder`.
   ```
2. Organizing music files by artist and album in `music_folder`:
   ```bash
   python custom_organization.py
   # Choose the 'music' option and enter `music_folder`.
   ```
3. Organizing Document Files by Type in `document_folder`:
   ```bash
   python custom_organization.py
   # Choose the 'doc' option and enter `document_folder`.
   ```

## Troubleshooting
- Ensure all dependencies are installed (`Pillow`, `mutagen`).
- Check that the source directory exists and is correctly entered.
- Python 3.x is required for running the script.