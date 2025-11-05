"""
Sets album name metadata of all FLAC and MP3 files present in input directory
"""

import os
import mutagen
from mutagen.id3 import ID3, TALB
from mutagen.flac import FLAC

def set_album_name(file_path, album_name):
    # Sets album name for FLAC files
    if file_path.endswith(".flac"):
        audio = FLAC(file_path)
        audio["album"] = album_name
        audio.save()
        
    # Sets album name for MP3 files
    elif file_path.endswith(".mp3"):
        audio = ID3(file_path)
        audio.add(TALB(encoding=3, text=album_name))
        audio.save()

def set_album_names(directory_path, album_name):
    # Check if the provided path exists and is a directory
    if not os.path.exists(directory_path) or not os.path.isdir(directory_path):
        print("Invalid directory path.")
        return

    # Iterate through files in the directory
    for file_name in os.listdir(directory_path):
        file_path = os.path.join(directory_path, file_name)
        if file_name.endswith(".flac") or file_name.endswith(".mp3"):
            set_album_name(file_path, album_name)
            print(f"Processed : {file_name}")

if __name__ == "__main__":
    directory_path = input("Enter the directory path: ").strip().strip('"').strip("'")
    album_name = input("Enter the album name: ").strip()
    set_album_names(directory_path, album_name)
    print("\n✓ Successfully set album name for all files!")