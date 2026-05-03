def generate_key_matrix(key):
    key = key.upper().replace("J", "I")
    used = set()
    matrix = []

    # Add key
    for ch in key:
        if ch.isalpha() and ch not in used:
            used.add(ch)
            matrix.append(ch)

    # Add remaining letters
    for ch in "ABCDEFGHIKLMNOPQRSTUVWXYZ":  # J excluded
        if ch not in used:
            matrix.append(ch)

    # Convert to 5x5
    return [matrix[i:i+5] for i in range(0, 25, 5)]


def display_matrix(matrix):
    print("\nKey Matrix:")
    for row in matrix:
        display_row = []
        for ch in row:
            if ch == 'I':
                display_row.append("I/J")   # show combined
            else:
                display_row.append(ch)
        print(display_row)


def find_position(matrix, ch):
    if ch == 'J':
        ch = 'I'
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == ch:
                return i, j


def prepare_text(text):
    text = text.upper().replace("J", "I")
    result = ""
    i = 0

    while i < len(text):
        a = text[i]

        if i + 1 < len(text):
            b = text[i + 1]
            if a == b:
                result += a + "X"
                i += 1
            else:
                result += a + b
                i += 2
        else:
            result += a + "X"
            i += 1

    return result


def encrypt(text, matrix):
    text = prepare_text(text)
    cipher = ""

    for i in range(0, len(text), 2):
        a, b = text[i], text[i+1]
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            cipher += matrix[r1][(c1 + 1) % 5]
            cipher += matrix[r2][(c2 + 1) % 5]
        elif c1 == c2:
            cipher += matrix[(r1 + 1) % 5][c1]
            cipher += matrix[(r2 + 1) % 5][c2]
        else:
            cipher += matrix[r1][c2]
            cipher += matrix[r2][c1]

    return cipher


def decrypt(cipher, matrix):
    text = ""

    for i in range(0, len(cipher), 2):
        a, b = cipher[i], cipher[i+1]
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            text += matrix[r1][(c1 - 1) % 5]
            text += matrix[r2][(c2 - 1) % 5]
        elif c1 == c2:
            text += matrix[(r1 - 1) % 5][c1]
            text += matrix[(r2 - 1) % 5][c2]
        else:
            text += matrix[r1][c2]
            text += matrix[r2][c1]

    return remove_filler_x(text)


def remove_filler_x(text):
    result = ""

    i = 0
    while i < len(text):
        if (i < len(text) - 2 and
            text[i] == text[i+2] and
            text[i+1] == 'X'):
            result += text[i]
            i += 2   # skip filler X
        else:
            result += text[i]
            i += 1

    # remove trailing X (padding)
    if result.endswith('X'):
        result = result[:-1]

    return result


# 🔹 Main
key = input("Enter key: ")
plaintext = input("Enter plaintext: ")

matrix = generate_key_matrix(key)
display_matrix(matrix)

cipher = encrypt(plaintext, matrix)
print("\nEncrypted:", cipher)

decrypted = decrypt(cipher, matrix)
print("Decrypted:", decrypted)