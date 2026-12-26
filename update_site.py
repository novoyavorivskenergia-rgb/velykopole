import json
import os
import re

# Налаштування розділів: папка на комп'ютері -> назва на сайті
# Для першого розділу folder="" означає головну папку velykopole
SECTIONS = [
    {
        "id": "ch1",
        "folder": "",
        "eyebrow": "РОЗДІЛ 01 • ЛЮДИ ТА РОДИНИ",
        "title": "Випускники, вчителі та мешканці",
        "description": "Світлини із сімейних альбомів села Великополе. Усі фото збережено з оригінальними краями.",
    },
    {
        "id": "ch2",
        "folder": "Школа",
        "eyebrow": "РОЗДІЛ 02 • ОСВІТА",
        "title": "Школа",
        "description": "Шкільні роки, випускні класи, вчителі, лінійки та будівля школи у різні десятиліття.",
    },
    {
        "id": "ch3",
        "folder": "Вулиці",
        "eyebrow": "РОЗДІЛ 03 • АРХІТЕКТУРА ТА ПРИРОДА",
        "title": "Вулиці та краєвиди",
        "description": "Старі хати, сільські вулиці, дороги, ставки та краєвиди Великополя.",
    },
    {
        "id": "ch4",
        "folder": "Церква",
        "eyebrow": "РОЗДІЛ 04 • ТРАДИЦІЇ",
        "title": "Церква та свята",
        "description": "Храмові свята, весілля, обряди та урочисті події громади.",
    },
    {
        "id": "ch5",
        "folder": "Вертеп",
        "eyebrow": "РОЗДІЛ 05 • РІЗДВЯНІ ТРАДИЦІЇ",
        "title": "Вертеп",
        "description": "Різдвяні вертепи, колядники та святкові виступи у селі Великополе.",
    },
]

ALLOWED_EXTS = {".jpg", ".jpeg", ".png", ".webp"}
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_FILE = os.path.join(BASE_DIR, "index.html")


def natural_sort_key(filename):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", filename)]


def build_chapters():
    chapters = []
    for sec in SECTIONS:
        folder_name = sec["folder"]
        target_dir = os.path.join(BASE_DIR, folder_name) if folder_name else BASE_DIR

        # Створюємо папку розділу, якщо її ще немає
        if folder_name and not os.path.exists(target_dir):
            os.makedirs(target_dir)

        files = [
            f for f in os.listdir(target_dir)
            if os.path.isfile(os.path.join(target_dir, f))
            and os.path.splitext(f)[1].lower() in ALLOWED_EXTS
        ]
        files.sort(key=natural_sort_key)

        photos = []
        for idx, filename in enumerate(files, start=1):
            rel_path = f"{folder_name}/{filename}" if folder_name else filename
            photo_id = f"{sec['id']}-{re.sub(r'[^a-zA-Z0-9_-]', '_', filename)}"
            photos.append({
                "id": photo_id,
                "title": f"Архівне фото {idx}",
                "year": "XX ст.",
                "desc": "Історія села Великополе.",
                "src": rel_path,
            })

        chapters.append({
            "id": sec["id"],
            "eyebrow": sec["eyebrow"],
            "title": sec["title"],
            "description": sec["description"],
            "photos": photos,
        })
    return chapters


def main():
    if not os.path.exists(HTML_FILE):
        print("Помилка: файл index.html не знайдено в цій папці!")
        return

    chapters = build_chapters()
    chapters_js = "const CHAPTERS = " + json.dumps(chapters, ensure_ascii=False, indent=2) + ";"

    with open(HTML_FILE, "r", encoding="utf-8") as f:
        html = f.read()

    # Замінюємо блок const CHAPTERS = [...]; у index.html
    pattern = r"const CHAPTERS\s*=\s*\[[\s\S]*?\];(?=\s*\n\s*let activeChapterIdx)"
    new_html, count = re.subn(pattern, chapters_js, html, count=1)

    if count == 0:
        print("Помилка: не вдалося знайти блок CHAPTERS у файлі index.html.")
        return

    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(new_html)

    total = sum(len(ch["photos"]) for ch in chapters)
    print(f"Готово! Оновлено index.html. Всього фото: {total}")
    for ch in chapters:
        print(f"  - {ch['title']}: {len(ch['photos'])} фото")


if __name__ == "__main__":
    main()
    input("\nНатисніть Enter, щоб закрити...")