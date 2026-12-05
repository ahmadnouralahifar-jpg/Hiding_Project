
from pathlib import Path
from PIL import Image
from coordinate_cipher import decrypt

BASE_DIR = Path(__file__).resolve().parent

# خواندن تصاویر
original_image = Image.open(
    BASE_DIR / "original.jpg"
).convert("RGB")

encoded_image = Image.open(
    BASE_DIR / "encoded.png"
).convert("RGB")

if original_image.size != encoded_image.size:
    raise ValueError("ابعاد دو تصویر یکسان نیستند.")

width, height = original_image.size

if (width, height) != (1024, 1024):
    raise ValueError("ابعاد تصویر با تنظیمات برنامه سازگار نیست.")


# بازسازی موقعیت‌های حامل
def find_positions(number_of_bits):

    positions = []

    for y in range(height):
        for x in range(width):

            red = original_image.getpixel((x, y))[0]

            if red <= 195:
                positions.append((x, y))

                if len(positions) == number_of_bits:
                    return positions

    raise ValueError("ظرفیت تصویر برای استخراج اطلاعات کافی نیست.")


# استخراج بیت‌ها
def extract_bits(positions):

    bits = []

    for x, y in positions:

        original_red = original_image.getpixel((x, y))[0]
        encoded_red = encoded_image.getpixel((x, y))[0]

        difference = encoded_red - original_red

        if difference == 20:
            bits.append("0")

        elif difference == 60:
            bits.append("1")

        else:
            raise ValueError(
                f"تغییر رنگ نامعتبر در پیکسل {(x, y)}"
            )

    return "".join(bits)


# استخراج سربرگ 32 بیتی
header_positions = find_positions(32)
header_bits = extract_bits(header_positions)

message_length = int(header_bits[:16], 2)
stored_checksum = int(header_bits[16:32], 2)

print("تعداد نویسه‌های پیام:", message_length)
print("Checksum ذخیره‌شده:", stored_checksum)


# محاسبه تعداد کل بیت‌ها
total_bits = 32 + message_length * 57

if total_bits > width * height:
    raise ValueError("طول پیام نامعتبر است.")

# استخراج تمام اطلاعات
all_positions = find_positions(total_bits)
binary_data = extract_bits(all_positions)

print("تعداد بیت‌های استخراج‌شده:", len(binary_data))


# بازیابی رکوردها
message = ""

print("\nرکوردهای بازیابی‌شده:")

for i in range(message_length):

    start = 32 + i * 57
    record_bits = binary_data[start:start + 57]

    order = int(record_bits[0:16], 2)
    unicode_number = int(record_bits[16:37], 2)
    x = int(record_bits[37:47], 2)
    y = int(record_bits[47:57], 2)

    if order != i + 1:
        raise ValueError(
            f"شماره ترتیب رکورد {i + 1} نامعتبر است."
        )

    if unicode_number > 0x10FFFF:
        raise ValueError("مقدار Unicode نامعتبر است.")

    if 0xD800 <= unicode_number <= 0xDFFF:
        raise ValueError("مقدار Unicode در محدوده نامعتبر است.")

    original_coordinate = decrypt((x, y))

    character = chr(unicode_number)
    message += character

    print("\nنویسه:", character)
    print("شماره ترتیب:", order)
    print("Unicode:", unicode_number)
    print("مختصات تبدیل‌شده:", (x, y))
    print("مختصات اصلی:", original_coordinate)


# محاسبه مجدد Checksum
calculated_checksum = sum(
    ord(character) for character in message
) % 65536

print("\nChecksum محاسبه‌شده:", calculated_checksum)

print("\n-----------------------------")

if calculated_checksum == stored_checksum:
    print("وضعیت: Checksum مطابقت دارد.")
    print("پیام بازیابی‌شده:", message)
else:
    print("هشدار: Checksum مطابقت ندارد.")
    print("پیام استخراج‌شده:", message)

print("-----------------------------")
