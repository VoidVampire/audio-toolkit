"""
Extracts song title and artist names from filename, and sets them in metadata of all FLAC and MP3 files present in input directory

Example -
Input files have names like - 
01. Gu Jiangshan (谷江山) - Peerless (无双)
02. Xu Xinwen (许馨文) - Rebirth (重生)

Then the script will extract separate values like "Gu Jiangshan (谷江山)", "Peerless (无双)", "Xu Xinwen (许馨文)", "Rebirth (重生)", and then put them in relevant metadata

"""

import os
import re
from mutagen.id3 import ID3, TIT2, TPE1, TPE2
from mutagen.flac import FLAC

def extract_info_from_filename(file_name):
    pattern = r"\d{2}\.\s(.*?)\s-\s(.*?)\.(flac|mp3)"
    match = re.match(pattern, file_name)
    
    if match:
        artist_names = match.group(1)
        music_title = match.group(2)
        # Split multiple artist names by underscore and strip extra spaces
        artist_list = [artist.strip() for artist in artist_names.split('_')]
        return artist_list, music_title
    else:
        return None, None

def set_metadata(file_path, artist_list, music_title):
    # Sets metadata for FLAC files
    if file_path.endswith(".flac"):
        audio = FLAC(file_path)
        audio["title"] = music_title
        audio["albumartist"] = ", ".join(artist_list)
        audio["artist"] = artist_list  
        audio.save()
        
    # Sets metadata for MP3 files
    elif file_path.endswith(".mp3"):
        audio = ID3(file_path)
        audio.add(TIT2(encoding=3, text=music_title))
        audio.add(TPE1(encoding=3, text="; ".join(artist_list)))  
        audio.add(TPE2(encoding=3, text=", ".join(artist_list)))  
        audio.save()

def set_title_artist(directory_path):
    # Check if the provided path exists and is a directory
    if not os.path.exists(directory_path) or not os.path.isdir(directory_path):
        print("Invalid directory path.")
        return

    # Iterate through files in the directory
    for file_name in os.listdir(directory_path):
        if file_name.endswith(".flac") or file_name.endswith(".mp3"):
            file_path = os.path.join(directory_path, file_name)
            artist_list, music_title = extract_info_from_filename(file_name)
            if artist_list and music_title:
                set_metadata(file_path, artist_list, music_title)
                print(f"Metadata  for: {file_name}")

if __name__ == "__main__":
    directory_path = input("Enter the directory path: ").strip().strip('"').strip("'")
    set_title_artist(directory_path)
    print("\n✓ Successfully set title and artist names for all files!")