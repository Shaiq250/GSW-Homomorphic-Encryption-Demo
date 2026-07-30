from util import *
from math import ceil, log2
import numpy as np

class GSWKeys:
    def __init__(self, k, q, t, e, A, B, datatype):
        self.n = k
        self.q = q
        self.l = ceil(log2(q))
        self.m = self.n * self.l
        self.SK = t
        self.e = e
        self.A = A
        self.PK = B
        self.datatype = datatype

def keygen(k):
    """Generates public and secret keys for GSW."""
    datatype = np.int64 if k <= 29 else "object"

    stat("Generating modulus")
    q = generateSophieGermainPrime(k)
    l = ceil(log2(q))
    print(f"            q = {q}")

    stat("Generating secret key")
    n = k
    m = n * l
    s = np.random.randint(q, size=n - 1, dtype=np.int64).astype(datatype)
    t = np.append(s, 1)

    stat("Generating error vector")
    e = np.rint(np.random.normal(scale=1.0, size=m)).astype(np.int64).astype(datatype)

    stat("Generating random matrix")
    A = np.random.randint(q, size=(n - 1, m), dtype=np.int64).astype(datatype)

    stat("Generating public key")
    B = np.vstack((-A, np.dot(s, A) + e)) % q

    check = np.dot(t, B) % q
    if np.all(check == (e % q)):
        stat("Keygen check passed")
    else:
        stat("\x1B[31;1mKeygen check failed\x1B[0m")
    return GSWKeys(k, q, t, e, A, B, datatype)

# Entry point
if __name__ == "__main__":
    keys = keygen(20)  # Example: Key size 20 bits
    print("\nGenerated Keys:")
    print(f"Public Key (Shape): {keys.PK.shape}")
    print(f"Secret Key: {keys.SK}")
    print(f"Modulus q: {keys.q}")
