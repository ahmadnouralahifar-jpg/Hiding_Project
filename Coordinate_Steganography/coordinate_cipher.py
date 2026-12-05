
import math

N = 1024

# کلید مشترک
m = 3
n = 2
p = 5
q = 7
c = 17
d = 29


def encrypt(point):

    a, b = point

    x = (m * a + n * b + c) % N
    y = (p * a + q * b + d) % N

    return (x, y)


def decrypt(point):

    x, y = point

    x = (x - c) % N
    y = (y - d) % N

    det = (m * q - n * p) % N

    if math.gcd(det, N) != 1:
        raise ValueError("Invalid key")

    det_inv = pow(det, -1, N)

    a = (det_inv * (q * x - n * y)) % N
    b = (det_inv * (-p * x + m * y)) % N

    return (a, b)
