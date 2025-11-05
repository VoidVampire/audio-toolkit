import os
import re 

def print_music_filenames(directory_path):
    files = [filename for filename in os.listdir(directory_path) if filename.endswith(".flac") or filename.endswith(".mp3") or filename.endswith(".opus")]

    filenames = []
    for file in files:
        fName, _ = os.path.splitext(file)
        filenames.append(fName)
    for file in filenames: print(file)
    
    english_list = []
    chinese_list = []

    for line in filenames:
        num = re.match(r'^\d+\.', line).group()  # numbering like 01.

        # --- English ---
        eng = re.sub(r'\([^\)]*\)', '', line)   # remove (...) parts
        eng = re.sub(r'[^\x00-\x7F]+', '', eng) # remove Chinese chars
        eng = re.sub(r'\s+', ' ', eng).strip()  # clean spacing
        english_list.append(f"{num} {eng[len(num):].strip()}")

        # --- Chinese ---
        # extract Chinese name and title separately
        m = re.match(r'^\d+\.\s*.*?\(([^)]+)\).*?\(([^)]+)\)', line)
        if m:
            cn_name, cn_title = m.groups()
            chinese_list.append(f"{num} {cn_name} - {cn_title}")

    print("\nEnglish:")
    print('\n'.join(english_list))
    print("\nChinese:")
    print('\n'.join(chinese_list))
    
    

if __name__ == "__main__":
    directory_path = input("Enter the directory path: ").strip().strip('"').strip("'")
    print_music_filenames(directory_path)
