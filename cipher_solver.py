# cipher_solver.py
# Simple Aristocrat Cipher Solver (human-written example)

from collections import Counter
import string

# Sample ciphertext (you can replace this with any message)
ciphertext = "GSV XLWV RH ZMW R'N HLIVGRMT"

# Step 1: Count letter frequencies
letters_only = [c for c in ciphertext.upper() if c in string.ascii_uppercase]
freq = Counter(letters_only)

print("Letter frequencies:", freq)

# Step 2: Define a substitution mapping (example)
# You can adjust this based on letter frequency analysis
substitution = {
    'G': 'T', 'S': 'H', 'V': 'E',
    'X': 'Q', 'L': 'U', 'W': 'I',
    'R': 'S', 'H': 'O', 'Z': 'A',
    'M': 'N', 'N': 'D', 'I': 'R'
}

# Step 3: Decode the ciphertext
decoded = ""
for c in ciphertext.upper():
    if c in substitution:
        decoded += substitution[c]
    else:
        decoded += c

print("Decoded text:", decoded)
