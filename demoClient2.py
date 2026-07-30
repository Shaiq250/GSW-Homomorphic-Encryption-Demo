from util import *
from dec import decrypt
import numpy as np
from math import ceil, log2

# Load the saved keys
with open("modulus.txt", "r") as f:
    q = int(f.read().strip())  # Load modulus q
secret_key = np.loadtxt("secret_key.txt", dtype=int)  # Load secret key

# Reconstruct the keys object
class DummyKeys:
    def __init__(self, q, secret_key):
        self.q = q
        self.SK = secret_key
        self.l = ceil(log2(q))  # Calculate l based on the modulus
        self.n = len(secret_key)  # Number of elements in the secret key
        self.m = self.n * self.l  # Compute m (n * l)

keys = DummyKeys(q, secret_key)

# Load the result ciphertext from the server
result = np.loadtxt("result.txt", dtype=int)

# Decrypt the result using the secret key
decrypted_result = decrypt(keys, result)

# Output the decrypted message
print(f"Decrypted result: {decrypted_result}")
