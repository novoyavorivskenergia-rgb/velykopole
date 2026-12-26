import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FOLDERS = ["Школа", "Вулиці", "Церква", "Вертеп"]
EXTS = {".jpg", ".jpeg", ".png", ".webp"}

photos = []
for folder in FOLDERS:
    base = ROOT / folder
    if not base.exists():
        continue
    for path in sorted(base.rglob("*")):
        if not path.is_file():
            continue
        if path.suffix.lower() not in EXTS:
            continue
        if path.stem.lower() == "header":
            continue
        photos.append(path.relative_to(ROOT).as_posix())

out_file = ROOT / "photos.json"
out_file.write_text(json.dumps(photos, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Сохранено {len(photos)} фото в {out_file}")