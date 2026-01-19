def vigenere_encrypt(plaintext, key):
    result = ""
    key = key.upper()
    j = 0

    for c in plaintext.upper():
        if c.isalpha():
            p = ord(c) - 65
            k = ord(key[j % len(key)]) - 65
            result += chr((p + k) % 26 + 65)
            j += 1
        else:
            result += c
    return result


def vigenere_decrypt(ciphertext, key):
    result = ""
    key = key.upper()
    j = 0

    for c in ciphertext.upper():
        if c.isalpha():
            c_val = ord(c) - 65
            k = ord(key[j % len(key)]) - 65
            result += chr((c_val - k) % 26 + 65)
            j += 1
        else:
            result += c
    return result


# Demo
P = "ATTACKATDAWN"
K = "LEMON"
C = vigenere_encrypt(P, K)
print("Cipher:", C)
print("Decrypt:", vigenere_decrypt(C, K))
