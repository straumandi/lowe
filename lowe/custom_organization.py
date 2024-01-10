#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# File: custom_organization.py
# Author: Andreas Armanious
# Date: 9th of November 2023
# Last modification: 10th of January 2024

import os
import shutil
from shutil import move
from PIL import Image
from mutagen.easyid3 import EasyID3
from mutagen.mp3 import MP3

def organize_by_type(source_dir):
    """
      Organize files in the source directory by moving them into subdirectories based on their file types.

      This function categorizes files such as PDFs, images, text files, and music files into specific directories.
      Files with unknown or unsupported types are placed in the 'other_files' directory.

      :param source_dir: The path to the source directory containing unorganized files.
    """
    type_directories = {
        '.pdf': 'pdf_files',
        '.jpg': 'image_files',
        '.jpeg': 'image_files',
        '.gif': 'image_files',
        '.png': 'image_files',
        '.svg': 'image_files',
        '.tiff': 'image_files',
        '.txt': 'text_files',
        '.mp3': 'music_files',
        '.wav': 'music_files'
    }

    for filename in os.listdir(source_dir):
        source_path = os.path.join(source_dir, filename)
        if os.path.isfile(source_path):
            file_extension = os.path.splitext(filename)[1].lower()
            destination_dir = type_directories.get(file_extension, 'other_files')

            type_dir = os.path.join(source_dir, destination_dir)
            if not os.path.exists(type_dir):
                os.makedirs(type_dir)

            destination_path = os.path.join(type_dir, filename)
            move(source_path, destination_path)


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
        if os.path.isfile(source_path) and any(filename.lower().endswith(ext) for ext in document_extensions):
            document_type = get_document_type(filename)
            type_dir = os.path.join(source_dir, document_type)
            if not os.path.exists(type_dir):
                os.makedirs(type_dir)
            shutil.move(source_path, os.path.join(type_dir, filename))

def get_document_type(document_filename):
    """
    Get document type from filename.
    """
    document_extension = os.path.splitext(document_filename)[1].lower()
    document_types = {
        '.pdf': 'pdf_files',
        '.docx': 'docx_files',
        '.xlsx': 'xlsx_files',
        '.pptx': 'pptx_files'
    }
    return document_types.get(document_extension, 'other_files')
