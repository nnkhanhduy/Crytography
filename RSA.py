import random
import sys

# RSA Implementation

def gcd(a, b):
    """Euclidean algorithm to find greatest common divisor."""
    while b:
        a, b = b, a % b
    return a

def extended_gcd(a, b):
    """Extended Euclidean Algorithm.
    Returns (g, x, y) such that ax + by = g = gcd(a, b).
    """
    if a == 0:
        return b, 0, 1
    else:
        g, y, x = extended_gcd(b % a, a)
        return g, x - (b // a) * y, y

def modinv(a, m):
    """Modular inverse using extended Euclidean algorithm.
    Returns x such that (a * x) % m == 1.
    """
    g, x, y = extended_gcd(a, m)
    if g != 1:
        raise Exception('modular inverse does not exist')
    else:
        return x % m

def is_prime(n, k=5):
    """Miller-Rabin primality test.
    k is the number of rounds of testing.
    """
    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0: return False

    # Find r and d such that n - 1 = 2^r * d
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2

    for _ in range(k):
        a = random.randint(2, n - 2)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def generate_prime(bits):
    """Generates a prime number with the specified number of bits."""
    while True:
        # Generate a random odd number
        n = random.getrandbits(bits)
        if n % 2 == 0: 
            n += 1
        
        # Make sure it has the correct number of bits
        mask = (1 << (bits - 1)) | 1
        n |= mask
        
        if is_prime(n):
            return n

def generate_keypair(bits=1024):
    """Generates a public/private key pair."""
    # 1. Generate two distinct primes p and q
    p = generate_prime(bits // 2)
    q = generate_prime(bits // 2)
    while p == q:
        q = generate_prime(bits // 2)
        
    # 2. Compute n = pq
    n = p * q
    
    # 3. Compute Euler's totient function phi(n) = (p-1)(q-1)
    phi = (p - 1) * (q - 1)
    
    # 4. Choose an integer e such that 1 < e < phi(n) and gcd(e, phi(n)) = 1
    # Common choice is 65537
    e = 65537
    # Ensure gcd(e, phi) == 1 (it usually is for 65537 unless p or q % e == 1)
    if gcd(e, phi) != 1:
        # Fallback to random choice if 65537 doesn't work (rare)
        while True:
            e = random.randrange(2, phi)
            if gcd(e, phi) == 1:
                break
                
    # 5. Determine d as d = e^-1 mod phi(n)
    d = modinv(e, phi)
    
    # Return ((e, n), (d, n))
    return ((e, n), (d, n))

def encrypt(public_key, plaintext):
    """Encrypts a plaintext string using the public key."""
    e, n = public_key
    # Convert string to integer
    # Simplest way: interpret bytes as integer
    # Note: message must be smaller than modulus n
    
    message_int = int.from_bytes(plaintext.encode('utf-8'), 'big')
    
    if message_int >= n:
        raise ValueError("Message too long for key size")
        
    cipher_int = pow(message_int, e, n)
    return cipher_int

def decrypt(private_key, ciphertext_int):
    """Decrypts a ciphertext integer using the private key."""
    d, n = private_key
    
    message_int = pow(ciphertext_int, d, n)
    
    # Convert integer back to bytes
    # We need to know the length of the bytes. 
    # (message_int.bit_length() + 7) // 8 calculates bytes needed.
    byte_len = (message_int.bit_length() + 7) // 8
    message_bytes = message_int.to_bytes(byte_len, 'big')
    
    return message_bytes.decode('utf-8')

if __name__ == "__main__":
    print("=== RSA Algorithm Simulation ===")
    
    # Generate keys (using small bits for speed in demo, e.g., 512)
    print("Generating keys (512 bits)...")
    public_key, private_key = generate_keypair(512)
    
    print(f"Public Key (e, n): ({public_key[0]}, {public_key[1]})")
    # print(f"Private Key (d, n): ({private_key[0]}, {private_key[1]})") # Keep private!
    
    message = "Hello RSA World!"
    print(f"\nOriginal Message: {message}")
    
    # Encrypt
    encrypted_msg = encrypt(public_key, message)
    print(f"Encrypted message (int): {encrypted_msg}")
    
    # Decrypt
    decrypted_msg = decrypt(private_key, encrypted_msg)
    print(f"Decrypted message: {decrypted_msg}")
    
    assert message == decrypted_msg
    print("\nVerification Successful!")
