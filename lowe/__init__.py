#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# __init__.py
# Author: Andreas Armanious
# Date: 9th of November 2023
# Last modification: 9th of November 2023

# This file is required to treat the directory as a Python package.


# Import modules from the package to make them accessible when the package is imported
from . import file_operations
from . import archive_operations
from . import duplicate_operations
from . import custom_organization

# Define any package-level variables or constants
DEFAULT_CONFIG_PATH = "/path/to/default/config"
DEFAULT_PROCESSING_DIR = "/path/to/default/processing"

# Ensure that this file is not empty to mark the directory as a package.
