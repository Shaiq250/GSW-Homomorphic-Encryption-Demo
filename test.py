from util import *
from keygen import keygen
from enc import encrypt
from dec import decrypt

keys = keygen(24)
for a, b in [(1, 1), (17, 19), (34, 62)]:
    ca = encrypt(keys, a)
    cb = encrypt(keys, b)
    a_b = a + b
    ca_cb = (ca + cb) % keys.q
    d_ca_cb = decrypt(keys, ca_cb)
    print(f"Expected {a_b}, Received {d_ca_cb}")
    if a_b == d_ca_cb:
        print("\x1B[32;1mPassed\x1B[0m")
    else:
        print("\x1B[31;1mFailed\x1B[0m")
