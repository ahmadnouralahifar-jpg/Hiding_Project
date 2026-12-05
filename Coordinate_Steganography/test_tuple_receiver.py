
from pathlib import Path
from PIL import Image
from coordinate_cipher import decrypt

BASE_DIR = Path(__file__).resolve().parent

# خواندن تصاویر
original_image = Image.open(
    BASE_DIR / "original.jpg"
).convert("RGB")

encoded_image = Image.open(
    BASE_DIR / "tuple_encoded.png"
).convert("RGB")

if original_image.size != encoded_image.size:
    raise ValueError("ابعاد تصاویر یکسان نیستند.")

width, height = original_image.size

# استخراج بیت‌ها
bits = []

for y in range(height):
    for x in range(width):

        original_color = original_image.getpixel((x, y))
        encoded_color = encoded_image.getpixel((x, y))

        original_red = original_color[0]
        encoded_red = encoded_color[0]

        # دقیقاً همان شرط فرستنده
        if original_red <= 195:

            difference = encoded_red - original_red

            if difference == 20:
                bits.append("0")

            elif difference == 60:
                bits.append("1")

            else:
                continue

            if len(bits) == 57:
                break

    if len(bits) == 57:
        break

if len(bits) != 57:
    raise ValueError("اطلاعات کامل پیدا نشد.")

binary_data = "".join(bits)

print("رشته باینری استخراج‌شده:")
print(binary_data)

# تبدیل رشته باینری به چهار مقدار
order = int(binary_data[0:16], 2)
unicode_number = int(binary_data[16:37], 2)
x = int(binary_data[37:47], 2)
y = int(binary_data[47:57], 2)

record = (order, unicode_number, x, y)

print("\nچهارتایی بازیابی‌شده:")
print(record)

# بازیابی مختصات اصلی
original_coordinate = decrypt((x, y))

# بازسازی حرف
character = chr(unicode_number)

print("\nنتیجه رمزگشایی:")
print("شماره ترتیب:", order)
print("Unicode:", unicode_number)
print("حرف:", character)
print("مختصات تبدیل‌شده:", (x, y))
print("مختصات اصلی:", original_coordinate)
