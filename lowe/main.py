# LOWE: Local Organizer and Workspace Enhancer
# main.py
# Import necessary modules from your package
import os
import platform
from lowe import *


def try_decrypt(encrypted_data_path, loaded_key):
    try:
        with open(encrypted_data_path, 'rb') as encrypted_file:
            encrypted_data = encrypted_file.read()
        decrypted_data = encryption.decrypt_data(encrypted_data, loaded_key)
        print(f"Decrypted data: {decrypted_data}")
    except FileNotFoundError:
        print(f"File not found at the specified path. Please check the file path.")
    except PermissionError:
        print(f"Permission denied. Make sure the script has read access to the file.")

def run_powershell_command(command):
    os.system(f"start powershell -Command \"{command}\"")

def main():
    """
    The main entry point of the LOWE script.
    """
    print("Welcome to LOWE: Local Organizer and Workspace Enhancer")
    # Print the current directory path
    current_directory = os.getcwd()
    print(f"Current directory: {current_directory}")
    print("Please select an option:")
    print("1. Sort files")
    print("2. Archive files")
    print("3. Find duplicate files")
    print("4. Organize files")
    print("5. Encrypt/Decrypt data")
    print("6. Exit")

    # Get the user's choice
    choice = input("Choice: ")

    # Execute the user's choice
    if choice == "1":
        print("Please implement this choice in main()")
        # Custom sorting logic can be implemented here
    elif choice == "2":
        # Archive files
        try:
            source_dir = input("Please enter source directory: ")
            destination_dir = input("Please enter destination directory: ")
            days_threshold = int(input("Please enter the maximum age (in days) of files/folders you want to keep: "))

            # Option to archive by file type
            file_type_choice = input("Do you want to archive files of a specific type? (yes/no): ").lower()
            if file_type_choice == "yes":
                file_type = input("Please enter the file type to archive (e.g., txt, pdf): ")
                archive_operations.archive_files_by_type(source_dir, destination_dir, file_type, days_threshold)
            else:
                archive_operations.archive_old_files(source_dir, destination_dir, days_threshold)

            print("Archiving successful!")
        except Exception as e:
            print(f"Error during archiving: {e}")
    elif choice == "3":
        # Find duplicate files
        duplicate_operations.main()
    elif choice == "4":
        # Organize files
        # Option to organize files by type, music, document, or image resolution
        organize_choice = input("Do you want to organize files by type, music, document, or image resolution? "
                                "(type/music/doc/res): ").lower()
        source_dir = input("Please enter the source directory: ")
        print("Organizing files...")

        if organize_choice == "type":
            custom_organization.organize_by_type(source_dir)
        elif organize_choice == "music":
            custom_organization.organize_music(source_dir)
        elif organize_choice == "doc":
            custom_organization.organize_documents(source_dir)
        elif organize_choice == "res":
            custom_organization.organize_images(source_dir)
        else:
            print("Invalid choice for organization. Please try again.")

        print("Organization successful!")
    elif choice == "5":
        # Encrypt/Decrypt data
        data_choice = input("Do you want to encrypt or decrypt data? (encrypt/decrypt): ").lower()

        if data_choice == "encrypt":
            data_to_encrypt = input("Enter the data (file or folder path) to encrypt: ")
            key = encryption.generate_key()
            encryption.save_key_to_file(key)
            encrypted_data = encryption.encrypt_data(data_to_encrypt, key)
            print(f"Encrypted data: {encrypted_data}")
        elif data_choice == "decrypt":
            encrypted_data_path = input("Enter the path to the file containing the encrypted data: ")
            print(f"Provided file path: {encrypted_data_path}")

            # Load the encryption key
            loaded_key = encryption.load_key_from_file()

            # Attempt to read and decrypt data
            try_decrypt(encrypted_data_path, loaded_key)

            # If permission error, prompt the user to give access
            try:
                with open(encrypted_data_path, 'rb') as test_file:
                    pass  # Just trying to open the file to trigger a permission error if needed
            except PermissionError:
                if platform.system() == "Windows":
                    grant_access = input(
                        "Permission denied. Do you want to give the script access to this file? (yes/no): ").lower()
                    if grant_access == "yes":
                        run_powershell_command(f"Start-Process '{encrypted_data_path}' -Verb RunAs")
                        print("Please grant access and run the script again.")
                    else:
                        print("Access not granted. Exiting...")
                        exit()
                else:
                    print("Permission denied. Make sure the script has read access to the file.")
            except Exception as e:
                print(f"Error during decryption: {e}")
        else:
            print("Invalid choice for data encryption/decryption. Please try again.")

    elif choice == "6":
        # Exit
        print("Exiting...")
        exit()
    else:
        # Invalid choice
        print("Invalid choice. Please try again.")
        main()


if __name__ == "__main__":
    # Execute the main function when the script is run
    main()