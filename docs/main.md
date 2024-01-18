# LOWE: Local Organizer and Workspace Enhancer

## Introduction
The LOWE project, authored by Andreas Armanious and Benedikt Schmatz, is a comprehensive suite of Python scripts designed to enhance workspace organization and data management. This project offers a variety of functionalities including file archiving, duplicate file management, custom organization, and data encryption. `main.py` serves as the central entry point, integrating all these functionalities into a cohesive system.

## Features
1. **File Archiving**: Automates the archiving of old files and folders based on age or type.
2. **Duplicate File Management**: Identifies and manages duplicate files, optionally replacing them with symbolic links.
3. **Custom File Organization**: Organizes files based on their type, resolution, or metadata.
4. **Data Encryption and Decryption**: Provides secure encryption and decryption of files and data, including key generation.
5. **Interactive User Interface**: `main.py` offers a user-friendly menu to access each function and can also be used with command-line arguments for direct function access.

## Requirements
- Python 3.x
- Libraries: `os`, `shutil`, `datetime`, `hashlib`, `PIL`, `mutagen`, `cryptography`
- For the correct library installation, use:
  ```bash
  pip install -r requirements.txt
  ```

## Installation
Clone or download the LOWE repository. Ensure all dependencies are installed as mentioned in the requirements.

## Usage
Run `main.py` using Python. You can select the desired function from the interactive menu or use command-line arguments for direct access.

Example:
```bash
python main.py
# Follow the interactive menu or provide a function name as an argument.
```

## Examples
1. Archiving old files:
   ```bash
   python main.py archive
   ```
2. Identifying and managing duplicate files:
   ```bash
   python main.py duplicate
   ```
3. Organizing files by resolution:
   ```bash
   python main.py organize
   ```
4. Encrypting a file:
   ```bash
   python main.py encrypt
   ```

## Troubleshooting
- Ensure all dependencies are correctly installed.
- Verify Python version compatibility.
- For any issues with specific functions, refer to the individual READMEs of the respective scripts.

## Contribution
Contributions are welcome to further enhance and expand the functionalities of LOWE. Follow standard practices for contributing to open-source projects.