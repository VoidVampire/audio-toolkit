import os
import shutil

IMAGE_EXTENSIONS = ('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.tiff', '.svg')

def collect_images(input_dir):
    """Collect all image files from input directory recursively."""
    image_files = []
    
    for root, _, files in os.walk(input_dir):
        for file in files:
            if file.lower().endswith(IMAGE_EXTENSIONS):
                file_path = os.path.join(root, file)
                image_files.append(file_path)
    
    return image_files


def copy_image(image_file, input_dir, output_dir):
    """Copy a single image file to output directory maintaining structure."""
    relative_path = os.path.relpath(image_file, input_dir)
    output_subdir = os.path.join(output_dir, os.path.dirname(relative_path))
    os.makedirs(output_subdir, exist_ok=True)
    
    output_path = os.path.join(output_subdir, os.path.basename(image_file))
    shutil.copy2(image_file, output_path)
    
    return output_path


def copy_images(image_files, input_dir, output_dir): 
    print("\nCopying image files...")
    for idx, image_file in enumerate(image_files, 1):
        print(f"Copying [{idx}/{len(image_files)}]: {os.path.basename(image_file)}")
        copy_image(image_file, input_dir, output_dir)

if __name__ == "__main__":
    input_dir = input("Enter folder 1 directory path: ").strip().strip('"').strip("'")
    output_dir = input("Enter folder 2 directory path: ").strip().strip('"').strip("'")

    image_files = collect_images(input_dir)
    if len(image_files) == 0:
        print("No image files found!")
    else: 
        print(f"Found {len(image_files)} image files")
        copy_images(image_files, input_dir, output_dir)
        print(f"\nAll images copied successfully to: {output_dir}")
