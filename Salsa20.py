import struct
import sys

# Salsa20 Implementation

def rotl(val, bits):
    """Bitwise rotate left."""
    return ((val << bits) & 0xffffffff) | (val >> (32 - bits))

def quarter_round(a, b, c, d):
    """The Salsa20 quarter round."""
    b ^= rotl((a + d) & 0xffffffff, 7)
    c ^= rotl((b + a) & 0xffffffff, 9)
    d ^= rotl((c + b) & 0xffffffff, 13)
    a ^= rotl((d + c) & 0xffffffff, 18)
    return a, b, c, d

def salsa20_block(key, nonce, block_counter):
    """
    Generates a 64-byte block.
    Key: 32 bytes (256 bits)
    Nonce: 8 bytes
    Block Counter: 8 bytes (integer or bytes)
    """
    if len(key) != 32:
        raise ValueError("Key must be 32 bytes")
    if len(nonce) != 8:
        raise ValueError("Nonce must be 8 bytes")
        
    # Constants for 32-byte key ("expand 32-byte k")
    start_const = b"expand 32-byte k" 
    # ints: 0x61707865, 0x3320646e, 0x79622d32, 0x6b206574
    # Little endian
    
    sigma = [0x61707865, 0x3320646e, 0x79622d32, 0x6b206574]
    
    k = list(struct.unpack('<8I', key))
    n = list(struct.unpack('<2I', nonce))
    
    # Handle block counter (can be passed as int or 8 bytes)
    if isinstance(block_counter, int):
        c = [block_counter & 0xffffffff, (block_counter >> 32) & 0xffffffff]
    else:
        c = list(struct.unpack('<2I', block_counter))
        
    # Initial state
    # 0: sigma[0], 1: k[0], 2: k[1], 3: k[2]
    # 4: k[3], 5: sigma[1], 6: n[0], 7: n[1]
    # 8: c[0], 9: c[1], 10: sigma[2], 11: k[4]
    # 12: k[5], 13: k[6], 14: k[7], 15: sigma[3]
    
    x = [0] * 16
    x[0] = sigma[0]
    x[1] = k[0]
    x[2] = k[1]
    x[3] = k[2]
    x[4] = k[3]
    x[5] = sigma[1]
    x[6] = n[0]
    x[7] = n[1]
    x[8] = c[0] # Low 32 bits of position
    x[9] = c[1] # High 32 bits of position
    x[10] = sigma[2]
    x[11] = k[4]
    x[12] = k[5]
    x[13] = k[6]
    x[14] = k[7]
    x[15] = sigma[3]
    
    input_state = list(x)
    
    # 20 rounds (10 double rounds)
    for _ in range(10):
        # Column round
        x[0], x[4], x[8], x[12] = quarter_round(x[0], x[4], x[8], x[12])
        x[5], x[9], x[13], x[1] = quarter_round(x[5], x[9], x[13], x[1])
        x[10], x[14], x[2], x[6] = quarter_round(x[10], x[14], x[2], x[6])
        x[15], x[3], x[7], x[11] = quarter_round(x[15], x[3], x[7], x[11])
        
        # Row round
        x[0], x[1], x[2], x[3] = quarter_round(x[0], x[1], x[2], x[3])
        x[5], x[6], x[7], x[4] = quarter_round(x[5], x[6], x[7], x[4])
        x[10], x[11], x[8], x[9] = quarter_round(x[10], x[11], x[8], x[9])
        x[15], x[12], x[13], x[14] = quarter_round(x[15], x[12], x[13], x[14])
        
    # Add initial state to result
    output = []
    for i in range(16):
        val = (x[i] + input_state[i]) & 0xffffffff
        output.append(val)
        
    # Pack back to bytes
    return struct.pack('<16I', *output)

def salsa20_encrypt(plaintext, key, nonce):
    """Encrypts (or decrypts) plaintext using Salsa20."""
    # Ensure key is bytes
    if isinstance(key, str):
        key = key.encode('utf-8')
    # Pad key if needed (simple padding for demo purposes, 
    # normally key should be 32 bytes provided by user)
    if len(key) < 32:
        key = key.ljust(32, b'\0')
    elif len(key) > 32:
        key = key[:32]
        
    # Ensure nonce is bytes
    if isinstance(nonce, str):
        nonce = nonce.encode('utf-8')
    if len(nonce) < 8:
        nonce = nonce.ljust(8, b'\0')
    elif len(nonce) > 8:
        nonce = nonce[:8]
        
    # Process text
    if isinstance(plaintext, str):
        plaintext_bytes = plaintext.encode('utf-8')
    else:
        plaintext_bytes = plaintext
        
    ciphertext = bytearray()
    
    # Counter starts at 0
    # In full implementation, nonce + counter is often handled as 64-bit Nonce + 64-bit Counter
    num_blocks = (len(plaintext_bytes) + 63) // 64
    
    for i in range(num_blocks):
        keystream = salsa20_block(key, nonce, i)
        
        block = plaintext_bytes[i*64 : (i+1)*64]
        
        for j in range(len(block)):
            ciphertext.append(block[j] ^ keystream[j])
            
    return ciphertext

def bytes_to_hex(b):
    return ''.join(f'{x:02x}' for x in b)

def hex_to_bytes(h):
    return bytes.fromhex(h)

if __name__ == "__main__":
    print("=== Salsa20 Algorithm Simulation ===")
    
    # 32 byte key
    key = b"This is a 32-byte key for Salsa!" 
    nonce = b"12345678" # 8 byte nonce
    
    message = "Hello Salsa20! This is a stream cipher test."
    print(f"Original Text: {message}")
    print(f"Key: {key}")
    print(f"Nonce: {nonce}")
    
    encrypted = salsa20_encrypt(message, key, nonce)
    print(f"Encrypted (Hex): {bytes_to_hex(encrypted)}")
    
    decrypted = salsa20_encrypt(encrypted, key, nonce)
    print(f"Decrypted: {decrypted.decode('utf-8')}")
    
    assert message == decrypted.decode('utf-8')
    print("\nVerification Successful!")
