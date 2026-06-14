"""批量切割全部拼合图"""
from PIL import Image
from pathlib import Path

IMG_DIR = Path(__file__).parent / "images"

# 切割映射：原文件名 → (左半输出, 右半输出)
MAP = [
    ("combined (1).jpg", "before.jpg", "after.jpg"),
    ("combined (2).jpg", "portrait.jpg", "portrait-after.jpg"),
    ("combined (3).jpg", "product.jpg", "product-after.jpg"),
    ("combined (4).jpg", "wedding.jpg", "wedding-after.jpg"),
    ("combined (5).jpg", "fashion.jpg", "fashion-after.jpg"),
]

for src_name, left_name, right_name in MAP:
    src = IMG_DIR / src_name
    if not src.exists():
        print(f"[MISS] {src_name}")
        continue

    img = Image.open(src)
    w, h = img.size
    half = h // 2

    before = img.crop((0, 0, w, half))
    after = img.crop((0, half, w, h))

    before.save(IMG_DIR / left_name, quality=92)
    after.save(IMG_DIR / right_name, quality=92)
    print(f"[OK] {src_name} ({w}x{h}) -> {left_name} + {right_name}")

print("\nDone! Refresh browser to see.")
