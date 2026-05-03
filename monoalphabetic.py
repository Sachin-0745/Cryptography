# Key mapping (A-Z)
key = "SHAIKLMNOPQRTUVWXYZBCDEFGJ"

# Create reverse mapping
reverse_key = {key[i]: chr(i + ord('A')) for i in range(26)}

def encrypt(text):
    result = ""
    for ch in text:
        if ch.isalpha():
            result += key[ord(ch.upper()) - ord('A')]
        else:
            result += ch
    return result

def decrypt(text):
    result = ""
    for ch in text:
        if ch.isalpha():
            result += reverse_key[ch.upper()]
        else:
            result += ch
    return result

text = input("Enter plain text: ")

enc = encrypt(text)
print("Encrypted:", enc)

print("Decrypted:", decrypt(enc))