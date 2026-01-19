import sys

# Constants and Tables
# Initial Permutation (IP)
IP = [
    58, 50, 42, 34, 26, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17, 9, 1,
    59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7
]

# Inverse Initial Permutation (IP^-1)
IP_INV = [
    40, 8, 48, 16, 56, 24, 64, 32,
    39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30,
    37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28,
    35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26,
    33, 1, 41, 9, 49, 17, 57, 25
]

# Expansion Table (E)
E = [
    32, 1, 2, 3, 4, 5,
    4, 5, 6, 7, 8, 9,
    8, 9, 10, 11, 12, 13,
    12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21,
    20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29,
    28, 29, 30, 31, 32, 1
]

# Permutation Function (P)
P = [
    16, 7, 20, 21,
    29, 12, 28, 17,
    1, 15, 23, 26,
    5, 18, 31, 10,
    2, 8, 24, 14,
    32, 27, 3, 9,
    19, 13, 30, 6,
    22, 11, 4, 25
]

# S-Boxes (S1 to S8)
S_BOX = [
    # S1
    [
        [14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
        [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
        [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
        [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13]
    ],
    # S2
    [
        [15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
        [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
        [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
        [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9]
    ],
    # S3
    [
        [10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
        [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
        [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
        [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12]
    ],
    # S4
    [
        [7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
        [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
        [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
        [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14]
    ],
    # S5
    [
        [2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
        [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
        [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
        [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3]
    ],
    # S6
    [
        [12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
        [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
        [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
        [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13]
    ],
    # S7
    [
        [4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
        [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
        [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
        [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12]
    ],
    # S8
    [
        [13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
        [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
        [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
        [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11]
    ]
]

# Permuted Choice 1 (PC-1)
PC1 = [
    57, 49, 41, 33, 25, 17, 9,
    1, 58, 50, 42, 34, 26, 18,
    10, 2, 59, 51, 43, 35, 27,
    19, 11, 3, 60, 52, 44, 36,
    63, 55, 47, 39, 31, 23, 15,
    7, 62, 54, 46, 38, 30, 22,
    14, 6, 61, 53, 45, 37, 29,
    21, 13, 5, 28, 20, 12, 4
]

# Permuted Choice 2 (PC-2)
PC2 = [
    14, 17, 11, 24, 1, 5,
    3, 28, 15, 6, 21, 10,
    23, 19, 12, 4, 26, 8,
    16, 7, 27, 20, 13, 2,
    41, 52, 31, 37, 47, 55,
    30, 40, 51, 45, 33, 48,
    44, 49, 39, 56, 34, 53,
    46, 42, 50, 36, 29, 32
]

# Number of left shifts for each round
LEFT_SHIFTS = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]


# Helper Functions
def hex_to_bin_str(hex_val, length=64):
    """Converts a hex string to a binary string."""
    return bin(int(hex_val, 16))[2:].zfill(length)

def bin_str_to_hex(bin_val):
    """Converts a binary string to a hex string."""
    return hex(int(bin_val, 2))[2:].upper()

def str_to_bin_str(text):
    """Converts string to binary representation."""
    return ''.join(format(ord(c), '08b') for c in text)

def bin_str_to_str(bin_val):
    """Converts binary string to text."""
    # Ensure divisible by 8
    padding = len(bin_val) % 8
    if padding != 0:
        bin_val = bin_val.zfill(len(bin_val) + (8-padding))
    
    chars = []
    for i in range(0, len(bin_val), 8):
        byte = bin_val[i:i+8]
        chars.append(chr(int(byte, 2)))
    return ''.join(chars)

def permute(block, table):
    """Permutes the block using the given table."""
    return ''.join([block[x - 1] for x in table])

def xor(a, b):
    """Performs XOR operation on two binary strings."""
    return ''.join(['1' if x != y else '0' for x, y in zip(a, b)])

def left_shift(block, n):
    """Performs circular left shift."""
    return block[n:] + block[:n]

# Dictionary defining the key schedule
def key_schedule(key):
    """Generates 16 subkeys from the main key."""
    # Convert hex key to binary if needed, but assuming key is binary string 64 bits here
    # If key is string, convert to binary first. 
    # For this implementation, let's assume inputs are binary strings for core logic.
    
    # PC-1 Permutation
    key_plus = permute(key, PC1)
    
    # Split into C0 and D0
    c = key_plus[:28]
    d = key_plus[28:]
    
    subkeys = []
    for shift in LEFT_SHIFTS:
        c = left_shift(c, shift)
        d = left_shift(d, shift)
        
        # PC-2 Permutation
        cd = c + d
        subkeys.append(permute(cd, PC2))
        
    return subkeys

def f_function(right, subkey):
    """The Feistel f function."""
    # Expansion
    expanded_right = permute(right, E)
    
    # XOR with subkey
    xor_result = xor(expanded_right, subkey)
    
    # S-Box Substitution
    s_box_output = ""
    for i in range(8):
        # Take 6 bits
        chunk = xor_result[i*6 : (i+1)*6]
        
        # Row is 1st and last bit
        row = int(chunk[0] + chunk[5], 2)
        # Column is middle 4 bits
        col = int(chunk[1:5], 2)
        
        # Get value from S-Box and convert to 4-bit binary
        val = S_BOX[i][row][col]
        s_box_output += format(val, '04b')
        
    # Permutation P
    return permute(s_box_output, P)

def des_block_encrypt(plaintext_block, subkeys):
    """Encrypts a single 64-bit block."""
    # Initial Permutation
    block = permute(plaintext_block, IP)
    
    # Split into L0 and R0
    left = block[:32]
    right = block[32:]
    
    # 16 Rounds
    for i in range(16):
        temp = right
        
        # f(R, K)
        f_val = f_function(right, subkeys[i])
        
        # R_new = L_old XOR f(R_old, K)
        right = xor(left, f_val)
        
        # L_new = R_old
        left = temp
        
    # Final Swap (Inverse of last round swap effectively, usually viewed as swap then inverse IP but careful with order)
    # The standard says R16L16 before IP-1
    combined = right + left
    
    # Inverse Initial Permutation
    cipher_block = permute(combined, IP_INV)
    return cipher_block

def des_block_decrypt(cipher_block, subkeys):
    """Decrypts a single 64-bit block."""
    # Initial Permutation
    block = permute(cipher_block, IP)
    
    # Split into L0 and R0
    left = block[:32]
    right = block[32:]
    
    # 16 Rounds with reversed subkeys
    for i in range(16):
        temp = right
        
        # f(R, K) - use keys in reverse order
        f_val = f_function(right, subkeys[15-i])
        
        # R_new = L_old XOR f(R_old, K)
        right = xor(left, f_val)
        
        # L_new = R_old
        left = temp
        
    # Final Swap
    combined = right + left
    
    # Inverse Initial Permutation
    plain_block = permute(combined, IP_INV)
    return plain_block

def pad(text):
    """PKCS5 Padding to ensure text is multiple of 64 bits."""
    # We deal with hex chars (4 bits) or bytes (8 bits)? 
    # Let's assume input text is string -> bytes -> bits.
    # Block size is 64 bits = 8 bytes.
    pad_len = 8 - (len(text) % 8)
    return text + chr(pad_len) * pad_len

def unpad(text):
    """Remove PKCS5 Padding."""
    pad_len = ord(text[-1])
    return text[:-pad_len]

def des_encrypt(plaintext, key):
    """Encrypts plaintext string with key string using DES."""
    # Ensure key is 64 bits (8 chars)
    if len(key) != 8:
        raise ValueError("Key must be 8 characters long (64 bits)")
        
    key_bin = str_to_bin_str(key)
    subkeys = key_schedule(key_bin)
    
    padded_text = pad(plaintext)
    cipher_bin_full = ""
    
    for i in range(0, len(padded_text), 8):
        block = padded_text[i:i+8]
        block_bin = str_to_bin_str(block)
        encrypted_block = des_block_encrypt(block_bin, subkeys)
        cipher_bin_full += encrypted_block
        
    # Return hex representation for readability
    return bin_str_to_hex(cipher_bin_full)

def des_decrypt(ciphertext_hex, key):
    """Decrypts hex ciphertext with key string using DES."""
    if len(key) != 8:
        raise ValueError("Key must be 8 characters long (64 bits)")
        
    key_bin = str_to_bin_str(key)
    subkeys = key_schedule(key_bin)
    
    # Convert hex to bin list
    cipher_bin_full = hex_to_bin_str(ciphertext_hex, length=len(ciphertext_hex)*4)
    
    plain_txt_full = ""
    
    for i in range(0, len(cipher_bin_full), 64):
        block_bin = cipher_bin_full[i:i+64]
        decrypted_block_bin = des_block_decrypt(block_bin, subkeys)
        plain_txt_full += bin_str_to_str(decrypted_block_bin)
        
    return unpad(plain_txt_full)

if __name__ == "__main__":
    print("=== DES Algorithm Simulation ===")
    
    # Example
    key = "SECRETKY" # 8 chars = 64 bits
    text = "Hello DES World!"
    
    print(f"Original Text: {text}")
    print(f"Key: {key}")
    
    encrypted = des_encrypt(text, key)
    print(f"Encrypted (Hex): {encrypted}")
    
    decrypted = des_decrypt(encrypted, key)
    print(f"Decrypted: {decrypted}")
    
    assert text == decrypted
    print("\nVerification Successful!")
