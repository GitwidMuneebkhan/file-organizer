# File Organizer

A Python CLI tool that automatically sorts files in any directory into categorized subfolders by file type.

## Features
- Organizes files into: Images, Videos, Audio, Documents, Code, Archives, Data, Executables, Others
- Dry-run mode to preview changes before moving anything
- Undo the last organize operation
- Directory scan with file count and size breakdown per category

## Tech Stack
- Python 3.11+ — standard library only (`os`, `shutil`, `json`, `argparse`)

## Usage
```bash
# Preview what will happen (no files moved)
python main.py organize --path /path/to/folder --dry-run

# Actually organize
python main.py organize --path /path/to/folder

# Scan directory contents
python main.py scan --path /path/to/folder

# Undo last organize
python main.py undo --path /path/to/folder
```

## Project Structure
```
file-organizer/
├── main.py              # CLI entry point
├── organizer.py         # FileOrganizer class
├── file_categories.py   # Extension → category mapping
└── requirements.txt
```
