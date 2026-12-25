"""Computes with random numbers of many sizes in Python.

A line has the name of an operation, its numbers and its results in decimal
digits. Sizes and digits lean towards the edges, where carries happen.
"""

import math
import os
import random
import sys

random.seed(9)
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))


def number(most, signed=True):
    out = 0
    for _ in range(random.randint(0, most)):
        digit = random.choice([0, 1, 0x7FFFFFFF, 0x80000000, 0xFFFFFFFF, random.getrandbits(32), random.getrandbits(32)])
        out = out << 32 | digit
    out >>= random.choice([0, 0, random.randint(0, 31)])
    return -out if signed and random.random() < 0.4 else out


def divide(left, right):
    whole = abs(left) // abs(right)
    whole = -whole if (left < 0) != (right < 0) else whole
    return whole, left - whole * right


def is_prime(value):
    if value < 2:
        return False
    for small in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        if value % small == 0:
            return value == small
    odd, twos = value - 1, 0
    while odd % 2 == 0:
        odd, twos = odd // 2, twos + 1
    for _ in range(30):
        power = pow(random.randrange(2, value - 1), odd, value)
        if power not in (1, value - 1) and not any(
            (power := power * power % value) == value - 1 for _ in range(twos - 1)
        ):
            return False
    return True


with open(os.path.join(HERE, "..", "testdata", "cases.txt"), "w", encoding="ascii") as out:

    def put(*parts):
        out.write(" ".join(str(int(part)) if not isinstance(part, str) else part for part in parts) + "\n")

    for at in range(500):
        most = [3, 6, 12, 30][at % 4]
        a, b = number(most), number(most)
        put("add", a, b, a + b, a - b, a * b, a & b, a | b, a ^ b, math.gcd(a, b), (a > b) - (a < b))
        c = number(random.randint(1, most)) or 7
        put("div", a, c, *divide(a, c), a % abs(c))
        # A product and its neighbours have quotients that are hard to guess.
        put("div", b * c - 1, c, *divide(b * c - 1, c), (b * c - 1) % abs(c))
        by = random.randint(0, 130)
        put("shift", a, by, a << by, a >> by, a.bit_length(), a >> by & 1)
        put("root", abs(a), math.isqrt(abs(a)))
    for size in (47, 48, 49, 95, 96, 97, 200, 400):
        for other in (47, 48, 73, 150, 400):
            a, b = (random.choice([(1 << size * 32) - 1, random.getrandbits(size * 32)]), random.getrandbits(other * 32))
            put("add", a, b, a + b, a - b, a * b, a & b, a | b, a ^ b, math.gcd(a, b), (a > b) - (a < b))
            put("div", a, b, *divide(a, b), a % b)
    for at in range(120):
        a, e, m = number(8), number(random.choice([1, 2, 4]), False), number(6, False) or 1
        put("power", a, e, m, pow(a, e, m))
        inverse = pow(a, -1, m) if math.gcd(a, m) == 1 else -1
        put("inverse", a, m, inverse)
    # Composite numbers that pass weaker tests: strong pseudoprimes to base 2,
    # strong Lucas pseudoprimes, squares and products of close primes.
    hard = [2047, 3277, 4033, 4681, 8321, 5459, 5777, 10877, 16109, 18971, 3215031751, 3825123056546413051,
            318665857834031151167461, 3317044064679887385961981, 1093**2, 3511**2, 561, 1729, 2**67 - 1,
            2**89 - 1, 2**127 - 1, 2**521 - 1, 2**523 - 1, 1, 0, 2, 3, 211, 223, 211 * 223, 227 * 229, 65537]
    for value in hard + [number(4, False) | 1 for _ in range(150)]:
        put("prime", value, is_prime(value))
    for value in (0, 2, 13, 2**32, 2**64, 10**30):
        after = value + 1
        while not is_prime(after):
            after += 1
        put("next", value, after)
