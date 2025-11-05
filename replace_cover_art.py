"""
Replaces cover art of all FLAC files by 1 cover image in the directory
"""

import os
import subprocess

def remove_all_covers(directory):
    for file in os.listdir(directory):
        file_path = os.path.join(directory, file)
        if file.lower().endswith('.flac'):
            try:
                # Remove picture and padding blocks
                subprocess.run(
                    ['metaflac', '--remove', '--block-type=PICTURE,PADDING', '--dont-use-padding', file_path],
                    check=True
                )
                # Remove COVERART tags
                subprocess.run(
                    ['metaflac', '--remove-tag=COVERART', '--dont-use-padding', file_path],
                    check=True
                )
                print(f"Removed cover art from: {file}")
            except subprocess.CalledProcessError as e:
                print(f"Error processing file {file}: {e}")

def add_cover_art(directory, cover_path):
    if not os.path.exists(cover_path):
        print(f"Cover image not found at: {cover_path}")
        return

    for file in os.listdir(directory):
        file_path = os.path.join(directory, file)
        if file.lower().endswith('.flac'):
            try:
                # Add cover art to the FLAC file
                subprocess.run(
                    ['metaflac', f'--import-picture-from={cover_path}', file_path],
                    check=True
                )
                print(f"Added cover art to: {file}")
            except subprocess.CalledProcessError as e:
                print(f"Error adding cover art to file {file}: {e}")


if __name__ == "__main__":
    flac_directory = input("Enter the directory path: ").strip().strip('"').strip("'")
    cover_art_path = input("Enter the cover art path: ").strip().strip('"').strip("'")
    
    remove_all_covers(flac_directory)    
    add_cover_art(flac_directory, cover_art_path)
