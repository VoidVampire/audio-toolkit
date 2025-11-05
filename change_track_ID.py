"""Increment/decrement value of track id all FLACs"""

import os
from mutagen import File

def change_track_ID_in_metadata(directory, value):
    flac_files = [filename for filename in os.listdir(directory) if filename.endswith(".flac")]
    for filename in flac_files:
        file_path = os.path.join(directory, filename)
        audio = File(file_path, easy=True)
        
        # Check if the file has a track number
        if 'tracknumber' in audio:
            track_number = audio['tracknumber'][0]
            
            # Increment the track number by value
            new_track_number = str(int(track_number) + value)
            audio['tracknumber'] = [new_track_number]
            audio.save()
            
            print(f"Updated track number of '{filename}' to {new_track_number}")

if __name__ == "__main__":
    directory_path = input("Enter the directory path: ").strip().strip('"').strip("'")
    value = int(input("Change value by: "))
    change_track_ID_in_metadata(directory_path, value)
    print("\n✓ Successfully changed track ID in metadata!")