import os

def get_all_files_without_extensions(root_dir):
    files_set = set()
    for dirpath, _, filenames in os.walk(root_dir):
        for filename in filenames:
            relative_path = os.path.relpath(os.path.join(dirpath, filename), root_dir)
            file_without_extension = os.path.splitext(relative_path)[0]
            files_set.add(file_without_extension)
    return files_set

def find_extra_files(folder1, folder2):
    files_in_folder1 = get_all_files_without_extensions(folder1)
    files_in_folder2 = get_all_files_without_extensions(folder2)
    
    # Find files that are in folder1 but not in folder2
    extra_files = files_in_folder1 - files_in_folder2
    
    return list(extra_files)

if __name__ == "__main__":
    folder1 = input("Enter folder 1 directory path: ").strip().strip('"').strip("'")
    folder2 = input("Enter folder 2 directory path: ").strip().strip('"').strip("'")

    extra_files = find_extra_files(folder1, folder2)

    if extra_files:
        print("Extra files in folder1: \n")
        for file in extra_files:
            print(file)
    else:
        print("No extra files in folder1.")