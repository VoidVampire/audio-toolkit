"""
Extract track number from FLAC metadata and append it in the filename
"""

import os
import re
from mutagen.flac import FLAC
from mutagen.mp3 import MP3
from mutagen.id3 import ID3, TRCK

def set_track_number_from_metadata(folder_path):
    flac_files = [f for f in os.listdir(folder_path) if f.endswith('.flac')]
    mp3_files = [f for f in os.listdir(folder_path) if f.endswith('.mp3')]
    
    # FLAC
    for filename in flac_files:
        file_path = os.path.join(folder_path, filename)
        cleaned_name = re.sub(r'^\d{1,2}\.\s+', '', filename)

        audio = FLAC(file_path)

        track_raw = audio.get('tracknumber', ['0'])[0]
        track_number = int(track_raw.split('/')[0]) if track_raw else 0

        if 1 <= track_number <= 9:
            new_filename = f'0{track_number}. {cleaned_name}'
        elif 10 <= track_number <= 99:
            new_filename = f'{track_number}. {cleaned_name}'
        else:
            new_filename = cleaned_name 

        # Full paths for rename
        new_path = os.path.join(folder_path, new_filename)

        # Rename only if name has changed
        if filename != new_filename:
            os.rename(file_path, new_path)
            print(f'Renamed: {filename} -> {new_filename}')
        else:
            print(f'Skipped: {filename} (no change)')
    
    
    #MP3 
    for filename in mp3_files:
        file_path = os.path.join(folder_path, filename)
        cleaned_name = re.sub(r'^\d{1,2}\.\s+', '', filename)

        try:
            audio = MP3(file_path, ID3=ID3)
            track_tag = audio.tags.get('TRCK')
            track_number = int(track_tag.text[0].split('/')[0]) if track_tag else 0

            if 1 <= track_number <= 9:
                new_filename = f'0{track_number}. {cleaned_name}'
            elif 10 <= track_number <= 99:
                new_filename = f'{track_number}. {cleaned_name}'
            else:
                new_filename = cleaned_name

            new_path = os.path.join(folder_path, new_filename)

            if filename != new_filename:
                os.rename(file_path, new_path)
                print(f'Renamed: {filename} -> {new_filename}')
            else:
                print(f'Skipped: {filename} (no change)')
        except Exception as e:
            print(f"Error processing {filename}: {e}")
            
            
if __name__ == "__main__":
    directory_path = input("Enter the directory path: ").strip().strip('"').strip("'")
    set_track_number_from_metadata(directory_path)
    print("\n✓ Successfully set track ID in filname from metadata!")