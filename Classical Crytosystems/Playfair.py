import string

def generate_playfair_matrix(key):
    key = key.upper().replace("J", "I")
    seen = set()
    matrix = []

    for c in key + string.ascii_uppercase:
        if c not in seen and c != "J":
            seen.add(c)
            matrix.append(c)

    return [matrix[i:i+5] for i in range(0, 25, 5)]


def playfair_encrypt(plaintext, key):
    matrix = generate_playfair_matrix(key)
    pos = {matrix[r][c]: (r, c) for r in range(5) for c in range(5)}

    text = plaintext.upper().replace("J", "I")
    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else "X"
        if a == b:
            pairs.append((a, "X"))
            i += 1
        else:
            pairs.append((a, b))
            i += 2

    cipher = ""
    for a, b in pairs:
        ra, ca = pos[a]
        rb, cb = pos[b]
        if ra == rb:
            cipher += matrix[ra][(ca+1)%5] + matrix[rb][(cb+1)%5]
        elif ca == cb:
            cipher += matrix[(ra+1)%5][ca] + matrix[(rb+1)%5][cb]
        else:
            cipher += matrix[ra][cb] + matrix[rb][ca]
    return cipher


# Demo
P = "INSTRUMENTS"
K = "MONARCHY"
print("Cipher:", playfair_encrypt(P, K))
