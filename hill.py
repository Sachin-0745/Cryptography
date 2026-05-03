import math

def get_key_matrix(key):
    n = int(math.sqrt(len(key)))
    if n * n != len(key):
        raise ValueError("Invalid key length")

    key = key.upper()
    matrix = []
    k = 0
    for i in range(n):
        row = []
        for j in range(n):
            row.append(ord(key[k]) - ord('A'))
            k += 1
        matrix.append(row)
    return matrix, n

def encrypt(text, key_matrix, n):
    text = text.upper()
    p = [ord(text[i]) - ord('A') for i in range(n)]
    c = []

    for i in range(n):
        val = 0
        for j in range(n):
            val += key_matrix[i][j] * p[j]
        c.append(val % 26)

    return "".join(chr(x + ord('A')) for x in c)

text = input("Enter plain text: ")
key = input("Enter key: ")

matrix, n = get_key_matrix(key)
print("Cipher text:", encrypt(text, matrix, n))