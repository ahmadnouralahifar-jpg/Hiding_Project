
from pathlib import Path
from PIL import Image
from coordinate_cipher import decrypt

print("RECEIVER STARTED")

BASE_DIR = Path(__file__).resolve().parent

image = Image.open(BASE_DIR / "original.jpg")
image = image.convert("RGB")

# دریافت مختصات تبدیل‌شده
input_file = BASE_DIR / "transmitted.txt"

with open(input_file, "r") as file:

    x = int(file.readline())
    y = int(file.readline())

encrypted_coordinate = (x, y)

print("مختصات دریافت‌شده:", encrypted_coordinate)

# بازیابی مختصات اصلی
original_coordinate = decrypt(encrypted_coordinate)

print("مختصات بازیابی‌شده:", original_coordinate)

# استخراج رنگ از تصویر مشترک
pixel_color = image.getpixel(original_coordinate)

print("رنگ پیکسل:", pixel_color)
