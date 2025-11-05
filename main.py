import os
import sys

from convert_flac_to_mp3 import convert_all, copy_images, collect_files, get_user_input_for_conversion
from extract_cover_art import extract_cover_art
from set_title_artist_using_filename import set_title_artist
from set_album_name import set_album_names
from set_trackID_metadata import set_track_number_from_filename 
from set_trackID_filename import set_track_number_from_metadata
from print_music_filenames import print_music_filenames
from change_track_ID import change_track_ID_in_metadata
from compare_folders_recursively import find_extra_files
from replace_cover_art import remove_all_covers, add_cover_art
from copy_images_recursively import copy_images, collect_images
from rename_files_with_txt import rename_files_with_txt

def get_directory():
    """Get directory path from user"""
    print("\n" + "-" * 60)
    directory = input("Enter the directory path: ").strip().strip('"').strip("'")
    
    if not os.path.exists(directory):
        print(f"❌ Error: Directory does not exist: {directory}")
        return None
    
    if not os.path.isdir(directory):
        print(f"❌ Error: Path is not a directory: {directory}")
        return None
    
    # Count audio files
    flac_files = [f for f in os.listdir(directory) if f.endswith(('.flac'))]
    mp3_files = [f for f in os.listdir(directory) if f.endswith(('.mp3'))]
    if not flac_files and not mp3_files:
        print(f"❌ Error: No FLAC or MP3 files found in: {directory}")
        return None
    
    print(f"✓ Found {len(flac_files)+len(mp3_files)} FLAC & MP3 audio file(s)")
    return directory

