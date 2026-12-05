
from pathlib import Path
from PIL import Image
from coordinate_cipher import encrypt
import math

BASE_DIR = Path(__file__).resolve().parent

# خواندن تصویر اصلی
image = Image.open(BASE_DIR / "original.jpg").convert("RGB")
width, height = image.size

if (width, height) != (1024, 1024):
    raise ValueError("این نسخه برای تصویر 1024 در 1024 تنظیم شده است.")

# دریافت پیام
message = input("پیام خود را وارد کنید: ")

if len(message) > 65535:
    raise ValueError("پیام بیش از ظرفیت مجاز است.")

# محاسبه Checksum
checksum = sum(ord(char) for char in message) % 65536

# تبدیل Unicode به رنگ
def unicode_to_rgb(number):
    return (
        number // 65536,
        (number // 256) % 256,
        number % 256
    )

# یافتن نزدیک‌ترین پیکسل
# برای سرعت بیشتر، پیکسل‌های تصویر فقط یک بار خوانده می‌شوند.
image_pixels = list(image.getdata())
coordinate_cache = {}

def find_nearest_pixel(target_color):

    if target_color in coordinate_cache:
        return coordinate_cache[target_color]

    best_distance = float("inf")
    best_index = 0

    for index, color in enumerate(image_pixels):

        distance = (
            (color[0] - target_color[0]) ** 2
            + (color[1] - target_color[1]) ** 2
            + (color[2] - target_color[2]) ** 2
        )

        if distance < best_distance:
            best_distance = distance
            best_index = index

    coordinate = (
        best_index % width,
        best_index // width
    )

    coordinate_cache[target_color] = coordinate
    return coordinate


# ساخت داده‌های باینری
bits = ""

# بخش اول: طول پیام و Checksum
bits += format(len(message), "016b")
bits += format(checksum, "016b")

# بخش دوم: رکوردهای نویسه‌ها
for order, character in enumerate(message, start=1):

    unicode_number = ord(character)

    target_color = unicode_to_rgb(unicode_number)

    original_coordinate = find_nearest_pixel(target_color)

    encrypted_coordinate = encrypt(original_coordinate)

    x, y = encrypted_coordinate

    record = (order, unicode_number, x, y)

    print("\nنویسه:", character)
    print("رکورد:", record)
    print("مختصات اصلی:", original_coordinate)
    print("مختصات تبدیل‌شده:", encrypted_coordinate)

    record_bits = (
        format(order, "016b")
        + format(unicode_number, "021b")
        + format(x, "010b")
        + format(y, "010b")
    )

    bits += record_bits


print("\nتعداد نویسه‌ها:", len(message))
print("Checksum:", checksum)
print("تعداد کل بیت‌ها:", len(bits))


# انتخاب پیکسل‌های حامل
available_positions = []

for y in range(height):
    for x in range(width):

        red = image.getpixel((x, y))[0]

        if red <= 195:
            available_positions.append((x, y))

            if len(available_positions) == len(bits):
                break

    if len(available_positions) == len(bits):
        break

if len(available_positions) < len(bits):
    raise ValueError("ظرفیت تصویر برای این پیام کافی نیست.")


# جاسازی بیت‌ها در تصویر
encoded_image = image.copy()
pixels = encoded_image.load()

for index, bit in enumerate(bits):

    x, y = available_positions[index]

    red, green, blue = pixels[x, y]

    if bit == "0":
        new_red = red + 20
    else:
        new_red = red + 60

    pixels[x, y] = (new_red, green, blue)


# ذخیره تصویر رمزگذاری‌شده
encoded_path = BASE_DIR / "encoded.png"
encoded_image.save(encoded_path)

# ساخت تصویر مقایسه‌ای
comparison = Image.new("RGB", (width * 2, height))
comparison.paste(image, (0, 0))
comparison.paste(encoded_image, (width, 0))

comparison_path = BASE_DIR / "comparison.png"
comparison.save(comparison_path)

print("\nتصویر رمزگذاری‌شده ذخیره شد:", encoded_path)
print("تصویر مقایسه‌ای ذخیره شد:", comparison_path)

comparison.show()
