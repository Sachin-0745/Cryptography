import math

# 🔹 Extended Euclidean Algorithm for modular inverse
def mod_inverse(e, phi):
    t, new_t = 0, 1
    r, new_r = phi, e

    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r

    if r > 1:
        return None
    if t < 0:
        t += phi

    return t


# 🔹 Key Generation
def generate_keys(p, q, e):
    n = p * q
    phi = (p - 1) * (q - 1)

    if math.gcd(e, phi) != 1:
        print("e is not coprime with φ(n), choose another e")
        return None

    d = mod_inverse(e, phi)

    print("\n--- Key Generation ---")
    print("n =", n)
    print("phi(n) =", phi)
    print("d =", d)

    print("\nPublic Key  = (e, n) =", (e, n))
    print("Private Key = (d, n) =", (d, n))

    return e, d, n


# 🔹 Encryption
def encrypt(m, e, n):
    return pow(m, e, n)


# 🔹 Decryption
def decrypt(c, d, n):
    return pow(c, d, n)


# 🔹 Main Program
p = int(input("Enter prime p: "))
q = int(input("Enter prime q: "))
e = int(input("Enter value of e: "))

keys = generate_keys(p, q, e)

if keys:
    e, d, n = keys

    m = int(input("\nEnter plaintext (number < n): "))

    if m >= n:
        print("Plaintext must be less than n")
    else:
        c = encrypt(m, e, n)
        print("\nEncrypted (Ciphertext) =", c)

        decrypted = decrypt(c, d, n)
        print("Decrypted (Plaintext) =", decrypted)