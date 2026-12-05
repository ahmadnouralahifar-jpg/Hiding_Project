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