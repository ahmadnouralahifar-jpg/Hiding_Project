

from pathlib import Path
from PIL import Image
from coordinate_cipher import encrypt

print("SENDER STARTED")

BASE_DIR = Path(__file__).resolve().parent

image = Image.open(BASE_DIR / "original.jpg")
image = image.convert("RGB")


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

            distance = color_distance(
                target_color, pixel
            )

            if distance < min_distance:
                min_distance = distance
                nearest_coordinate = (x, y)

    return nearest_coordinate


# پیام فرستنده
message = "م"

# تبدیل حرف به RGB
target_color = unicode_to_rgb(ord(message))

# پیدا کردن مختصات
coordinate = find_nearest_pixel(image, target_color)

# تبدیل مختصات
encrypted_coordinate = encrypt(coordinate)

# ذخیره مختصات تبدیل‌شده
output_file = BASE_DIR / "transmitted.txt"

with open(output_file, "w") as file:

    file.write(f"{encrypted_coordinate[0]}\n")
    file.write(f"{encrypted_coordinate[1]}\n")

print("پیام آماده ارسال شد.")
print("مختصات اصلی:", coordinate)
print("مختصات ارسالی:", encrypted_coordinate)
