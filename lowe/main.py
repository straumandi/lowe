# LOWE: Local Organizer and Workspace Enhancer
# main.py
# TODO: write modules
# Import necessary modules from your package
from lowe import *


def main():
    """
    The main entry point of the LOWE script.
    """
    print("Welcome to LOWE: Local Organizer and Workspace Enhancer")
    print("Please select an option:")
    print("1. Sort files")
    print("2. Archive files")
    print("3. Find duplicate files")
    print("4. Organize files")
    print("5. Exit")

    # Get the user's choice
    choice = input("Choice: ")

    # Execute the user's choice
    if choice == "1":
        print("Please implement this choice in main()")
        # custom_starting_directory = input("please enter starting directory: ")
        # file_type = input("please enter file type: ")
        # directory = input("please enter target directory (starts from specified  starting directory): ")
        # print("Sorting files...")
        # file_operations.move_files(file_type, directory, custom_starting_directory)
        # Sort files
    elif choice == "2":
        # Archive files
        try:
            source_dir = input("please enter source directory: ")
            destination_dir = input("please enter destination directory: ")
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
        print("Please implement this choice in main()")
        # print("Finding duplicate files...")
        # duplicate_operations.main()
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