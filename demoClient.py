from util import *
from keygen import keygen
from enc import encrypt
import numpy as np

# Generate keys
keys = keygen(20)

# Encrypt inputs
a = int(input("A = "))
b = int(input("B = "))
ca = encrypt(keys, a)
cb = encrypt(keys, b)

# Display ciphertexts
print(f"Ciphertext of A: {ca}")
print(f"Ciphertext of B: {cb}")

# Save ciphertexts, modulus, and secret key to files
np.savetxt("cA.txt", ca, fmt="%d")
np.savetxt("cB.txt", cb, fmt="%d")
with open("modulus.txt", "w") as f:
    f.write(str(keys.q))  # Save modulus q
np.savetxt("secret_key.txt", keys.SK, fmt="%d")  # Save secret key
print("Ciphertexts saved to cA.txt and cB.txt. Keys saved to modulus.txt and secret_key.txt.")
