#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# File: custom_organization.py
# Author: Andreas Armanious, Benedikt Schmatz
# Date: 9th of November 2023
# Last modification: 16th of January 2024

import os
import shutil
from shutil import move
from PIL import Image
from mutagen.easyid3 import EasyID3
from mutagen.mp3 import MP3


def get_image_resolution(image_path):
    """
    Get the resolution of an image.
    """
    try:
        with Image.open(image_path) as img:
            width, height = img.size
            resolution = f"{width}x{height}"
            return resolution
    except Exception as e:
        print(f"Error getting resolution for image {image_path}: {e}")
        return "unknown_resolution"


def organize_images(source_dir):
    """
    Organize image files into subdirectories based on their resolution.
    """
    image_extensions = ['.jpg', '.jpeg', '.png', '.gif']
    for filename in os.listdir(source_dir):
        source_path = os.path.join(source_dir, filename)
        if os.path.isfile(source_path) and any(filename.lower().endswith(ext) for ext in image_extensions):
            try:
                image_resolution = get_image_resolution(source_path)
                resolution_dir = os.path.join(source_dir, image_resolution)
                if not os.path.exists(resolution_dir):
                    os.makedirs(resolution_dir)
                shutil.move(source_path, os.path.join(resolution_dir, filename))
            except Exception as e:
                print(f"Error organizing image {filename}: {e}")


def organize_music(source_dir):
    """
    Organize music files into subdirectories based on artist and album.
    """
    music_extensions = ['.mp3', '.wav', '.flac']
    for filename in os.listdir(source_dir):
        source_path = os.path.join(source_dir, filename)
        if os.path.isfile(source_path) and any(filename.lower().endswith(ext) for ext in music_extensions):
            try:
                artist, album = get_music_metadata(source_path)
                artist_dir = os.path.join(source_dir, artist)
                album_dir = os.path.join(artist_dir, album)
                if not os.path.exists(artist_dir):
                    os.makedirs(artist_dir)
                if not os.path.exists(album_dir):
                    os.makedirs(album_dir)
                shutil.move(source_path, os.path.join(album_dir, filename))
                print(f"Moved {filename} to {album_dir}")
            except Exception as e:
                print(f"Error organizing music {filename}: {e}")


def get_music_metadata(music_path):
    """
    Get artist and album metadata from music file.
    """
    try:
        audio = MP3(music_path, ID3=EasyID3)
        artist = audio.get('artist', ['unknown_artist'])[0]
        album = audio.get('album', ['unknown_album'])[0]
        return artist, album
    except Exception as e:
        print(f"Error getting metadata for music {music_path}: {e}")
        return "unknown_artist", "unknown_album"


def organize_documents(source_dir):
    """
    Organize document files into subdirectories based on file type.
    """
    document_extensions = ['.pdf', '.docx', '.xlsx', '.pptx']
    for filename in os.listdir(source_dir):
        source_path = os.path.join(source_dir, filename)
        document_type = get_document_type(filename)
        type_dir = os.path.join(source_dir, document_type)
        if not os.path.exists(type_dir):
            os.makedirs(type_dir)
        shutil.move(source_path, os.path.join(type_dir, filename))
        print(f"Moved {filename} to {type_dir}")


def get_document_type(document_filename):
    """
    Get document type from filename.
    """
    # Extract the file extension and remove the leading dot
    document_extension = os.path.splitext(document_filename)[1].lower()[1:]
    return document_extension + '_files'


def organize_by_type(source_dir):
    """
    Organize files in the source directory into subdirectories based on their file extensions.
    """
    for filename in os.listdir(source_dir):
        source_path = os.path.join(source_dir, filename)

        # Check if it's a file and not a directory
        if os.path.isfile(source_path):
            # Extract the file extension and remove the leading dot
            file_extension = os.path.splitext(filename)[1].lower()[1:]

            # Create a directory name based on the file extension
            extension_dir = os.path.join(source_dir, file_extension + '_files')

            # Create the directory if it doesn't exist
            if not os.path.exists(extension_dir):
                os.makedirs(extension_dir)

            # Move the file to the corresponding directory
            shutil.move(source_path, os.path.join(extension_dir, filename))
            print(f"Moved {filename} to {extension_dir}")


def main():
    organize_choice = input("Do you want to organize files by type, music, document, or image resolution? "
                            "(type/music/doc/res): ").lower()
    source_dir = input("Please enter the source directory: ")
    print("Organizing files...")

    if organize_choice == "type":
        organize_by_type(source_dir)
    elif organize_choice == "music":
        organize_music(source_dir)
    elif organize_choice == "doc":
        organize_documents(source_dir)
    elif organize_choice == "res":
        organize_images(source_dir)
    else:
        print("Invalid choice for organization. Please try again.")


if __name__ == "__main__":
    main()