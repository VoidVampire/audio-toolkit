# 🎵 Audio Toolkit

> A comprehensive command-line toolkit for managing FLAC and MP3 music collections with metadata manipulation, cover art handling, and batch conversion capabilities.

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## ✨ Features

### Metadata Management
- **Title & Artist Modification**: Automatically parse and set metadata from filenames
- **Album Name Setting**: Batch update album names across multiple files
- **Track Number Management**: Sync track numbers between filenames and metadata
- **Flexible Track ID Editing**: Increment or decrement track numbers in bulk

### Cover Art Operations
- **Cover Art Extraction**: Extract embedded cover art from FLAC files
- **Batch Cover Replacement**: Replace cover art across entire albums with a single image

### Format Conversion
- **FLAC to MP3 Conversion**: Recursive conversion with metadata preservation
  - 320kbps CBR encoding
  - Variable Bitrate (VBR) high-quality encoding
- **Image Preservation**: Automatically copy album artwork during conversion

### File Operations
- **Recursive Image Copying**: Mirror image files while maintaining directory structure
- **Batch Renaming**: Rename files from text file
- **Folder Comparison**: Find discrepancies between music collections
- **File Listing**: Display music files with English/Chinese character handling

## 🛠️ Requirements

**Python Dependencies:**
```bash
pip install mutagen
```

**External Tools: (Add them to PATH)**
- [FFmpeg](https://ffmpeg.org/download.html)
- [metaflac](https://xiph.org/flac/download.html)


---

## 🚀 Quick Start

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/audio-toolkit.git
cd audio-toolkit
```

2. **Run the main menu:**
```bash
python main.py
```

## 📖 Usage Guide

### Interactive Menu
Run `python main.py` to access the interactive menu with 13 operations:

```
1. Set Title & Artist from Filename
2. Set Album Name
3. Set Track ID in Metadata from Filename
4. Set Track ID in Filename from Metadata
5. Increment/Decrement track ID of FLAC in metadata
6. Extract Cover Art
7. Replace cover art of all FLAC with 1 cover
8. Convert all FLAC in a directory (recursively) to MP3
9. Copy all images from source to destination directory recursively
10. Renames all FLACs with names from a txt file
11. Print all music filenames
12. Compare 2 folders
13. EXIT
```

### Standalone Module Usage

Each module can also be run independently, example:

```bash
# Extract cover art from FLAC files
python extract_cover_art.py

# Convert FLAC to MP3 recursively
python convert_flac_to_mp3.py

# Set metadata from filename
python set_title_artist_using_filename.py
```

## 🔧 Module Descriptions

| Module | Purpose |
|--------|---------|
| `main.py` | Interactive menu interface |
| `set_title_artist_using_filename.py` | Sets title and artist metadata from filename |
| `set_album_name.py` | Sets album name metadata for all files |
| `set_trackID_metadata.py` | Extract track number from filename and puts in metadata |
| `set_trackID_filename.py` | Extract track number from metadata and puts in filename |
| `change_track_ID.py` | Increment/decrement track numbers |
| `extract_cover_art.py` | Export embedded cover art as JPEG files |
| `replace_cover_art.py` | Replace all FLAC cover art with single image |
| `convert_flac_to_mp3.py` | Batch FLAC to MP3 conversion |
| `copy_images_recursively.py` | Mirror image directory structures |
| `rename_files_with_txt.py` | Batch rename files from  single directory from text file list |
| `print_music_filenames.py` | Display file names |
| `compare_folders_recursively.py` | Find differences between folders |

## ⚠️ Important Notes

- **Backup Your Files**: Always maintain backups before bulk operations
- **Filename Format**: Track number extraction expects `XX. ` format at start
- **Metadata Preservation**: ID3v2.3 tags used for maximum compatibility


## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.