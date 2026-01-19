import struct
import sys

# SHA-256 Implementation

# Initial Hash Values (First 32 bits of fractional parts of square roots of first 8 primes)
H_INIT = [
    0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
    0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19
]

# Round Constants (First 32 bits of fractional parts of cube roots of first 64 primes)
K = [
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2
]

def rotr(x, n):
    """Rotate Right x by n bits."""
    return ((x >> n) | (x << (32 - n))) & 0xffffffff

def shr(x, n):
    """Shift Right x by n bits."""
    return (x >> n) & 0xffffffff

def ch(x, y, z):
    """Choice function."""
    return (x & y) ^ (~x & z)

def maj(x, y, z):
    """Majority function."""
    return (x & y) ^ (x & z) ^ (y & z)

def big_sigma0(x):
    return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)

def big_sigma1(x):
    return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)

def small_sigma0(x):
    return rotr(x, 7) ^ rotr(x, 18) ^ shr(x, 3)

def small_sigma1(x):
    return rotr(x, 17) ^ rotr(x, 19) ^ shr(x, 10)

def sha256(message):
    """Computes the SHA-256 hash of a string message."""
    if isinstance(message, str):
        message = message.encode('utf-8')
    
    # Pre-processing
    length = len(message) * 8 # Length in bits
    
    # Append '1' bit (0x80 byte)
    message += b'\x80'
    
    # Append '0' bits until length = 448 mod 512
    # Current length in bytes
    while (len(message) * 8) % 512 != 448:
        message += b'\x00'
        
    # Append original length as 64-bit big-endian integer
    message += struct.pack('>Q', length)
    
    # Initialize Hash Values
    h = list(H_INIT)
    
    # Process the message in 512-bit (64-byte) blocks
    for i in range(0, len(message), 64):
        chunk = message[i:i+64]
        
        # Break chunk into sixteen 32-bit big-endian words w[0..15]
        w = list(struct.unpack('>16I', chunk))
        
        # Extend the sixteen 32-bit words into sixty-four 32-bit words
        for j in range(16, 64):
            val = small_sigma1(w[j-2]) + w[j-7] + small_sigma0(w[j-15]) + w[j-16]
            w.append(val & 0xffffffff)
            
        # Initialize working variables
        a, b, c, d, e, f, g, href = h
        
        # Main Loop
        for j in range(64):
            t1 = (href + big_sigma1(e) + ch(e, f, g) + K[j] + w[j]) & 0xffffffff
            t2 = (big_sigma0(a) + maj(a, b, c)) & 0xffffffff
            
            href = g
            g = f
            f = e
            e = (d + t1) & 0xffffffff
            d = c
            c = b
            b = a
            a = (t1 + t2) & 0xffffffff
            
        # Add the compressed chunk to the current hash value
        h[0] = (h[0] + a) & 0xffffffff
        h[1] = (h[1] + b) & 0xffffffff
        h[2] = (h[2] + c) & 0xffffffff
        h[3] = (h[3] + d) & 0xffffffff
        h[4] = (h[4] + e) & 0xffffffff
        h[5] = (h[5] + f) & 0xffffffff
        h[6] = (h[6] + g) & 0xffffffff
        h[7] = (h[7] + href) & 0xffffffff
        
    # Produce the final hash value (big-endian)
    return ''.join(f'{x:08x}' for x in h)

if __name__ == "__main__":
    print("=== SHA-256 Algorithm Simulation ===")
    
    message = "Hello SHA256 World!"
    print(f"Message: {message}")
    
    digest = sha256(message)
    print(f"Hash: {digest}")
    
    # Verification with a known output might be better, but self-consistency is hard to check without lib
    # Let's check against an empty string known hash
    empty_hash = sha256("")
    print(f"Empty String Hash: {empty_hash}")
    expected_empty = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
    
    if empty_hash == expected_empty:
         print("Verification Successful (Empty String Match)!")
    else:
         print("Verification Failed!")
