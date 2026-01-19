def caesar_encrypt(plaintext, k):
    result = ""
    for c in plaintext:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            result += chr((ord(c) - base + k) % 26 + base)
        else:
            result += c
    return result


def caesar_decrypt(ciphertext, k):
    return caesar_encrypt(ciphertext, -k)


# Demo
P = "HELLO"
k = 3
C = caesar_encrypt(P, k)
print("Cipher:", C)
print("Decrypt:", caesar_decrypt(C, k))
