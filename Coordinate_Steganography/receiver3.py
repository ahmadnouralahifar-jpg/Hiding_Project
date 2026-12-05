
from pathlib import Path
from PIL import Image
from coordinate_cipher import decrypt

BASE_DIR = Path(__file__).resolve().parent

# خواندن تصویر مشترک
image = Image.open(BASE_DIR / "original.jpg").convert("RGB")

input_file = BASE_DIR / "transmitted.txt"

received_records = []

# خواندن اطلاعات
with open(input_file, "r", encoding="utf-8") as file:

    for line in file:

        unicode_number, x, y = map(
            int,
            line.strip().split(",")
        )

        received_records.append(
            (unicode_number, (x, y))
        )


print("تعداد نویسه‌های دریافت‌شده:", len(received_records))

decoded_letters = []

# رمزگشایی و بازسازی متن
for unicode_number, encrypted_coordinate in received_records:

    original_coordinate = decrypt(encrypted_coordinate)

    pixel_color = image.getpixel(original_coordinate)

    character = chr(unicode_number)

    decoded_letters.append(character)

    print(
        f"Unicode: {unicode_number} | "
        f"مختصات بازیابی‌شده: {original_coordinate} | "
        f"نویسه: {character!r}"
    )


decoded_message = "".join(decoded_letters)

print("\nپیام نهایی:")
print(decoded_message)

print("\nتعداد نویسه‌های بازسازی‌شده:", len(decoded_message))