def main():
    print("\n" + "=" * 60)
    print("VoidVampire's Music Manager".center(60))
    print("=" * 60)
    
    while True:
        print("1. Set Title & Artist from Filename")
        print("2. Set Album Name")
        print("3. Set Track ID in Metadata from Filename")
        print("4. Set Track ID in Filename from Metadata")
        print("5. Increment/Decrement track ID of FLAC in metadata")
        print("6. Extract Cover Art")
        print("7. Replace cover art of all FLAC with 1 cover")
        print("8. Convert all FLAC in a directory (recursively) to MP3")
        print("9. Copy all images from source to destination directory recursively")
        print("10. Renames all FLACs with names from a txt file (IMP: Numbers should match)")
        print("11. Print all music filenames")
        print("12. Compare 2 folders")
        print("13. EXIT")
        print("=" * 60)
        
        choice = input("\nEnter your choice (1-13): ").strip()
        
        if choice == '1':
            # Set title and artist from filename
            directory = get_directory()
            if directory:
                print("\n" + "=" * 60)
                print("Setting Title & Artist from Filenames...".center(60))
                print("=" * 60 + "\n")
                set_title_artist(directory)
                print("\n✓ Successfully set title and artist names for all files!")
        
        elif choice == '2':
            # Set album name
            directory = get_directory()
            if directory:
                album = input("Enter the album name: ").strip()
                if album:
                    print("\n" + "=" * 60)
                    print("Setting Album Names...".center(60))
                    print("=" * 60 + "\n")
                    set_album_names(directory, album)
                    print("\n✓ Successfully set album name for all files!")
        
        elif choice == '3':
            # Set track ID metadata from filename
            directory = get_directory()
            if directory:
                print("\n" + "=" * 60)
                print("Setting track ID in metadata from filename...".center(60))
                print("=" * 60 + "\n")
                set_track_number_from_filename(directory)
                print("\n✓ Successfully set track ID metadata from filenames!")
        
        elif choice == '4':
            # Set track ID in filename from metadata
            directory = get_directory()
            if directory:
                print("\n" + "=" * 60)
                print("Setting track ID in filename from metadata...".center(60))
                print("=" * 60 + "\n")
                set_track_number_from_metadata(directory)
                print("\n✓ Successfully set track ID in filname from metadata!")
                
        elif choice == '5':
            # Increment/decrement track ID of FLAC in metadata
            directory = get_directory()
            value = int(input("Change value by: "))
            if directory:
                print("\n" + "=" * 60)
                print("Modifying track ID in metadata...".center(60))
                print("=" * 60 + "\n")
                change_track_ID_in_metadata(directory, value)
                print("\n✓ Successfully modified track ID in metadata!")

        elif choice == '6':
            # Extract cover art
            directory = get_directory()
            if directory:
                print("\n" + "=" * 60)
                print("Extracting Cover Art...".center(60))
                print("=" * 60 + "\n")
                extract_cover_art(directory)
                print("\n✓ Cover art extraction completed!")
        
        elif choice == '7':
            # Replace cover art of all FLAC with 1 cover
            flac_directory = input("Enter the directory path: ").strip().strip('"').strip("'")
            
            if not os.path.exists(flac_directory) or not os.path.isdir(flac_directory):
                print(f"❌ Invalid input: {flac_directory}")
                break
            
            cover_art_path = input("Enter the cover art path: ").strip().strip('"').strip("'")
            
            if not os.path.exists(cover_art_path) or not os.path.isfile(cover_art_path):
                print(f"❌ Invalid input: {cover_art_path}")
                break
    
            if flac_directory and cover_art_path:
                print("\n" + "=" * 60)
                print("Replacing cover art of all FLAC with 1 cover...".center(60))
                print("=" * 60 + "\n")
                remove_all_covers(flac_directory)    
                add_cover_art(flac_directory, cover_art_path)
                print("\n✓ Successfully replaced cover art!")
        
        elif choice == '8':
            # Converts all FLACs to MP3 from a directory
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
            
        elif choice == '9': 
            # Copy images from source to destination recursively
            input_dir = input("Enter source directory path: ").strip().strip('"').strip("'")
            
            if not os.path.exists(input_dir) or not os.path.isdir(input_dir):
                print(f"❌ Invalid input: {input_dir}")
                break
            
            output_dir = input("Enter destination directory path: ").strip().strip('"').strip("'")
            
            if not os.path.exists(output_dir) or not os.path.isdir(output_dir):
                print(f"❌ Invalid input: {output_dir}")
                break
            
            if input_dir and output_dir:
                print("\n" + "=" * 60)
                print("Copying images...".center(60))
                print("=" * 60 + "\n")
                
                image_files = collect_images(input_dir)
                if len(image_files) == 0:
                    print("No image files found!")
                else: 
                    print(f"Found {len(image_files)} image files")
                    copy_images(image_files, input_dir, output_dir)
                    print("\n✓ Successfully copied all images!")
            
        elif choice == '10':
            # Renames all FLACs with names from a txt file. (IMP: Numbers should match)
            flac_directory = input("Enter the directory path: ").strip().strip('"').strip("'")
            
            if not os.path.exists(flac_directory) or not os.path.isdir(flac_directory):
                print(f"❌ Invalid input: {flac_directory}")
                break
            
            names_file = input("Enter the names txt path: ").strip().strip('"').strip("'")
            
            if not os.path.exists(names_file) or not os.path.isfile(names_file):
                print(f"❌ Invalid input: {names_file}")
                break
    
            if flac_directory and names_file:
                print("\n" + "=" * 60)
                print("...".center(60))
                print("=" * 60 + "\n")
                rename_files_with_txt(flac_directory, names_file)
                print("\n✓ Successfully renamed the files!")
        
        elif choice == '11':
            # Print all music filenames in a directory
            directory = get_directory()
            if directory:
                print("\n" + "=" * 60)
                print("All music files inside directory...".center(60))
                print("=" * 60 + "\n")
                print_music_filenames(directory)
                
        elif choice == '12':
            # Compare 2 folders recursively
            print("\n" + "-" * 60)
            folder1_dir = input("Enter 1st folder directory path: ").strip().strip('"').strip("'")
            
            if not os.path.exists(folder1_dir) or not os.path.isdir(folder1_dir):
                print(f"❌ Invalid input: {folder1_dir}")
                break
            
            folder2_dir = input("Enter 1st folder directory path: ").strip().strip('"').strip("'")
            
            if not os.path.exists(folder2_dir) or not os.path.isdir(folder2_dir):
                print(f"❌ Invalid input: {folder2_dir}")
                break
            
            if folder1_dir and folder2_dir:
                print("\n" + "=" * 60)
                print("Comparing 2 folders...".center(60))
                print("=" * 60 + "\n")
                extra_files = find_extra_files(folder1_dir, folder2_dir)
                if extra_files:
                    print("Extra files in folder1: \n")
                    for file in extra_files:
                        print(file)
                else:
                    print("\nNo extra files in folder1.\n")
                    
        elif choice == '13':
            sys.exit(0)
        
        else:
            print("\n❌ Invalid choice. Please enter a number between 1-5.")
            continue
        
        # Ask if user wants to continue
        print("\n" + "-" * 60)
        continue_choice = input("\nPerform another operation? (y/n): ").strip().lower()
        if continue_choice != 'y':
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {str(e)}")
        sys.exit(1)