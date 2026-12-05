
from pathlib import Path
from PIL import Image
from coordinate_cipher import encrypt
import math

BASE_DIR = Path(__file__).resolve().parent

# خواندن تصویر اصلی
image = Image.open(
    BASE_DIR / "original.jpg"
).convert("RGB")

width, height = image.size

# پیام موردنظر
message = "بابا"


# تبدیل Unicode به رنگ RGB
def unicode_to_rgb(number):

    red = number // 65536
    green = (number // 256) % 256
    blue = number % 256

    return (red, green, blue)


# محاسبه فاصله دو رنگ
def color_distance(color1, color2):

    return math.sqrt(
        (color1[0] - color2[0]) ** 2
        + (color1[1] - color2[1]) ** 2
        + (color1[2] - color2[2]) ** 2
    )


# پیدا کردن نزدیک‌ترین پیکسل
def find_nearest_pixel(image, target_color):

    min_distance = float("inf")
    best_coordinate = None

    for y in range(height):
        for x in range(width):

            current_color = image.getpixel((x, y))

            distance = color_distance(
                current_color,
                target_color
            )

            if distance < min_distance:

                min_distance = distance
                best_coordinate = (x, y)

    return best_coordinate


# ساخت رشته باینری
bits = ""

# تعداد نویسه‌های پیام
message_length = len(message)

if message_length > 65535:
    raise ValueError("پیام بیش از ظرفیت شماره طول است.")

# محاسبه Checksum
checksum = sum(ord(char) for char in message) % 65536

print("Checksum:", checksum)

# ذخیره طول پیام و Checksum
bits += format(message_length, "016b")
bits += format(checksum, "016b")


# ساخت رکوردهای نویسه‌ها
for order, character in enumerate(message, start=1):

    unicode_number = ord(character)

    # رنگ متناظر با Unicode
    target_color = unicode_to_rgb(unicode_number)

    # مختصات اصلی
    original_coordinate = find_nearest_pixel(
        image,
        target_color
    )

    # تبدیل مختصات
    encrypted_coordinate = encrypt(
        original_coordinate
    )

    # ساخت رکورد
    record = (
        order,
        unicode_number,
        encrypted_coordinate[0],
        encrypted_coordinate[1]
    )

    print("\nنویسه:", character)
    print("رکورد:", record)
    print("مختصات اصلی:", original_coordinate)
    print("مختصات تبدیل‌شده:", encrypted_coordinate)

    # تبدیل رکورد به 57 بیت
    record_bits = (
        format(order, "016b")
        + format(unicode_number, "021b")
        + format(encrypted_coordinate[0], "010b")
        + format(encrypted_coordinate[1], "010b")
    )

    bits += record_bits


print("\nتعداد نویسه‌ها:", message_length)
print("تعداد کل بیت‌ها:", len(bits))


# انتخاب پیکسل‌های حامل اطلاعات
available_positions = []

for y in range(height):
    for x in range(width):

        red, green, blue = image.getpixel((x, y))

        if red <= 195:
            available_positions.append((x, y))

            if len(available_positions) == len(bits):
                break

    if len(available_positions) == len(bits):
        break


if len(available_positions) < len(bits):
    raise ValueError("ظرفیت تصویر کافی نیست.")


# ساخت تصویر رمزگذاری‌شده
encoded_image = image.copy()
pixels = encoded_image.load()


# ذخیره بیت‌ها با تغییر رنگ قرمز
for bit_index, bit in enumerate(bits):

    x, y = available_positions[bit_index]

    red, green, blue = pixels[x, y]

    if bit == "0":
        new_red = red + 20
    else:
        new_red = red + 60

    pixels[x, y] = (new_red, green, blue)


# ذخیره تصویر
encoded_path = BASE_DIR / "message_encoded.png"
encoded_image.save(encoded_path)

print("\nتصویر رمزگذاری‌شده ذخیره شد:")
print(encoded_path)

# نمایش تصویر رمزگذاری‌شده
encoded_image.show()
