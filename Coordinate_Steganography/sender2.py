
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
