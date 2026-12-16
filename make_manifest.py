import json
import os

PHOTO_FOLDER = "Photos"
EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}

files = sorted(
    f for f in os.listdir(PHOTO_FOLDER)
    if os.path.splitext(f)[1].lower() in EXTENSIONS
)

with open("photos.json", "w", encoding="utf-8") as out:
    json.dump(files, out, indent=2, ensure_ascii=False)

print(f"Found {len(files)} photos. photos.json updated.")
