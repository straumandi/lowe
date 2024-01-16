# LOWE: Local Organizer and Workspace Enhancer
# main.py
# Import necessary modules from your package
import argparse
import os
import encryption, archive_operations, duplicate_operations, custom_organization


def main(function=None):
    """
    The main entry point of the LOWE script.
    """
    if function:
        if function == 'archive':
            archive_operations.main()
        elif function == 'duplicate':
            duplicate_operations.main()
        elif function == 'organize':
            custom_organization.main()
        elif function == 'encrypt':
            encryption.main()
        else:
            print("Invalid command line argument. Showing menu...")
            show_menu()
    else:
        show_menu()


def show_menu():
    print("Welcome to LOWE: Local Organizer and Workspace Enhancer")
    # Print the current directory path
    current_directory = os.getcwd()
    print(f"Current directory: {current_directory}")
    print("Please select an option:")
    print("1. Archive files")
    print("2. Find duplicate files")
    print("3. Organize files")
    print("4. Encrypt/Decrypt data or generate key")
    print("5. Exit")

    # Get the user's choice
    choice = input("Choice: ")

    # Execute the user's choice
    if choice == "1":
        archive_operations.main()
    elif choice == "2":
        duplicate_operations.main()
    elif choice == "3":
        custom_organization.main()
    elif choice == "4":
        encryption.main()
    elif choice == "5":
        print("Exiting...")
        exit()
    else:
        print("Invalid choice. Please try again.")
        main()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="LOWE: Local Organizer and Workspace Enhancer")
    parser.add_argument("function", nargs='?', choices=['archive', 'duplicate', 'organize', 'encrypt'],
                        help="Run a specific function directly")
    args = parser.parse_args()
    main(args.function)
