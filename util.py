from time import time
from random import randint
import numpy as np

start = None

def stat(msg):
    global start
    now = time()
    if start is None:
        start = now
    print(f"\x1B[2m{now - start:10.4f} {msg}\x1B[0m")

def powmod(a, b, m):
    """Returns the power a**b % m."""
    if b == 0:
        return 1
    return ((a if b % 2 == 1 else 1) * powmod(a, b // 2, m) ** 2) % m

def is_prime(p):
    """Returns whether p is probably prime using Fermat's test."""
    for _ in range(16):
        a = randint(1, p - 1)
        if powmod(a, p - 1, p) != 1:
            return False
    return True

def gen_prime(b):
    """Generates a prime number with b bits."""
    p = randint(2 ** (b - 1), 2 ** b)
    while not is_prime(p):
        p = randint(2 ** (b - 1), 2 ** b)
    return p

def generateSophieGermainPrime(k):
    """Generates a Sophie Germain prime."""
    p = gen_prime(k - 1)
    sp = 2 * p + 1
    while not is_prime(sp):
        p = gen_prime(k - 1)
        sp = 2 * p + 1
    return p

def text2array(txt):
    """Converts text to a NumPy array."""
    ary = []
    for row in txt.split("\n"):
        if row.strip() != "":
            row = row.replace("[", "").replace("]", "").strip()
            ary.append([int(x) for x in row.split()])
    return np.array(ary, dtype=np.int64)
