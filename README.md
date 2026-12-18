# Smart File Organizer

A simple Python script that sorts the files in a folder into category folders based on their file extension.

## Features

- Scans every file in the `test_files` folder
- Moves each file into `org_file/<Category>`
- Creates `org_file` and the category folders automatically
- Prints the total number of files organized

## Categories

| Category  | Extensions |
|-----------|------------|
| Images    | `.jpg` `.jpeg` `.gif` `.bmp` `.tiff` `.webp` `.png` |
| Documents | `.pdf` `.docx` `.rtf` `.txt` `.doc` `.docm` `.dotx` `.dot` `.html` |
| Excel     | `.xlsx` `.xls` `.csv` |
| Others    | everything else |

## Requirements

- Python 3.6 or newer
- No external packages (uses only `pathlib` and `shutil`)

## Usage

1. Put the files you want to organize in a folder named `test_files` next to `main.py`.
2. Run the script (`org_file` is created automatically):

   ```
   python main.py
   ```

Example output:

```
Total files organized: 12
```

If `test_files` has no files, it prints `No files to Org`.

> `test_files` is **not** created automatically. If it is missing, the script fails with `FileNotFoundError`.

## Project Structure

```
Smart_File_Organizer/
├── main.py
├── README.md
├── .gitignore
├── test_files/   # input files
└── org_file/     # organized output (auto-created)
```

## Notes

- Files are **moved**, not copied. Keep a backup of important files.
- If a file with the same name already exists in the destination, it may be overwritten or raise an error.
