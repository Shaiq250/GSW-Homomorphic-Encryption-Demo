# GSW Homomorphic Encryption Demo

This project is a Python implementation of the **GSW (Gentry-Sahai-Waters)** homomorphic encryption scheme. It demonstrates a privacy-preserving client-server architecture where a server can perform computations (specifically addition) on encrypted data without ever seeing the raw values or possessing the secret key.

## Project Overview

Homomorphic encryption allows computations to be carried out on ciphertext, taking an input ciphertext and generating an encrypted result which, when decrypted, matches the result of operations performed on the plaintext.

This demo simulates a workflow where:
1.  **Client (`demoClient.py`)**: Generates keys, encrypts two numbers (A and B), and sends the encrypted data to the "server" (via file storage).
2.  **Server (`demoServer.py`)**: Reads the encrypted numbers and performs addition on them directly in the encrypted domain. The server does not know the values of A or B.
3.  **Client (`demoClient2.py`)**: Receives the encrypted result from the server, uses the secret key to decrypt it, and reveals the sum (A + B).

## Features

*   **Key Generation**: specific to the GSW scheme using Sophie Germain primes.
*   **Encryption**: Matrix-based encryption of integer messages.
*   **Homomorphic Operations**: Supports homomorphic addition `E(A) + E(B) = E(A + B)`.
*   **Decryption**: Recovering the original integer from the ciphertext matrix.

## Prerequisites

*   Python 3.x
*   NumPy
*   SciPy

## Installation

1.  Clone or download this repository.
2.  Install the required Python packages:

    ```bash
    pip install numpy scipy
    ```

## Usage

Follow these steps to run the full demonstration cycle:

### Step 1: Client - Key Gen & Encryption
Run the first client script to generate keys, input your numbers, and encrypt them.

```bash
python demoClient.py
```
*   You will be prompted to enter two integers (e.g., `A = 5`, `B = 10`).
*   **Output**: Generates `cA.txt` (Ciphertext A), `cB.txt` (Ciphertext B), `modulus.txt`, and `secret_key.txt`.

### Step 2: Server - Homomorphic Computation
Run the server script. The server reads the encrypted files and processes them. It does **not** need the secret key.

```bash
python demoServer.py
```
*   **Action**: Performs `Ciphertext A + Ciphertext B`.
*   **Output**: Saves the result to `result.txt`.

### Step 3: Client - Decryption
Run the second client script to decrypt the result returned by the server.

```bash
python demoClient2.py
```
*   **Action**: Reads `result.txt` and uses `secret_key.txt` to decrypt.
*   **Output**: Prints the decrypted result (e.g., `Decrypted result: 15`).

## File Description

*   **`enc.py`**: Implementation of the encryption logic using the GSW scheme.
*   **`dec.py`**: Implementation of the decryption logic.
*   **`keygen.py`**: Handles generation of the Public Key (PK) and Secret Key (SK).
*   **`util.py`**: Helper functions for prime generation, modular arithmetic, and matrix operations.
*   **`demoClient.py`**: Script to setup keys and encrypt initial values.
*   **`demoServer.py`**: Script to perform operations on encrypted data.
*   **`demoClient2.py`**: Script to decrypt the final result.
*   **`test.py`**: Contains basic tests for the encryption/decryption functions.

## Technical Details

This implementation uses:
*   **Sophie Germain Primes** for modulus generation.
*   **Gadget Matrices** for managing noise growth during homomorphic operations.
*   **LWE (Learning With Errors)** based security assumptions.
