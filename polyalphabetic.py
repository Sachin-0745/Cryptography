def generate_key(text, key):
    key = list(key)
    if len(text) == len(key):
        return "".join(key)
    else:
        for i in range(len(text) - len(key)):
            key.append(key[i % len(key)])
    return "".join(key)

def encrypt(text, key):
    new_key = generate_key(text, key)
    result = ""

    for i in range(len(text)):
        if text[i].isalpha():
            val = (ord(text[i].upper()) + ord(new_key[i].upper()) - 2 * ord('A')) % 26
            result += chr(val + ord('A'))
        else:
            result += text[i]
    return result

def decrypt(text, key):
    new_key = generate_key(text, key)
    result = ""

    for i in range(len(text)):
        if text[i].isalpha():
            val = (ord(text[i].upper()) - ord(new_key[i].upper()) + 26) % 26
            result += chr(val + ord('A'))
        else:
            result += text[i]
    return result

text = input("Enter plain text: ")
key = input("Enter key: ")

encrypted = encrypt(text, key)
print("Cipher text:", encrypted)

print("Decrypted:", decrypt(encrypted, key))