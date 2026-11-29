import shutil
import sys
from pathlib import Path


if len(sys.argv) != 2:
    sys.exit("Usage: python downloadsFolder.py <source_folder>")
folder=Path(sys.argv[1])
for file in folder.iterdir():
    if not file.is_file():
        continue
ext=file.suffix.lower().lstrip(".") or "other"    
dest =folder / ext
dest.mkdir(exist_ok=True)
shutil.move(str(file), str(dest / file.name))
print(f"{file.name} moved to {ext}/")