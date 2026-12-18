from pathlib import Path
import shutil

folder = Path("test_files")
Org_file=Path("org_file")
count = 0

for file in folder.iterdir():
    if file.is_file():
        
        extension = file.suffix.lower()

        if extension in [".jpg", ".jpeg", ".gif", ".bmp", ".tiff", ".webp", ".png"]:
            category = "Images"

        elif extension in [".pdf", ".docx", ".rtf", ".txt", ".doc", ".docm", ".dotx", ".dot", ".html"]:
            category = "Documents"

        elif extension in [".xlsx", ".xls", ".csv"]:
            category = "Excel"

        else:
            category = "Others"
            
        destination = Org_file / category
        destination.mkdir(parents=True, exist_ok=True)

        shutil.move(str(file), str(destination / file.name))
        count = count + 1

if count == 0:
    print("No files to Org")
else:
    print(f"Total files organized: {count}")