#!/usr/bin/env python3

# LOWE: Local Organizer and Workspace Enhancer
# File: test_custom_organization.py
# Author: Andreas Armanious, Benedikt Schmatz
# Date: 9th of November 2023
# Last modification: 11th of January 2024


import unittest
import tempfile
from mutagen.id3 import ID3, TPE1, TALB
from lowe.custom_organization import *


class TestCustomOrganization(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.test_dir = tempfile.mkdtemp()

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.test_dir)

    def create_dummy_file(self, filename):
        with open(os.path.join(self.test_dir, filename), 'wb') as f:
            f.write(b"Test content")

    def create_dummy_mp3(self, filename, artist, album):
        silent_mp3_path = './resources/test.mp3'
        file_path = os.path.join(self.test_dir, filename)
        shutil.copy(silent_mp3_path, file_path)
        audio = ID3()
        audio.add(TPE1(encoding=3, text=[artist]))
        audio.add(TALB(encoding=3, text=[album]))
        audio.save(file_path)
        return file_path

    def create_dummy_image(self, filename, size):
        img = Image.new('RGB', size)
        img.save(os.path.join(self.test_dir, filename))

    def test_organize_images(self):
        resolutions = {"small.jpg": (100, 100), "medium.png": (500, 500), "large.gif": (1000, 1000)}
        for filename, size in resolutions.items():
            self.create_dummy_image(filename, size)

        organize_images(self.test_dir)

        for filename, size in resolutions.items():
            resolution_dir = os.path.join(self.test_dir, f"{size[0]}x{size[1]}")
            self.assertTrue(os.path.exists(os.path.join(resolution_dir, filename)))

    def test_organize_music(self):
        mock_music_files = [("song1.mp3", "Artist1", "Album1"), ("song2.mp3", "Artist2", "Album2")]
        for filename, artist, album in mock_music_files:
            self.create_dummy_mp3(filename, artist, album)

        organize_music(self.test_dir)

        for filename, artist, album in mock_music_files:
            artist_dir = os.path.join(self.test_dir, artist)
            album_dir = os.path.join(artist_dir, album)
            self.assertTrue(os.path.exists(os.path.join(album_dir, filename)))

    def test_get_music_metadata(self):
        filename = "test_song.mp3"
        artist = "Test Artist"
        album = "Test Album"
        self.create_dummy_mp3(filename, artist, album)

        returned_artist, returned_album = get_music_metadata(os.path.join(self.test_dir, filename))
        self.assertEqual(returned_artist, artist)
        self.assertEqual(returned_album, album)

    def test_organize_documents(self):
        documents = ["test.pdf",
                     "test.docx",
                     "test.mp3",
                     "test.wav",
                     "test.pptx",
                     "test.zip",
                     "test.xlsx"]
        for filename in documents:
            self.create_dummy_file(filename)

        organize_documents(self.test_dir)

        for filename in documents:
            doc_type = get_document_type(filename)
            type_dir = os.path.join(self.test_dir, doc_type)
            self.assertTrue(os.path.exists(os.path.join(type_dir, filename)))

    def test_get_document_type(self):
        document_types = {"document.pdf": "pdf_files",
                          "music.mp3": "mp3_files",
                          "presentation.pptx": "pptx_files",
                          "spreadsheet.xlsx": "xlsx_files"}
        for filename, expected_type in document_types.items():
            self.assertEqual(get_document_type(filename), expected_type)


if __name__ == '__main__':
    unittest.main()
