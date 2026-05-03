def encrypt(text, key):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = 'a' if ch.islower() else 'A'
            result += chr((ord(ch) - ord(base) + key) % 26 + ord(base))
        else:
            result += ch
    return result

def decrypt(text, key):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = 'a' if ch.islower() else 'A'
            result += chr((ord(ch) - ord(base) - key) % 26 + ord(base))
        else:
            result += ch
    return result

text = input("Enter text: ")
key = int(input("Enter key: "))

encrypted = encrypt(text, key)
print("Encrypted:", encrypted)

print("Decrypted:", decrypt(encrypted, key))