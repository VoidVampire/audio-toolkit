"""
Extract track number from filename and set it in FLAC metadata
"""

import os
import re
from mutagen.flac import FLAC

def set_track_number_from_filename(folder_path):
    flac_files = [f for f in os.listdir(folder_path) if f.endswith('.flac')]
    
    for filename in flac_files:
        file_path = os.path.join(folder_path, filename)
        match = re.match(r'(\d+)\.', filename)
        if match:
            track_number = match.group(1)
        else:
            print(f'No track number found in filename: {filename}')
            continue

        audio = FLAC(file_path)
        audio['tracknumber'] = [track_number]
        audio.save()
        print(f'Set track number {track_number} for: {filename}')

if __name__ == "__main__":
    directory_path = input("Enter the directory path: ").strip().strip('"').strip("'")
    set_track_number_from_filename(directory_path)
    print("\n✓ Successfully set track ID metadata from filenames!")