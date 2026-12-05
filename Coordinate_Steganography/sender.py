
from pathlib import Path
from PIL import Image
from coordinate_cipher import encrypt

BASE_DIR = Path(__file__).resolve().parent
image = Image.open(BASE_DIR / "original.jpg").convert("RGB")


def unicode_to_rgb(number):
    red = number // 65536
    green = (number // 256) % 256
    blue = number % 256
    return (red, green, blue)


def color_distance(color1, color2):
    return sum(
        (color1[i] - color2[i]) ** 2
        for i in range(3)
    ) ** 0.5


def find_nearest_pixel(image, target_color):
    width, height = image.size
    min_distance = float("inf")
    nearest_coordinate = None

    for y in range(height):
        for x in range(width):
            pixel = image.getpixel((x, y))
            distance = color_distance(target_color, pixel)

            if distance < min_distance:
                min_distance = distance
                nearest_coordinate = (x, y)

    return nearest_coordinate


# جمله آزمایشی
message = "من ، فردا به دانشگاه نمی آیم."

records = []

for character in message:

    unicode_number = ord(character)

    target_color = unicode_to_rgb(unicode_number)

    coordinate = find_nearest_pixel(image, target_color)

    encrypted_coordinate = encrypt(coordinate)

    records.append((unicode_number, encrypted_coordinate))

    print(
        f"نویسه: {character!r} | "
        f"Unicode: {unicode_number} | "
        f"مختصات: {encrypted_coordinate}"
    )


output_file = BASE_DIR / "transmitted.txt"

with open(output_file, "w", encoding="utf-8") as file:

    for unicode_number, (x, y) in records:
        file.write(f"{unicode_number},{x},{y}\n")


print("\nارسال جمله آماده شد.")
print("تعداد نویسه‌ها:", len(records))


# ---------------------------------
# آزمایش پنهان‌سازی با مختصات تبدیل‌شده
# ---------------------------------

# حرف آزمایشی
character = "ب"

# تبدیل حرف به عدد یونیکد
unicode_number = ord(character)

# تبدیل یونیکد به رنگ RGB
target_color = unicode_to_rgb(unicode_number)

# پیدا کردن نزدیک‌ترین پیکسل در تصویر اصلی
original_coordinate = find_nearest_pixel(image, target_color)

# تبدیل مختصات با تابع مشترک
encrypted_coordinate = encrypt(original_coordinate)

print("حرف:", character)
print("مختصات اصلی:", original_coordinate)
print("مختصات تبدیل‌شده:", encrypted_coordinate)

# ساخت یک کپی از تصویر اصلی
encoded_image = image.copy()

# تغییر رنگ پیکسل در مختصات تبدیل‌شده
x, y = encrypted_coordinate

old_color = encoded_image.getpixel((x, y))

# تغییر کوچک رنگ پیکسل
new_color = (
    (old_color[0] + 1) % 256,
    old_color[1],
    old_color[2]
)

encoded_image.putpixel((x, y), new_color)

print("\n--- بررسی پیکسل ---")

print(
    "رنگ اصلی:",
    image.getpixel((x, y))
)

print(
    "رنگ جدید:",
    encoded_image.getpixel((x, y))
)

print(
    "تغییر انجام شده:",
    image.getpixel((x, y)) != encoded_image.getpixel((x, y))
)

# ذخیره تصویر جدید
encoded_path = BASE_DIR / "encoded_image.png"
encoded_image.save(encoded_path)

# بررسی تغییر پیکسل

original_color = image.getpixel(encrypted_coordinate)
encoded_color = encoded_image.getpixel(encrypted_coordinate)

print("\nبررسی پیکسل تغییرکرده:")
print("رنگ قبل از تغییر:", original_color)
print("رنگ بعد از تغییر:", encoded_color)

print(
    "آیا رنگ پیکسل تغییر کرده است؟",
    original_color != encoded_color
)

# ساخت تصویر مقایسه‌ای
width, height = image.size

comparison = Image.new("RGB", (width * 2, height))
comparison.paste(image, (0, 0))
comparison.paste(encoded_image, (width, 0))

comparison_path = BASE_DIR / "comparison.png"
comparison.save(comparison_path)

# نمایش تصاویر
comparison.show()

print("\nتصویر رمزگذاری‌شده ذخیره شد.")
print("مسیر:", encoded_path)
print("تصویر مقایسه‌ای:", comparison_path)

# بررسی تغییر پیکسل

original_color = image.getpixel(encrypted_coordinate)
encoded_color = encoded_image.getpixel(encrypted_coordinate)

print("\nبررسی پیکسل تغییرکرده:")
print("رنگ قبل از تغییر:", original_color)
print("رنگ بعد از تغییر:", encoded_color)

# بررسی اختلاف تصاویر
print(
    "آیا رنگ پیکسل تغییر کرده است؟",
    original_color != encoded_color
)