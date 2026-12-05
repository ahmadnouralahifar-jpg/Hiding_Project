
from pathlib import Path
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent

# خواندن تصاویر
original_image = Image.open(
    BASE_DIR / "original.jpg"
).convert("RGB")

encoded_image = Image.open(
    BASE_DIR / "message_encoded.png"
).convert("RGB")

width, height = original_image.size

# پیدا کردن موقعیت‌های حامل
positions = []

for y in range(height):
    for x in range(width):

        red = original_image.getpixel((x, y))[0]

        if red <= 195:
            positions.append((x, y))

            if len(positions) == 49:
                break

    if len(positions) == 49:
        break


# بیت شماره 48، اولین بیت Unicode نویسه اول است
x, y = positions[48]

original_red = original_image.getpixel((x, y))[0]
encoded_red = encoded_image.getpixel((x, y))[0]

difference = encoded_red - original_red

print("مختصات پیکسل:", (x, y))
print("اختلاف رنگ قبلی:", difference)

# تغییر بیت 0 به 1 یا برعکس
if difference == 20:
    new_red = original_red + 60

elif difference == 60:
    new_red = original_red + 20

else:
    raise ValueError("بیت موردنظر معتبر نیست.")

encoded_image.putpixel(
    (x, y),
    (new_red,
     encoded_image.getpixel((x, y))[1],
     encoded_image.getpixel((x, y))[2])
)

# ذخیره تصویر دست‌کاری‌شده
tampered_path = BASE_DIR / "message_tampered.png"

encoded_image.save(tampered_path)

print("تصویر آزمایشی ساخته شد:")
print(tampered_path)
print("بیت موردنظر تغییر کرد.")
