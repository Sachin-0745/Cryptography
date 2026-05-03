def encrypt(text):
    text = text.replace(" ", "")  # remove spaces

    rail1 = ""
    rail2 = ""

    for i in range(len(text)):
        if i % 2 == 0:
            rail1 += text[i]
        else:
            rail2 += text[i]

    return rail1 + rail2


def decrypt(cipher):
    n = len(cipher)

    # split into two rails
    if n % 2 == 0:
        mid = n // 2
    else:
        mid = (n + 1) // 2   # as in your notes

    rail1 = cipher[:mid]
    rail2 = cipher[mid:]

    result = ""
    i = j = 0

    for k in range(n):
        if k % 2 == 0:
            result += rail1[i]
            i += 1
        else:
            result += rail2[j]
            j += 1

    return result


# 🔹 Main
text = input("Enter plaintext: ")

cipher = encrypt(text)
print("\nCipher text:", cipher)

print("Decrypted:", decrypt(cipher))