from pathlib import Path
from PIL import Image
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent

image = Image.open(BASE_DIR / "original.jpg")
image = image.convert("RGB")

# دریافت ابعاد تصویر
width, height = image.size

print("تصویر با موفقیت خوانده شد.")

print("عرض تصویر:", width)

print("ارتفاع تصویر:", height)

print("تعداد کل پیکسل‌ها:", width * height)

# بررسی یک پیکسل
pixel = image.getpixel((10, 20))

print("مقدار RGB پیکسل:", pixel)

# نمایش تصویر
plt.imshow(image)
plt.title("Original Image")
plt.axis("off")
plt.show()

def unicode_to_rgb(number):

    red = number // 65536

    green = (number // 256) % 256

    blue = number % 256

    return (red, green, blue)



print("\nتبدیل حروف به RGB:")

letters = ["م", "ن", "ا", "ب"]

for letter in letters:

    number = ord(letter)

    rgb = unicode_to_rgb(number)

    print(letter, number, rgb)

    import math


def color_distance(color1, color2):

    red_difference = color1[0] - color2[0]

    green_difference = color1[1] - color2[1]

    blue_difference = color1[2] - color2[2]

    distance = math.sqrt(
        red_difference ** 2
        + green_difference ** 2
        + blue_difference ** 2
    )

    return distance


target_color = (0, 6, 69)

pixel_color = image.getpixel((10, 20))

distance = color_distance(target_color, pixel_color)

print("\nمحاسبه فاصله رنگ‌ها:")
print("رنگ هدف:", target_color)
print("رنگ پیکسل:", pixel_color)
print("فاصله:", distance)


def find_nearest_pixel(image, target_color):

    width, height = image.size

    min_distance = float("inf")

    nearest_coordinate = None

    for y in range(height):

        for x in range(width):

            pixel_color = image.getpixel((x, y))

            distance = color_distance(target_color, pixel_color)

            if distance < min_distance:

                min_distance = distance

                nearest_coordinate = (x, y)

    return nearest_coordinate, min_distance


target_color = unicode_to_rgb(ord("م"))

coordinate, distance = find_nearest_pixel(image, target_color)

print("\nجست‌وجوی نزدیک‌ترین پیکسل:")
print("حرف هدف: م")
print("رنگ هدف:", target_color)
print("مختصات نزدیک‌ترین پیکسل:", coordinate)
print("کمترین فاصله:", distance)
print("رنگ پیکسل پیدا شده:", image.getpixel(coordinate))