import numpy as np

# Load ciphertexts
ca = np.loadtxt("cA.txt", dtype=int)
cb = np.loadtxt("cB.txt", dtype=int)

# Load modulus
with open("modulus.txt", "r") as f:
    q = int(f.read().strip())  # Read modulus q
print("Loaded ciphertexts and modulus.")

# Perform homomorphic addition
result = (ca + cb) % q
np.savetxt("result.txt", result, fmt="%d")
print("Result saved to result.txt.")
