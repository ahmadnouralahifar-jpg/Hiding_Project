
from math import gcd


# کلید محرمانه
N = 256

m = 3
n = 2
p = 5
q = 7

c = 17
d = 29


# تبدیل مختصات
def encrypt(point):

    a, b = point

    x = (m * a + n * b + c) % N
    y = (p * a + q * b + d) % N

    return (x, y)


# بازیابی مختصات
def decrypt(point):

    x, y = point

    # حذف انتقال
    x = (x - c) % N
    y = (y - d) % N

    # دترمینان ماتریس
    det = (m * q - n * p) % N

    if gcd(det, N) != 1:
        raise ValueError("کلید معتبر نیست")

    # معکوس پیمانه‌ای دترمینان
    det_inv = pow(det, -1, N)

    # حل دستگاه معادلات
    a = (det_inv * (q * x - n * y)) % N
    b = (det_inv * (-p * x + m * y)) % N

    return (a, b)


# آزمایش
original = (2, 5)

encrypted = encrypt(original)
decrypted = decrypt(encrypted)

print("مختصات اصلی:", original)
print("مختصات رمزگذاری‌شده:", encrypted)
print("مختصات بازیابی‌شده:", decrypted)

original = (3, 5)

encrypted = encrypt(original)
decrypted = decrypt(encrypted)

print("مختصات اصلی:", original)
print("مختصات رمزگذاری‌شده:", encrypted)
print("مختصات بازیابی‌شده:", decrypted)
