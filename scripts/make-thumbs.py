# Creates small JPEG thumbnails for every prompt photo.
# Source:  prompts/**  (skips prompts/thumbs)
# Output:  prompts/thumbs/<same path>.jpg  (max 720 px wide, quality 82)
import os
from PIL import Image, ImageOps, ImageFile

ImageFile.LOAD_TRUNCATED_IMAGES = True
ROOT = "prompts"
THUMBS = os.path.join(ROOT, "thumbs")
MAX_SIZE = (720, 900)

made = 0
for dirpath, _dirs, files in os.walk(ROOT):
    if dirpath == THUMBS or dirpath.startswith(THUMBS + os.sep):
        continue
    for name in files:
        if not name.lower().endswith((".png", ".jpg", ".jpeg")):
            continue
        src = os.path.join(dirpath, name)
        rel = os.path.splitext(os.path.relpath(src, ROOT))[0]
        dst = os.path.join(THUMBS, rel + ".jpg")
        if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
            continue
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        try:
            im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
            im.thumbnail(MAX_SIZE, Image.LANCZOS)
            im.save(dst, "JPEG", quality=82, optimize=True, progressive=True)
            made += 1
        except Exception as err:
            print(f"Could not make thumbnail for {src}: {err}")

print(f"Thumbnails written: {made}")
