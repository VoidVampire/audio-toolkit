"""
Extracts cover art images from all FLAC files (only) present in input directory. 
Generates cover_01.jpg, cover_02.jpg, cover_03.jpg and so on...
"""

import os
import subprocess

def extract_cover_art(flac_directory):
    flac_files = [filename for filename in os.listdir(flac_directory) if filename.endswith(".flac")]

    cover_counter = 1

    for flac_file in flac_files:
        cover_filename = f"cover_{cover_counter:02d}.jpg"
        cover_filepath = os.path.join(flac_directory, cover_filename)
        flac_filepath = os.path.join(flac_directory, flac_file)

        metaflac_command = ["metaflac", f"--export-picture-to={cover_filepath}", flac_filepath]
        
        result = subprocess.run(metaflac_command, capture_output=True)
        
        if result.returncode == 0:
            print(f"✓ Extracted cover art from: {flac_file} -> {cover_filename}")
        else:
            print(f"✗ Failed to extract cover art from: {flac_file}")
        
        cover_counter += 1

if __name__ == "__main__":
    flac_directory = input("Enter the directory path: ").strip().strip('"').strip("'")
    extract_cover_art(flac_directory)
    print("\n✓ Cover art extraction completed!")