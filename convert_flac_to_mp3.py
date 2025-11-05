"""Converts all FLACs (recursively) to MP3"""

import os
import subprocess
import shutil
from pathlib import Path

IMAGE_EXTENSIONS = ('.jpg', '.jpeg', '.png', '.gif')
FLAC_EXTENSION = '.flac'

CONVERSION_COMMANDS = {
    'MP3-320K': '-ab 320k -map_metadata 0 -id3v2_version 3',
    'MP3-VBR': '-codec:a libmp3lame -q:a 0 -map_metadata 0 -id3v2_version 3 -write_id3v1 1'
}

def get_user_input_for_conversion():
    input_dir = input("Enter input directory path: ").strip()
    if not os.path.isdir(input_dir):
        raise ValueError(f"Input directory does not exist: {input_dir}")
    
    output_dir = input("Enter output directory path: ").strip()
    
    print("\nAvailable conversion types:")
    for idx, conv_type in enumerate(CONVERSION_COMMANDS.keys(), 1):
        print(f"  {idx}. {conv_type}")
    
    conversion_choice = input("Enter conversion type (1 or 2): ").strip()
    conversion_types = list(CONVERSION_COMMANDS.keys())
    
    if conversion_choice == '1':
        conversion_type = conversion_types[0]
    elif conversion_choice == '2':
        conversion_type = conversion_types[1]
    else:
        raise ValueError("Invalid conversion type. Please enter 1 or 2.")
    
    return input_dir, output_dir, conversion_type


def collect_files(input_dir):
    """Collect all FLAC and image files from input directory recursively."""
    flac_files = []
    image_files = []
    
    for root, _, files in os.walk(input_dir):
        for file in files:
            file_path = os.path.join(root, file)
            file_lower = file.lower()
            
            if file_lower.endswith(FLAC_EXTENSION):
                flac_files.append(file_path)
            elif file_lower.endswith(IMAGE_EXTENSIONS):
                image_files.append(file_path)
    
    return flac_files, image_files

def convert_single_flac_to_mp3(flac_file, input_dir, output_dir, conversion_type):
    """Convert a single FLAC file to MP3."""
    relative_path = os.path.relpath(flac_file, input_dir)
    output_subdir = os.path.join(output_dir, os.path.dirname(relative_path))
    os.makedirs(output_subdir, exist_ok=True)
    
    base_name = os.path.splitext(os.path.basename(flac_file))[0]
    output_path = os.path.join(output_subdir, f"{base_name}.mp3")
    
    ffmpeg_options = CONVERSION_COMMANDS[conversion_type]
    command = f'ffmpeg -i "{flac_file}" {ffmpeg_options} "{output_path}"'
    
    subprocess.run(command, shell=True, check=True)
    return output_path

def copy_image(image_file, input_dir, output_dir):
    """Copy a single image file to output directory maintaining structure."""
    relative_path = os.path.relpath(image_file, input_dir)
    output_subdir = os.path.join(output_dir, os.path.dirname(relative_path))
    os.makedirs(output_subdir, exist_ok=True)
    
    output_path = os.path.join(output_subdir, os.path.basename(image_file))
    shutil.copy2(image_file, output_path)

def copy_images(image_files, input_dir, output_dir): 
    print("\nCopying image files...")
    for idx, image_file in enumerate(image_files, 1):
        print(f"Copying [{idx}/{len(image_files)}]: {os.path.basename(image_file)}")
        copy_image(image_file, input_dir, output_dir)


def convert_all(flac_files, input_dir, output_dir, conversion_type):
    for idx, flac_file in enumerate(flac_files, 1):
        print(f"Processing [{idx}/{len(flac_files)}]: {os.path.basename(flac_file)}")
        convert_single_flac_to_mp3(flac_file, input_dir, output_dir, conversion_type)
        

if __name__ == "__main__":
    input_dir, output_dir, conversion_type = get_user_input_for_conversion()
    
    flac_files, image_files = collect_files(input_dir)
    print(f"Found {len(flac_files)} FLAC files and {len(image_files)} image files")
    
    # Convert FLAC files
    convert_all(flac_files, input_dir, output_dir, conversion_type)
    print("\nAll FLAC files converted to MP3!")
    
    # Copy image files
    copy_images(image_files, input_dir, output_dir)
    print("All image files copied!")
    
    print(f"\nConversion complete! Output saved to: {output_dir}")
        
 
