"""
Renames all FLACs with names from a txt file. (IMP: Numbers should match)
"""

import os

album_dict = {}
def rename_files_with_txt(directory, names_file):
    with open(names_file, 'r', encoding='utf-8') as file:
        for line in file:
            parts = line.split(' ', 1)
            if len(parts) == 2:
                number, title = parts
                number = number.strip('.')
                album_dict[number] = title.strip()

    # Iterate through the files in the folder and rename them
    flac_files = [filename for filename in os.listdir(directory) if filename.endswith(".flac")]
    for filename in flac_files:
        number_part = filename.split('.')[0]
        
        if number_part in album_dict:
            old_file_path = os.path.join(directory, filename)
            new_file_name = f"{number_part}. {album_dict[number_part]}{os.path.splitext(filename)[1]}"
            new_file_path = os.path.join(directory, new_file_name)
            
            os.rename(old_file_path, new_file_path)
            print(f'Renamed: {filename} -> {new_file_name}')

if __name__ == "__main__":
    directory = input("Enter the directory path: ").strip().strip('"').strip("'")
    names_file = input("Enter the filenames txt path: ").strip().strip('"').strip("'")
    rename_files_with_txt(directory, names_file)

    